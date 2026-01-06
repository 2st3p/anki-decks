import json
import os
import re
import time
import urllib.parse
import urllib.request

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
RESULT_PATH = os.path.join(OUT_DIR, "forum_scan.json")
LOG_PATH = os.path.join(OUT_DIR, "forum_scan.log")

QUERIES = {
    "Search/IR": [
        "introduction to information retrieval anki deck",
        "information retrieval anki deck",
        "search engine anki deck",
        "lucene anki deck",
        "elasticsearch anki deck",
        "bm25 anki deck",
    ],
    "Payments": [
        "payments processing anki deck",
        "stripe anki deck",
        "pci dss anki deck",
        "card networks anki deck",
        "ach payments anki deck",
        "sepa payments anki deck",
    ],
    "Messaging/Email": [
        "smtp anki deck",
        "imap anki deck",
        "spf dkim dmarc anki deck",
        "websocket anki deck",
        "message queues anki deck",
    ],
    "iOS/Swift": [
        "swift anki deck",
        "swiftui anki deck",
        "ios development anki deck",
        "stanford cs193p anki deck",
    ],
    "Crypto/Blockchain": [
        "bitcoin anki deck",
        "ethereum anki deck",
        "blockchain anki deck",
        "applied cryptography anki deck",
    ],
    "Trading/HFT": [
        "quant interview anki deck",
        "market microstructure anki deck",
        "order book anki deck",
        "high frequency trading anki deck",
    ],
    "Web Scraping": [
        "scrapy anki deck",
        "beautifulsoup anki deck",
        "playwright anki deck",
        "selenium anki deck",
    ],
    "Content Distribution": [
        "cdn anki deck",
        "hls streaming anki deck",
        "dash streaming anki deck",
    ],
    "Social/Platforms": [
        "social network analysis anki deck",
        "recommender systems anki deck",
        "graph theory anki deck",
    ],
    "LLM/NLP": [
        "transformer anki deck",
        "cs224n anki deck",
        "nlp anki deck",
        "llm anki deck",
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
    results = {"topics": {}}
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

        results["topics"][topic] = {
            "ids": sorted(topic_ids),
            "forum_urls": sorted(topic_forums)[:25],
        }
        log(f"topic={topic} ids={len(topic_ids)} forums={len(topic_forums)}")

    results["all_ids"] = sorted(all_ids)

    with open(RESULT_PATH, "w") as f:
        json.dump(results, f, indent=2)

    log(f"done: total_ids={len(all_ids)}")


if __name__ == "__main__":
    main()
