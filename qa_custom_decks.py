import re
from pathlib import Path

BASE = Path("/Users/erikkernan/Desktop/anki-decks-apkg")
FILES = sorted(BASE.glob("custom_deck_0*_*.csv"))

cloze_re = re.compile(r"\{\{c\d+::")

errors = []
warns = []

for path in FILES:
    lines = path.read_text(encoding="utf-8").splitlines()
    seen_front = {}
    is_cloze = path.name.endswith("_cloze.csv")
    for idx, line in enumerate(lines, start=1):
        if "\\t" in line:
            errors.append(f"{path.name}:{idx} literal \\t found")
        if any(ord(ch) > 127 for ch in line):
            errors.append(f"{path.name}:{idx} non-ASCII char found")
        parts = line.split("\t")
        if len(parts) != 3:
            errors.append(f"{path.name}:{idx} expected 3 fields, got {len(parts)}")
            continue
        front, back, tags = parts
        if not front.strip():
            errors.append(f"{path.name}:{idx} empty front/text")
        if not back.strip() and not is_cloze:
            errors.append(f"{path.name}:{idx} empty back")
        if is_cloze and not cloze_re.search(front):
            errors.append(f"{path.name}:{idx} missing cloze pattern")
        key = front.strip()
        if key in seen_front:
            warns.append(f"{path.name}:{idx} duplicate front (also line {seen_front[key]})")
        else:
            seen_front[key] = idx

print("QA RESULTS")
if errors:
    print("ERRORS")
    for e in errors:
        print("-", e)
else:
    print("No errors found")

if warns:
    print("WARNINGS")
    for w in warns:
        print("-", w)
else:
    print("No warnings")
