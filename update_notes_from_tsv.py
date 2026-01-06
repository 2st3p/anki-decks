#!/usr/bin/env python3
"""Apply manually edited note fields from a TSV export back into Anki via AnkiConnect."""

import argparse
import csv
import json
import urllib.request

ANKI_CONNECT_URL = "http://localhost:8765"


def request(payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ANKI_CONNECT_URL,
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def update_note_fields(note_id: int, fields: dict) -> None:
    payload = {
        "action": "updateNoteFields",
        "version": 6,
        "params": {"note": {"id": note_id, "fields": fields}},
    }
    response = request(payload)
    if response.get("error"):
        raise RuntimeError(response["error"])


def main() -> None:
    parser = argparse.ArgumentParser(description="Update notes from a TSV export.")
    parser.add_argument("--input", required=True, help="TSV export file path")
    parser.add_argument(
        "--note-ids",
        help="Comma-separated note IDs to update; if omitted, update all notes",
    )
    args = parser.parse_args()

    selected_ids = None
    if args.note_ids:
        selected_ids = {int(x.strip()) for x in args.note_ids.split(",") if x.strip()}

    with open(args.input, newline="") as f:
        reader = csv.reader(f, delimiter="\t")
        header = next(reader, None)
        if not header:
            raise RuntimeError("TSV header missing")

        for row in reader:
            note_id = int(row[0])
            if selected_ids is not None and note_id not in selected_ids:
                continue
            fields = json.loads(row[3])
            update_note_fields(note_id, fields)


if __name__ == "__main__":
    main()
