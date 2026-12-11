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


_SCALES = (1.0, 100.0, 0.01, 1e3, 1e-3, 1e6, 1e-6)


def _in(v: float, pool: set[float]) -> bool:
    """v equals a figure in pool, allowing the same digits at another scale (thousands vs units, % vs fraction).
    v0.4: tolerance 1e-6 so a figure rewritten as 1.97188e+07 still matches 19,718.8 (thousands)."""
    return any(math.isclose(abs(v) * s, p, rel_tol=1e-6, abs_tol=1e-9) for p in pool for s in _SCALES)


def matches_value(x: float, v: float) -> bool:
    """x (as written in the answer) agrees with the computed v at some rounding or within 0.5%, also when the
    answer shows a fraction as a percentage (v0.4)."""
    for w in (abs(v), abs(v) * 100):
        if math.isclose(abs(x), w, rel_tol=5e-3, abs_tol=5e-3):
            return True
        if any(math.isclose(abs(x), round(w, d), abs_tol=1e-9) for d in range(5)):
            return True
    return False


def _looks_like_result(answer: str, x: float) -> bool:
    """x is the only non-year figure in the answer, i.e. the answer presents it as the result."""
    others = [f for f in figures(answer) if not _YEAR.match(f"{f:g}") and f not in ALLOWED_CONSTANTS]
    return others == [x]


def _snap(quote: str, passage: str) -> str | None:
    """The passage's own text for a quote the model copied with small slips (spacing, table bars, punctuation).
    Accepted only if the words match at >= 0.9 and every figure in the quote appears in the snapped span."""
    from difflib import SequenceMatcher
    qt = canon(quote).split()
    toks = passage.split()
    keep = [(i, canon(t)) for i, t in enumerate(toks) if canon(t)]  # table bars and $ signs carry no words
    ct = [c for _, c in keep]
    n = len(qt)
    if n < 3:
        return None
    best, span = 0.0, None
    for size in {max(1, n - 2), n - 1, n, n + 1, n + 2}:
        for i in range(max(1, len(ct) - size + 1)):
            r = SequenceMatcher(None, qt, ct[i:i + size], autojunk=False).ratio()
            if r > best:
                best, span = r, (keep[i][0], keep[min(i + size, len(keep)) - 1][0] + 1)
    if best < 0.9 or span is None:
        return None
    text = " ".join(toks[span[0]:span[1]])
    if not figures(quote.replace(",", "")) <= figures(text) | {f for f in figures(quote) if _YEAR.match(f"{f:g}")}:
        return None
    return text


def repair_quotes(quotes: list[dict], passages: list[str]) -> tuple[list[dict], list[str]]:
    """v0.4: before checking, point each quote at the passage that really holds it, and replace a near-verbatim
    quote with the passage's exact words. What is shown is then always the filing's own text. Quotes that
    cannot be found stay as they are and fail the verbatim check."""
    fixed, notes = [], []
    for q in quotes:
        q = dict(q)
        t = q.get("text", "")
        i = q.get("passage", 0)
        order = ([i] if 1 <= i <= len(passages) else []) + [j for j in range(1, len(passages) + 1) if j != i]
        hit = next((j for j in order if len(canon(t)) >= 4 and canon(t) in canon(passages[j - 1])), None)
        if hit is not None and t not in passages[hit - 1]:
            snapped = _snap(t, passages[hit - 1])  # same words, different spacing: show the filing's own text
            if snapped:
                q["text"] = snapped
                notes.append(f"quote snapped to passage [{hit}] text")
        if hit is None:
            for j in order:
                snapped = _snap(t, passages[j - 1])
                if snapped:
                    notes.append(f"quote snapped to passage [{j}] text")
                    q["text"], hit = snapped, j
                    break
        if hit is not None and hit != i:
            notes.append(f"quote moved from [{i}] to [{hit}]")
        if hit is not None:
            q["passage"] = hit
        fixed.append(q)
    return fixed, notes


EMPTY_CALC = {"", "none", "null", "n/a", "na", "true", "false", "-"}


def _decimals(x_text: str) -> int:
    return len(x_text.split(".")[1]) if "." in x_text else 0


def derive(x: float, pool: set[float]) -> str | None:
    """v0.5: rebuild a figure the model stated without a calculation from two quoted figures, in code.
    Tried: a/b, a/b*100 (margin, share), (a-b)/b*100 (% change), a-b (difference, also percentage points).
    Accepted only at the figure's own rounding and only for figures with >= 3 significant digits, or 2 with a
    decimal point, so short numbers cannot match by chance. Returns the formula, or None."""
    txt = f"{x:g}"
    digits = len(txt.replace(".", "").replace("-", "").lstrip("0"))
    if digits < 2 or (digits == 2 and "." not in txt):
        return None
    tol = 0.5 * 10 ** -_decimals(txt) + 1e-9
    nums = sorted(p for p in pool if p not in ALLOWED_CONSTANTS and not _YEAR.match(f"{p:g}"))
    for a in nums:
        for b in nums:
            if a == b or b == 0:
                continue
            for expr, v in ((f"margin({a:g}, {b:g})", a / b * 100), (f"ratio({a:g}, {b:g})", a / b),
                            (f"pct_change({b:g}, {a:g})", abs(a - b) / abs(b) * 100), (f"{a:g} - {b:g}", a - b)):
                if abs(v - abs(x)) <= tol:
                    return expr
    return None


