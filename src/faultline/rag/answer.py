"""CMP-004 Answerer: write a short answer from the retrieved passages only, citing them, or abstain."""
from __future__ import annotations

from pydantic import BaseModel, Field, ValidationError

from faultline.config import ROOT
from faultline.llm.gateway import Gateway, Result
from faultline.retrieval.retrieve import Hit

PROMPT_FILE = ROOT / "prompts/policy_answer.md"
PROMPT_VERSION = "policy_answer@3"
MAX_PASSAGE_WORDS = 170


class Quote(BaseModel):
    passage: int
    text: str


class Answer(BaseModel):
    abstain: bool
    quotes: list[Quote] = Field(default_factory=list)
    answer: str = ""

    @property
    def citations(self) -> list[int]:
        return list(dict.fromkeys(q.passage for q in self.quotes))


# Field order matters: the grammar makes the model copy the evidence before it writes the answer.
SCHEMA = {"type": "object", "properties": {
    "abstain": {"type": "boolean"},
    "quotes": {"type": "array", "maxItems": 3, "items": {"type": "object", "properties": {
        "passage": {"type": "integer"}, "text": {"type": "string"}}, "required": ["passage", "text"]}},
    "answer": {"type": "string"}},
    "required": ["abstain", "quotes", "answer"]}


def build_user(question: str, hits: list[Hit], feedback: str = "") -> str:
    parts = []
    for i, h in enumerate(hits, 1):
        body = " ".join(h.chunk.body.split()[:MAX_PASSAGE_WORDS]) if not h.chunk.body.count("\n|") \
            else h.chunk.body  # keep tables whole
        parts.append(f"[{i}] {h.chunk.header}\n{body}")
    msg = (f"Passages (numbered 1 to {len(hits)}):\n\n" + "\n\n".join(parts)
           + f"\n\nQuestion: {question}")
    if feedback:
        msg += f"\n\nYour previous answer was rejected: {feedback} Answer again following the rules."
    return msg


def answer(gw: Gateway, question: str, hits: list[Hit], feedback: str = "") -> tuple[Answer, Result]:
    system = PROMPT_FILE.read_text().split("-->", 1)[1].strip()
    res = gw.complete_json(system, build_user(question, hits, feedback), SCHEMA, PROMPT_VERSION)
    try:
        return Answer(**res.data), res
    except ValidationError:
        return Answer(abstain=True, answer="", citations=[]), res
