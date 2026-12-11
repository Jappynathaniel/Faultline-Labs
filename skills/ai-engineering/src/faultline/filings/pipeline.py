"""P6 Filing analyst: retrieve (scoped to one filing) -> answer (CMP-007) -> check (CMP-008, CMP-009)
-> one retry -> cited, code-calculated answer or abstention. Also the B1 naive-RAG baseline."""
from __future__ import annotations

import time
from dataclasses import asdict, dataclass, field

from faultline.filings.answer import answer, fcfg, naive_answer
from faultline.filings.check import EMPTY_CALC, CalcError, check_many, code_wins, evaluate, repair_quotes
from faultline.filings.route import pinned_pages
from faultline.llm.gateway import Gateway
from faultline.retrieval.index import Chunk, Index
from faultline.retrieval.retrieve import Hit, Retriever

ABSTAIN_TEXT = "I can't support an answer to this from the filing's pages I found. Please check the filing directly."
AS_OF = "9999-12-31"
OVERLAP = 50  # words shared by consecutive chunks of a page (config/filings.toml overlap_words)


@dataclass
class Response:
    abstained: bool
    answer: str
    value: float | None = None
    calculation: str = ""
    calculations: list[dict] = field(default_factory=list)
    citations: list[dict] = field(default_factory=list)
    reason: str = ""
    latency_s: float = 0.0
    model_calls: int = 0
    retrieved_pages: list[int] = field(default_factory=list)
    attempts: list[dict] = field(default_factory=list)


def statement_hit(index: Index, doc: str, page: int) -> Hit | None:
    """The whole statement page as one passage (CMP-010 pins it), built from the page's chunks in order."""
    parts = [c for c in index.chunks if c.doc_id == doc and c.n == page]
    if not parts:
        return None
    first = parts[0]
    body = " ".join(c.body.split(" ", OVERLAP)[-1] if i else c.body for i, c in enumerate(parts))
    return Hit(Chunk(**(first.__dict__ | {"cid": f"{doc}:p{page}#page", "body": body})), 99.0)


def top_pages(r: Retriever, question: str, doc: str, k: int, route: bool = True, extra: bool = False) -> list[Hit]:
    """CMP-010 pinned statement pages first (at most 2), then the best chunk per page from search, k pages.
    With extra=True the pins are added on top of k searched pages, so a pin never pushes out a search hit."""
    out, seen = [], set()
    if route:
        for pg in pinned_pages(question, doc):
            h = statement_hit(r.index, doc, pg)
            if h and pg not in seen:
                seen.add(pg)
                out.append(h)
    pinned = len(out)
    for h in r.search(question, [doc], AS_OF, k=k * 4):
        if h.chunk.n not in seen:
            seen.add(h.chunk.n)
            out.append(h)
        if len(out) == k + (pinned if extra else 0):
            break
    return out


def _parses(expr: str) -> bool:
    try:
        evaluate(expr)
        return True
    except CalcError:
        return False


class FilingQA:
    def __init__(self, index: Index, gateway: Gateway, rerank: bool | None = None, mode: str | None = None):
        c = fcfg()["index"]
        self.r = Retriever(index, rerank=c["rerank"] if rerank is None else rerank, mode=mode or c["mode"])
        self.gw, self.k, self.extra = gateway, c["final_k"], c.get("pins_extra", False)

    def ask(self, question: str, doc: str) -> Response:
        t0 = time.time()
        hits = top_pages(self.r, question, doc, self.k, extra=getattr(self, "extra", False))
        pages = [h.chunk.n for h in hits]
        if not hits:
            return Response(True, ABSTAIN_TEXT, reason="no pages retrieved", latency_s=time.time() - t0)
        passages = [h.chunk.body for h in hits]
        feedback, attempts = "", []
        for _ in range(2):  # one retry with the checker's reasons, then abstain
            ans, _res = answer(self.gw, question, hits, feedback)
            if ans.abstain:
                attempts.append({"abstain": True, "answer": ans.answer})
                why = "invalid model output" if ans.answer == "(invalid model output)" else "model abstained"
                return Response(True, ABSTAIN_TEXT, reason=why, latency_s=time.time() - t0,
                                model_calls=len(attempts), retrieved_pages=pages, attempts=attempts)
            calcs = [c.model_dump() for c in ans.calculations]
            quotes, notes = repair_quotes([q.model_dump() for q in ans.quotes], passages)
            derived: list[dict] = []
            problems, values = check_many(quotes, calcs, ans.answer, passages, question,
                                          derived=derived if fcfg().get("check", {}).get("derive") else None)
            calcs = [c for c in calcs if c["expr"].strip().lower() not in EMPTY_CALC and _parses(c["expr"])]
            attempts.append(ans.model_dump() | {"problems": problems, "values": values, "repairs": notes,
                                                "derived": derived})
            if not problems:
                break
            override = code_wins(ans.answer, problems, calcs, values, question)
            if override:
                ans.answer, problems = override, []
                attempts[-1]["code_wins"] = override
                break
            feedback = " ".join(problems)
        else:
            return Response(True, ABSTAIN_TEXT, reason="checker rejected: " + feedback, latency_s=time.time() - t0,
                            model_calls=len(attempts), retrieved_pages=pages, attempts=attempts)
        cites = [{"doc": doc, "page": hits[q["passage"] - 1].chunk.n, "quote": q["text"]} for q in quotes]
        shown = ans.answer
        done = [c | {"value": v} for c, v in zip(calcs, values)]
        for c in done:
            shown += f"\nComputed {c['label'] or 'value'}: {c['value']:,.4g} = {c['expr']}"
        value = done[-1]["value"] if done else None  # the final calculation answers the question
        for d in derived:
            shown += f"\nVerified {d['figure']} = {d['expr']} (recomputed in code from the quotes)"
        shown += "".join(f'\n“{c["quote"]}” [{doc} p{c["page"]}]' for c in cites)
        return Response(False, shown, value, done[-1]["expr"] if done else "", done, cites, latency_s=time.time() - t0,
                        model_calls=len(attempts), retrieved_pages=pages, attempts=attempts)

    @staticmethod
    def to_dict(r: Response) -> dict:
        return asdict(r)


class NaiveQA:
    """B1: BM25 top-5 pages, same generator, plain prompt, no quotes, no calculator, no checker."""

    def __init__(self, index: Index, gateway: Gateway):
        self.r, self.gw, self.k = Retriever(index, rerank=False, mode="bm25"), gateway, fcfg()["index"]["final_k"]

    def ask(self, question: str, doc: str) -> Response:
        t0 = time.time()
        hits = top_pages(self.r, question, doc, self.k, route=False)  # B1 as frozen: plain BM25, no router
        text, _ = naive_answer(self.gw, question, hits)
        return Response(not text.strip(), text, latency_s=time.time() - t0, model_calls=1,
                        retrieved_pages=[h.chunk.n for h in hits])
