import json
import urllib.request

ANKI_URL = "http://localhost:8765"


def anki(payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(ANKI_URL, data=data)
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.loads(f.read().decode("utf-8"))


def create_deck(name):
    resp = anki({"action": "createDeck", "version": 6, "params": {"deck": name}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])


def find_cards(deck_name):
    resp = anki({"action": "findCards", "version": 6, "params": {"query": f'deck:"{deck_name}"'}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    return resp.get("result", [])


def change_deck(card_ids, target):
    if not card_ids:
        return 0
    resp = anki({"action": "changeDeck", "version": 6, "params": {"cards": card_ids, "deck": target}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    return len(card_ids)


def rename_deck(old, new):
    resp = anki({"action": "renameDeck", "version": 6, "params": {"deck": old, "newName": new}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])


# Rename only to preserve subdeck structure
rename_map = {
    "CS50": "01 Computing Mental Models (CS50)",
}

# Combine multiple sources into plan-aligned decks
combine_map = {
    "03 JavaScript/TypeScript Core": [
        "JavaScript fundamentals",
        "Eloquent JS",
        "Web Development::Typescript",
    ],
    "04 Python Core": [
        "Python Fundamentals",
        "Programming::Python",
    ],
    "05 Tooling Basics": [
        "Git fundamentals",
        "Programming::Command Line",
        "Programming::linux",
    ],
    "06 Discrete Math + Logic": [
        "Programming::Math_vocabulary",
        "Programming::Math in Code",
    ],
    "08 Algorithms": [
        "Programming::Algorithms",
    ],
    "14 Databases": [
        "Programming::Databases",
        "Programming::Databases::SQL",
    ],
    "20 Web Dev 101": [
        "Web Development",
    ],
    "42 ML Foundations": [
        "Programming::Machine Learning",
    ],
    "02 Programming Fundamentals": [
        "Programming::Fundamentals",
        "Programming::Terminology",
    ],
}


for old, new in rename_map.items():
    try:
        rename_deck(old, new)
        print(f"Renamed: {old} -> {new}")
    except Exception as e:
        print(f"Rename skipped for {old}: {e}")

for target, sources in combine_map.items():
    create_deck(target)
    total = 0
    for src in sources:
        try:
            cards = find_cards(src)
        except Exception as e:
            print(f"Find skipped for {src}: {e}")
            continue
        moved = change_deck(cards, target)
        total += moved
    print(f"Combined into {target}: moved {total} cards")
