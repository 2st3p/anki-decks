# Custom Decks Phase 2 Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Author all Phase 2 custom decks from scratch to “ready for QA,” then perform QA on one unreviewed deck.

**Architecture:** Use AnkiConnect to create new cards directly in target decks. Work in batches per deck (25–40 cards), logging progress in `manual_quality_plan.md`. Each deck proceeds: scope → outline → author cards → self-check → mark “ready for QA.” After all decks are ready, run QA on the next unreviewed deck and log findings.

**Tech Stack:** AnkiConnect (HTTP), Python for payloads, `manual_quality_plan.md` for tracking.

### Task 1: Set up Phase 2 tracking for each deck

**Files:**
- Modify: `manual_quality_plan.md`

**Step 1: Add WIP status and outline**
- For each not-started deck, set status to WIP and add a scope/sections note entry in the progress log.

**Step 2: Verify log consistency**
- Ensure each WIP deck has a progress log entry with scope and sections.

**Step 3: Commit**
- N/A (no git repo).

### Task 2: Author cards for each deck in batches

**Files:**
- Modify: `manual_quality_plan.md`
- Anki decks via AnkiConnect

**Step 1: Write batch cards (25–40)**
- Use AnkiConnect `addNotes` with `Basic` model.
- Ensure fronts cue recall; backs include explanation/example.

**Step 2: Update progress log**
- Log batch size, sections covered, and any open questions.

**Step 3: Repeat until deck meets target count and coverage**
- Use deck spec targets and required examples.

### Task 3: Self-check and mark ready for QA

**Files:**
- Modify: `manual_quality_plan.md`

**Step 1: Run QA checklist for deck**
- Verify coverage, clarity, context, accuracy, alignment, imagery.

**Step 2: Mark deck as “ready for QA”**
- Update status in progress tracking and log.

### Task 4: QA one unreviewed deck after all are ready

**Files:**
- Modify: `manual_quality_plan.md`

**Step 1: Audit against principles**
- Sample/inspect full deck for clarity, spacing, misconceptions, examples.

**Step 2: Log QA findings**
- Record issues, fixes, and remaining risks.

**Step 3: Commit**
- N/A (no git repo).
