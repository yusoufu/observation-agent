"""Command line for the deterministic stages. Claude Code calls these; so can you.

    python3 -m obs prep            parse + dedup + shard (idempotent)
    python3 -m obs pending         shards that still need a subagent
    python3 -m obs check SHARD     validate one findings file (or 'all')
    python3 -m obs synth-input     compact observation list for the synthesizer
    python3 -m obs synth-needed    exit 0 if processes.json must be (re)built
    python3 -m obs check-processes validate work/processes.json
    python3 -m obs score           hours/dollars, ranking, artifact queue
    python3 -m obs draft-pending   processes that still need an artifact
    python3 -m obs check-draft F   validate one draft file
    python3 -m obs build           report, data.json, artifacts into out/
    python3 -m obs verify [N]      re-check N random shipped claims against raw files
    python3 -m obs serve [PORT]    dashboard on localhost
    python3 -m obs hook            PostToolUse hook entry point (reads JSON on stdin)
"""
from __future__ import annotations

import hashlib
import json
import random
import sys
import time
from pathlib import Path

from . import CORPUS, OUT, WORK, RATE
from .parse import parse_corpus, Message
from .shard import build_shards, write_shards
from .validate import (validate_findings, validate_processes, validate_draft,
                       check_citation, load_json)
from .score import score_process, index_threads, rank, assign_threads

# An artifact costs a person about 35 minutes to review and adopt (~$50 at $85/h). It is worth
# drafting when the opportunity repays that review within a month with a 2x margin: $100/month.
ARTIFACT_MIN_DOLLARS = 100
ARTIFACT_MAX = 8              # and never more than this many


# ---------- helpers ----------

def log(event: str, **kw):
    (WORK / "logs").mkdir(parents=True, exist_ok=True)
    rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "event": event, **kw}
    with open(WORK / "logs" / "events.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")


def sha(obj) -> str:
    return hashlib.sha1(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:16]


def load_messages() -> list[Message]:
    cache = WORK / "messages.json"
    if cache.exists():
        data = json.loads(cache.read_text())
        return [Message(**d) for d in data]
    return parse_corpus(CORPUS)


def findings_path(shard: str) -> Path:
    return WORK / "findings" / f"{shard}.json"


def shard_manifest() -> dict:
    return json.loads((WORK / "shards.json").read_text())


def folder_coverage() -> dict:
    """Files in each folder are numbered 1..N by the original export. Files present / highest
    number estimates how much of that folder this archive kept."""
    nums: dict[str, list[int]] = {}
    for p in CORPUS.rglob("*"):
        if p.is_file() and p.name.rstrip(".").isdigit():
            nums.setdefault(p.parent.relative_to(CORPUS).as_posix(), []).append(int(p.name.rstrip(".")))
    return {f: {"present": len(v), "highest": max(v), "share": round(len(v) / max(v), 3)}
            for f, v in sorted(nums.items())}


# ---------- stages ----------

def cmd_prep():
    t = time.time()
    msgs = parse_corpus(CORPUS)
    WORK.mkdir(exist_ok=True)
    (WORK / "messages.json").write_text(json.dumps([m.to_dict() for m in msgs]))
    shards = build_shards(msgs)
    manifest = write_shards(shards, WORK)
    canon = [m for m in msgs if not m.duplicate_of]
    in_shards = {i for s in manifest.values() for i in s["ids"]}
    coverage = {
        "files": len(msgs),
        "canonical": len(canon),
        "duplicates": len(msgs) - len(canon),
        "in_shards": len(in_shards),
        "unaccounted": sorted({m.id for m in canon} - in_shards),
        "date_issues": [{"id": m.id, "raw": m.date_raw, "issue": m.date_issue}
                        for m in msgs if m.date_issue],
        "duplicate_map": {m.id: m.duplicate_of for m in msgs if m.duplicate_of},
        "corpus_hash": sha([m.content_hash for m in msgs]),
        "folder_coverage": folder_coverage(),
    }
    (WORK / "coverage.json").write_text(json.dumps(coverage, indent=1))
    assert not coverage["unaccounted"], "every canonical message must sit in a shard"
    log("prep", files=len(msgs), canonical=len(canon), shards=len(manifest),
        seconds=round(time.time() - t, 1))
    print(f"parsed {len(msgs)} files: {len(canon)} canonical, {coverage['duplicates']} duplicates, "
          f"{len(coverage['date_issues'])} unusable dates -> {len(manifest)} shards")


def shard_status(name: str, info: dict) -> str:
    p = findings_path(name)
    if not p.exists():
        return "missing"
    try:
        data = load_json(p)
    except json.JSONDecodeError:
        return "invalid-json"
    if data.get("shard_hash") != info["hash"]:
        return "stale"
    if not data.get("observations") and not data.get("no_recurring_work"):
        return "empty"
    return "done"


