#!/usr/bin/env python3
"""Check the docs: broken local links, and old values listed in FACTS.md.

Run from the repo root: python3 tools/check_docs.py
Exit code 1 if anything is found.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = [ROOT / "README.md", ROOT / "INDEX.md", ROOT / "RESOURCES.md", ROOT / "FACTS.md",
        *sorted((ROOT / "docs").glob("*.md"))]
# Files allowed to mention old values: they record history or list them on purpose.
HISTORY = {"FACTS.md", "timeline.md", "open-questions.md"}

def slug(h):
    h = re.sub(r"[`*]", "", h.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")

def anchors(path):
    return {slug(m.group(1)) for m in re.finditer(r"^#+\s+(.*)$", path.read_text(), re.M)}

def old_values():
    out = []
    for line in (ROOT / "FACTS.md").read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0] not in ("Fact", "---"):
            for v in re.findall(r"`([^`]+)`", cells[4]):
                out.append((cells[0], v))
    return out

problems = []
for doc in DOCS:
    text = doc.read_text()
    for m in re.finditer(r"\]\(([^)\s]+)\)", text):
        target = m.group(1)
        if re.match(r"[a-z]+://|mailto:", target):
            continue
        path, _, frag = target.partition("#")
        dest = (doc.parent / path).resolve() if path else doc
        line = text[: m.start()].count("\n") + 1
        if not dest.exists():
            problems.append(f"{doc.relative_to(ROOT)}:{line} broken link: {target}")
        elif frag and dest.suffix == ".md" and frag not in anchors(dest):
            problems.append(f"{doc.relative_to(ROOT)}:{line} no such heading: {target}")
    if doc.name in HISTORY:
        continue
    for fact, old in old_values():
        for i, l in enumerate(text.splitlines(), 1):
            if old.lower() in l.lower():
                problems.append(f"{doc.relative_to(ROOT)}:{i} old value '{old}' ({fact})")

print("\n".join(problems) if problems else "docs ok")
sys.exit(1 if problems else 0)
