import json
import re
import urllib.request
from collections import OrderedDict

ANKI_URL = "http://localhost:8765"

# Ordered mapping to keep consistent replacements
ACRONYMS = OrderedDict([
    ("HTTP", "Hypertext Transfer Protocol"),
    ("HTTPS", "Hypertext Transfer Protocol Secure"),
    ("TLS", "Transport Layer Security"),
    ("SSL", "Secure Sockets Layer"),
    ("TCP", "Transmission Control Protocol"),
    ("UDP", "User Datagram Protocol"),
    ("IP", "Internet Protocol"),
    ("DNS", "Domain Name System"),
    ("CDN", "Content Delivery Network"),
    ("URL", "Uniform Resource Locator"),
    ("URI", "Uniform Resource Identifier"),
    ("API", "Application Programming Interface"),
    ("REST", "Representational State Transfer"),
    ("JSON", "JavaScript Object Notation"),
    ("HTML", "Hypertext Markup Language"),
    ("CSS", "Cascading Style Sheets"),
    ("DOM", "Document Object Model"),
    ("CORS", "Cross-Origin Resource Sharing"),
    ("CSRF", "Cross-Site Request Forgery"),
    ("XSS", "Cross-Site Scripting"),
    ("SSE", "Server-Sent Events"),
    ("HSTS", "HTTP Strict Transport Security"),
    ("SNI", "Server Name Indication"),
    ("ETag", "Entity Tag"),
    ("SQL", "Structured Query Language"),
    ("DB", "Database"),
    ("ACID", "Atomicity, Consistency, Isolation, Durability"),
    ("CAP", "Consistency, Availability, Partition Tolerance"),
    ("SLO", "Service-Level Objective"),
    ("SLI", "Service-Level Indicator"),
    ("SLA", "Service-Level Agreement"),
    ("RBAC", "Role-Based Access Control"),
    ("ABAC", "Attribute-Based Access Control"),
    ("JWT", "JSON Web Token"),
    ("OAuth", "Open Authorization"),
    ("HMAC", "Hash-based Message Authentication Code"),
    ("OWASP", "Open Web Application Security Project"),
    ("CLI", "Command Line Interface"),
    ("OS", "Operating System"),
    ("CPU", "Central Processing Unit"),
    ("RAM", "Random Access Memory"),
    ("I/O", "Input/Output"),
    ("GC", "Garbage Collection"),
    ("SMTP", "Simple Mail Transfer Protocol"),
    ("IMAP", "Internet Message Access Protocol"),
    ("POP3", "Post Office Protocol version 3"),
    ("MTA", "Mail Transfer Agent"),
    ("MUA", "Mail User Agent"),
    ("MIME", "Multipurpose Internet Mail Extensions"),
    ("SPF", "Sender Policy Framework"),
    ("DKIM", "DomainKeys Identified Mail"),
    ("DMARC", "Domain-based Message Authentication, Reporting and Conformance"),
    ("SMS", "Short Message Service"),
    ("MMS", "Multimedia Messaging Service"),
    ("DLQ", "Dead-letter Queue"),
    ("TTL", "Time To Live"),
    ("HLS", "HTTP Live Streaming"),
    ("DASH", "Dynamic Adaptive Streaming over HTTP"),
    ("PCI DSS", "Payment Card Industry Data Security Standard"),
    ("PAN", "Primary Account Number"),
    ("CVV", "Card Verification Value"),
    ("CVC", "Card Verification Code"),
    ("3DS", "3-D Secure"),
    ("SCA", "Strong Customer Authentication"),
    ("ACH", "Automated Clearing House"),
    ("SEPA", "Single Euro Payments Area"),
    ("KYC", "Know Your Customer"),
    ("AML", "Anti-Money Laundering"),
    ("BIN", "Bank Identification Number"),
    ("AVS", "Address Verification System"),
    ("TF", "Term Frequency"),
    ("IDF", "Inverse Document Frequency"),
    ("TF-IDF", "Term Frequency–Inverse Document Frequency"),
    ("BM25", "Best Matching 25"),
    ("NDCG", "Normalized Discounted Cumulative Gain"),
    ("MAP", "Mean Average Precision"),
    ("MRR", "Mean Reciprocal Rank"),
    ("ANN", "Approximate Nearest Neighbors"),
    ("RAG", "Retrieval-Augmented Generation"),
    ("LLM", "Large Language Model"),
    ("NLP", "Natural Language Processing"),
    ("ML", "Machine Learning"),
    ("JS", "JavaScript"),
    ("TS", "TypeScript"),
    ("AI", "Artificial Intelligence"),
])

