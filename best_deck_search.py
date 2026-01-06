import json
import os
import re
import time
import urllib.parse
import urllib.request

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_PATH = os.path.join(OUT_DIR, "best_deck_search.json")
LOG_PATH = os.path.join(OUT_DIR, "best_deck_search.log")
CANDIDATES_PATH = os.path.join(OUT_DIR, "candidates.json")

# 7 buckets: Security/Crypto, OS+Networking, Algorithms/DSA, Databases/SQL, JS fundamentals, LLM/NLP, iOS/Swift
QUERIES = {
    "Security/Crypto": [
        "owasp top 10 anki deck",
        "security+ anki deck",
        "cissp anki deck",
        "applied cryptography anki deck",
        "intro to cryptography anki deck",
    ],
    "OS+Networking": [
        "operating system concepts anki deck",
        "operating systems anki deck",
        "computer networking a top down approach anki deck",
        "kurose ross anki deck",
        "tcp ip anki deck",
    ],
    "Algorithms/DSA": [
        "mit 6.006 anki deck",
        "data structures algorithms anki deck",
        "clrs anki deck",
        "algorithms anki deck",
    ],
    "Databases/SQL": [
        "ultimate sql anki deck",
        "sql anki deck",
        "database systems anki deck",
    ],
    "JS Fundamentals": [
        "eloquent javascript anki deck",
        "javascript fundamentals anki deck",
        "you don't know js anki deck",
    ],
    "LLM/NLP": [
        "cs224n anki deck",
        "nlp anki deck",
        "transformer anki deck",
        "llm anki deck",
    ],
    "iOS/Swift": [
        "swift anki deck",
        "swiftui anki deck",
        "ios development anki deck",
        "cs193p anki deck",
    ],
}

FORUM_DOMAINS = (
    "reddit.com",
    "news.ycombinator.com",
    "stackexchange.com",
    "stackoverflow.com",
    "discourse",
    "forum",
)


def log(msg: str) -> None:
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_PATH, "a") as f:
        f.write(f"[{ts}] {msg}\n")


def ddg(query: str) -> str:
    url = "https://duckduckgo.com/html/?" + urllib.parse.urlencode({"q": query})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def extract_urls(html: str):
    urls = set()
    for enc in re.findall(r"https?://duckduckgo.com/l/\?uddg=([^&\"\s]+)", html):
        urls.add(urllib.parse.unquote(enc))
    return urls


def extract_ids(html: str):
    return set(re.findall(r"ankiweb.net/shared/info/(\d+)", html))


def main() -> None:
    candidates_meta = {}
    if os.path.exists(CANDIDATES_PATH):
        with open(CANDIDATES_PATH) as f:
            candidates_meta = json.load(f).get("meta", {})

    results = {"topics": {}, "all_ids": [], "notes": "IDs are raw candidates; verify quality before download."}
    all_ids = set()

    for topic, queries in QUERIES.items():
        topic_ids = set()
        topic_forums = set()
        for q in queries:
            try:
                html = ddg(q)
            except Exception as e:
                log(f"error query={q}: {e}")
                time.sleep(3)
                continue
            ids = extract_ids(html)
            urls = extract_urls(html)
            if ids:
                topic_ids.update(ids)
                all_ids.update(ids)
            for u in urls:
                if any(d in u for d in FORUM_DOMAINS):
                    topic_forums.add(u)
            time.sleep(2)

        # attach meta if we already have it
        meta = {}
        for sid in sorted(topic_ids):
            if sid in candidates_meta:
                meta[sid] = candidates_meta[sid]

        results["topics"][topic] = {
            "ids": sorted(topic_ids),
            "forum_urls": sorted(topic_forums)[:25],
            "known_meta": meta,
        }
        log(f"topic={topic} ids={len(topic_ids)} forums={len(topic_forums)}")

    results["all_ids"] = sorted(all_ids)

    with open(RESULT_PATH, "w") as f:
        json.dump(results, f, indent=2)

    log(f"done: total_ids={len(all_ids)}")


if __name__ == "__main__":
    main()
