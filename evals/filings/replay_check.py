"""Replay a dev run's recorded model outputs through the current checker (CMP-008), with no model calls.

Use: measure a checker change in minutes instead of a one-hour CPU run. The model's attempts are recorded
in each case's `attempts`; retrieval is deterministic, so the passages are rebuilt. A case is answered by
its first attempt that the current checker passes, as the pipeline would. Dev only.

    python evals/filings/replay_check.py runs/WO-2026-003/2026-12-07-answer-dev-full-v4 --label cmp008v04

A replay is an estimate: in a live run a passing first attempt means no retry, and a retry would have seen
different feedback. The live dev run is the evidence; the replay chooses what to run live.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "evals/filings")]
from answer_eval import first_figure, numeric_correct, summarise
from common import load_cases

from faultline.filings.answer import fcfg
from faultline.filings.check import EMPTY_CALC, CalcError, check_many, code_wins, evaluate, repair_quotes
from faultline.filings.ingest import load_index
from faultline.filings.pipeline import top_pages
from faultline.retrieval.retrieve import Retriever


def _parses(e: str) -> bool:
    try:
        evaluate(e)
        return True
    except CalcError:
        return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--label", required=True)
    a = ap.parse_args()
    src = Path(a.run)
    c = fcfg()
    r = Retriever(load_index(c["index"]["max_words"]), rerank=c["index"]["rerank"], mode=c["index"]["mode"])
    gold = {x["id"]: x for x in load_cases("dev")}
    rows = []
    for line in (src / "cases.jsonl").open():
        row = json.loads(line)
        cs = gold[row["id"]]
        hits = top_pages(r, cs["question"], cs["doc"], c["index"]["final_k"], extra=c["index"].get("pins_extra", False))
        passages = [h.chunk.body for h in hits]
        assert [h.chunk.n for h in hits] == row["retrieved_pages"], f"retrieval drifted on {row['id']}"
        new = dict(row, replayed_from=src.name)
        if not row["abstained"]:
            rows.append(new)  # answered before: kept as recorded, grade included (the checker only got more lenient)
            continue
        for att in row["attempts"]:
            if att.get("abstain"):
                break
            att.setdefault("calculations", [{"label": "", "expr": att.get("calculation", "")}])
            quotes, notes = repair_quotes(att["quotes"], passages)
            derived: list[dict] = []
            probs, values = check_many(quotes, att["calculations"], att["answer"], passages, cs["question"],
                                       derived=derived)
            override = code_wins(att["answer"], probs, [x for x in att["calculations"] if _parses(x["expr"])], values,
                                 cs["question"])
            if override:
                att, probs = dict(att, answer=override), []
            if not probs:
                calcs = [x for x in att["calculations"] if x["expr"].strip().lower() not in EMPTY_CALC
                         and _parses(x["expr"])]
                value = values[-1] if values else None
                cites = [{"doc": cs["doc"], "page": hits[q["passage"] - 1].chunk.n, "quote": q["text"]} for q in quotes]
                new |= {"abstained": False, "answer": att["answer"], "value": value, "citations": cites,
                        "calculations": [x | {"value": v} for x, v in zip(calcs, values)], "repairs": notes, "derived": derived,
                        "reason": "", "cited_evidence_page": bool(set(cs["evidence_pages"]) & {x["page"] for x in cites})}
                break
        else:
            new |= {"abstained": True}
        if new["abstained"]:
            new["correct"] = False
        elif cs["gold_class"] == "numeric":
            pred = new["value"] if new["value"] is not None else first_figure(new["answer"])
            new["pred_value"], new["correct"] = pred, numeric_correct(pred, cs["gold_value"])
        else:
            new["correct"] = None  # newly answered text: needs a grade
        new["traceable"] = None if new["abstained"] else True
        rows.append(new)
    out = ROOT / "runs/WO-2026-003" / f"{src.name}-replay-{a.label}"
    out.mkdir(parents=True, exist_ok=True)
    (out / "cases.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    rep = {"run_id": out.name, "replay_of": src.name, "kind": "replay", "model_calls": 0} | summarise(rows)
    (out / "report.json").write_text(json.dumps(rep, indent=2))
    flips = [(x["id"], x["gold_class"], x["correct"]) for x, o in zip(rows, map(json.loads, (src / "cases.jsonl").open()))
             if o["abstained"] and not x["abstained"]]
    print(json.dumps({k: rep[k] for k in ("n", "graded", "M1_correct", "M2_confident_wrong", "abstain_rate")}))
    print("newly answered:", flips)


if __name__ == "__main__":
    main()
