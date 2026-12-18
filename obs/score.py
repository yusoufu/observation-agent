"""Hours and dollars. Plain arithmetic over validated evidence; no model in here."""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime

from . import RATE
from .parse import Message

DAYS_PER_MONTH = 30.44
STALL_GAP_HOURS = 48
STALL_SIGNALS = {"stall", "rework", "reminder"}


def _dt(iso: str) -> datetime:
    return datetime.fromisoformat(iso)


def span_months(dates: list[str]) -> float:
    """Observed span of a process, floored at one month so a burst is not inflated."""
    if len(dates) < 2:
        return 1.0
    ds = sorted(_dt(d) for d in dates)
    return max(1.0, (ds[-1] - ds[0]).days / DAYS_PER_MONTH)


def thread_max_gap_hours(msgs: list[Message]) -> float:
    ds = sorted(_dt(m.date) for m in msgs if m.date)
    if len(ds) < 2:
        return 0.0
    return max((b - a).total_seconds() / 3600 for a, b in zip(ds, ds[1:]))


GENERIC_SUBJECTS = {"", "hi", "hello", "update", "updates", "question", "questions", "fyi", "help",
                    "thanks", "thank you", "info", "information", "meeting", "status", "test", "request"}


def is_generic(key: str) -> bool:
    return key in GENERIC_SUBJECTS or len(key) < 4 or "/" in key and " " not in key


def assign_threads(procs_evidence: dict[str, list[dict]], by_id: dict[str, Message]) -> dict[str, set[str]]:
    """Each thread counts toward one process only, so the running total never double counts.
    Owner = the process citing the most messages in that thread; ties go to the lower id."""
    votes: dict[str, Counter] = defaultdict(Counter)
    for pid, ev in procs_evidence.items():
        for mid in {e["msg"] for e in ev}:
            m = by_id.get(mid)
            if m is None:
                continue
            m = by_id.get(m.duplicate_of, m) if m.duplicate_of else m
            votes[m.thread_key or m.id][pid] += 1
    owned: dict[str, set[str]] = defaultdict(set)
    for key, c in votes.items():
        best = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
        owned[best].add(key)
    return owned


def money(occ_per_month: float, minutes: float, share: float) -> tuple[float, float]:
    hours = occ_per_month * minutes * share / 60.0
    return round(hours, 1), round(hours * RATE, 0)


def score_process(proc: dict, evidence: list[dict], by_id: dict[str, Message],
                  threads: dict[str, list[Message]], owned: set[str] | None = None,
                  folder_share: dict[str, float] | None = None) -> dict:
    canon_ids = []
    for e in evidence:
        m = by_id.get(e["msg"])
        if m is None:
            continue
        canon_ids.append(m.duplicate_of or m.id)
    canon_ids = sorted(set(canon_ids))
    msgs = [by_id[i] for i in canon_ids]
    thread_keys = sorted({m.thread_key or m.id for m in msgs})
    if owned is not None:
        counted_keys = [k for k in thread_keys if k in owned]
    else:
        counted_keys = thread_keys
    # An instance of the work is one day of activity on one thread. A cited thread counts
    # with all its messages in the corpus (subagents cite at most 12 per observation, so
    # counting only cited messages would measure the citation cap, not the work). Generic
    # subjects ("hi", "", "update") cannot be trusted to be one thread: only cited messages count.
    instance_msgs: list[Message] = []
    thread_rows = []
    for k in counted_keys:
        tm = threads.get(k, []) if not is_generic(k) else [m for m in msgs if (m.thread_key or m.id) == k]
        instance_msgs += tm
        days = {m.date[:10] if m.date else m.id for m in tm}
        thread_rows.append({"thread": k, "messages": len(tm), "instances": len(days),
                            "cited": sum(1 for m in msgs if (m.thread_key or m.id) == k)})
    instances = {((m.thread_key or m.id), m.date[:10] if m.date else m.id) for m in instance_msgs}
    dates = [m.date for m in instance_msgs if m.date]
    months = span_months(dates)
    occurrences = len(instances)
    occ_pm = occurrences / months
    hours, dollars = money(occ_pm, proc["minutes_per_occurrence"], proc["automatable_share"])
    # Sample-gap adjustment: weight each instance by 1 / share of its folder the archive kept.
    # Shown beside the observed figure, never instead of it; ranking uses the observed one.
    first_of: dict[tuple, Message] = {}
    for m in sorted(instance_msgs, key=lambda m: (m.date or "9999", m.id)):
        first_of.setdefault(((m.thread_key or m.id), m.date[:10] if m.date else m.id), m)
    share = folder_share or {}
    weighted = sum(1 / max(share.get(m.folder, 1.0), 0.05) for m in first_of.values())
    adj_hours, adj_dollars = money(weighted / months, proc["minutes_per_occurrence"], proc["automatable_share"])

    people = Counter()
    for m in msgs:
        if m.sender:
            people[m.sender] += 1
        for r in m.recipients[:10]:
            people[r] += 1
    stalled = []
    for k in counted_keys:
        tm = threads.get(k, [])
        gap = thread_max_gap_hours(tm)
        if gap > STALL_GAP_HOURS:
            stalled.append({"thread": k, "messages": len(tm), "max_gap_hours": round(gap)})
    stalled.sort(key=lambda s: -s["max_gap_hours"])
    signals = Counter(e["signal"] for e in evidence)
    return {
        **proc,
        "evidence": evidence,
        "messages": canon_ids,
        "threads": thread_rows,
        "shared_threads": [k for k in thread_keys if k not in counted_keys],
        "occurrences": occurrences,
        "counted_messages": len({m.id for m in instance_msgs}),
        "first_seen": min(dates)[:10] if dates else None,
        "last_seen": max(dates)[:10] if dates else None,
        "span_months": round(months, 1),
        "occurrences_per_month": round(occ_pm, 2),
        "hours_per_month": hours,
        "dollars_per_month": dollars,
        "adjusted_occurrences": round(weighted, 1),
        "adjusted_hours_per_month": adj_hours,
        "adjusted_dollars_per_month": adj_dollars,
        "actors": [{"who": w, "messages": n} for w, n in people.most_common(8)],
        "signals": dict(signals),
        "stall_evidence": sum(signals[s] for s in STALL_SIGNALS),
        "stalled_threads": stalled[:10],
        "stalled_thread_count": len(stalled),
    }


def index_threads(messages: list[Message]) -> dict[str, list[Message]]:
    t: dict[str, list[Message]] = defaultdict(list)
    for m in messages:
        if not m.duplicate_of:
            t[m.thread_key or m.id].append(m)
    return t


def rank(scored: list[dict]) -> list[dict]:
    scored = sorted(scored, key=lambda p: (-p["dollars_per_month"], p["id"]))
    for i, p in enumerate(scored, 1):
        p["rank"] = i
    return scored
