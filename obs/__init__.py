"""Observation agent: deterministic core. Models never touch anything in this package."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
WORK = ROOT / "work"
OUT = ROOT / "out"
RATE = 85.0  # blended $/hour, fixed by the brief
