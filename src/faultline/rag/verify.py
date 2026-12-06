"""CMP-005 Citation verifier (code only). Blocks an answer when a citation is missing, out of range,
not visible to the user, not in force, or when a figure in the answer appears in no cited passage."""
from __future__ import annotations

from faultline.rag.answer import Answer
from faultline.rag.normalise import norm, numbers
from faultline.retrieval.retrieve import Hit


def verify(ans: Answer, hits: list[Hit], groups: list[str], as_of: str, question: str) -> list[str]:
    if ans.abstain:
        return []
    problems = []
    if not ans.answer.strip():
        problems.append("empty answer without abstaining.")
    if not ans.citations:
        problems.append("no citations.")
    cited = []
    for c in ans.citations:
        if not 1 <= c <= len(hits):
            problems.append(f"citation [{c}] does not exist.")
            continue
        ch = hits[c - 1].chunk
        if not set(groups) & set(ch.access_groups):
            problems.append(f"citation [{c}] is not visible to this user.")
        if ch.effective_from > as_of or (ch.effective_to and ch.effective_to < as_of):
            problems.append(f"citation [{c}] is not in force on {as_of}.")
        cited.append(ch)
    source = norm(" ".join(c.text for c in cited) + " " + question)
    src_nums = numbers(source)
    for n in sorted(numbers(ans.answer) - src_nums):
        problems.append(f"the figure {n} is not in the cited passages.")
    return problems
