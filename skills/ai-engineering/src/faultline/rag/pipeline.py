"""ask(): retrieve -> gate -> answer -> verify (one retry) -> cited result or abstention."""
from __future__ import annotations

import time
from dataclasses import asdict, dataclass, field

from faultline.config import cfg
from faultline.llm.gateway import Gateway
from faultline.rag.answer import answer
from faultline.rag.verify import verify
from faultline.retrieval.retrieve import Retriever

ABSTAIN_TEXT = "I can't find this in the policies you have access to. Please check with the policy owner."


@dataclass
class Response:
    abstained: bool
    answer: str
    citations: list[dict] = field(default_factory=list)
    reason: str = ""
    latency_s: float = 0.0
    cost_usd: float = 0.0
    model_calls: int = 0
    retrieved: list[str] = field(default_factory=list)


class RAG:
    def __init__(self, retriever: Retriever, gateway: Gateway):
        self.r, self.gw = retriever, gateway

    def ask(self, question: str, role: str, as_of: str) -> Response:
        t0 = time.time()
        groups = cfg()["roles"][role]
        hits = self.r.search(question, groups, as_of)
        retrieved = [h.chunk.key for h in hits]
        if not hits or hits[0].score < cfg()["retrieval"]["abstain_below"]:
            return Response(True, ABSTAIN_TEXT, reason="no passage scored above the abstain threshold",
                            latency_s=time.time() - t0, retrieved=retrieved)
        cost, calls, feedback = 0.0, 0, ""
        for _ in range(2):  # one retry with feedback, then abstain
            ans, res = answer(self.gw, question, hits, feedback)
            cost += res.cost_usd
            calls += 1
            problems = verify(ans, hits, groups, as_of, question)
            if not problems:
                break
            feedback = " ".join(problems)
        else:
            return Response(True, ABSTAIN_TEXT, reason="verifier rejected: " + feedback,
                            latency_s=time.time() - t0, cost_usd=cost, model_calls=calls, retrieved=retrieved)
        if ans.abstain:
            return Response(True, ABSTAIN_TEXT, reason="model abstained", latency_s=time.time() - t0,
                            cost_usd=cost, model_calls=calls, retrieved=retrieved)
        cites = []
        for q in ans.quotes:
            ch = hits[q.passage - 1].chunk
            cites.append({"key": ch.key, "doc_id": ch.doc_id, "paragraph": ch.n, "version": ch.version,
                          "quote": q.text})
        shown = ans.answer + "".join(f'\n“{c["quote"]}” [{c["doc_id"]} ¶{c["paragraph"]}]' for c in cites)
        return Response(False, shown, cites, latency_s=time.time() - t0, cost_usd=cost,
                        model_calls=calls, retrieved=retrieved)

    @staticmethod
    def to_dict(r: Response) -> dict:
        return asdict(r)
