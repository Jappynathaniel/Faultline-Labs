"""CMP-006 Filing ingestor: filing PDFs -> one record per page (layout text, column gaps as ' | ')
-> page-keyed chunks -> BM25 + dense index in data/index-filings/ (versioned by corpus hash, chunker, model).

    python -m faultline.filings.ingest            # extract pages and build the index
    python -m faultline.filings.ingest --pages    # extract pages only
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

import numpy as np

from faultline.config import ROOT, cfg
from faultline.retrieval.index import INJECTION, Chunk, Index

RAW = ROOT / "data/raw/financebench"
PAGES = ROOT / "data/processed/filings_pages.jsonl"
INDEX_DIR = ROOT / "data/index-filings"
CHUNKER = "filings-v1"
GAP = re.compile(r" {3,}")


def clean_page(text: str) -> str:
    lines = [GAP.sub(" | ", ln.strip()) for ln in text.splitlines()]
    return "\n".join(ln for ln in lines if ln)


def extract(pdf: Path) -> list[str]:
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, check=True).stdout
    pages = out.decode("utf-8", "replace").split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]  # pdftotext ends with a form feed
    return [clean_page(p) for p in pages]


def doc_info() -> dict[str, dict]:
    return {d["doc_name"]: d for d in map(json.loads, (RAW / "financebench_document_information.jsonl").open())}


def build_pages() -> dict:
    info, rows, empty = doc_info(), [], 0
    for pdf in sorted(RAW.glob("*.pdf")):
        for i, text in enumerate(extract(pdf)):
            empty += not text
            rows.append({"doc": pdf.stem, "page": i, "text": text})
    PAGES.parent.mkdir(parents=True, exist_ok=True)
    PAGES.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    return {"filings": len({r["doc"] for r in rows}), "pages": len(rows), "empty_pages": empty,
            "missing_info": sorted({r["doc"] for r in rows} - set(info))}


def make_chunks(pages: list[dict], max_words: int, overlap: int) -> list[Chunk]:
    info, out = doc_info(), []
    for p in pages:
        if not p["text"]:
            continue
        d = info.get(p["doc"], {})
        header = f"[{p['doc']} p{p['page']}] {d.get('company', '')} {d.get('doc_type', '')} {d.get('doc_period', '')}"
        words = p["text"].split(" ")  # keep newlines inside words so table rows survive
        i, j = 0, 0
        while True:
            body = " ".join(words[i:i + max_words])
            out.append(Chunk(cid=f"{p['doc']}:p{p['page']}#{j}", key=f"{p['doc']}:p{p['page']}", doc_id=p["doc"],
                             n=p["page"], header=header, body=body, version=str(d.get("doc_period", "")),
                             effective_from="0000-01-01", effective_to=None, access_groups=[p["doc"]],
                             synthetic=False))
            if i + max_words >= len(words):
                break
            i, j = i + max_words - overlap, j + 1
    return out


def load_pages() -> tuple[list[dict], str]:
    raw = PAGES.read_bytes()
    return [json.loads(x) for x in raw.decode().splitlines()], hashlib.sha256(raw).hexdigest()


def build_index(max_words: int = 350, overlap: int = 50, dense: bool = True, save: bool = True) -> Index:
    pages, digest = load_pages()
    chunks = make_chunks(pages, max_words, overlap)
    quarantined = [c.cid for c in chunks if INJECTION.search(c.body)]
    chunks = [c for c in chunks if c.cid not in quarantined]
    emb = np.zeros((len(chunks), 1), dtype=np.float32)
    if dense:
        from fastembed import TextEmbedding
        c = cfg()
        model = TextEmbedding(c["models"]["embedding"], cache_dir=str(ROOT / c["models"]["cache"]))
        emb = np.array(list(model.embed([ch.text for ch in chunks], batch_size=64)), dtype=np.float32)
        emb /= np.linalg.norm(emb, axis=1, keepdims=True)
    manifest = {"corpus_sha256": digest, "chunker": CHUNKER, "max_words": max_words, "overlap_words": overlap,
                "embedding_model": cfg()["models"]["embedding"] if dense else None,
                "chunks": len(chunks), "quarantined": quarantined}
    idx = Index(chunks, emb, manifest)
    if save:
        d = INDEX_DIR / f"w{max_words}"
        d.mkdir(parents=True, exist_ok=True)
        np.save(d / "emb.npy", emb)
        (d / "chunks.json").write_text(json.dumps([c.__dict__ for c in chunks], ensure_ascii=False))
        (d / "manifest.json").write_text(json.dumps(manifest, indent=2))
    return idx


def load_index(max_words: int = 350) -> Index:
    d = INDEX_DIR / f"w{max_words}"
    manifest = json.loads((d / "manifest.json").read_text())
    if manifest["corpus_sha256"] != load_pages()[1]:
        raise RuntimeError("filings index is stale: pages changed since build; rebuild it")
    return Index([Chunk(**c) for c in json.loads((d / "chunks.json").read_text())], np.load(d / "emb.npy"), manifest)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", action="store_true")
    ap.add_argument("--max-words", type=int, default=350)
    ap.add_argument("--overlap", type=int, default=50)
    a = ap.parse_args()
    if a.pages or not PAGES.exists():
        print(json.dumps(build_pages()))
    if not a.pages:
        print(json.dumps(build_index(a.max_words, a.overlap).manifest | {"quarantined": "…"}))
