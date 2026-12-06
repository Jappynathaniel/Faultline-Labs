"""CMP-001 Ingestor: source documents -> structured sections with provenance.

One section = one numbered paragraph of a direction (with its sub-clauses and any tables that
follow it), or one numbered clause of a synthetic policy. Every section carries doc_id, version,
effective dates and access groups. Default deny: a section without access groups is an error.
"""
from __future__ import annotations

import csv
import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path

from lxml import html as lhtml

ROOT = Path(__file__).resolve().parents[3]
WS = re.compile(r"\s+")
NUM = re.compile(r"^(\d+)\.\s")


@dataclass
class Section:
    doc_id: str
    n: int
    title: str
    heading_path: list[str]
    text: str
    version: str
    effective_from: str
    effective_to: str | None
    access_groups: list[str]
    source: str
    synthetic: bool = False
    tables: list[str] = field(default_factory=list)

    @property
    def key(self) -> str:
        return f"{self.doc_id}:{self.n}"

    def full_text(self) -> str:
        return "\n".join([self.text, *self.tables])


def _t(e) -> str:
    return WS.sub(" ", e.text_content()).strip()


def _table_md(tbl) -> str:
    rows = []
    for tr in tbl.iter("tr"):
        cells = [_t(c) for c in tr if c.tag in ("td", "th")]
        if any(cells):
            rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def parse_rbi_html(path: Path, meta: dict) -> list[Section]:
    root = lhtml.fromstring(path.read_bytes().decode("utf-8", errors="ignore"))
    body = root.xpath('//table[contains(@class,"tablebg")]')[0]
    inner = {t for t in body.iter("table") if t is not body and not t.xpath(".//table")
             and not _t(t).startswith("Table of Contents")}
    # Skip the table of contents / title block: content starts at the first numbered paragraph.
    sections: list[Section] = []
    path_stack: list[str] = []
    cur: Section | None = None
    started = False
    for e in body.iter("p", "li", "table"):
        if e.tag == "table":
            if e in inner and cur is not None and started:
                md = _table_md(e)
                if md:
                    cur.tables.append(md)
            continue
        if any(a in inner for a in e.iterancestors("table")):
            continue  # text inside a data table is captured by _table_md
        tx = _t(e)
        if not tx:
            continue
        m = NUM.match(tx)
        if e.get("class") == "head":
            if m:  # numbered clause heading (style used by some directions)
                started = True
                cur = _new(meta, int(m.group(1)), tx, path_stack, tx)
                sections.append(cur)
            else:
                if re.match(r"^(Chapter|Annex)\b", tx):
                    path_stack = [tx]
                else:
                    path_stack = path_stack[:1] + [tx]
                cur = None
            continue
        if m and (not sections or int(m.group(1)) > sections[-1].n):
            started = True
            cur = _new(meta, int(m.group(1)), "", path_stack, tx)
            sections.append(cur)
        elif cur is not None:
            cur.text += " " + tx
    return sections


def _new(meta: dict, n: int, title: str, path_stack: list[str], text: str) -> Section:
    return Section(doc_id=meta["doc_id"], n=n, title=title or (path_stack[-1] if path_stack else ""),
                   heading_path=list(path_stack), text=text, version=meta["version"],
                   effective_from=meta.get("effective_from", meta["version"]),
                   effective_to=meta.get("effective_to") or None,
                   access_groups=[g for g in meta["access_groups"].split(";") if g],
                   source=meta["url"], synthetic=meta.get("synthetic", "false") == "true")


def parse_synthetic_md(path: Path) -> list[Section]:
    """Synthetic internal policies: YAML-ish front matter, then '## N. Title' clauses."""
    raw = path.read_text()
    fm, body = raw.split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in fm.strip("-\n").splitlines() if ": " in line)
    sections, title, n, buf = [], "", None, []

    def flush():
        if n is not None:
            sections.append(Section(
                doc_id=meta["doc_id"], n=n, title=title, heading_path=[meta["title"]],
                text=f"{n}. {title}. " + WS.sub(" ", " ".join(buf)).strip(), version=meta["version"],
                effective_from=meta["effective_from"], effective_to=meta.get("effective_to") or None,
                access_groups=[g.strip() for g in meta["access_groups"].split(";")],
                source=f"internal:{path.name}", synthetic=True))

    for line in body.splitlines():
        m = re.match(r"^##\s+(\d+)\.\s+(.*)$", line)
        if m:
            flush()
            n, title, buf = int(m.group(1)), m.group(2).strip(), []
        elif n is not None:
            buf.append(line)
    flush()
    return sections


def ingest(manifest: Path, synthetic_dir: Path) -> list[Section]:
    out: list[Section] = []
    with manifest.open() as f:
        for row in csv.DictReader(f):
            row.setdefault("effective_from", row["version"])
            secs = parse_rbi_html(ROOT / row["file"], row)
            if not secs:
                raise ValueError(f"{row['doc_id']}: parsed 0 sections")
            out.extend(secs)
    for p in sorted(synthetic_dir.glob("*.md")):
        out.extend(parse_synthetic_md(p))
    for s in out:
        if not s.access_groups:
            raise ValueError(f"{s.key}: no access groups (default deny)")
    return out


def main() -> None:
    secs = ingest(ROOT / "knowledge/corpus/WO-2026-001-manifest.csv", ROOT / "knowledge/corpus/synthetic")
    dest = ROOT / "data/processed/sections.jsonl"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w") as f:
        for s in secs:
            f.write(json.dumps(asdict(s), ensure_ascii=False) + "\n")
    from collections import Counter
    c = Counter(s.doc_id for s in secs)
    print(f"{len(secs)} sections -> {dest.relative_to(ROOT)}")
    for k, v in sorted(c.items()):
        tables = sum(len(s.tables) for s in secs if s.doc_id == k)
        print(f"  {k:12} {v:4} sections {tables:3} tables")


if __name__ == "__main__":
    main()
