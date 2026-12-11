"""Shared helpers for WO-2026-003 evals: load cases (keys from the golden set + questions from raw),
Wilson intervals, paired bootstrap."""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GOLDEN = ROOT / "evals/golden/WO-2026-003"
RAW = ROOT / "data/raw/financebench/financebench_open_source.jsonl"


def load_cases(split: str) -> list[dict]:
    raw = {r["financebench_id"]: r for r in map(json.loads, RAW.open())}
    parts = ["dev", "test"] if split == "all" else [split]
    out = []
    for p in parts:
        for k in map(json.loads, (GOLDEN / p / "keys.jsonl").open()):
            r = raw[k["id"]]
            out.append(k | {"split": p, "question": r["question"], "gold_answer": r["answer"],
                            "justification": r["justification"]})
    return out


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(c - h, 3), round(c + h, 3))


def paired_bootstrap(a: list[int], b: list[int], iters: int = 10000, seed: int = 0) -> tuple[float, float, float]:
    """Mean difference a-b with a 95% bootstrap interval, resampling cases."""
    rng, n = random.Random(seed), len(a)
    diffs = sorted(sum(a[i] - b[i] for i in (rng.randrange(n) for _ in range(n))) / n for _ in range(iters))
    return (round((sum(a) - sum(b)) / n, 3), round(diffs[int(0.025 * iters)], 3), round(diffs[int(0.975 * iters)], 3))


def mcnemar_exact(a: list[int], b: list[int]) -> float:
    n01 = sum(1 for x, y in zip(a, b) if x and not y)
    n10 = sum(1 for x, y in zip(a, b) if y and not x)
    n, k = n01 + n10, min(n01, n10)
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)
