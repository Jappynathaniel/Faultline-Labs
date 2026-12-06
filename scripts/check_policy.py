#!/usr/bin/env python3
"""Policy checks for the Faultline Labs handbook. Run before every commit; CI runs it too.

  python scripts/check_policy.py                 run all checks (exit 1 on any failure)
  python scripts/check_policy.py --lock DIR [NAME]  write DIR/NAME.lock from DIR/NAME/ (default NAME=test; ENG-9.2 step 6)
  python scripts/check_policy.py --freeze WO     write work/WO.freeze: the hash of the frozen headings
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "handbook", "templates", "node_modules", ".venv", "__pycache__"}

CARD_HEADINGS = ["Purpose", "Inputs", "Outputs", "Knowledge", "Dependencies", "Contract",
                 "Permissions", "Tests", "Failure modes", "Budget", "Observability", "Changelog"]
TYPES = {"Product", "Feature", "Component", "Research", "Incident", "Maintenance"}
FLOWS = ("Product (Gremlin)", "Client engagement")
LATEST = re.compile(r"\b(?:claude|gpt|gemini|llama|mistral|command|o\d)[\w.-]*-latest\b"
                    r"|model[\w-]*\s*[:=]\s*[\"']?latest\b", re.I)
SECRETS = [
    ("Anthropic key", re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}")),
    ("OpenAI-style key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{32,}")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |)PRIVATE KEY-----")),
    ("Assigned secret", re.compile(r"(?i)\b(api_key|secret|password|token)\s*[:=]\s*[\"'][^\"'\s]{12,}[\"']")),
]
TEXT_EXT = {".py", ".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".toml", ".csv", ".env",
            ".ts", ".js", ".sh", ".cfg", ".ini", ""}

errors: list[str] = []


def fail(path: Path, msg: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def files(base: Path = ROOT, pattern: str = "*"):
    for p in base.rglob(pattern):
        if p.is_file() and not (set(p.relative_to(ROOT).parts) & SKIP_DIRS):
            yield p


def headings(text: str) -> set[str]:
    return {m.group(1).strip() for m in re.finditer(r"^##\s+(?:\d+\.\s*|L\d\s*·\s*)?(.+?)\s*$", text, re.M)}


def git_tags() -> set[str]:
    try:
        out = subprocess.run(["git", "tag", "-l"], cwd=ROOT, capture_output=True, text=True, check=True)
        return set(out.stdout.split())
    except (OSError, subprocess.CalledProcessError):
        return set()


def check_cards() -> None:
    for p in files(ROOT / "components", "CMP-*.md"):
        missing = [h for h in CARD_HEADINGS if h not in headings(p.read_text())]
        if missing:
            fail(p, f"component card missing headings: {', '.join(missing)}")


FROZEN_LEAN = ("L1", "L2", "L3")
FROZEN_FULL = tuple(f"{n}." for n in range(1, 10))


def frozen_text(text: str) -> str:
    """The frozen part of a work order: L1-L3 (lean) or headings 1-9 (full), whitespace-normalised."""
    parts, keep = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            h = line[3:].strip()
            keep = h.startswith(FROZEN_LEAN) or h.startswith(FROZEN_FULL)
        if keep:
            parts.append(" ".join(line.split()))
    return "\n".join(p for p in parts if p)


def freeze_hash(p: Path) -> str:
    return hashlib.sha256(frozen_text(p.read_text()).encode()).hexdigest()


def check_work_orders() -> None:
    tags = git_tags()
    for p in files(ROOT / "work", "WO-*.md"):
        text = p.read_text()
        t = re.search(r"^Type:\s*(.+)$", text, re.M)
        if not t or t.group(1).strip() not in TYPES:
            fail(p, "Type line must name exactly one of " + ", ".join(sorted(TYPES)))
        f = re.search(r"^Flow:\s*(.+)$", text, re.M)
        if not f or "|" in f.group(1).split("·")[0] or not f.group(1).startswith(FLOWS):
            fail(p, "Flow line must name exactly one flow: " + " or ".join(FLOWS))
        stage = re.search(r"Stage:\s*S(\d)", text)
        cp = re.search(r"Checkpoint:\s*(\d)", text)
        past_frame = (stage and int(stage.group(1)) > 2) or (cp and int(cp.group(1)) >= 2)
        freeze = p.with_suffix(".freeze")
        if freeze.exists():
            if freeze.read_text().split()[0] != freeze_hash(p):
                fail(p, "frozen headings changed after the freeze (re-freezing needs a decision record)")
        elif past_frame and f"{p.stem}-frozen" not in tags:
            fail(p, f"past framing but not frozen: no {p.stem}.freeze file and no git tag {p.stem}-frozen")


def check_latest() -> None:
    for p in files():
        if p.name != "check_policy.py" and p.suffix in {".py", ".json", ".yaml", ".yml", ".toml", ".ts", ".js", ".env", ".cfg", ".ini"}:
            for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if LATEST.search(line):
                    fail(p, f"line {i}: 'latest' model alias; pin a dated model id (rule 4)")


def lock_digest(test_dir: Path) -> str:
    lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(test_dir).as_posix()}"
             for f in sorted(test_dir.rglob("*")) if f.is_file()]
    return "\n".join(lines) + "\n"


def check_locks() -> None:
    golden = ROOT / "evals" / "golden"
    for test_dir in sorted(d for d in golden.glob("*/test*") if d.is_dir()) if golden.exists() else []:
        lock = test_dir.parent / f"{test_dir.name}.lock"
        if not lock.exists():
            fail(test_dir, "locked test set has no test.lock; run --lock before building (ENG-9.2 step 6)")
        elif lock.read_text() != lock_digest(test_dir):
            fail(test_dir, "locked test set changed since it was locked (rule 2)")


def check_secrets() -> None:
    for p in files():
        if p.suffix not in TEXT_EXT or p.name == "check_policy.py":
            continue
        for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
            for name, rx in SECRETS:
                if rx.search(line):
                    fail(p, f"line {i}: possible {name}; move it to a secret store")


MAX_BYTES = 5 * 1024 * 1024


def check_large_files() -> None:
    """Model weights, indexes and raw data never go into git (they are rebuilt; hashes live in config)."""
    try:
        out = subprocess.run(["git", "ls-files", "-s", "--cached"], cwd=ROOT, capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return
    for line in out.stdout.splitlines():
        path = ROOT / line.split("\t", 1)[1]
        if path.is_file() and path.stat().st_size > MAX_BYTES:
            fail(path, f"{path.stat().st_size // 1_000_000} MB tracked by git; keep large files out (add to .gitignore)")


def main(argv: list[str]) -> int:
    if len(argv) in (3, 4) and argv[1] == "--lock":
        d = Path(argv[2]).resolve()
        name = argv[3] if len(argv) == 4 else "test"
        test_dir = d / name
        if not test_dir.is_dir() or not any(test_dir.rglob("*")):
            print(f"{test_dir}: missing or empty", file=sys.stderr)
            return 1
        if (d / f"{name}.lock").exists():
            print(f"{d / (name + '.lock')} already exists; a lock is never rewritten. Re-locking needs a decision record.",
                  file=sys.stderr)
            return 1
        (d / f"{name}.lock").write_text(lock_digest(test_dir))
        print(f"locked {test_dir}")
        return 0
    if len(argv) == 3 and argv[1] == "--freeze":
        p = ROOT / "work" / f"{argv[2]}.md"
        f = p.with_suffix(".freeze")
        if f.exists():
            print(f"{f} already exists; re-freezing needs a decision record.", file=sys.stderr)
            return 1
        f.write_text(f"{freeze_hash(p)}  sha256 of the frozen headings of {p.name}\n")
        print(f"froze {p.name}")
        return 0
    for check in (check_cards, check_work_orders, check_latest, check_locks, check_secrets, check_large_files):
        check()
    if errors:
        print("Policy check FAILED:\n" + "\n".join(f"  - {e}" for e in errors))
        return 1
    print("Policy check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
