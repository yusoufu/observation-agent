"""Citation and schema validation. A claim that cannot name its evidence does not ship."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from . import CORPUS
from .parse import read_raw

MIN_QUOTE = 12
MAX_QUOTE = 500
SIGNALS = {"occurrence", "stall", "rework", "handoff", "request", "reminder"}
ARTIFACT_TYPES = {"sop", "email", "checklist", "template"}
_TRANSLATE = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                            "\u2013": "-", "\u2014": "-", "\u00a0": " "})
_WS = re.compile(r"\s+")
# Quoted-reply markers ("> ") are stripped so a quote that spans a re-quoted line still matches.
_QUOTE_PREFIX = re.compile(r"(?m)^[ \t]*(>[ \t]*)+")


def norm(text: str) -> str:
    text = text.translate(_TRANSLATE).replace("=\n", "")
    text = _QUOTE_PREFIX.sub("", text)
    return _WS.sub(" ", text).strip().lower()


@lru_cache(maxsize=4096)
def raw_norm(msg_id: str, corpus: str = str(CORPUS)) -> str | None:
    root = Path(corpus)
    p = (root / msg_id).resolve()
    if root.resolve() not in p.parents or not p.is_file():
        return None
    return norm(read_raw(p))


def check_citation(msg: str, quote: str, corpus: Path = CORPUS) -> str | None:
    """Return None when the citation is good, else the reason it fails."""
    if not isinstance(msg, str) or not isinstance(quote, str):
        return "msg and quote must be strings"
    raw = raw_norm(msg, str(corpus))
    if raw is None:
        return f"no such message: {msg}"
    q = norm(quote)
    if len(q) < MIN_QUOTE:
        return f"quote shorter than {MIN_QUOTE} chars"
    if len(q) > MAX_QUOTE:
        return f"quote longer than {MAX_QUOTE} chars"
    if q not in raw:
        return "quote not found verbatim in message"
    return None


def validate_findings(data: dict, corpus: Path = CORPUS) -> tuple[dict, list[str]]:
    """Drop bad evidence, drop observations left with none. Returns (clean, errors)."""
    errors: list[str] = []
    if not isinstance(data, dict) or not isinstance(data.get("observations"), list):
        return {"observations": []}, ["top level must be an object with an 'observations' list"]
    clean_obs = []
    for i, o in enumerate(data["observations"]):
        if not isinstance(o, dict) or not o.get("process"):
            errors.append(f"observation {i}: missing 'process'")
            continue
        good = []
        for j, e in enumerate(o.get("evidence") or []):
            if not isinstance(e, dict):
                errors.append(f"observation {i} evidence {j}: not an object")
                continue
            why = check_citation(e.get("msg"), e.get("quote"), corpus)
            if why is None and e.get("signal", "occurrence") not in SIGNALS:
                why = f"signal must be one of {sorted(SIGNALS)}"
            if why:
                errors.append(f"observation {i} ({o.get('process')}) evidence {j} [{e.get('msg')}]: {why}")
            else:
                good.append({"msg": e["msg"], "quote": e["quote"].strip(),
                             "signal": e.get("signal", "occurrence")})
        if good:
            clean_obs.append({**o, "evidence": good})
        else:
            errors.append(f"observation {i} ({o.get('process')}): no valid evidence, dropped")
    return {**data, "observations": clean_obs}, errors


def validate_processes(data: dict, known_refs: set[str]) -> list[str]:
    errors = []
    procs = data.get("processes") if isinstance(data, dict) else None
    if not isinstance(procs, list) or not procs:
        return ["top level must be an object with a non-empty 'processes' list"]
    seen = set()
    for p in procs:
        pid = p.get("id")
        if not pid or pid in seen:
            errors.append(f"process id missing or repeated: {pid}")
        seen.add(pid)
        refs = p.get("observation_refs") or []
        missing = [r for r in refs if r not in known_refs]
        if not refs:
            errors.append(f"{pid}: no observation_refs")
        if missing:
            errors.append(f"{pid}: unknown observation_refs {missing[:5]}")
        m = p.get("minutes_per_occurrence")
        if not isinstance(m, (int, float)) or not (1 <= m <= 600):
            errors.append(f"{pid}: minutes_per_occurrence must be a number 1-600")
        s = p.get("automatable_share")
        if not isinstance(s, (int, float)) or not (0 < s <= 1):
            errors.append(f"{pid}: automatable_share must be in (0, 1]")
        art = (p.get("opportunity") or {}).get("artifact_type")
        if art not in ARTIFACT_TYPES:
            errors.append(f"{pid}: opportunity.artifact_type must be one of {sorted(ARTIFACT_TYPES)}")
    return errors


def validate_draft(data: dict, corpus: Path = CORPUS) -> list[str]:
    errors = []
    for k in ("process_id", "title", "artifact_type", "body_markdown", "citations"):
        if k not in data:
            errors.append(f"missing '{k}'")
    if errors:
        return errors
    if data["artifact_type"] not in ARTIFACT_TYPES:
        errors.append(f"artifact_type must be one of {sorted(ARTIFACT_TYPES)}")
    cites = data["citations"]
    if not isinstance(cites, list) or not cites:
        errors.append("an artifact needs at least one citation")
        return errors
    for i, c in enumerate(cites):
        why = check_citation(c.get("msg"), c.get("quote"), corpus)
        if why:
            errors.append(f"citation {i} [{c.get('msg')}]: {why}")
    body = data["body_markdown"]
    for n in re.findall(r"\[(\d+)\]", body):
        if not (1 <= int(n) <= len(cites)):
            errors.append(f"body references [{n}] but there are {len(cites)} citations")
    return errors


def load_json(path: Path):
    return json.loads(path.read_text())
