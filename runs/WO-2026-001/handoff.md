# Handoff · WO-2026-001 · 2026-12-06

**State:** built through checkpoint 2, with three dev iterations. The locked test set has **not** been run.

**Next step:** decide on `runs/WO-2026-001/checkpoint-3/readiness.md`. The recommendation is a Claude API key, a dev confirm, then one locked run.

**Resume:**
```
uv venv -p 3.12 .venv && uv pip install -p .venv/bin/python pydantic lxml numpy fastembed httpx pytest ruff llama-cpp-python
python scripts/fetch_corpus.py                      # RBI pages -> data/raw (or reuse the hashes in the manifest)
PYTHONPATH=src .venv/bin/python -m faultline.retrieval.ingest
PYTHONPATH=src .venv/bin/python -m faultline.retrieval.index
.venv/bin/python -m pytest -q && python scripts/check_policy.py
.venv/bin/python evals/run_eval.py --system rag --split dev --label <name>
```
The local model is `data/models/qwen2.5-3b-instruct-q4_k_m.gguf` from Hugging Face (Qwen/Qwen2.5-3B-Instruct-GGUF); its sha256 is in `config/rag.toml`.

**Open questions:**
- RBI website terms for external use.
- Real staff questions (OPS-03) to replace synthetic labels before any real use.
