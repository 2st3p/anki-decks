import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple


MAP_LINE_RE = re.compile(r"^-\s+(?P<title>.+?)\s+-\s+`(?P<file>[^`]+)`\s+\((?P<count>\d+)\s+cards\)\s*$")


@dataclass(frozen=True)
class Topic:
    title: str
    doc_path: Path
    expected_cards: int


def parse_map(map_path: Path) -> List[Topic]:
    topics: List[Topic] = []
    for line in map_path.read_text(encoding="utf-8").splitlines():
        m = MAP_LINE_RE.match(line.strip())
        if not m:
            continue
        topics.append(
            Topic(
                title=m.group("title").strip(),
                doc_path=Path(m.group("file").strip()),
                expected_cards=int(m.group("count")),
            )
        )
    if not topics:
        raise SystemExit(f"No topics found in map: {map_path}")
    return topics


def count_doc_cards(doc_path: Path) -> int:
    return sum(1 for line in doc_path.read_text(encoding="utf-8").splitlines() if line.startswith("- Front:"))


def read_deck_lines(deck_path: Path) -> List[Tuple[str, str, str]]:
    rows: List[Tuple[str, str, str]] = []
    for i, raw in enumerate(deck_path.read_text(encoding="utf-8").splitlines(), start=1):
        if "\\t" in raw and "\t" not in raw:
            raise ValueError(f"{deck_path}:{i}: literal \\\\t found (should be real tabs).")
        parts = raw.split("\t")
        if len(parts) != 3:
            raise ValueError(f"{deck_path}:{i}: expected 3 tab-separated fields, got {len(parts)}.")
        front, back, tags = parts[0].strip(), parts[1].strip(), parts[2].strip()
        if not front:
            raise ValueError(f"{deck_path}:{i}: empty Front.")
        if not back:
            raise ValueError(f"{deck_path}:{i}: empty Back.")
        rows.append((front, back, tags))
    return rows


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    learning_plan_dir = repo_root / "learning-plan"
    decks_dir = repo_root / "decks"
    map_path = learning_plan_dir / "anki-cs-map.md"

    topics = parse_map(map_path)

    errors: List[str] = []
    stats: Dict[str, int] = {"topics": 0, "doc_cards": 0, "deck_cards": 0}

    for topic in topics:
        stats["topics"] += 1
        doc_path = learning_plan_dir / topic.doc_path
        deck_path = decks_dir / f"{topic.doc_path.stem}.csv"

        if not doc_path.exists():
            errors.append(f"{topic.title}: missing doc {doc_path}")
            continue
        if not deck_path.exists():
            errors.append(f"{topic.title}: missing deck {deck_path}")
            continue

        doc_cards = count_doc_cards(doc_path)
        stats["doc_cards"] += doc_cards
        if doc_cards != topic.expected_cards:
            errors.append(f"{topic.title}: doc card count {doc_cards} != expected {topic.expected_cards} ({doc_path.name})")

        try:
            deck_rows = read_deck_lines(deck_path)
        except ValueError as e:
            errors.append(str(e))
            continue

        fronts_seen = set()
        dup_fronts = set()
        for front, _, _ in deck_rows:
            if front in fronts_seen:
                dup_fronts.add(front)
            fronts_seen.add(front)
        if dup_fronts:
            examples = ", ".join(sorted(list(dup_fronts))[:3])
            errors.append(f"{topic.title}: duplicate Front values in deck ({deck_path.name}) e.g., {examples}")

        deck_cards = len(deck_rows)
        stats["deck_cards"] += deck_cards
        if deck_cards != doc_cards:
            errors.append(f"{topic.title}: deck card count {deck_cards} != doc card count {doc_cards} ({deck_path.name})")

    if errors:
        print("Pre-import QA failed:")
        for e in errors:
            print(f"- {e}")
        sys.exit(1)

    print(
        "OK: "
        f"{stats['topics']} topics; "
        f"{stats['doc_cards']} doc cards; "
        f"{stats['deck_cards']} deck cards."
    )


if __name__ == "__main__":
    main()