def cmd_pending():
    man = shard_manifest()
    todo = [n for n, i in man.items() if shard_status(n, i) != "done"]
    done = len(man) - len(todo)
    log("pending", done=done, todo=len(todo))
    print(json.dumps({"done": done, "todo": todo, "hashes": {n: man[n]["hash"] for n in todo}}))


def cmd_check(target: str):
    man = shard_manifest()
    names = list(man) if target == "all" else [target]
    bad = 0
    for n in names:
        p = findings_path(n)
        if not p.exists():
            print(f"{n}: missing")
            bad += 1
            continue
        try:
            data = load_json(p)
        except json.JSONDecodeError as e:
            print(f"{n}: invalid JSON: {e}")
            bad += 1
            continue
        _, errs = validate_findings(data)
        st = shard_status(n, man[n])
        print(f"{n}: {st}, {len(data.get('observations', []))} observations, {len(errs)} citation problems")
        for e in errs[:20]:
            print("   -", e)
        bad += st != "done"
    return 1 if bad else 0


def all_observations() -> dict[str, dict]:
    """ref -> validated observation, across every findings file. Bad evidence never gets past here."""
    obs, dropped = {}, 0
    for p in sorted((WORK / "findings").glob("shard-*.json")):
        data, errs = validate_findings(load_json(p))
        dropped += len(errs)
        for i, o in enumerate(data["observations"]):
            obs[f"{p.stem}#{i}"] = o
    return obs


def cmd_synth_input():
    obs = all_observations()
    msgs = {m.id: m for m in load_messages()}
    lines = ["# Observations from every shard (validated citations only)",
             f"# {len(obs)} observations. Refs look like shard-007#3.\n"]
    for ref, o in obs.items():
        dates = sorted(msgs[e["msg"]].date[:10] for e in o["evidence"]
                       if e["msg"] in msgs and msgs[e["msg"]].date)
        span = f"{dates[0]}..{dates[-1]}" if dates else "undated"
        sig = ",".join(sorted({e["signal"] for e in o["evidence"]}))
        q = o["evidence"][0]["quote"].replace("\n", " ")[:110]
        lines.append(f"- {ref} | {o['process']} | {len(o['evidence'])} msgs {span} | {sig}\n"
                     f"  {str(o.get('description', ''))[:220]}\n  e.g. \"{q}\"")
    text = "\n".join(lines) + "\n"
    (WORK / "synth_input.md").write_text(text)
    (WORK / "synth_input.hash").write_text(sha(sorted(obs)) + sha(text))
    log("synth-input", observations=len(obs), chars=len(text))
    print(f"wrote work/synth_input.md: {len(obs)} observations, {len(text)} chars")


def cmd_synth_needed():
    p = WORK / "processes.json"
    h = (WORK / "synth_input.hash").read_text()
    if p.exists():
        try:
            data = load_json(p)
            if data.get("input_hash") == h and not validate_processes(data, set(all_observations())):
                print("cached: processes.json matches current observations")
                return 1
        except json.JSONDecodeError:
            pass
    print(f"needed: input_hash={h}")
    return 0


def cmd_check_processes():
    data = load_json(WORK / "processes.json")
    errs = validate_processes(data, set(all_observations()))
    for e in errs:
        print("-", e)
    print("ok" if not errs else f"{len(errs)} problems")
    return 1 if errs else 0


def cmd_score():
    msgs = load_messages()
    by_id = {m.id: m for m in msgs}
    threads = index_threads(msgs)
    obs = all_observations()
    procs = load_json(WORK / "processes.json")["processes"]
    pev = {}
    for p in procs:
        ev, seen = [], set()
        for ref in p["observation_refs"]:
            for e in obs.get(ref, {}).get("evidence", []):
                k = (e["msg"], e["quote"])
                if k not in seen:
                    seen.add(k)
                    ev.append({**e, "ref": ref})
        if not ev:
            log("process-dropped", id=p["id"], reason="no validated evidence")
            continue
        pev[p["id"]] = ev
    owned = assign_threads(pev, by_id)
    cov = {f: v["share"] for f, v in load_json(WORK / "coverage.json")["folder_coverage"].items()}
    scored = [score_process(p, pev[p["id"]], by_id, threads, owned.get(p["id"], set()), cov)
              for p in procs if p["id"] in pev]
    scored = rank(scored)
    queue = [p for p in scored if p["dollars_per_month"] >= ARTIFACT_MIN_DOLLARS][:ARTIFACT_MAX]
    for p in scored:
        p["artifact_queued"] = p in queue
        p["input_hash"] = sha({k: p[k] for k in ("id", "name", "description", "opportunity", "messages")})
    (WORK / "scored.json").write_text(json.dumps(scored, indent=1))
    total = sum(p["dollars_per_month"] for p in scored)
    adj = sum(p["adjusted_dollars_per_month"] for p in scored)
    print(f"sample-gap adjusted: ${adj:,.0f}/month")
    log("score", processes=len(scored), dollars_per_month=total, queued=len(queue))
    print(f"{len(scored)} processes, ${total:,.0f}/month total, {len(queue)} queued for artifacts")
    for p in scored[:15]:
        print(f"  #{p['rank']:>2} {p['id']} ${p['dollars_per_month']:>7,.0f}/mo "
              f"{p['hours_per_month']:>6}h  {p['occurrences']} threads  {p['name']}")


