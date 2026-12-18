"""Deterministic parsing of the raw corpus.

Every file under corpus/ becomes one Message record. Nothing here calls a model.
"""
from __future__ import annotations

import email
import email.policy
import hashlib
import re
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime, getaddresses
from pathlib import Path

VALID_FROM = datetime(1997, 1, 1, tzinfo=timezone.utc)
VALID_TO = datetime(2002, 12, 31, tzinfo=timezone.utc)

SUBJECT_PREFIX = re.compile(r"^\s*((re|fw|fwd|aw)\s*(\[\d+\])?\s*:\s*)+", re.I)
WS = re.compile(r"\s+")

# Fallback date shapes seen in the corpus ("7/13/01 2:00 PM", "3/15/02").
FALLBACK_FORMATS = ["%m/%d/%y %I:%M %p", "%m/%d/%Y %I:%M %p", "%m/%d/%y", "%m/%d/%Y"]


@dataclass
class Message:
    id: str                    # path relative to corpus/, e.g. "giron-d/sent/5."
    message_id: str
    date: str | None           # ISO 8601 UTC, None when unusable
    date_raw: str
    date_issue: str | None     # why the date was rejected, if it was
    sender: str
    recipients: list[str]
    subject: str
    thread_key: str
    body: str
    body_chars: int
    content_hash: str
    duplicate_of: str | None = None
    folder: str = ""
    extra: dict = field(default_factory=dict)

    def to_dict(self) -> dict:
        return asdict(self)


def normalize_ws(text: str) -> str:
    return WS.sub(" ", text).strip()


def thread_key(subject: str) -> str:
    s = SUBJECT_PREFIX.sub("", subject or "")
    return normalize_ws(s).lower()


def parse_date(raw: str) -> tuple[str | None, str | None]:
    """Return (iso_utc, issue). Dates outside 1997-2002 are rejected, not guessed."""
    raw = (raw or "").strip()
    if not raw:
        return None, "missing"
    dt = None
    try:
        dt = parsedate_to_datetime(raw)
    except (TypeError, ValueError, IndexError):
        dt = None
    if dt is None:
        cleaned = normalize_ws(raw)
        for fmt in FALLBACK_FORMATS:
            try:
                dt = datetime.strptime(cleaned, fmt)
                break
            except ValueError:
                continue
    if dt is None:
        return None, f"unparseable: {raw[:40]}"
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    dt = dt.astimezone(timezone.utc)
    if not (VALID_FROM <= dt <= VALID_TO):
        return None, f"out of range: {dt.date().isoformat()}"
    return dt.isoformat(), None


def read_raw(path: Path) -> str:
    return path.read_bytes().decode("utf-8", errors="replace")


def parse_file(path: Path, corpus_root: Path) -> Message:
    raw = read_raw(path)
    msg = email.message_from_string(raw, policy=email.policy.compat32)
    rel = path.relative_to(corpus_root).as_posix()
    body = msg.get_payload()
    if isinstance(body, list):  # multipart: keep text parts only
        body = "\n".join(p.get_payload() for p in body if isinstance(p.get_payload(), str))
    body = body or ""
    date_raw = msg.get("Date", "") or ""
    iso, issue = parse_date(date_raw)
    sender = (getaddresses([msg.get("From", "")]) or [("", "")])[0][1].lower()
    rcpts = [a.lower() for _, a in getaddresses(
        msg.get_all("To", []) + msg.get_all("Cc", [])) if a]
    subject = normalize_ws(msg.get("Subject", "") or "")
    norm_body = normalize_ws(body).lower()
    content_hash = hashlib.sha1(
        f"{sender}\n{thread_key(subject)}\n{norm_body}".encode()).hexdigest()
    return Message(
        id=rel,
        message_id=(msg.get("Message-ID", "") or "").strip(),
        date=iso, date_raw=date_raw.strip(), date_issue=issue,
        sender=sender, recipients=rcpts, subject=subject,
        thread_key=thread_key(subject), body=body, body_chars=len(body),
        content_hash=content_hash, folder=str(Path(rel).parent),
    )


def corpus_files(corpus_root: Path) -> list[Path]:
    files = [p for p in corpus_root.rglob("*") if p.is_file() and not p.name.startswith(".")]

    def key(p: Path):
        rel = p.relative_to(corpus_root)
        stem = rel.name.rstrip(".")
        return (str(rel.parent), int(stem) if stem.isdigit() else 10**9, rel.name)

    return sorted(files, key=key)


def parse_corpus(corpus_root: Path) -> list[Message]:
    """Parse every file and mark duplicates. The first copy (in sorted order) is canonical.

    A message is a duplicate when it has the same Message-ID as an earlier one, or the
    same sender, thread and whitespace-normalized body (copies filed in two folders
    get different Message-IDs in this archive).
    """
    messages = [parse_file(p, corpus_root) for p in corpus_files(corpus_root)]
    seen_hash: dict[str, str] = {}
    seen_mid: dict[str, str] = {}
    for m in messages:
        if m.message_id and m.message_id in seen_mid:
            m.duplicate_of = seen_mid[m.message_id]
        elif m.content_hash in seen_hash:
            m.duplicate_of = seen_hash[m.content_hash]
        else:
            if m.message_id:
                seen_mid[m.message_id] = m.id
            seen_hash[m.content_hash] = m.id
    return messages
