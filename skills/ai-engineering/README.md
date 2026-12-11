# AI engineering

*Skill 1 · Jasper Nathaniel*

Building AI systems that can be trusted: typed, measured, observable and safe by construction. Retrieval, LLM apps, agents, evals, ML, production and safety.

## Start here

| Read | For |
| --- | --- |
| [Build playbook](../../PLAYBOOK.md) | The path from idea to shipped, with the checks at each gate (any skill) |
| [AI checks per gate](checks.md) | What AI work adds at each gate, and the commands |
| [Engineering Manual](handbook/engineering-manual.md) | What must be true technically, and why. Wins any conflict |
| [SOPs](handbook/sop.md) | Step tables for every AI engineering task (Part B: ENG-1 to ENG-11) |
| [Builder's Manual](handbook/builders-manual/README.md) | Defaults for every AI block, by hardware and project size |
| [Software Engineering Handbook](handbook/software-handbook/README.md) | Architecture, testing, delivery, security for the software around the model |
| [Builder Kit](handbook/builder-kit/README.md) | The handbooks as a Claude Code plugin that pair-programs the stages |
| [Learning Map](handbook/learning-map.md) | The 542 lessons of *AI Engineering from Scratch*, mapped to what each becomes |

## Proof of work

| Project | What it shows |
| --- | --- |
| [Filing Analyst](case-studies/filing-analyst.md) | Page-cited, code-checked Q&A over SEC filings on a local 4B model. Dev: 57% correct and 20% confidently wrong vs 40% / 60% for naive RAG; evidence recall@5 from 40% to 93% |
| Policy Q&A for bank staff (`work/WO-2026-001.md`) | Reusable cited-retrieval core, built to checkpoint 2 with two locked golden sets; parked (DEC-004) |

The full trail behind every number is here: work orders (`work/`), component cards (`components/`), golden sets (`evals/golden/`), experiment and evidence registries (`experiments/`, `evidence/`), decisions (`decisions/`) and every run (`runs/`, indexed in `runs/index.csv`).

## Layout

| Folder | Holds |
| --- | --- |
| `src/faultline/` | Code: `llm/gateway`, `retrieval/`, `rag/`, `filings/`, `domain/` |
| `tests/` | Unit tests and failure-mode fixtures (recorded model responses, no live calls) |
| `evals/` | Golden sets (test parts locked by hash), scorers, eval scripts |
| `prompts/`, `config/` | Versioned prompts; pinned models and settings |
| `knowledge/`, `data/register.md` | Corpus manifests and synthetic docs; dataset rights |
| `components/`, `work/`, `templates/` | Component cards, work orders and their templates |
| `experiments/`, `evidence/`, `decisions/`, `runs/` | Append-only records |
| `discovery/`, `intake/`, `compliance/`, `incidents/` | Problem evidence, idea log, risk file, incident log |
| `scripts/` | Policy check, corpus fetch, golden-set builders |

## Run it

```bash
cd skills/ai-engineering
python scripts/check_policy.py
PYTHONPATH=src python -m pytest -q tests/
```

Open Claude Code in this folder to get the `/intake`, `/work-order`, `/golden-set` and `/task` commands and the rules in `CLAUDE.md`.
