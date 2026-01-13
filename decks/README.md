# Learning Plan Decks

These deck files are generated from `learning-plan/*.md` (the docs are the source of truth).

## File format
- Tab-separated values (TSV) saved as `.csv`
- One card per line, no header row
- Columns: `Front<TAB>Back<TAB>tags` (tags may be blank)

## Generate / verify
- Generate (or regenerate) all decks: `python3 generate_learning_plan_decks.py`
- Pre-import QA (counts + 3-field TSV validation): `python3 verify_learning_plan_decks.py`

## Import into Anki (example)
Basic note type import (requires Anki + AnkiConnect):
`python3 anki_import_deck.py --deck "01 Computing Mental Models" --basic decks/01-computing-mental-models.csv --purge`
