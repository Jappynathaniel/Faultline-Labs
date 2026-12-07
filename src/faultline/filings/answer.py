"""CMP-007 Analyst answerer: quote -> calculations -> answer -> abstain, from up to 5 pages of ONE filing."""
from __future__ import annotations

import hashlib
import tomllib
from functools import lru_cache

from pydantic import BaseModel, Field, ValidationError

from faultline.config import ROOT
from faultline.llm.gateway import Gateway, Result
from faultline.retrieval.retrieve import Hit

PROMPT_FILE = ROOT / "prompts/filing_answer.md"
PROMPT_VERSION = "filing_answer@4"
NAIVE_FILE = ROOT / "prompts/filing_naive.md"
NAIVE_VERSION = "filing_naive@1"


@lru_cache
def fcfg() -> dict:
    return tomllib.loads((ROOT / "config/filings.toml").read_text())


def pinned_gateway(candidate: str | None = None) -> Gateway:
    """Gateway on the pinned generator. Refuses a model file whose sha256 differs from config (rule 4).
    `candidate` (dev evaluation only) swaps in another local model file; the eval records its sha256."""
    c = dict(fcfg()["llm"])
    if candidate:
        c["local_model_path"] = candidate
        h = hashlib.sha256()
        with (ROOT / candidate).open("rb") as f:
            for block in iter(lambda: f.read(1 << 24), b""):
                h.update(block)
        c["local_model_sha256"] = h.hexdigest()
        return Gateway(provider="local", llm=c)
    if c["provider"] == "local":
        h = hashlib.sha256()
        with (ROOT / c["local_model_path"]).open("rb") as f:
            for block in iter(lambda: f.read(1 << 24), b""):
                h.update(block)
        if h.hexdigest() != c["local_model_sha256"]:
            raise RuntimeError("generator model file does not match its pinned sha256")
    return Gateway(provider=c["provider"], llm=c)


class Quote(BaseModel):
    passage: int
    text: str


class Calc(BaseModel):
    label: str = ""
    expr: str = ""


class FilingAnswer(BaseModel):
    quotes: list[Quote] = Field(default_factory=list)
    calculations: list[Calc] = Field(default_factory=list)
    answer: str = ""
    abstain: bool = False


# Field order matters: the grammar makes the model copy evidence, then write arithmetic, then answer.
SCHEMA = {"type": "object", "properties": {
    "quotes": {"type": "array", "maxItems": 6, "items": {"type": "object", "properties": {
        "passage": {"type": "integer"}, "text": {"type": "string"}}, "required": ["passage", "text"]}},
    "calculations": {"type": "array", "maxItems": 4, "items": {"type": "object", "properties": {
        "label": {"type": "string"}, "expr": {"type": "string"}}, "required": ["label", "expr"]}},
    "answer": {"type": "string"},
    "abstain": {"type": "boolean"}},
    "required": ["quotes", "calculations", "answer", "abstain"]}
NAIVE_SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"]}


def passage_text(h: Hit, max_words: int) -> str:
    words = h.chunk.body.split(" ")
    return " ".join(words[:max_words])


def build_user(question: str, hits: list[Hit], feedback: str = "") -> str:
    mw = fcfg()["answer"]["max_passage_words"]
    parts = [f"[{i}] (page {h.chunk.n}) {h.chunk.header}\n{passage_text(h, mw)}" for i, h in enumerate(hits, 1)]
    msg = f"Passages (numbered 1 to {len(hits)}):\n\n" + "\n\n".join(parts) + f"\n\nQuestion: {question}"
    if feedback:
        msg += f"\n\nYour previous answer was rejected: {feedback} Answer again following the rules."
    return msg


def system_prompt(path=PROMPT_FILE) -> str:
    return path.read_text().split("-->", 1)[1].strip()


def answer(gw: Gateway, question: str, hits: list[Hit], feedback: str = "") -> tuple[FilingAnswer, Result]:
    res = gw.complete_json(system_prompt(), build_user(question, hits, feedback), SCHEMA, PROMPT_VERSION)
    if not res.data:  # empty, truncated or malformed output
        return FilingAnswer(abstain=True, answer="(invalid model output)"), res
    try:
        return FilingAnswer(**res.data), res
    except ValidationError:
        return FilingAnswer(abstain=True), res


def naive_answer(gw: Gateway, question: str, hits: list[Hit]) -> tuple[str, Result]:
    res = gw.complete_json(system_prompt(NAIVE_FILE), build_user(question, hits), NAIVE_SCHEMA, NAIVE_VERSION)
    return str(res.data.get("answer", "")), res
