"""Tests for the deterministic core. None of them call a model."""
import io
import json
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from obs import CORPUS, RATE  # noqa: E402
from obs import parse, shard, validate, score, server  # noqa: E402
from obs import __main__ as cli  # noqa: E402

RAW = """Message-ID: <1.2@x>
Date: Tue, 11 Dec 2001 06:13:39 -0800 (PST)
From: a.b@enron.com
To: c.d@enron.com
Subject: RE: FW: Centana Storage Deal

Rita,

We are getting the contracts and counter parties
activated so they can be pathed.
> quoted line one
> quoted line two
"""


def write_corpus(tmp: Path, files: dict) -> Path:
    for rel, text in files.items():
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    return tmp


class DateTests(unittest.TestCase):
    def test_rfc_date(self):
        iso, issue = parse.parse_date("Tue, 11 Dec 2001 06:13:39 -0800 (PST)")
        self.assertEqual(iso, "2001-12-11T14:13:39+00:00")
        self.assertIsNone(issue)

    def test_fallback_formats(self):
        self.assertTrue(parse.parse_date("7/13/01 2:00 PM")[0].startswith("2001-07-13"))
        self.assertTrue(parse.parse_date("3/15/02")[0].startswith("2002-03-15"))

    def test_rejects_impossible_and_out_of_range(self):
        self.assertIsNone(parse.parse_date("Tues, 32 Febuary 2001 25:61:00")[0])
        self.assertIsNone(parse.parse_date("Wed, 12 Mar 2031 08:14:00 -0600")[0])
        self.assertEqual(parse.parse_date("")[1], "missing")


class ParseTests(unittest.TestCase):
    def test_thread_key_strips_prefixes(self):
        self.assertEqual(parse.thread_key("RE: FW: Centana  Storage Deal"), "centana storage deal")

    def test_duplicates_by_body_and_by_message_id(self):
        with tempfile.TemporaryDirectory() as d:
            root = write_corpus(Path(d), {
                "a/inbox/1.": RAW,
                "b/sent/1.": RAW.replace("<1.2@x>", "<9.9@x>"),        # same content, new id
                "b/sent/2.": RAW.replace("Rita,", "Bob,"),             # same id, edited body
                "b/sent/3.": RAW.replace("<1.2@x>", "<3.3@x>").replace("Rita,", "Sam,"),
            })
            ms = {m.id: m for m in parse.parse_corpus(root)}
            self.assertIsNone(ms["a/inbox/1."].duplicate_of)
            self.assertEqual(ms["b/sent/1."].duplicate_of, "a/inbox/1.")
            self.assertEqual(ms["b/sent/2."].duplicate_of, "a/inbox/1.")
            self.assertIsNone(ms["b/sent/3."].duplicate_of)

    def test_numeric_file_order(self):
        with tempfile.TemporaryDirectory() as d:
            root = write_corpus(Path(d), {"x/10.": RAW, "x/9.": RAW, "x/100.": RAW})
            self.assertEqual([p.name for p in parse.corpus_files(root)], ["9.", "10.", "100."])


class CitationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = write_corpus(Path(self.tmp.name), {"m/1.": RAW})
        validate.raw_norm.cache_clear()

    def tearDown(self):
        self.tmp.cleanup()

    def test_verbatim_across_line_break(self):
        self.assertIsNone(validate.check_citation(
            "m/1.", "counter parties activated so they can be pathed", self.root))

    def test_across_reply_markers(self):
        self.assertIsNone(validate.check_citation("m/1.", "quoted line one quoted line two", self.root))

    def test_paraphrase_rejected(self):
        self.assertIn("not found", validate.check_citation(
            "m/1.", "counterparties are being activated for pathing", self.root))

    def test_missing_message_and_traversal(self):
        self.assertIn("no such", validate.check_citation("m/2.", "anything at all here", self.root))
        self.assertIn("no such", validate.check_citation("../../etc/passwd", "root:x:0:0:root", self.root))

    def test_short_quote_rejected(self):
        self.assertIn("shorter", validate.check_citation("m/1.", "Rita", self.root))

    def test_findings_drop_bad_evidence(self):
        data = {"observations": [
            {"process": "good", "evidence": [
                {"msg": "m/1.", "quote": "We are getting the contracts", "signal": "request"},
                {"msg": "m/1.", "quote": "invented sentence that is not there", "signal": "request"}]},
            {"process": "all bad", "evidence": [
                {"msg": "m/1.", "quote": "invented sentence that is not there"}]}]}
        clean, errs = validate.validate_findings(data, self.root)
        self.assertEqual(len(clean["observations"]), 1)
        self.assertEqual(len(clean["observations"][0]["evidence"]), 1)
        self.assertEqual(len(errs), 3)

    def test_draft_citation_numbers(self):
        d = {"process_id": "P01", "title": "t", "artifact_type": "sop",
             "body_markdown": "Step one [1]. Step two [2].",
             "citations": [{"msg": "m/1.", "quote": "We are getting the contracts"}]}
        errs = validate.validate_draft(d, self.root)
        self.assertTrue(any("[2]" in e for e in errs))


