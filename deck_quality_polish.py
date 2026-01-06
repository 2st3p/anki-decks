import html
import json
import re
import urllib.request

url = "http://localhost:8765"

QUESTION_START = re.compile(r"^(what|why|how|when|where|which|who|define|name|list|explain)\b", re.IGNORECASE)
HTML_WRAPPER_TAGS = re.compile(r"<(div|span|table|tbody|tr|td|pre|center|font)\b", re.IGNORECASE)


def anki(payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.loads(f.read().decode("utf-8"))


def looks_like_code(text):
    code_tokens = ["`", "=>", "{", "}", ";", "==", "!=", "<=", ">=", "::", "()", "def ", "class ", "function ", "let ", "const ", "var ", "import ", "return ", "for ("]
    return any(tok in text for tok in code_tokens)


def strip_html_wrappers(text):
    if not HTML_WRAPPER_TAGS.search(text):
        return text
    t = text.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    t = re.sub(r"<[^>]+>", "", t)
    return t


def normalize_text(text):
    t = strip_html_wrappers(text)
    t = html.unescape(t)
    # trim overall and per-line
    t = "\n".join(line.strip() for line in t.replace("\r\n", "\n").split("\n"))
    t = t.strip()
    # remove space before punctuation
    t = re.sub(r"\s+([\.,!\?])", r"\1", t)
    return t


def ensure_question(front):
    if not front:
        return front
    if front.endswith("?"):
        return front
    if QUESTION_START.match(front):
        return front + "?"
    return front


def ensure_capitalization(text):
    if not text:
        return text
    if looks_like_code(text):
        return text
    # find first alpha char
    for i, ch in enumerate(text):
        if ch.isalpha():
            if ch.islower():
                return text[:i] + ch.upper() + text[i+1:]
            break
    return text


def ensure_terminal_punct(text):
    if not text:
        return text
    if looks_like_code(text):
        return text
    if text.endswith((".", "!", "?")):
        return text
    return text + "."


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


names = anki({"action": "deckNames", "version": 6}).get("result", [])

updated = 0
for name in names:
    stats = anki({"action": "getDeckStats", "version": 6, "params": {"decks": [name]}})
    if stats.get("error"):
        continue
    deck_stats = stats.get("result", {})
    if not deck_stats:
        continue
    total = list(deck_stats.values())[0].get("total_in_deck", 0)
    if total == 0:
        continue

    for note in iter_notes(name):
        model = note.get("modelName", "")
        fields = note.get("fields", {})
        if "Front" in fields and "Back" in fields:
            front = fields["Front"]["value"]
            back = fields["Back"]["value"]
            new_front = ensure_question(ensure_capitalization(normalize_text(front)))
            new_back = ensure_terminal_punct(ensure_capitalization(normalize_text(back)))
            if new_front != front or new_back != back:
                resp = anki({"action": "updateNoteFields", "version": 6, "params": {"note": {"id": note["noteId"], "fields": {"Front": new_front, "Back": new_back}}}})
                if resp.get("error"):
                    raise RuntimeError(resp["error"])
                updated += 1
        elif "Text" in fields and "Extra" in fields:
            text = fields["Text"]["value"]
            extra = fields["Extra"]["value"]
            new_text = ensure_capitalization(normalize_text(text))
            new_extra = ensure_terminal_punct(ensure_capitalization(normalize_text(extra))) if extra.strip() else normalize_text(extra)
            if new_text != text or new_extra != extra:
                resp = anki({"action": "updateNoteFields", "version": 6, "params": {"note": {"id": note["noteId"], "fields": {"Text": new_text, "Extra": new_extra}}}})
                if resp.get("error"):
                    raise RuntimeError(resp["error"])
                updated += 1
        else:
            # skip unknown models
            continue

print(f"Updated notes: {updated}")
