"""CMP-009 Finance computation library (law 5: calculations live in code). Pure functions, no I/O.
Percent-type results are in percent points."""
from __future__ import annotations


def _nz(x: float, what: str) -> float:
    if x == 0:
        raise ValueError(f"{what} is zero")
    return x


def cagr(start: float, end: float, years: float) -> float:
    if start <= 0 or end <= 0 or years <= 0:
        raise ValueError("cagr needs positive start, end and years")
    return ((end / start) ** (1 / years) - 1) * 100


def pct_change(old: float, new: float) -> float:
    return (new - old) / abs(_nz(old, "old value")) * 100


def ratio(a: float, b: float) -> float:
    return a / _nz(b, "denominator")


def margin(part: float, total: float) -> float:
    return part / _nz(total, "total") * 100


def avg(*xs: float) -> float:
    if not xs:
        raise ValueError("avg of nothing")
    return sum(xs) / len(xs)


def total(*xs: float) -> float:
    return float(sum(xs))


def largest(*xs: float) -> float:
    if not xs:
        raise ValueError("max of nothing")
    return max(xs)


def smallest(*xs: float) -> float:
    if not xs:
        raise ValueError("min of nothing")
    return min(xs)


FUNCTIONS = {"cagr": cagr, "pct_change": pct_change, "ratio": ratio, "margin": margin, "avg": avg, "total": total,
             "max": largest, "min": smallest, "abs": abs}
