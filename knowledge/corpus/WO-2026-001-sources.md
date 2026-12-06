# Corpus sources · WO-2026-001 (candidates; licence to confirm in L4)
| Source | Why | Licence |
| --- | --- | --- |
| eCFR Title 12, Part 1005 (Regulation E, electronic transfers) | Common staff questions on disputes and error resolution | US federal: public domain |
| eCFR Title 12, Part 1026 (Regulation Z, truth in lending) | Credit card and loan disclosure rules; heavy on tables | US federal: public domain |
| eCFR Title 12, Part 1030 (Regulation DD, truth in savings) | Deposit account terms and fees | US federal: public domain |
| eCFR Title 12, Part 229 (Regulation CC, funds availability) | Hold periods; frequent front-line questions | US federal: public domain |
| FFIEC BSA/AML Examination Manual | CIP, CDD, SAR and CTR procedures; the acronym slice | US federal: public domain (confirm). **Not fetched: the site blocks automated download (CAPTCHA).** Download it by hand into `data/raw/ffiec/` or drop it from scope |
| FDIC Consumer Compliance Examination Manual | Procedure-style documents, like internal policy | US federal: public domain (confirm) |
| Synthetic internal policies (marked) | Access control, version conflicts, injection fixtures | Ours |

Fetched: Regulations E, Z, DD and CC with `python scripts/fetch_corpus.py` (eCFR as of 2026-12-03). Hashes are in `WO-2026-001-manifest.csv`. Raw files stay in `data/raw/` (not committed); re-fetch with `--date 2026-12-03`.
