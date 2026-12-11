"""CMP-010 Statement router (code). Maps metric keywords to primary statements (decision table in
knowledge/rules/metric_statements.csv) and finds each filing's statement pages by their titles."""
from __future__ import annotations

import csv
import json
import re
from functools import lru_cache

from faultline.config import ROOT

RULES = ROOT / "knowledge/rules/metric_statements.csv"
TITLES = {
    "income": re.compile(r"statements? of (consolidated )?(income|operations|earnings)|income statements?"
                         r"|statements? of (comprehensive )?income", re.IGNORECASE),
    "balance": re.compile(r"balance sheets?|statements? of financial (position|condition)", re.IGNORECASE),
    "cashflow": re.compile(r"statements? of cash ?flows?", re.IGNORECASE),
}
_FIG = re.compile(r"\d[\d,]{2,}")


@lru_cache
def rules() -> list[tuple[str, list[str]]]:
    with RULES.open() as f:
        return [(r["keyword"].lower(), r["statements"].split(";")) for r in csv.DictReader(f)]


def needed_statements(question: str) -> list[str]:
    q = question.lower()
    out: list[str] = []
    for kw, sts in rules():
        if re.search(r"(?<![a-z])" + re.escape(kw) + r"(?:e?s)?(?![a-z])", q):  # plurals too (v0.2)
            out += [s for s in sts if s not in out]
    return out


def detect(pages: list[dict]) -> dict[str, dict[str, int]]:
    """{doc: {statement: page}}. Candidates: a statement title in the first 8 non-empty lines of a page with a
    table (>= 15 figures), excluding contents pages and comprehensive-income pages. The primary statements sit
    together, so choose the combination with the smallest page span (ties: earliest)."""
    cands: dict[str, dict[str, list[int]]] = {}
    for p in pages:
        if len(_FIG.findall(p["text"])) < 15:
            continue
        lines = [x.strip() for x in p["text"].splitlines() if x.strip()][:8]
        # A title is a short line of its own (not prose that mentions a statement), with no sentence end.
        cells = [x.split("|")[0].strip() for x in lines]
        titles = [x for x in cells if len(x) <= 90 and not x.endswith(".")]
        hits = set()
        for st, rx in TITLES.items():
            for x in titles:
                if rx.search(x) and not (st == "income" and re.search(r"comprehensive (income|loss)", x, re.IGNORECASE)
                                         and not re.search(r"(operations|earnings)", x, re.IGNORECASE)):
                    hits.add(st)
        if len(hits) == 1:  # a page titled with several statements is a list or index, not a statement
            cands.setdefault(p["doc"], {}).setdefault(hits.pop(), []).append(p["page"])
    out: dict[str, dict[str, int]] = {}
    for doc, by in cands.items():
        anchors = sorted({pg for v in by.values() for pg in v})
        best, best_key = {}, None
        for a in anchors:
            pick = {st: min(v, key=lambda x: (abs(x - a), x)) for st, v in by.items()}
            span = max(pick.values()) - min(pick.values())
            key = (-len(pick), span > 4, min(pick.values()))  # the first compact block: restated copies come later
            if best_key is None or key < best_key:
                best, best_key = pick, key
        out[doc] = best
    return out


STATEMENTS = ROOT / "data/processed/filings_statements.json"


@lru_cache
def statement_map() -> dict[str, dict[str, int]]:
    if not STATEMENTS.exists():
        from faultline.filings.ingest import load_pages
        STATEMENTS.write_text(json.dumps(detect(load_pages()[0])))
    return json.loads(STATEMENTS.read_text())


def pinned_pages(question: str, doc: str, limit: int = 2) -> list[int]:
    m = statement_map().get(doc, {})
    return [m[s] for s in needed_statements(question) if s in m][:limit]
