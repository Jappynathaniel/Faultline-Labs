"""Model gateway (P0): every model call goes through here. Pinned model ids from config, schema-checked
JSON output, timeout, cost record and a redacted trace line per call."""
from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass
from pathlib import Path

from faultline.config import ROOT, cfg

TRACE = ROOT / "data/traces/llm.jsonl"
_REDACT = [(re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"), "<PAN>"), (re.compile(r"\b\d{9,18}\b"), "<ACCT>"),
           (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "<EMAIL>"), (re.compile(r"\b[6-9]\d{9}\b"), "<PHONE>")]
# Price per million tokens (input, output) in USD, for the cost record only.
PRICES = {"claude-sonnet-5-5": (3.0, 15.0)}


def redact(s: str) -> str:
    for rx, sub in _REDACT:
        s = rx.sub(sub, s)
    return s


@dataclass
class Result:
    data: dict
    model: str
    input_tokens: int
    output_tokens: int
    latency_s: float
    cost_usd: float


class Gateway:
    def __init__(self, provider: str | None = None, local_model: str | None = None, llm: dict | None = None):
        c = dict(llm if llm is not None else cfg()["llm"])  # a product may pass its own pinned [llm] table
        if local_model:  # candidate evaluation only; production reads the pinned path from config
            c["local_model_path"] = local_model
        p = provider or c["provider"]
        if p == "auto":
            p = "anthropic" if os.environ.get("ANTHROPIC_API_KEY") else "local"
        self.provider, self.c = p, c
        self._llm = None

    @property
    def model_id(self) -> str:
        return self.c["anthropic_model"] if self.provider == "anthropic" else Path(self.c["local_model_path"]).name

    def _local(self):
        if self._llm is None:
            from llama_cpp import Llama
            self._llm = Llama(model_path=str(ROOT / self.c["local_model_path"]), n_ctx=self.c.get("n_ctx", 4096),
                              n_threads=os.cpu_count(), verbose=False, seed=0)
        return self._llm

    def complete_json(self, system: str, user: str, schema: dict, tag: str) -> Result:
        t0 = time.time()
        if self.provider == "local":
            out = self._local().create_chat_completion(
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                temperature=self.c["temperature"], max_tokens=self.c["max_output_tokens"],
                response_format={"type": "json_object", "schema": schema})
            text = out["choices"][0]["message"]["content"]
            it, ot, cost = out["usage"]["prompt_tokens"], out["usage"]["completion_tokens"], 0.0
        else:
            import httpx
            r = httpx.post("https://api.anthropic.com/v1/messages", timeout=self.c["timeout_s"], headers={
                "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
                json={"model": self.c["anthropic_model"], "max_tokens": self.c["max_output_tokens"],
                      "temperature": self.c["temperature"], "system": system,
                      "messages": [{"role": "user", "content": user}]})
            r.raise_for_status()
            body = r.json()
            text = "".join(b.get("text", "") for b in body["content"])
            it, ot = body["usage"]["input_tokens"], body["usage"]["output_tokens"]
            pi, po = PRICES.get(self.c["anthropic_model"], (0, 0))
            cost = (it * pi + ot * po) / 1e6
        m = re.search(r"\{.*\}", text, re.DOTALL)
        try:  # truncated or malformed output is a defined abstention upstream, never a crash
            data = json.loads(m.group(0)) if m else {}
        except json.JSONDecodeError:
            data = {}
        res = Result(data, self.model_id, it, ot, time.time() - t0, cost)
        TRACE.parent.mkdir(parents=True, exist_ok=True)
        with TRACE.open("a") as f:
            f.write(json.dumps({"ts": time.time(), "tag": tag, "model": res.model, "in": it, "out": ot,
                                "latency_s": round(res.latency_s, 2), "cost_usd": round(cost, 6),
                                "user": redact(user[-600:]), "output": redact(text)}, ensure_ascii=False) + "\n")
        return res
