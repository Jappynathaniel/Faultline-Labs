"""End-to-end eval for WO-2026-003 (ENG-9.4). Dev by default; the locked test split only through --locked-run
(G5, accountable person), which refuses a second run per system (rule 2).

    python evals/filings/answer_eval.py --system full            # P6 pipeline on dev
    python evals/filings/answer_eval.py --system naive           # B1 naive RAG on dev

Scoring (frozen in WO-2026-003 §5, §11):
- numeric gold: code. Predicted value = the code-computed value if any, else the first non-year figure in the
  answer. Correct if within 1% relative or equal at the gold's rounding, allowing x100/x1000 scale equivalents.
- text gold: a person, blind to the system. This script writes `grading_sheet.csv`; `--merge-grades FILE`
  folds the grades back in and recomputes M1/M2.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import math
import random
import re
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "evals/filings")]
from common import GOLDEN, load_cases, wilson

YEAR = re.compile(r"^(19|20)\d\d$")
NUM = re.compile(r"-?\$?\(?\d[\d,]*\.?\d*")


def first_figure(text: str) -> float | None:
    for m in NUM.findall(text):
        s = m.replace("$", "").replace(",", "").replace("(", "").rstrip(".")
        if not s or s == "-" or YEAR.match(s.lstrip("-")):
            continue
        try:
            return float(s)
        except ValueError:
            continue
    return None


def numeric_correct(pred: float | None, gold: float) -> bool:
    if pred is None:
        return False
    for scale in (1, 100, 0.01, 1000, 0.001):
        p = abs(pred * scale)
        g = abs(gold)
        if math.isclose(p, g, rel_tol=0.01, abs_tol=1e-9):
            return True
        dec = len(f"{gold}".split(".")[1]) if "." in f"{gold}" else 0
        if round(p, dec) == round(g, dec):
            return True
    return False


def git_rev() -> str:
    return subprocess.run(["git", "rev-parse", "--short", "HEAD"], check=False, cwd=ROOT, capture_output=True, text=True).stdout.strip()


def percentile(xs: list[float], q: float) -> float:
    if not xs:
        return 0.0
    xs = sorted(xs)
    return round(xs[min(len(xs) - 1, math.ceil(q * len(xs)) - 1)], 1)


def summarise(rows: list[dict]) -> dict:
    n = len(rows)
    graded = [r for r in rows if r["correct"] is not None]
    k = sum(r["correct"] for r in graded)
    wrong_conf = sum(1 for r in graded if not r["correct"] and not r["abstained"])
    rep = {"n": n, "graded": len(graded), "ungraded_text": n - len(graded),
           "M1_correct": round(k / len(graded), 3) if graded else None, "M1_ci": wilson(k, len(graded)),
           "M2_confident_wrong": round(wrong_conf / len(graded), 3) if graded else None,
           "M2_ci": wilson(wrong_conf, len(graded)),
           "abstain_rate": round(sum(r["abstained"] for r in rows) / n, 3),
           "M3_recall@5": round(sum(r["evidence_in_top5"] for r in rows) / n, 3),
           "M3_ci": wilson(sum(r["evidence_in_top5"] for r in rows), n),
           "latency_p50_s": percentile([r["latency_s"] for r in rows], 0.5),
           "M5_latency_p95_s": percentile([r["latency_s"] for r in rows], 0.95)}
    answered = [r for r in rows if not r["abstained"] and r["traceable"] is not None]
    rep["M4_traceability"] = round(sum(r["traceable"] for r in answered) / len(answered), 3) if answered else None
    slices = {}
    for key in ("type", "gold_class"):
        for v in sorted({r[key] for r in rows}):
            sub = [r for r in rows if r[key] == v and r["correct"] is not None]
            if sub:
                slices[f"{key}={v}"] = {"n": len(sub), "correct": round(sum(r["correct"] for r in sub) / len(sub), 3),
                                        "ci": wilson(sum(r["correct"] for r in sub), len(sub))}
    rep["slices"] = slices
    return rep


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--system", required=True, choices=["full", "naive"])
    ap.add_argument("--limit", type=int, default=0, help="dev smoke runs only")
    ap.add_argument("--label", default="")
    ap.add_argument("--locked-run", action="store_true")
    ap.add_argument("--candidate-model", help="dev only: evaluate another local model file (rule 4: eval before any swap)")
    ap.add_argument("--resume", help="dev only: run folder of an interrupted run; finish the remaining cases")
    ap.add_argument("--merge-grades", help="run folder: fold grading_sheet.csv (with 'correct' filled) into results")
    a = ap.parse_args()

    if a.merge_grades:
        out = Path(a.merge_grades)
        rows = [json.loads(x) for x in (out / "cases.jsonl").read_text().splitlines()]
        key = json.loads((out / "sheet_key.json").read_text())
        for g in csv.DictReader((out / "grading_sheet.csv").open()):
            if g["correct"].strip() in ("0", "1"):
                rid = key[g["sheet_id"]]
                for r in rows:
                    if r["id"] == rid:
                        r["correct"] = g["correct"].strip() == "1"
        (out / "cases.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        rep = json.loads((out / "report.json").read_text()) | summarise(rows)
        (out / "report.json").write_text(json.dumps(rep, indent=2))
        print(json.dumps({k: v for k, v in rep.items() if k != "slices"}))
        return

    split = "dev"
    if a.locked_run and a.candidate_model:
        sys.exit("refused: the locked run uses the model pinned in config/filings.toml only")
    if a.locked_run:
        if a.limit:
            sys.exit("refused: a locked run scores the whole test split")
        marker = GOLDEN / f"test-{a.system}.ran"
        if marker.exists():
            sys.exit(f"refused: {marker.name} exists; the locked test split is run once (rule 2)")
        inprog = GOLDEN / f"test-{a.system}.inprogress"
        if inprog.exists() and not a.resume:
            sys.exit(f"refused: {inprog.name} names an interrupted locked run; continue it with --resume "
                     f"{inprog.read_text().strip()} (DEC-007 §4)")
        if a.resume and (not inprog.exists() or Path(a.resume).name != Path(inprog.read_text().strip()).name):
            sys.exit("refused: a locked run is resumed only in the folder its .inprogress marker names")
        split = "test"

    from faultline.filings.answer import NAIVE_VERSION, PROMPT_VERSION, fcfg, pinned_gateway
    from faultline.filings.check import check_many
    from faultline.filings.ingest import load_index
    from faultline.filings.pipeline import FilingQA, NaiveQA

    c = fcfg()
    idx = load_index(c["index"]["max_words"])
    gw = pinned_gateway(a.candidate_model)
    qa = FilingQA(idx, gw) if a.system == "full" else NaiveQA(idx, gw)
    pages = {}
    for line in (ROOT / "data/processed/filings_pages.jsonl").open():
        p = json.loads(line)
        pages[(p["doc"], p["page"])] = p["text"]

    cases = load_cases(split)
    if a.limit:
        cases = cases[: a.limit]
    name = f"{dt.date.today()}-answer-{split}-{a.system}{('-' + a.label) if a.label else ''}"
    out = ROOT / "runs/WO-2026-003" / name
    done: list[dict] = []
    if a.resume:
        out = Path(a.resume)  # locked runs: only the folder the .inprogress marker names; answered cases never re-asked
        name = out.name
        done = [json.loads(x) for x in (out / "cases.jsonl").read_text().splitlines()]
    out.mkdir(parents=True, exist_ok=True)
    if a.locked_run and not a.resume:
        inprog.write_text(str(out.relative_to(ROOT)) + "\n")
    rows = list(done)
    finished = {x["id"] for x in done}
    for i, cs in enumerate(cases, 1):
        if cs["id"] in finished:
            continue
        r = qa.ask(cs["question"], cs["doc"])
        gold_pages = set(cs["evidence_pages"])
        row = {"id": cs["id"], "type": cs["type"], "gold_class": cs["gold_class"], "doc": cs["doc"],
               "abstained": r.abstained, "answer": r.answer, "value": r.value, "calculation": r.calculation, "calculations": r.calculations,
               "citations": r.citations, "reason": r.reason, "latency_s": round(r.latency_s, 1),
               "model_calls": r.model_calls, "retrieved_pages": r.retrieved_pages,
               "evidence_in_top5": bool(gold_pages & set(r.retrieved_pages)),
               "cited_evidence_page": bool(gold_pages & {x["page"] for x in r.citations}), "attempts": r.attempts}
        if cs["gold_class"] == "numeric":
            pred = r.value if r.value is not None else (None if r.abstained else first_figure(r.answer))
            row["pred_value"] = pred
            row["correct"] = (not r.abstained) and numeric_correct(pred, cs["gold_value"])
        else:
            row["correct"] = False if r.abstained else None  # abstention is not correct; the rest goes to a person
        if a.system == "full" and not r.abstained:
            # M4: re-check every quote and operand against the full cited pages, independently of retrieval chunks
            cited = [pages.get((cs["doc"], x["page"]), "") for x in r.citations]
            qs = [{"passage": j + 1, "text": x["quote"]} for j, x in enumerate(r.citations)]
            probs, _ = check_many(qs, r.calculations, "-", cited, cs["question"])
            row["traceable"] = not [p for p in probs if "empty answer" not in p]
        else:
            row["traceable"] = None
        rows.append(row)
        print(f"[{i}/{len(cases)}] {cs['id']} {cs['gold_class']} correct={row['correct']} "
              f"abstain={r.abstained} top5={row['evidence_in_top5']} {row['latency_s']}s", flush=True)
        (out / "cases.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))

    # Blind grading sheet for text-gold cases (shuffled; system identity hidden behind sheet ids).
    raw = {x["id"]: x for x in cases}
    rng = random.Random(f"{name}")
    todo = [r for r in rows if r["correct"] is None]
    rng.shuffle(todo)
    key = {}
    with (out / "grading_sheet.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheet_id", "question", "gold_answer", "gold_justification", "system_answer", "correct"])
        for j, r in enumerate(todo, 1):
            sid = f"{rng.randrange(16**6):06x}-{j}"
            key[sid] = r["id"]
            w.writerow([sid, raw[r["id"]]["question"], raw[r["id"]]["gold_answer"], raw[r["id"]]["justification"],
                        r["answer"], ""])
    (out / "sheet_key.json").write_text(json.dumps(key, indent=1))

    rep = {"run_id": name, "work_order": "WO-2026-003", "system": a.system, "split": split, "date": str(dt.date.today()),
           "git": git_rev(), "prompt": PROMPT_VERSION if a.system == "full" else NAIVE_VERSION,
           "model": Path(gw.c["local_model_path"]).name, "model_sha256": gw.c["local_model_sha256"],
           "candidate_model": bool(a.candidate_model),
           "index": {k: v for k, v in idx.manifest.items() if k != "quarantined"},
           "limit": a.limit or None, "resumed": bool(a.resume)} | summarise(rows)
    (out / "report.json").write_text(json.dumps(rep, indent=2))
    with (ROOT / "experiments/registry.jsonl").open("a") as f:
        f.write(json.dumps({k: v for k, v in rep.items() if k not in ("slices", "index")}
                           | {"corpus_sha256": idx.manifest["corpus_sha256"], "kind": "answer"}) + "\n")
    if a.locked_run:
        marker.write_text(name + "\n")
        inprog.unlink(missing_ok=True)
    print(json.dumps({k: v for k, v in rep.items() if k not in ("index",)}, indent=1))
    _ = statistics  # kept for future bootstrap use


if __name__ == "__main__":
    main()
