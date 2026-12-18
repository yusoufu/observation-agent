"""Build out/: data.json for the dashboard, report.md, rendered artifacts, run logs."""
from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

from . import OUT, WORK, RATE
from .validate import validate_draft, load_json


def slug(s: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-")[:60]


def render_artifact(d: dict, proc: dict) -> str:
    lines = [f"# {d['title']}", "",
             f"*{d['artifact_type'].upper()} for opportunity {proc['id']} (rank #{proc['rank']}): "
             f"{proc['name']}. Est. {proc['hours_per_month']} h/month, "
             f"${proc['dollars_per_month']:,.0f}/month at ${RATE:.0f}/h.*", "",
             d["body_markdown"].strip(), "", "---", "", "## Evidence", ""]
    for i, c in enumerate(d["citations"], 1):
        q = c["quote"].replace("\n", " ").strip()
        lines.append(f"[{i}] `{c['msg']}`: \"{q}\"")
    return "\n".join(lines) + "\n"


def build():
    scored = load_json(WORK / "scored.json")
    coverage = load_json(WORK / "coverage.json")
    OUT.mkdir(exist_ok=True)
    art_dir = OUT / "artifacts"
    if art_dir.exists():
        shutil.rmtree(art_dir)
    art_dir.mkdir()
    artifacts = []
    by_id = {p["id"]: p for p in scored}
    for p in scored:
        if not p.get("artifact_queued"):
            continue
        dp = WORK / "drafts" / f"{p['id']}.json"
        if not dp.exists():
            continue
        d = load_json(dp)
        if validate_draft(d) or d.get("input_hash") != p["input_hash"]:
            continue  # unvalidated or stale drafts do not ship
        fname = f"{p['rank']:02d}-{p['id']}-{slug(d['title'])}.md"
        (art_dir / fname).write_text(render_artifact(d, p))
        artifacts.append({"process_id": p["id"], "title": d["title"], "type": d["artifact_type"],
                          "file": f"artifacts/{fname}", "why": d.get("why_this_artifact", ""),
                          "citations": d["citations"], "markdown": render_artifact(d, p)})
    total_h = sum(p["hours_per_month"] for p in scored)
    total_d = sum(p["dollars_per_month"] for p in scored)
    events = []
    lp = WORK / "logs" / "events.jsonl"
    if lp.exists():
        events = [json.loads(l) for l in lp.read_text().splitlines() if l.strip()]
    data = {
        "generated": time.strftime("%Y-%m-%d %H:%M"),
        "rate": RATE,
        "totals": {"hours_per_month": round(total_h, 1), "dollars_per_month": total_d,
                   "processes": len(scored), "artifacts": len(artifacts),
                   "citations": sum(len(p["evidence"]) for p in scored),
                   "adjusted_dollars_per_month": sum(p["adjusted_dollars_per_month"] for p in scored)},
        "coverage": {k: coverage[k] for k in ("files", "canonical", "duplicates", "in_shards", "date_issues", "folder_coverage")},
        "processes": scored,
        "artifacts": artifacts,
    }
    (OUT / "data.json").write_text(json.dumps(data, indent=1))
    (OUT / "report.md").write_text(report_md(data))
    logs = OUT / "logs"
    logs.mkdir(exist_ok=True)
    if lp.exists():
        shutil.copy(lp, logs / "events.jsonl")
    print(f"out/: {len(scored)} processes, {len(artifacts)} artifacts, "
          f"${total_d:,.0f}/month, {data['totals']['citations']} citations")


def report_md(data: dict) -> str:
    t, c = data["totals"], data["coverage"]
    L = [f"# Where the company loses time", "",
         f"Generated {data['generated']}. Every figure below traces to quoted messages; "
         f"the dashboard (`python3 -m obs serve`) lets you click through to each one.", "",
         f"**{t['processes']} recurring processes, {t['hours_per_month']} hours/month of automatable work, "
         f"${t['dollars_per_month']:,.0f}/month at ${data['rate']:.0f}/hour.** "
         f"Adjusted for files missing from the archive: ${t['adjusted_dollars_per_month']:,.0f}/month.", "",
         f"Coverage: {c['files']} files read, {c['duplicates']} duplicates folded into their originals, "
         f"{c['canonical']} distinct messages analysed, {len(c['date_issues'])} with unusable dates "
         f"(kept, but excluded from frequency maths).", "",
         "## Ranked opportunities", "",
         "| # | Process | Instances | Per month | Min each | Automatable | Hours/mo | $/mo | Adjusted $/mo |",
         "|---|---|---|---|---|---|---|---|---|"]
    for p in data["processes"]:
        L.append(f"| {p['rank']} | {p['name']} | {p['occurrences']} | {p['occurrences_per_month']} | "
                 f"{p['minutes_per_occurrence']} | {int(p['automatable_share'] * 100)}% | "
                 f"{p['hours_per_month']} | ${p['dollars_per_month']:,.0f} | ${p['adjusted_dollars_per_month']:,.0f} |")
    L += ["", "How a row is computed (code, not a model): instances = days of activity on threads the "
          "evidence cites, counting every archived message in those threads, each thread owned by one "
          "process; per month = instances / months between first and last instance (floor 1); hours = per month x "
          "minutes each x automatable share / 60; dollars = hours x rate. Minutes and share are the "
          "model's estimates and are shown with their reasoning. Adjusted = each instance weighted by "
          "1 / share of its folder the archive kept (file numbering gaps).", ""]
    for p in data["processes"]:
        L += [f"## {p['rank']}. {p['name']}  (${p['dollars_per_month']:,.0f}/month)", "",
              p.get("description", ""), "",
              f"- Seen as {p['occurrences']} instances in {len(p['threads'])} threads, {p['first_seen']} to {p['last_seen']} "
              f"({p['occurrences_per_month']}/month)",
              f"- Who: " + ", ".join(f"{a['who']} ({a['messages']})" for a in p["actors"][:5]),
              f"- Where it stalls: {p.get('stall_summary', '')} "
              f"({p['stalled_thread_count']} threads with a gap over 48 h)",
              f"- Estimate: {p['minutes_per_occurrence']} min each, "
              f"{int(p['automatable_share'] * 100)}% automatable. {p.get('estimate_rationale', '')}",
              f"- Opportunity: {p['opportunity'].get('title', '')}: {p['opportunity'].get('what_to_automate', '')}",
              "", "Evidence:"]
        for e in p["evidence"][:6]:
            L.append(f"- `{e['msg']}` ({e['signal']}): \"{e['quote'].strip()[:200]}\"")
        if len(p["evidence"]) > 6:
            L.append(f"- ... {len(p['evidence']) - 6} more in data.json")
        L.append("")
    if data["artifacts"]:
        L += ["## Drafted artifacts", ""]
        for a in data["artifacts"]:
            L.append(f"- [{a['title']}]({a['file']}) ({a['type']}, {a['process_id']})")
    return "\n".join(L) + "\n"
