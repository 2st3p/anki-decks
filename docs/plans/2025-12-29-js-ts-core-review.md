# 03 JavaScript/TypeScript Core Deck Review Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Export, manually review, and re-import every card from the `03 JavaScript/TypeScript Core` deck so the notes fully satisfy the manual quality rubric.

**Architecture:** Use the running Anki MCP HTTP server for exporting/importing and rely on manual editing of exported TSV/CSV data, keeping Basic and Cloze note types intact and avoiding open Anki browser sessions while applying edits through MCP.

**Tech Stack:** Node.js/Anki MCP (`anki-mcp-server` CLI), AnkiConnect (local HTTP API), Python for lightweight helpers, manual text editing.

### Task 1: Export the deck for offline manual review

**Files:**
- Create: `exports/03-js-ts-core-export.tsv`
- Modify: `manual_quality_plan.md`

**Step 1:** Run `curl -s -H "Content-Type: application/json" -d '{"action":"findNotes","version":6,"params":{"query":"deck:\"03 JavaScript/TypeScript Core\""}}' http://localhost:8765` and record the list of note IDs.
- Expected: A JSON array of IDs for every card in the deck.

**Step 2:** Fetch full note info using `notesInfo` (e.g. `{"action":"notesInfo","version":6,"params":{"notes":[<batch of IDs>]}}`), and write the front/back (or text/extra for Cloze) fields into `exports/03-js-ts-core-export.tsv`.
- Expected: One row per card in CSV/TSV format, preserving the model field structure.

**Step 3:** Manually inspect and edit `exports/03-js-ts-core-export.tsv`, rewriting every card by hand (fix grammar, add examples, ensure accuracy) before re-import.
- Expected: A fully revised export ready for import, with no automated grammar transformations.

### Task 2: Re-import the cleaned deck and verify

**Files:**
- Modify: `exports/03-js-ts-core-export.tsv`, `manual_quality_plan.md`

**Step 1:** Use the existing `anki_import_deck.py` (or equivalent) to purge and import the cleaned TSV back into `03 JavaScript/TypeScript Core`.
- Expected: Deck contains the revised cards; AnkiConnect returns success for the import action.

**Step 2:** Spot-check a few notes via `notesInfo` to confirm fields match the edited TSV (no missing cloze markers, tags preserved).

**Step 3:** Log the completed batch (cards 1–N) in `manual_quality_plan.md` and mark the deck as done before moving to the next priority deck.