def check_many(quotes: list[dict], calculations: list[dict], answer: str, passages: list[str], question: str,
               derived: list[dict] | None = None) -> tuple[list[str], list[float]]:
    """Several named calculations (v0.3). Every calculation is checked like a single one; the answer's figures
    may match any computed value. Returns (problems, values)."""
    calcs = [c for c in calculations if str(c.get("expr", "")).strip().lower() not in EMPTY_CALC][:4]
    problems: list[str] = []
    values: list[float] = []
    for c in calcs:
        p, v = check(quotes, c["expr"], "", passages, question)
        if any(x.startswith("calculation rejected") for x in p) and v is None:
            continue  # v0.4: a calculation that is not arithmetic is dropped; nothing it would show is accepted
        problems += [x for x in p if "empty answer" not in x and "no quotes" not in x]
        if v is not None:
            values.append(v)
    # answer figures: quoted, in the question, any computed value, or in a passage a quote is cited from (v0.4)
    cited = " ".join(passages[q["passage"] - 1] for q in quotes if 1 <= q.get("passage", 0) <= len(passages))
    p, _ = check(quotes, "", answer, passages, question, extra_values=values, cited_text=cited)
    if derived is not None:
        pool = figures(" ".join(q.get("text", "") for q in quotes)) | set(values) | {v * 100 for v in values}
        kept = []
        for x in p:
            m = _FIG_PROBLEM.match(x)
            expr = derive(float(m.group(1)), pool) if m else None
            if expr:
                derived.append({"figure": m.group(1), "expr": expr})
            else:
                kept.append(x)
        p = kept
    problems += [x for x in p if x not in problems]
    problems += direction_problems(answer)
    return problems, values


def check(quotes: list[dict], calculation: str, answer: str, passages: list[str], question: str,
          extra_values: list[float] | None = None, cited_text: str = "") -> tuple[list[str], float | None]:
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
    allowed = pool | figures(question) | figures(canon(cited_text))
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


_FIG_PROBLEM = re.compile(r"^the figure (\S+) is neither quoted nor the computed value\.$")


_YES_NO = re.compile(r"^\s*(is|are|was|were|does|do|did|has|have|had|can|could|will|would|should)\b", re.IGNORECASE)


def code_wins(answer: str, problems: list[str], calculations: list[dict], values: list[float],
              question: str = "") -> str | None:
    """v0.4, law 5: when a short result answer is blocked only because the model wrote its own arithmetic and
    code computed a value, show the code's value instead of abstaining. The replacement is stated openly.
    Returns the new answer, or None when the rule does not apply (other problems, a long answer, no value)."""
    if not values or not problems or not all(_FIG_PROBLEM.match(p) for p in problems):
        return None
    if _YES_NO.match(question):
        return None  # a yes/no question is not answered by a bare figure
    if len(answer.split()) > 30 or len(problems) > 2:
        return None
    calcs = [c for c in calculations if str(c.get("expr", "")).strip().lower() not in EMPTY_CALC]
    label = (calcs[-1].get("label") or "result") if calcs else "result"
    wrong = ", ".join(_FIG_PROBLEM.match(p).group(1) for p in problems)
    return (f"{label}: {values[-1]:,.4g} (computed in code). "
            f"The model's own figure ({wrong}) did not match the code calculation and was replaced.")


_DIRECTION = re.compile(r"\b(increas|decreas|ros|grew|grow|fell|fall|declin|improv)\w*\s+(?:\w+\s+){0,3}?from\s+\$?\(?(-?[\d,]*\.?\d+)%?\)?"
                        r"(?:\s+(?!to\b)[\w']+){0,4}?\s+to\s+\$?\(?(-?[\d,]*\.?\d+)", re.IGNORECASE)


def direction_problems(answer: str) -> list[str]:
    """v0.4: an answer that says a figure rose while its own numbers fall (or the reverse) contradicts itself."""
    out = []
    for verb, a, b in _DIRECTION.findall(answer):
        try:
            x, y = float(a.replace(",", "")), float(b.replace(",", ""))
        except ValueError:
            continue
        up = verb.lower() in ("increas", "ros", "grew", "grow", "improv")
        if x != y and (y > x) != up:
            out.append(f"the answer says the figure {'rose' if up else 'fell'} from {a} to {b}, which is the opposite "
                       "direction; state the direction the figures show.")
    return out
