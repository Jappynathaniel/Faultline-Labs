"""CMP-008 Calculation and evidence checker (code only).

Blocks an answer unless: every quote is verbatim from its passage; the calculation is arithmetic over numbers
and CMP-009 functions only; every operand appears in a quote (or is a small count / unit constant); and every
other figure in the answer is in a quote or the question, or equals the computed value at some rounding.
The computed value replaces the model's own arithmetic."""
from __future__ import annotations

import ast
import math
import re

from faultline.domain.finance import FUNCTIONS

ALLOWED_CONSTANTS = {float(x) for x in range(1, 13)} | {100.0, 1000.0, 1_000_000.0, 1_000_000_000.0}
_NUM = re.compile(r"\d[\d,]*\.?\d*")
_YEAR = re.compile(r"^(19|20)\d\d$")


def canon(s: str) -> str:
    s = s.replace("|", " ").replace("$", " ").replace("’", "'").replace("—", "-").replace("–", "-")
    s = re.sub(r"(?<=\d),(?=\d)", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def figures(s: str) -> set[float]:
    out = set()
    for m in _NUM.findall(s.replace(",", "")):
        m = m.rstrip(".")
        if m:
            out.add(float(m))
    return out


class CalcError(ValueError):
    pass


def _eval(node: ast.AST, operands: list[float]) -> float:
    if isinstance(node, ast.Expression):
        return _eval(node.body, operands)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        operands.append(float(node.value))
        return float(node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _eval(node.operand, operands)
        return -v if isinstance(node.op, ast.USub) else v
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        a, b = _eval(node.left, operands), _eval(node.right, operands)
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Mult):
            return a * b
        if b == 0:
            raise CalcError("division by zero")
        return a / b
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in FUNCTIONS
            and not node.keywords):
        args = [_eval(x, operands) for x in node.args]
        try:
            return FUNCTIONS[node.func.id](*args)
        except (TypeError, ValueError) as e:
            raise CalcError(f"{node.func.id}: {e}") from e
    raise CalcError(f"not allowed in a calculation: {ast.dump(node)[:60]}")


def evaluate(expr: str) -> tuple[float, list[float]]:
    """Safe evaluation. Returns (value, operands). Raises CalcError."""
    expr = expr.replace("$", "").replace("%", "").strip()
    if re.search(r"\d,\d{3}(?!\d)", expr) and not re.search(r"\(", expr):
        raise CalcError("write numbers without thousands commas, e.g. 1577 not 1,577")
    if len(expr) > 300:
        raise CalcError("calculation too long")
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise CalcError("calculation is not valid arithmetic") from e
    operands: list[float] = []
    v = _eval(tree, operands)
    if not math.isfinite(v):
        raise CalcError("result is not finite")
    return v, operands


def _in(v: float, pool: set[float]) -> bool:
    return any(math.isclose(abs(v), p, rel_tol=1e-9, abs_tol=1e-9) or math.isclose(abs(v) * 100, p, rel_tol=1e-9)
               for p in pool)


def matches_value(x: float, v: float) -> bool:
    """x (as written in the answer) agrees with the computed v at some rounding or within 0.5%."""
    if math.isclose(abs(x), abs(v), rel_tol=5e-3, abs_tol=5e-3):
        return True
    return any(math.isclose(abs(x), round(abs(v), d), abs_tol=1e-9) for d in range(5))


def _looks_like_result(answer: str, x: float) -> bool:
    """x is the only non-year figure in the answer, i.e. the answer presents it as the result."""
    others = [f for f in figures(answer) if not _YEAR.match(f"{f:g}") and f not in ALLOWED_CONSTANTS]
    return others == [x]


EMPTY_CALC = {"", "none", "null", "n/a", "na", "true", "false", "-"}


def check_many(quotes: list[dict], calculations: list[dict], answer: str, passages: list[str], question: str
               ) -> tuple[list[str], list[float]]:
    """Several named calculations (v0.3). Every calculation is checked like a single one; the answer's figures
    may match any computed value. Returns (problems, values)."""
    calcs = [c for c in calculations if str(c.get("expr", "")).strip().lower() not in EMPTY_CALC][:4]
    problems: list[str] = []
    values: list[float] = []
    for c in calcs:
        p, v = check(quotes, c["expr"], "", passages, question)
        problems += [x for x in p if "empty answer" not in x and "no quotes" not in x]
        if v is not None:
            values.append(v)
    # answer figures: quoted, in the question, or any computed value
    p, _ = check(quotes, "", answer, passages, question, extra_values=values)
    problems += [x for x in p if x not in problems]
    return problems, values


def check(quotes: list[dict], calculation: str, answer: str, passages: list[str], question: str,
          extra_values: list[float] | None = None) -> tuple[list[str], float | None]:
    problems: list[str] = []
    quote_text = []
    for q in quotes:
        i = q.get("passage", 0)
        if not 1 <= i <= len(passages):
            problems.append(f"passage [{i}] does not exist.")
            continue
        qt = canon(q.get("text", ""))
        if len(qt) < 4 or qt not in canon(passages[i - 1]):
            problems.append(f"quote from [{i}] is not copied exactly from that passage.")
        quote_text.append(q.get("text", ""))
    pool = figures(" ".join(quote_text))
    value = None
    if calculation.strip().lower() in EMPTY_CALC:
        calculation = ""
    if calculation.strip():
        try:
            value, operands = evaluate(calculation)
        except CalcError as e:
            problems.append(f"calculation rejected: {e}.")
            operands = []
        qpool = figures(question)  # constants the question defines (e.g. 365 days in DPO) are legitimate operands
        for v in operands:
            if v not in ALLOWED_CONSTANTS and not _in(v, pool) and not _in(v, qpool):
                problems.append(f"the operand {v:g} is not in your quotes or the question.")
    allowed = pool | figures(question)
    for x in figures(answer):
        if _YEAR.match(f"{x:g}") or x in ALLOWED_CONSTANTS:
            continue
        if value is not None and matches_value(x, value):
            continue
        if extra_values and any(matches_value(x, v) for v in extra_values):
            continue
        if value is not None and _in(x, pool) and x not in figures(question):
            # F3: with a calculation, a quoted figure stated as the answer contradicts the computed result
            if abs(x - abs(value)) > 0.005 * max(1.0, abs(value)) and _looks_like_result(answer, x):
                problems.append(f"the answer states {x:g} but your calculation gives {value:.4g}; "
                                "state the computed value, or fix the calculation.")
            continue
        if _in(x, allowed):
            continue
        problems.append(f"the figure {x:g} is neither quoted nor the computed value.")
    if not answer.strip():
        problems.append("empty answer without abstaining.")
    if not quotes:
        problems.append("no quotes.")
    return problems, value
