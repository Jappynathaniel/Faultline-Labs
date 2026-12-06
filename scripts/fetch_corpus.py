#!/usr/bin/env python3
"""Fetch the public corpus for WO-2026-001 and write a manifest with hashes.

  python scripts/fetch_corpus.py

Sources: knowledge/corpus/WO-2026-001-sources.json (RBI Directions for Commercial Banks, by page id).
Raw files go to data/raw/rbi/<fetch date>/ (not committed). The manifest is committed:
knowledge/corpus/WO-2026-001-manifest.csv. RBI pages change in place ("Updated as on ..."), so the
manifest records the version string and hash of what was fetched; re-fetching may give newer text.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "knowledge" / "corpus" / "WO-2026-001-sources.json"
MANIFEST = ROOT / "knowledge" / "corpus" / "WO-2026-001-manifest.csv"
RBI_URL = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id={id}"
UA = "Mozilla/5.0 (X11; Linux x86_64) corpus-fetch/0.2"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def main() -> None:
    today = dt.date.today().isoformat()
    out = ROOT / "data" / "raw" / "rbi" / today
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for doc_id, src in json.loads(SOURCES.read_text())["rbi"].items():
        url = RBI_URL.format(id=src["id"])
        data = get(url)
        page = data.decode("utf-8", errors="ignore")
        title = re.search(r"Reserve Bank of India \((Commercial Banks[^)]*)\) Directions, \d{4}[^<]*", page)
        updated = re.search(r"Updated as on ([A-Za-z]+ \d{1,2}, \d{4})", title.group(0) if title else "")
        path = out / f"{doc_id}.html"
        path.write_bytes(data)
        rows.append({
            "doc_id": doc_id, "title": " ".join(title.group(0).split()) if title else src["short"],
            "version": updated.group(1) if updated else "as issued", "fetched": today, "url": url,
            "file": path.relative_to(ROOT).as_posix(), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "licence": "RBI website content; internal evaluation use only (check RBI terms before external use)",
            "access_groups": "all-staff", "synthetic": "false"})
        print(f"{doc_id:9} {len(data):>9,} bytes  {rows[-1]['version']}")
        time.sleep(1)
    with MANIFEST.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"manifest: {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
