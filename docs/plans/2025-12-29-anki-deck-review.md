# Anki Deck Manual Review Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Export the next not-started deck, manually review and rewrite every card against the rubric, then import the updated deck into Anki and log progress.

**Architecture:** Use AnkiConnect/MCP to export deck notes to local TSV/JSON for human review, apply manual edits note-by-note through AnkiConnect (preserving note types), then re-export and log progress in the plan.

**Tech Stack:** AnkiConnect (local), MCP client tools, manual edits via updateNoteFields, TSV/JSON exports for reference.

### Task 1: Claim the next not-started deck

**Files:**
- Modify: `manual_quality_plan.md:85`

**Step 1: Identify the next not-started deck**
- Check `manual_quality_plan.md` progress tracking.

**Step 2: Mark it as in progress**
- Update the deck status line to “in progress”.

### Task 2: Export the deck to TSV/JSON

**Files:**
- Create: `exports/<deck-name>.tsv`
- Create: `exports/<deck-name>.json`

**Step 1: Query all note IDs in the deck**
- Use AnkiConnect `findNotes` with `deck:"<Deck Name>"`.

**Step 2: Fetch note fields**
- Use AnkiConnect `notesInfo` in batches.

**Step 3: Write TSV/JSON export**
- Save note IDs, model names, tags, and ordered fields into `exports/`.

### Task 3: Manual review and edits (batch size 200–300)

**Files:**
- Modify: Anki notes via AnkiConnect `updateNoteFields`
- Modify: `manual_quality_plan.md:107`

**Step 1: Read each card**
- Inspect front/back (or equivalent fields) for every note.

**Step 2: Rewrite as needed**
- Fix grammar, clarity, accuracy.
- Add concise examples where helpful.
- Preserve cloze markers and note types.

**Step 3: Apply edits**
- Use `updateNoteFields` per note; do not use automated text transforms.

**Step 4: Log the batch**
- Add a progress entry with batch range, date, and issues found.

### Task 4: Import/refresh the deck and finalize

**Files:**
- Modify: `manual_quality_plan.md`

**Step 1: Re-export to confirm updates**
- Re-run export for updated local record.

**Step 2: Mark deck status**
- Update deck status to completed if fully reviewed.

**Step 3: Move to next deck**
- Repeat tasks in priority order.
