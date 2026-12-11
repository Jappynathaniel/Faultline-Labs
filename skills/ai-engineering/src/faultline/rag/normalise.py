"""Text normalisation shared by grading, verification and golden-set validation."""
from __future__ import annotations

import re

_WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
          "eight": "8", "nine": "9", "ten": "10", "fifteen": "15", "thirty": "30"}
_QUOTES = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-"})


def norm(s: str) -> str:
    s = s.translate(_QUOTES).lower()
    s = re.sub(r"(?:₹|rs\.?|inr)\s*", "₹", s)
    s = re.sub(r"(?<=\d),(?=\d)", "", s)               # 2,00,000 -> 200000
    s = re.sub(r"\b(" + "|".join(_WORDS) + r")\b", lambda m: _WORDS[m.group(1)], s)
    s = re.sub(r"\bper ?cent\b|%", " percent", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def numbers(s: str) -> set[str]:
    """Numeric tokens in normalised text (used to check every figure in an answer is sourced)."""
    return set(re.findall(r"\d+(?:\.\d+)?", norm(s)))