def draft_path(pid: str) -> Path:
    return WORK / "drafts" / f"{pid}.json"


def cmd_draft_pending():
    scored = load_json(WORK / "scored.json")
    todo = []
    for p in scored:
        if not p["artifact_queued"]:
            continue
        d = draft_path(p["id"])
        if d.exists():
            try:
                data = load_json(d)
                if data.get("input_hash") == p["input_hash"] and not validate_draft(data):
                    continue
            except json.JSONDecodeError:
                pass
        todo.append({"id": p["id"], "input_hash": p["input_hash"], "name": p["name"],
                     "artifact_type": p["opportunity"]["artifact_type"]})
    print(json.dumps({"todo": todo}))


def cmd_check_draft(path: str):
    errs = validate_draft(load_json(Path(path)))
    for e in errs:
        print("-", e)
    print("ok" if not errs else f"{len(errs)} problems")
    return 1 if errs else 0


def cmd_build():
    from .report import build
    build()


def cmd_verify(n: str = "25"):
    data = load_json(OUT / "data.json")
    claims = [(p["id"], e) for p in data["processes"] for e in p["evidence"]]
    claims += [(a["process_id"], c) for a in data["artifacts"] for c in a["citations"]]
    random.seed(time.time())
    sample = random.sample(claims, min(int(n), len(claims)))
    bad = 0
    for pid, c in sample:
        why = check_citation(c["msg"], c["quote"])
        bad += bool(why)
        print(f"{'FAIL' if why else 'ok  '} {pid} {c['msg']}: \"{c['quote'][:70]}\"" + (f"  ({why})" if why else ""))
    print(f"{len(sample) - bad}/{len(sample)} sampled claims found verbatim in the raw files")
    return 1 if bad else 0


def cmd_hook():
    """PostToolUse: any write into work/findings, work/processes.json or work/drafts is
    validated at once. Exit 2 sends the problems back to the subagent that wrote it."""
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    fp = (payload.get("tool_input") or {}).get("file_path", "")
    if not fp:
        return 0
    p = Path(fp).resolve()
    try:
        rel = p.relative_to(WORK.resolve()).as_posix()
    except ValueError:
        return 0
    try:
        data = load_json(p)
    except Exception as e:
        print(f"{rel} is not valid JSON: {e}", file=sys.stderr)
        return 2
    if rel.startswith("findings/"):
        man = shard_manifest()
        errs = []
        if data.get("shard_hash") != man.get(p.stem, {}).get("hash"):
            errs.append(f"shard_hash must be {man.get(p.stem, {}).get('hash')}")
        _, cerrs = validate_findings(data)
        errs += cerrs
    elif rel == "processes.json":
        errs = validate_processes(data, set(all_observations()))
    elif rel.startswith("drafts/"):
        errs = validate_draft(data)
    else:
        return 0
    if errs:
        print(f"{rel}: {len(errs)} problems. Fix them and write the file again. "
              "Quotes must be copied character for character from the raw message.\n- "
              + "\n- ".join(errs[:30]), file=sys.stderr)
        log("hook-rejected", file=rel, problems=len(errs))
        return 2
    log("hook-ok", file=rel)
    return 0


def cmd_serve(port: str = "8765"):
    from .server import serve
    serve(int(port))


COMMANDS = {
    "prep": cmd_prep, "pending": cmd_pending, "check": cmd_check,
    "synth-input": cmd_synth_input, "synth-needed": cmd_synth_needed,
    "check-processes": cmd_check_processes, "score": cmd_score,
    "draft-pending": cmd_draft_pending, "check-draft": cmd_check_draft,
    "build": cmd_build, "verify": cmd_verify, "hook": cmd_hook, "serve": cmd_serve,
}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in COMMANDS:
        print(__doc__)
        return 2
    return COMMANDS[argv[0]](*argv[1:]) or 0


if __name__ == "__main__":
    sys.exit(main())
