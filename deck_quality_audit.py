import json
import re
import urllib.request
from collections import defaultdict

url = "http://localhost:8765"

QUESTION_START = re.compile(r"^(what|why|how|when|where|which|who|define|name|list|explain)\b", re.IGNORECASE)
HTML_ENTITY = re.compile(r"&[a-zA-Z#0-9]+;")


def anki(payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.loads(f.read().decode("utf-8"))


def iter_notes(deck_name, batch=100):
    resp = anki({"action": "findNotes", "version": 6, "params": {"query": f'deck:"{deck_name}"'}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    note_ids = resp.get("result", [])
    for i in range(0, len(note_ids), batch):
        chunk = note_ids[i:i+batch]
        info = anki({"action": "notesInfo", "version": 6, "params": {"notes": chunk}})
        if info.get("error"):
            raise RuntimeError(info["error"])
        for note in info.get("result", []):
            yield note


def get_front_back(note):
    fields = note.get("fields", {})
    model = note.get("modelName", "")
    # Basic
    if "Front" in fields and "Back" in fields:
        return fields["Front"]["value"], fields["Back"]["value"], model
    # Cloze
    if "Text" in fields and "Extra" in fields:
        return fields["Text"]["value"], fields["Extra"]["value"], model
    # Fallback: first two fields
    values = [v["value"] for v in fields.values()]
    front = values[0] if values else ""
    back = values[1] if len(values) > 1 else ""
    return front, back, model


def ends_with_punct(text):
    t = text.rstrip()
    if not t:
        return False
    return t[-1] in ".!?"


def first_alpha_lower(text):
    for ch in text:
        if ch.isalpha():
            return ch.islower()
        if ch.isdigit():
            return False
    return False


names = anki({"action": "deckNames", "version": 6}).get("result", [])

report = []
for name in sorted(names):
    # get count
    stats = anki({"action": "getDeckStats", "version": 6, "params": {"decks": [name]}})
    if stats.get("error"):
        continue
    deck_stats = stats.get("result", {})
    if not deck_stats:
        continue
    total = list(deck_stats.values())[0].get("total_in_deck", 0)
    if total == 0:
        continue

    counts = defaultdict(int)
    samples = []

    for note in iter_notes(name):
        front, back, model = get_front_back(note)
        front_str = front.strip()
        back_str = back.strip()
        if not back_str and "Cloze" not in model:
            counts["empty_back"] += 1
            if len(samples) < 3:
                samples.append((front_str, back_str, "empty_back"))
        if len(back_str) < 25:
            counts["short_back"] += 1
            if len(samples) < 3:
                samples.append((front_str, back_str, "short_back"))
        if back_str and not ends_with_punct(back_str):
            counts["back_no_punct"] += 1
        if front_str and QUESTION_START.match(front_str) and not front_str.endswith("?"):
            counts["front_no_qmark"] += 1
        if front_str and first_alpha_lower(front_str):
            counts["front_lowercase"] += 1
        if back_str and first_alpha_lower(back_str):
            counts["back_lowercase"] += 1
        if HTML_ENTITY.search(front_str) or HTML_ENTITY.search(back_str):
            counts["html_entities"] += 1

    report.append((name, total, dict(counts), samples))

lines = ["# Deck Quality Audit", ""]
for name, total, counts, samples in report:
    lines.append(f"## {name}")
    lines.append(f"- Total cards: {total}")
    for key in ["empty_back", "short_back", "back_no_punct", "front_no_qmark", "front_lowercase", "back_lowercase", "html_entities"]:
        if key in counts:
            lines.append(f"- {key}: {counts[key]}")
    if samples:
        lines.append("- samples:")
        for front, back, reason in samples:
            lines.append(f"  - {reason}: {front} || {back}")
    lines.append("")

Path = __import__("pathlib").Path
out = Path("/Users/erikkernan/Desktop/anki-decks-apkg/deck_quality_report.md")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {out}")
