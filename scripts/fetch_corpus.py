#!/usr/bin/env python3
"""Fetch the public-domain corpus for WO-2026-001 at a pinned date, and write a manifest with hashes.

  python scripts/fetch_corpus.py [--date YYYY-MM-DD]

Raw files go to data/raw/ (not committed; reproducible from the pinned date).
The manifest goes to knowledge/corpus/WO-2026-001-manifest.csv (committed).
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "ecfr"
MANIFEST = ROOT / "knowledge" / "corpus" / "WO-2026-001-manifest.csv"
API = "https://www.ecfr.gov/api/versioner/v1"
PARTS = {  # part: (regulation, title)
    "1005": ("Regulation E", "Electronic Fund Transfers"),
    "1026": ("Regulation Z", "Truth in Lending"),
    "1030": ("Regulation DD", "Truth in Savings"),
    "229": ("Regulation CC", "Availability of Funds and Collection of Checks"),
}


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "corpus-fetch/0.1", "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
        return gzip.decompress(data) if r.headers.get("Content-Encoding") == "gzip" else data


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="eCFR point-in-time date; default: title 12's latest up-to-date date")
    date = ap.parse_args().date
    if not date:
        titles = json.loads(get(f"{API}/titles.json"))["titles"]
        date = next(t["up_to_date_as_of"] for t in titles if t["number"] == 12)
    out = RAW / date
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for part, (reg, title) in PARTS.items():
        url = f"{API}/full/{date}/title-12.xml?part={part}"
        data = get(url)
        path = out / f"part-{part}.xml"
        path.write_bytes(data)
        rows.append({"doc_id": f"12CFR{part}", "regulation": reg, "title": title, "as_of": date,
                     "url": url, "file": path.relative_to(ROOT).as_posix(), "bytes": len(data),
                     "sha256": hashlib.sha256(data).hexdigest(), "licence": "US federal work: public domain",
                     "access_groups": "all-staff", "synthetic": "false"})
        print(f"{reg:15} part {part:5} {len(data):>10,} bytes")
    with MANIFEST.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"manifest: {MANIFEST.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
