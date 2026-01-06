# Anki Manual Review (CS50 Mental Models) Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Export the next priority deck (01 Computing Mental Models (CS50)), manually rewrite cards using the rubric, and import back into Anki while logging batch progress.

**Architecture:** Use AnkiConnect export via `export_deck.py` into a TSV file, manually edit each card in batches (200–300 cards) without automated transforms, then re-import via AnkiConnect while preserving note types.

**Tech Stack:** Anki + AnkiConnect, Python export/import scripts, TSV editing.

### Task 1: Identify and claim the next deck

**Files:**
- Modify: `manual_quality_plan.md`

**Step 1: Confirm next highest-priority deck not started**

Review `manual_quality_plan.md` and select the top deck still marked not started.

**Step 2: Mark deck as in progress**

Update `manual_quality_plan.md` progress tracking entry.

### Task 2: Export deck via AnkiConnect

**Files:**
- Create: `exports/01-cs50-mental-models.tsv`
- Modify: `manual_quality_plan.md`

**Step 1: Export deck**

Run:
```
python3 export_deck.py --deck "01 Computing Mental Models (CS50)" --output exports/01-cs50-mental-models.tsv
```

**Step 2: Log export details**

Add a progress log entry noting export success and model/fields.

### Task 3: Manual review and rewrite (batch 1)

**Files:**
- Modify: `exports/01-cs50-mental-models.tsv`
- Modify: `manual_quality_plan.md`

**Step 1: Review cards 1–250**

Read each card, rewrite for clarity, accuracy, and context. Add concise examples where helpful. Delete duplicates or low-value cards. Preserve note type and tags.

**Step 2: Log batch**

Record batch range, date, and key issues in `manual_quality_plan.md`.

### Task 4: Import updated deck back into Anki

**Files:**
- Modify: `manual_quality_plan.md`

**Step 1: Import updated TSV**

Use the existing Anki import flow (Anki UI or AnkiConnect import script) to update notes, preserving note types.

**Step 2: Verify in Anki**

Spot-check a handful of edited cards.

**Step 3: Mark deck status**

Update progress tracking entry.