QUESTION_START = re.compile(r"^(what|why|how|when|where|which|who|define|name|list|explain)\b", re.IGNORECASE)
HTML_TAG = re.compile(r"<[^>]+>")


def anki(payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(ANKI_URL, data=data)
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.loads(f.read().decode("utf-8"))


def iter_notes(deck_name, batch=100):
    resp = anki({"action": "findNotes", "version": 6, "params": {"query": f'deck:"{deck_name}"'}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    note_ids = resp.get("result", [])
    for i in range(0, len(note_ids), batch):
        chunk = note_ids[i:i+batch]
        info = anki({"action": "notesInfo", "version": 6, "params": {"notes": chunk}})
        if info.get("error"):
            raise RuntimeError(info["error"])
        for note in info.get("result", []):
            yield note


def has_expansion(text, expansion):
    return expansion.lower() in text.lower()


def word_re(acronym):
    # handle acronyms with special chars
    if acronym == "I/O":
        return re.compile(r"\bI/O\b")
    if acronym == "TF-IDF":
        return re.compile(r"\bTF-IDF\b")
    if acronym == "PCI DSS":
        return re.compile(r"\bPCI DSS\b")
    return re.compile(r"\b" + re.escape(acronym) + r"\b")


def add_expansion_to_back(front, back, acronym, expansion):
    # If back has HTML, append a sentence at the end
    if HTML_TAG.search(back):
        suffix = f" {acronym} = {expansion}."
        if suffix.strip() not in back:
            return back + suffix
        return back
    # If back already mentions acronym, add parenthetical once
    if word_re(acronym).search(back):
        return word_re(acronym).sub(f"{acronym} ({expansion})", back, count=1)
    # Otherwise append a sentence
    return back + f" {acronym} = {expansion}."


def should_expand(front, back, acronym, expansion):
    combined = f"{front} {back}".strip()
    if not word_re(acronym).search(combined):
        return False
    if has_expansion(combined, expansion):
        return False
    return True


names = anki({"action": "deckNames", "version": 6}).get("result", [])

updated = 0
for name in names:
    stats = anki({"action": "getDeckStats", "version": 6, "params": {"decks": [name]}})
    if stats.get("error"):
        continue
    deck_stats = stats.get("result", {})
    if not deck_stats:
        continue
    total = list(deck_stats.values())[0].get("total_in_deck", 0)
    if total == 0:
        continue

    for note in iter_notes(name):
        model = note.get("modelName", "")
        fields = note.get("fields", {})

        if "Front" in fields and "Back" in fields:
            front = fields["Front"]["value"]
            back = fields["Back"]["value"]
            new_front = front
            new_back = back

            for acronym, expansion in ACRONYMS.items():
                if not should_expand(new_front, new_back, acronym, expansion):
                    continue
                # If acronym appears only in front, add to back
                if word_re(acronym).search(new_front) and not word_re(acronym).search(new_back):
                    new_back = add_expansion_to_back(new_front, new_back, acronym, expansion)
                else:
                    new_back = add_expansion_to_back(new_front, new_back, acronym, expansion)

            if new_front != front or new_back != back:
                resp = anki({"action": "updateNoteFields", "version": 6, "params": {"note": {"id": note["noteId"], "fields": {"Front": new_front, "Back": new_back}}}})
                if resp.get("error"):
                    raise RuntimeError(resp["error"])
                updated += 1

        elif "Text" in fields and "Extra" in fields:
            text = fields["Text"]["value"]
            extra = fields["Extra"]["value"]
            new_text = text
            new_extra = extra

            for acronym, expansion in ACRONYMS.items():
                if not should_expand(new_text, new_extra, acronym, expansion):
                    continue
                if word_re(acronym).search(new_text) and not has_expansion(new_extra, expansion):
                    suffix = f"{acronym} = {expansion}."
                    new_extra = (new_extra + " " + suffix).strip()

            if new_text != text or new_extra != extra:
                resp = anki({"action": "updateNoteFields", "version": 6, "params": {"note": {"id": note["noteId"], "fields": {"Text": new_text, "Extra": new_extra}}}})
                if resp.get("error"):
                    raise RuntimeError(resp["error"])
                updated += 1

print(f"Updated notes: {updated}")