class ProcessSchemaTests(unittest.TestCase):
    def test_ranges_and_refs(self):
        good = {"id": "P01", "observation_refs": ["shard-001#0"], "minutes_per_occurrence": 30,
                "automatable_share": 0.5, "opportunity": {"artifact_type": "sop"}}
        self.assertEqual(validate.validate_processes({"processes": [good]}, {"shard-001#0"}), [])
        bad = {**good, "minutes_per_occurrence": 0, "automatable_share": 1.5,
               "observation_refs": ["shard-999#0"], "opportunity": {"artifact_type": "poem"}}
        self.assertEqual(len(validate.validate_processes({"processes": [bad]}, {"shard-001#0"})), 4)


class ScoreTests(unittest.TestCase):
    def msg(self, i, date, thread):
        return parse.Message(id=f"m/{i}.", message_id=str(i), date=date, date_raw="", date_issue=None,
                             sender="a@x", recipients=["b@x"], subject=thread, thread_key=thread,
                             body="", body_chars=0, content_hash=str(i))

    def test_arithmetic(self):
        hours, dollars = score.money(occ_per_month=4, minutes=30, share=0.5)
        self.assertEqual(hours, 1.0)
        self.assertEqual(dollars, RATE)

    def test_span_floor_and_threads(self):
        ms = [self.msg(1, "2001-01-01T00:00:00+00:00", "t1"),
              self.msg(2, "2001-01-05T00:00:00+00:00", "t1"),
              self.msg(3, "2001-07-02T00:00:00+00:00", "t2")]
        by_id = {m.id: m for m in ms}
        proc = {"id": "P01", "minutes_per_occurrence": 60, "automatable_share": 0.5}
        ev = [{"msg": m.id, "quote": "q" * 20, "signal": "stall"} for m in ms]
        s = score.score_process(proc, ev, by_id, score.index_threads(ms))
        self.assertEqual(s["occurrences"], 3)               # three thread-days in two threads
        self.assertAlmostEqual(s["span_months"], 182 / 30.44, places=1)
        expected_h = round(3 / (182 / 30.44) * 60 * 0.5 / 60, 1)
        self.assertEqual(s["hours_per_month"], expected_h)
        self.assertEqual(s["stalled_thread_count"], 1)     # t1 has a 4-day gap
        self.assertEqual(score.span_months(["2001-01-01T00:00:00+00:00"]), 1.0)

    def test_whole_thread_counts_and_ownership(self):
        ms = [self.msg(i, f"2001-01-{i:02d}T00:00:00+00:00", "daily noms") for i in range(1, 11)]
        by_id = {m.id: m for m in ms}
        proc = {"id": "P01", "minutes_per_occurrence": 60, "automatable_share": 1.0}
        ev = [{"msg": "m/1.", "quote": "q" * 20, "signal": "request"}]   # one citation
        s = score.score_process(proc, ev, by_id, score.index_threads(ms))
        self.assertEqual(s["occurrences"], 10)              # the cited thread's ten days
        owned = score.assign_threads({"P01": ev, "P02": ev + [{"msg": "m/2.", "quote": "x"}]}, by_id)
        self.assertEqual(owned["P02"], {"daily noms"})      # more citations wins
        s1 = score.score_process(proc, ev, by_id, score.index_threads(ms), owned.get("P01", set()))
        self.assertEqual(s1["occurrences"], 0)              # never counted twice

    def test_sample_gap_adjustment(self):
        ms = [self.msg(1, "2001-01-01T00:00:00+00:00", "t1")]
        ms[0].folder = "x/logistics"
        proc = {"id": "P01", "minutes_per_occurrence": 60, "automatable_share": 1.0}
        ev = [{"msg": "m/1.", "quote": "q" * 20, "signal": "request"}]
        s = score.score_process(proc, ev, {"m/1.": ms[0]}, score.index_threads(ms), None, {"x/logistics": 0.5})
        self.assertEqual(s["adjusted_occurrences"], 2.0)
        self.assertEqual(s["dollars_per_month"] * 2, s["adjusted_dollars_per_month"])

    def test_rank_order(self):
        r = score.rank([{"id": "a", "dollars_per_month": 5}, {"id": "b", "dollars_per_month": 9}])
        self.assertEqual([p["id"] for p in r], ["b", "a"])
        self.assertEqual(r[0]["rank"], 1)


