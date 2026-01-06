import argparse
import csv
import json
import urllib.request
from pathlib import Path

ANKI_URL = "http://localhost:8765"


def anki_request(payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(ANKI_URL, data=data)
    with urllib.request.urlopen(req) as f:
        return json.loads(f.read().decode("utf-8"))


def iter_tsv(path):
    with path.open("r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.rstrip("\n")
            if "\t" not in line and "\\t" in line:
                line = line.replace("\\t", "\t")
            if not line.strip():
                continue
            row = next(csv.reader([line], delimiter="\t"))
            if len(row) < 3:
                row += [""] * (3 - len(row))
            yield row[0], row[1], row[2]


def add_notes(notes):
    if not notes:
        return 0
    resp = anki_request({"action": "addNotes", "version": 6, "params": {"notes": notes}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    return sum(1 for r in resp.get("result", []) if r is not None)


def chunked(iterable, size):
    buf = []
    for item in iterable:
        buf.append(item)
        if len(buf) >= size:
            yield buf
            buf = []
    if buf:
        yield buf


def purge_deck(deck_name):
    resp = anki_request({
        "action": "findNotes",
        "version": 6,
        "params": {"query": f'deck:"{deck_name}"'},
    })
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    note_ids = resp.get("result", [])
    if not note_ids:
        return 0
    resp = anki_request({
        "action": "deleteNotes",
        "version": 6,
        "params": {"notes": note_ids},
    })
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    return len(note_ids)


def _note_options(deck_name):
    return {
        "allowDuplicate": False,
        "duplicateScope": "deck",
        "duplicateScopeOptions": {"deckName": deck_name, "checkChildren": False},
    }


def build_basic_notes(deck_name, path):
    for front, back, tags in iter_tsv(path):
        yield {
            "deckName": deck_name,
            "modelName": "Basic",
            "fields": {"Front": front, "Back": back},
            "tags": tags.split() if tags else [],
            "options": _note_options(deck_name),
        }


def build_cloze_notes(deck_name, path):
    for text, extra, tags in iter_tsv(path):
        yield {
            "deckName": deck_name,
            "modelName": "Cloze",
            "fields": {"Text": text, "Extra": extra},
            "tags": tags.split() if tags else [],
            "options": _note_options(deck_name),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--deck", required=True)
    parser.add_argument("--basic", required=False)
    parser.add_argument("--cloze", required=False)
    parser.add_argument("--purge", action="store_true")
    args = parser.parse_args()

    if not args.basic and not args.cloze:
        raise SystemExit("Provide --basic and/or --cloze")

    resp = anki_request({"action": "createDeck", "version": 6, "params": {"deck": args.deck}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])

    if args.purge:
        removed = purge_deck(args.deck)
        print(f"Purged notes: {removed}")

    added = 0
    if args.basic:
        for batch in chunked(build_basic_notes(args.deck, Path(args.basic)), 50):
            added += add_notes(batch)

    if args.cloze:
        for batch in chunked(build_cloze_notes(args.deck, Path(args.cloze)), 50):
            added += add_notes(batch)

    print(f"Added notes: {added}")


if __name__ == "__main__":
    main()
