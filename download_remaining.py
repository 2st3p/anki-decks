import json
import os
import time
import urllib.parse
import urllib.request

BASE = "https://ankiweb.net"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
CANDIDATES_PATH = os.path.join(OUT_DIR, "candidates.json")
LOG_PATH = os.path.join(OUT_DIR, "download.log")

SELECTED_IDS = [
    "1020811104",  # CS50
    "30407963",    # meta programming/cs
    "1467076527",  # JS fundamentals
    "1280841250",  # Eloquent JS
    "944729936",   # TypeScript
    "1474795388",  # Python Anki Cards
    "1891426471",  # Git fundamentals
    "382357513",   # Bash fundamentals
    "459654739",   # LPI Linux Essential
    "2020752249",  # Discrete Math AMIR
    "1912549694",  # Logic Gates Improved
    "1941530701",  # DSA FAANG
    "1521919915",  # DSA large
    "1198757921",  # MIT 6.006
    "1394749108",  # Operating System Concepts
    "1867834795",  # Computer Networking Top-Down
    "2135537724",  # TCP/IP Ports
    "53827622",    # Ultimate SQL
    "2050240694",  # DDIA
    "1132746727",  # Distributed Systems ETH
    "1267325437",  # System design
    "1389326137",  # Cyber Security Fundamentals
    "1760020495",  # OWASP Top 10
    "481413336",   # Intro to Cryptography
    "712210246",   # HTML and CSS
    "1471627040",  # NodeJS Javascript
    "1934098573",  # Web development
    "2142501408",  # Automate the boring stuff
    "611022655",   # Machine Learning AAIC
    "734548613",   # STAT0003
    "591260962",   # Linear Algebra S1
]


def log(msg: str) -> None:
    ts = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {msg}\n"
    with open(LOG_PATH, "a") as f:
        f.write(line)


# Minimal protobuf reader to extract download key.

def read_varint(buf: bytes, idx: int):
    shift = 0
    result = 0
    while True:
        b = buf[idx]
        idx += 1
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            return result, idx
        shift += 7


def read_len(buf: bytes, idx: int):
    length, idx = read_varint(buf, idx)
    end = idx + length
    return buf[idx:end], end


def skip_field(buf: bytes, idx: int, wire: int):
    if wire == 0:
        _, idx = read_varint(buf, idx)
    elif wire == 1:
        idx += 8
    elif wire == 2:
        _, idx = read_len(buf, idx)
    elif wire == 5:
        idx += 4
    else:
        raise ValueError(f"unknown wire {wire}")
    return idx


def parse_deck(msg: bytes):
    idx = 0
    out = {}
    while idx < len(msg):
        key, idx = read_varint(msg, idx)
        field = key >> 3
        wire = key & 7
        if field == 5 and wire == 2:
            val, idx = read_len(msg, idx)
            out["download_key"] = val.decode("utf-8", errors="replace")
        else:
            idx = skip_field(msg, idx, wire)
    return out


def parse_available(msg: bytes):
    idx = 0
    out = {}
    while idx < len(msg):
        key, idx = read_varint(msg, idx)
        field = key >> 3
        wire = key & 7
        if field == 5 and wire == 2:
            val, idx = read_len(msg, idx)
            out["title"] = val.decode("utf-8", errors="replace")
        elif field == 10 and wire == 2:
            val, idx = read_len(msg, idx)
            out["deck"] = parse_deck(val)
        else:
            idx = skip_field(msg, idx, wire)
    return out


def parse_item_info(data: bytes):
    idx = 0
    out = {}
    while idx < len(data):
        key, idx = read_varint(data, idx)
        field = key >> 3
        wire = key & 7
        if field == 1 and wire == 2:
            val, idx = read_len(data, idx)
            out["available"] = parse_available(val)
        else:
            idx = skip_field(data, idx, wire)
    return out


def fetch_item(shared_id: str) -> bytes:
    url = f"{BASE}/svc/shared/item-info?sharedId={shared_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def download_deck(shared_id: str, download_key: str, filename: str) -> None:
    url = f"{BASE}/svc/shared/download-deck/{shared_id}?t={urllib.parse.quote(download_key)}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    with open(filename, "wb") as f:
        f.write(data)


def safe_name(title: str, sid: str) -> str:
    safe = "".join(c for c in title if c.isalnum() or c in (" ", "-", "_"))
    safe = safe.strip().replace(" ", "_")
    return safe or f"deck_{sid}"


def main():
    if not os.path.exists(CANDIDATES_PATH):
        log("missing candidates.json; aborting")
        return

    with open(CANDIDATES_PATH) as f:
        meta = json.load(f).get("meta", {})

    missing = []
    for sid in SELECTED_IDS:
        m = meta.get(sid)
        if not m:
            missing.append((sid, f"deck_{sid}.apkg"))
            continue
        name = safe_name(m.get("title") or sid, sid)
        filename = os.path.join(OUT_DIR, f"{name}.apkg")
        if not os.path.exists(filename):
            missing.append((sid, filename))

    if not missing:
        log("no missing decks")
        return

    log(f"starting download of {len(missing)} decks")
    for sid, filename in missing:
        while True:
            try:
                info = parse_item_info(fetch_item(sid)).get("available", {})
                deck = info.get("deck", {})
                title = info.get("title") or sid
                filename = os.path.join(OUT_DIR, f"{safe_name(title, sid)}.apkg")
                download_key = deck.get("download_key")
                if not download_key:
                    log(f"no download key for {sid}")
                    break
                download_deck(sid, download_key, filename)
                log(f"downloaded {sid} -> {os.path.basename(filename)}")
                time.sleep(90)
                break
            except Exception as e:
                msg = str(e)
                if "HTTP Error 429" in msg:
                    log(f"rate limit hit for {sid}; sleeping 180s")
                    time.sleep(180)
                    continue
                if "HTTP Error 400" in msg:
                    log(f"bad request for {sid}; refreshing key")
                    time.sleep(30)
                    continue
                log(f"error for {sid}: {msg}")
                time.sleep(60)
                break


if __name__ == "__main__":
    main()
