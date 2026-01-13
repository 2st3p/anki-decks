# Deck Qualitative Polish Plan (Applied Recall Upgrade)

## Goal
Upgrade the learning-plan decks from “strong glossary” → “usable engineering intuition” by rewriting a *subset* of cards in each topic into higher-friction, applied-recall prompts (while keeping the decks importable, consistent, and not bloated).

This is a **doc-first** workflow: edit `learning-plan/*.md`, then regenerate `decks/*.csv`.

## Scope
- Applies to every topic listed in `learning-plan/anki-cs-map.md`.
- Focus is **qualitative improvement**, not Anki scheduling settings or AnkiConnect QA (that’s a later phase).

## Quality Targets (what “better” means)
Per topic deck:
- **25–40% “applied recall” cards**: backs include a concrete anchor (mini-example, snippet, formula, pitfall, decision rule, or tradeoff).
- **0 known inaccuracies**: definitions are correct *and* not misleading (especially around complexity, concurrency, security, and ML math).
- **Fronts force retrieval** (not recognition): avoid “What is X?” when “When would you choose X vs Y?” or “What breaks if…?” would be more valuable.
- **Backs stay tight**: usually 2–5 sentences, plus *one* small anchor (example/snippet/formula). No essays.
- **Atomicity preserved**: one concept per card; if a back has “and…and…and…”, split.

## Upgrade Patterns (pick 1 per card, don’t stack them)
Use these as “rewrite moves” when a card feels too shallow:

1) **Definition + anchor example**
   - Add a tiny, realistic example that makes the definition sticky.
   - Best for: foundations, web, databases, OS concepts.

2) **Boundary / contrast**
   - “X vs Y” with the *decision boundary* (when you’d pick each).
   - Best for: algorithms, data structures, distributed systems tradeoffs.

3) **Common pitfall + mitigation**
   - Name the failure mode and the standard fix.
   - Best for: concurrency, caching, crypto/security, networking.

4) **Mini decision rule**
   - A short heuristic: “If A, prefer B; if C, prefer D.”
   - Best for: architecture choices, performance tuning, reliability patterns.

5) **Minimal snippet**
   - 1–4 lines that demonstrate the concept (not a full program).
   - Best for: JS/TS/Python, web, testing, tooling, SQL.

6) **Formula + interpretation**
   - Provide the formula and what each term *means*.
   - Best for: linear algebra, probability/stats, complexity.

7) **“Given / When / Then” micro-scenario**
   - Makes cards feel like production reality.
   - Best for: debugging, observability, incident response, distributed systems.

## Workflow (repeat per topic)
1) **Triage quickly**
   - Pull a random sample of ~15 cards from the topic deck.
   - Identify which upgrade patterns would add the most value.

2) **Rewrite in the doc**
   - Edit `learning-plan/XX-*.md` bullets directly.
   - Prefer *small, surgical changes*: add one anchor, tighten wording, fix ambiguity.
   - If you add significant detail, consider splitting into 2 cards to keep atomicity.

3) **Regenerate just that deck**
   - `python3 generate_learning_plan_decks.py --only 09`
   - (Use `--only 09-complexity-performance.md` if you want to be explicit.)

4) **Pre-import QA**
   - `python3 verify_learning_plan_decks.py`
   - If it fails, fix in doc first, regenerate, re-run QA.

5) **Spot-check final CSV**
   - Confirm prompts are answerable from memory, and backs have the right amount of “handholding”.

## Quick Commands (for sampling)
- Sample 15 random cards from one deck (shows line numbers):
  - `python3 - <<'PY'\nimport random\nfrom pathlib import Path\np = Path('decks/09-complexity-performance.csv')\nlines = [ln for ln in p.read_text(encoding='utf-8').splitlines() if ln.strip()]\nidxs = sorted(random.sample(range(len(lines)), k=15))\nfor i in idxs:\n    front, back, _ = lines[i].split('\\t')\n    print(f'[{p.name}:{i+1}] {front} || {back}')\nPY`
- Regenerate one topic deck:
  - `python3 generate_learning_plan_decks.py --only 09`
- Run pre-import QA (all topics):
  - `python3 verify_learning_plan_decks.py`

## Suggested Priority Order (value per minute)
1) **Foundations** (`01–10`): sets the tone for everything later.
2) **Core systems** (`11–19`): where “applied recall” matters most for real-world intuition.
3) **Web + backend** (`20–24`, `14`, `15`): add snippets + failure modes.
4) **ML math & foundations** (`40–46`, `74`): add formulas + “what it means” anchors.
5) **Everything else**: apply the same patterns as needed.

## Known High-ROI Fix Targets (from spot QA)
These are specific “upgrade vectors” that are likely to pay off quickly:
- **Complexity**: tighten formal language (e.g., Big-Ω is a lower bound; “best case” is separate and can be expressed using bounds).
- **Linear algebra**: add formulas + ranges (e.g., cosine similarity) and one concrete use case (embeddings/search).
- **Web basics**: add canonical snippets where helpful (e.g., favicon `<link rel="icon" ...>`; `defer`/`async` consequences).
- **Messaging**: clarify ordering scope (global vs per-partition/per-key), and the operational tradeoff.

## Definition of Done (for this polish phase)
- Every topic deck still matches its doc 1:1 after regen.
- Pre-import QA passes (`python3 verify_learning_plan_decks.py`).
- Manual QA sample per topic shows the deck is no longer “just definitions”: at least ~1/3 of sampled cards have a concrete anchor and force real recall.
