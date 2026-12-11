# Data register
Required by Part 0 (Records). One entry per dataset acquired. Client data goes through OPS-12.

| Id | Dataset | Source | Rights and licence | Personal data | Where stored | Retention / deletion | Used by |
|---|---|---|---|---|---|---|---|
| DS-001 | RBI Master Directions (14) | rbi.org.in, public | public regulatory text | none | `data/raw/` (not committed) | keep while WO-2026-001 is open | WO-2026-001 |
| DS-002 | Synthetic bank policies (8) | written by Claude | own | none (synthetic) | `knowledge/corpus/synthetic/` | permanent | WO-2026-001 |
| DS-003 | FinanceBench open-source sample: 150 questions, 84 filings (159 MB) | github.com/patronus-ai/financebench (sparse clone, 2026-12-06) | **CC BY-NC 4.0**: internal, non-commercial evaluation only; attribution to Patronus AI; not redistributed (repo holds grading keys only) | executive names in public filings only | `data/raw/financebench/` (not committed) | delete or re-licence before any commercial use of results | WO-2026-002 (withdrawn), WO-2026-003 |
| DS-004 | Open-weight models: Qwen2.5-3B/7B, Qwen3-4B (GGUF), bge-small, MiniLM reranker | Hugging Face | Apache-2.0 (Qwen 2.5 3B: Qwen research licence, check before commercial use) | none | `data/models/` (not committed) | permanent | WO-2026-001, WO-2026-003 |