class CorpusTests(unittest.TestCase):
    """Run against the real corpus: every message is read and lands in exactly one shard."""

    @classmethod
    def setUpClass(cls):
        cls.msgs = parse.parse_corpus(CORPUS)
        cls.shards = shard.build_shards(cls.msgs)

    def test_reads_every_file(self):
        self.assertEqual(len(self.msgs), 3240)

    def test_every_canonical_message_in_one_shard(self):
        ids = [i for s in self.shards for i in s["ids"]]
        canon = {m.id for m in self.msgs if not m.duplicate_of}
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), canon)

    def test_shards_fit_one_read(self):
        self.assertTrue(all(len(s["text"]) <= shard.SHARD_CHARS + shard.BODY_CAP + 2000 for s in self.shards))

    def test_huge_message_is_summarised(self):
        big = next(m for m in self.msgs if m.id == "farmer-d/logistics/3221.")
        body, notes = shard.compact_body(big)
        self.assertLess(len(body), shard.BODY_CAP + 1)
        self.assertTrue(any("tabular" in n for n in notes))

    def test_shards_are_stable(self):
        again = shard.build_shards(parse.parse_corpus(CORPUS))
        self.assertEqual([s["hash"] for s in again], [s["hash"] for s in self.shards])


class HookTests(unittest.TestCase):
    def test_ignores_files_outside_work(self):
        with mock.patch("sys.stdin", io.StringIO(json.dumps({"tool_input": {"file_path": "/tmp/x.json"}}))):
            self.assertEqual(cli.cmd_hook(), 0)


class ServerTests(unittest.TestCase):
    def test_endpoints_and_drill_through(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            corpus = write_corpus(out / "corpus", {"m/1.": RAW})
            quote = "counter parties activated"
            (out / "data.json").write_text(json.dumps({
                "processes": [{"id": "P01", "name": "Deal entry", "evidence": [{"msg": "m/1.", "quote": quote}]}],
                "artifacts": []}))
            with mock.patch.object(server, "OUT", out), mock.patch.object(server, "CORPUS", corpus):
                srv = server.make_server(0)
                t = threading.Thread(target=srv.serve_forever, daemon=True)
                t.start()
                base = f"http://127.0.0.1:{srv.server_address[1]}"
                try:
                    self.assertIn(b"Where the company loses time", urllib.request.urlopen(base + "/").read())
                    r = json.loads(urllib.request.urlopen(base + "/api/msg?id=m/1.").read())
                    s, e = r["citations"][0]["spans"][0]
                    self.assertEqual(" ".join(r["raw"][s:e].split()), quote)
                    with self.assertRaises(urllib.error.HTTPError):
                        urllib.request.urlopen(base + "/api/msg?id=../../etc/passwd")
                finally:
                    srv.shutdown()


if __name__ == "__main__":
    unittest.main()
