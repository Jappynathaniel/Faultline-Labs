#!/usr/bin/env python3
"""Copy the handbook sections each skill names into skills/<skill>/references/.

Every skill names the files it needs as `references/se-...md` (Software Engineering
Handbook) or `references/ai-...md` (Builder's Manual). This script copies exactly those,
so each skill folder works on its own. The handbooks stay the single source of truth.

    python scripts/sync_references.py          # copy / update
    python scripts/sync_references.py --check  # exit 1 if any copy is missing or stale
"""
import re, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SOURCES = {"se": KIT.parent / "software-handbook", "ai": KIT.parent / "builders-manual"}
REF = re.compile(r"references/((se|ai)-([\w.-]+\.md))")
LINK = re.compile(r"\]\((?!https?:|#|\.\./)([\w.-]+\.md)")

def render(prefix: str, name: str) -> str:
    text = (SOURCES[prefix] / name).read_text()
    text = LINK.sub(lambda m: f"]({prefix}-{m.group(1)}", text)          # links inside one handbook
    text = text.replace("](../software-handbook/", "](se-").replace("](../builders-manual/", "](ai-")
    return f"<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->\n{text}"

def main() -> int:
    check, problems = "--check" in sys.argv, []
    for skill in sorted((KIT / "skills").iterdir()):
        md = skill / "SKILL.md"
        if not md.exists():
            continue
        wanted = {m.group(1): (m.group(2), m.group(3)) for m in REF.finditer(md.read_text())}
        refdir = skill / "references"
        for fname, (prefix, name) in sorted(wanted.items()):
            if not (SOURCES[prefix] / name).exists():
                problems.append(f"{skill.name}: names {fname}, but {SOURCES[prefix].name}/{name} does not exist")
                continue
            body, dest = render(prefix, name), refdir / fname
            if dest.exists() and dest.read_text() == body:
                continue
            if check:
                problems.append(f"{skill.name}: references/{fname} is missing or stale")
            else:
                refdir.mkdir(exist_ok=True)
                dest.write_text(body)
        if refdir.exists():
            for extra in refdir.glob("*.md"):
                if extra.name not in wanted:
                    problems.append(f"{skill.name}: references/{extra.name} is no longer named") if check else extra.unlink()
    for p in problems:
        print(p)
    if check:
        print("references in sync" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
