from __future__ import annotations

import tomllib
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@lru_cache
def cfg() -> dict:
    return tomllib.loads((ROOT / "config/rag.toml").read_text())
