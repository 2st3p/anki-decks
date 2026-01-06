# Custom Anki Deck Workflow

Goal: keep authoring simple (TSV/CSV), support Basic + Cloze note types, and make re-imports safe.

## File format
- Use real tab separators (not the literal characters "\\t").
- One card per line.
- No header row.

Basic note type (3 fields):
- Front<TAB>Back<TAB>tags

Cloze note type (3 fields):
- Text<TAB>Extra<TAB>tags

Tags:
- Space-separated (e.g., `search_ir::foundations search_ir::example`).

## Import script
Use `anki_import_deck.py` to create/purge/import:

```
python3 anki_import_deck.py \
  --deck "Search 101 - IR Foundations" \
  --basic custom_deck_01_search_ir_foundations.csv \
  --cloze custom_deck_01_search_ir_foundations_cloze.csv \
  --purge
```

Notes:
- `--purge` deletes all notes in the deck before re-importing (prevents duplicates).
- The script also auto-fixes lines that still contain literal "\\t".

## Quick sanity checks
- `rg "\\\\t" <file>` to detect literal tab escapes.
- Open a few lines to verify 3 fields per row.

## Naming convention
- `custom_deck_XX_<topic>_foundations.csv` (Basic)
- `custom_deck_XX_<topic>_foundations_cloze.csv` (Cloze)
- Deck name mirrors the topic, e.g., "Web Protocols 101".
