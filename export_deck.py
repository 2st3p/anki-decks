#!/usr/bin/env python3
"""Export an Anki deck's notes via AnkiConnect into a TSV-friendly file for manual review."""

import argparse
import csv
import json
import os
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


def find_notes(deck: str) -> list[int]:
    payload = {
        "action": "findNotes",
        "version": 6,
        "params": {"query": f'deck:"{deck}"'},
    }
    response = request(payload)
    if response.get("error"):
        raise RuntimeError(response["error"])
    return response.get("result", [])


def fetch_notes(ids: list[int]) -> list[dict]:
    if not ids:
        return []
    payload = {
        "action": "notesInfo",
        "version": 6,
        "params": {"notes": ids},
    }
    response = request(payload)
    if response.get("error"):
        raise RuntimeError(response["error"])
    return response.get("result", [])


def main() -> None:
    parser = argparse.ArgumentParser(description="Export a deck into TSV for manual review.")
    parser.add_argument("--deck", required=True, help="Deck name to export")
    parser.add_argument("--output", required=True, help="TSV/CSV output path")
    parser.add_argument("--chunk", type=int, default=200, help="Chunk size for notesInfo requests")
    args = parser.parse_args()

    note_ids = find_notes(args.deck)
    print(f"Found {len(note_ids)} notes in deck '{args.deck}'.")

    os_path = args.output
    with open(os_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile, delimiter="\t")
        writer.writerow(["noteId", "modelName", "tags", "fields"])
        for i in range(0, len(note_ids), args.chunk):
            chunk = note_ids[i : i + args.chunk]
            note_infos = fetch_notes(chunk)
            for note in note_infos:
                fields = {
                    key: note["fields"][key]["value"] for key in note["fields"]
                }
                writer.writerow(
                    [
                        note["noteId"],
                        note["modelName"],
                        " ".join(note.get("tags", [])),
                        json.dumps(fields, ensure_ascii=False),
                    ]
                )
    print(f"Deck exported to {os_path}")


if __name__ == "__main__":
    main()
