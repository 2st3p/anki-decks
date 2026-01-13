import argparse
import re
from pathlib import Path
from typing import Iterable, List, Tuple


CARD_LINE_RE = re.compile(r"^- Front:\s*(.*?)\s*\|\s*Back:\s*(.*)\s*$")
TOPIC_FILE_RE = re.compile(r"^\d{2}-.*\.md$")


def iter_topic_files(learning_plan_dir: Path) -> List[Path]:
    files = [p for p in learning_plan_dir.iterdir() if p.is_file() and TOPIC_FILE_RE.match(p.name)]
    return sorted(files, key=lambda p: p.name)


def parse_cards(path: Path) -> Tuple[List[Tuple[str, str]], List[str]]:
    cards: List[Tuple[str, str]] = []
    errors: List[str] = []

    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.rstrip()
        if not line.startswith("- Front:"):
            continue
        m = CARD_LINE_RE.match(line)
        if not m:
            errors.append(f"{path.name}:{line_no}: Could not parse card line (expected `- Front: ... | Back: ...`).")
            continue
        front = m.group(1).strip()
        back = m.group(2).strip()

        if not front:
            errors.append(f"{path.name}:{line_no}: Empty Front.")
        if not back:
            errors.append(f"{path.name}:{line_no}: Empty Back.")

        if "\t" in front or "\t" in back:
            errors.append(f"{path.name}:{line_no}: Tab character found in Front/Back (would break TSV import).")

        cards.append((front, back))

    if not cards:
        errors.append(f"{path.name}: No cards found (no lines starting with `- Front:`).")

    return cards, errors


def write_deck_csv(output_path: Path, cards: Iterable[Tuple[str, str]]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as f:
        for front, back in cards:
            f.write(f"{front}\t{back}\t\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate tab-separated Anki deck files (.csv) from learning-plan topic docs.",
    )
    parser.add_argument("--learning-plan-dir", default="learning-plan", help="Directory containing topic .md files.")
    parser.add_argument("--output-dir", default="decks", help="Directory to write per-topic deck .csv files.")
    parser.add_argument(
        "--only",
        action="append",
        default=[],
        help="Only generate specific topic(s) by file name (e.g., 01-computing-mental-models.md) or prefix (e.g., 01). Can be repeated.",
    )
    parser.add_argument("--lint-only", action="store_true", help="Validate docs but do not write deck files.")
    args = parser.parse_args()

    learning_plan_dir = Path(args.learning_plan_dir)
    output_dir = Path(args.output_dir)

    if not learning_plan_dir.exists():
        raise SystemExit(f"Missing learning plan dir: {learning_plan_dir}")

    topic_files = iter_topic_files(learning_plan_dir)
    if args.only:
        wanted = set(args.only)

        def keep(p: Path) -> bool:
            if p.name in wanted or p.stem in wanted:
                return True
            for w in wanted:
                if p.name.startswith(w) or p.stem.startswith(w):
                    return True
            return False

        topic_files = [p for p in topic_files if keep(p)]

    if not topic_files:
        raise SystemExit("No topic files selected.")

    all_errors: List[str] = []
    total_cards = 0
    written = 0

    for topic_path in topic_files:
        cards, errors = parse_cards(topic_path)
        total_cards += len(cards)
        all_errors.extend(errors)

        if not args.lint_only and not errors:
            out_path = output_dir / f"{topic_path.stem}.csv"
            write_deck_csv(out_path, cards)
            written += 1

    if all_errors:
        print("Errors:")
        for e in all_errors:
            print(f"- {e}")
        raise SystemExit(1)

    if args.lint_only:
        print(f"OK: {len(topic_files)} docs validated ({total_cards} cards).")
    else:
        print(f"OK: {written} decks written to `{output_dir}` ({total_cards} cards).")


if __name__ == "__main__":
    main()
