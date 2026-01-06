import json
import urllib.request

ANKI_URL = "http://localhost:8765"


def anki(payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(ANKI_URL, data=data)
    with urllib.request.urlopen(req, timeout=60) as f:
        return json.loads(f.read().decode("utf-8"))


def note(deck, front, back, tags):
    return {
        "deckName": deck,
        "modelName": "Basic",
        "fields": {"Front": front, "Back": back},
        "tags": tags,
        "options": {
            "allowDuplicate": False,
            "duplicateScope": "deck",
            "duplicateScopeOptions": {"deckName": deck, "checkChildren": False},
        },
    }


def add_notes(notes):
    if not notes:
        return 0
    resp = anki({"action": "addNotes", "version": 6, "params": {"notes": notes}})
    if resp.get("error"):
        raise RuntimeError(resp["error"])
    return sum(1 for r in resp.get("result", []) if r is not None)


cards = []

cards += [
    note("01 Computing Mental Models (CS50)", "Why do we distinguish CPU, memory, and storage?", "CPU executes instructions, memory holds working data, and storage persists data. Example: loading a file reads storage into memory for CPU use.", ["context", "foundations"]),
    note("01 Computing Mental Models (CS50)", "Example of process vs thread in a web server?", "A process isolates resources; threads share memory inside a process. Example: a web server may run one process with many request-handling threads.", ["context", "foundations"]),
    note("01 Computing Mental Models (CS50)", "What does the OS kernel do in one sentence?", "It mediates hardware access, schedules work, and provides system calls to programs.", ["context", "foundations"]),
]

cards += [
    note("02 Programming Fundamentals", "When use recursion vs loops?", "Recursion fits tree/graph problems and divide-and-conquer; loops suit simple iteration. Example: DFS is naturally recursive.", ["context", "programming"]),
    note("02 Programming Fundamentals", "What is state and why is it risky?", "State is stored data that can change; it creates hidden dependencies. Example: a global counter makes functions non-deterministic.", ["context", "programming"]),
    note("02 Programming Fundamentals", "A simple debugging checklist?", "Reproduce, minimize, inspect inputs, add logs, and verify assumptions. Example: log parameters before a failure point.", ["context", "programming"]),
]

cards += [
    note("03 JavaScript/TypeScript Core", "Example of event loop order with microtasks?", "Promise callbacks (microtasks) run before timers (macrotasks). Example: Promise.then runs before setTimeout(0).", ["context", "javascript"]),
    note("03 JavaScript/TypeScript Core", "Why use TypeScript type narrowing?", "It lets the compiler prove a value's shape for safe access. Example: check typeof before calling string methods.", ["context", "typescript"]),
    note("03 JavaScript/TypeScript Core", "Why avoid implicit any?", "It hides type errors; explicit types improve refactors. Example: set noImplicitAny to catch missing types.", ["context", "typescript"]),
]

cards += [
    note("04 Python Core", "Example of list vs generator use?", "Lists hold all items; generators stream. Example: use a generator to read a large file line by line.", ["context", "python"]),
    note("04 Python Core", "Why avoid mutable default arguments?", "They persist between calls. Example: def f(a, lst=[]) reuses the same list.", ["context", "python"]),
    note("04 Python Core", "When to use virtual environments?", "To isolate dependencies per project. Example: separate requirements for a web app vs a data script.", ["context", "python"]),
]

cards += [
    note("05 Tooling Basics", "What is a minimal git workflow?", "Branch, commit small changes, open PR, review, merge. Example: git checkout -b feature, git commit, git push.", ["context", "tooling"]),
    note("05 Tooling Basics", "Why use lockfiles?", "They pin dependency versions for repeatable builds. Example: npm package-lock.json ensures the same installs.", ["context", "tooling"]),
    note("05 Tooling Basics", "How does PATH affect command resolution?", "The shell searches PATH order for executables. Example: a local ./node_modules/.bin can shadow a system binary.", ["context", "tooling"]),
]

cards += [
    note("06 Discrete Math + Logic", "Example of proof by induction?", "Prove base case, assume n, show n+1. Example: sum 1..n = n(n+1)/2.", ["context", "math"]),
    note("06 Discrete Math + Logic", "Set vs multiset example?", "Set has unique elements; multiset counts duplicates. Example: {a,b} vs {a,a,b}.", ["context", "math"]),
    note("06 Discrete Math + Logic", "Truth table for AND?", "AND is true only when both inputs are true. Example: T and F = F.", ["context", "math"]),
]

cards += [
    note("08 Algorithms", "BFS vs DFS example?", "BFS finds shortest paths in unweighted graphs; DFS explores deeply. Example: BFS in a maze yields shortest steps.", ["context", "algorithms"]),
    note("08 Algorithms", "Greedy vs DP rule of thumb?", "Greedy works when local choices yield global optimum; DP when subproblems overlap. Example: coin change needs DP for arbitrary coins.", ["context", "algorithms"]),
    note("08 Algorithms", "Big-O vs real performance?", "Big-O shows growth, but constants and cache effects matter. Example: O(n log n) with high constants can lose on small n.", ["context", "algorithms"]),
]

cards += [
    note("14 Databases", "Index tradeoff example?", "Indexes speed reads but slow writes and use space. Example: indexing email speeds search but slows insert.", ["context", "databases"]),
    note("14 Databases", "When to use transactions?", "When multiple changes must be atomic. Example: transfer funds updates two balances.", ["context", "databases"]),
    note("14 Databases", "Query plan example?", "Planner chooses index scan vs full scan. Example: WHERE user_id=... uses an index on user_id.", ["context", "databases"]),
]

cards += [
    note("42 ML Foundations", "Bias-variance tradeoff example?", "Simple models bias high; complex models variance high. Example: linear regression vs deep tree.", ["context", "ml"]),
    note("42 ML Foundations", "Why keep a test set?", "To estimate generalization without tuning on it. Example: tune on validation, report on test.", ["context", "ml"]),
    note("42 ML Foundations", "Precision vs recall example?", "High precision means few false positives; high recall means few false negatives. Example: spam filter tuning.", ["context", "ml"]),
]

cards += [
    note("Search 101 - IR Foundations", "Example: build an inverted index?", "Map each term to doc IDs where it appears. Example: 'cat' -> [doc1, doc3].", ["context", "search_ir"]),
    note("Search 101 - IR Foundations", "Why normalize text?", "Reduce variants to improve matching. Example: lowercasing makes Apple and apple match.", ["context", "search_ir"]),
    note("Search 101 - IR Foundations", "Simple precision/recall example?", "If 8 results and 5 are relevant, precision=5/8; if 20 relevant total, recall=5/20.", ["context", "search_ir"]),
]

cards += [
    note("Web Protocols 101", "ETag caching example?", "Client sends If-None-Match with ETag; server returns 304. Example: browser reuses cached CSS.", ["context", "web_protocols"]),
    note("Web Protocols 101", "CORS example?", "Browser blocks cross-origin unless allowed. Example: API must send Access-Control-Allow-Origin for a frontend.", ["context", "web_protocols"]),
    note("Web Protocols 101", "TLS handshake purpose?", "Agree on keys and verify server identity. Example: browser checks certificate for the domain.", ["context", "web_protocols"]),
]

cards += [
    note("Automation 201", "Idempotency key example?", "Reuse the same key on retries to avoid duplicates. Example: payment retries with the same key.", ["context", "automation"]),
    note("Automation 201", "Webhook verification example?", "Validate HMAC signature using a shared secret. Example: Stripe signatures.", ["context", "automation"]),
    note("Automation 201", "Retry policy example?", "Exponential backoff with jitter and a max retry cap. Example: 1s, 2s, 4s with random jitter.", ["context", "automation"]),
]

cards += [
    note("Backend Web 201", "Cache stampede mitigation example?", "Use request coalescing or locks. Example: only one cache miss triggers recompute.", ["context", "backend_web"]),
    note("Backend Web 201", "Background job use case?", "Send emails or process uploads asynchronously. Example: queue image resizing after upload.", ["context", "backend_web"]),
    note("Backend Web 201", "Correlation ID example?", "Attach a request ID across services. Example: log X-Request-Id in API and worker.", ["context", "backend_web"]),
]

cards += [
    note("Web Scraping 101", "Respectful scraping flow example?", "Check robots, rate limit, and cache. Example: 1 request per second per host with backoff.", ["context", "web_scraping"]),
    note("Web Scraping 101", "API vs HTML scraping example?", "Prefer API when available for stability. Example: use an RSS feed instead of parsing HTML.", ["context", "web_scraping"]),
    note("Web Scraping 101", "Selector example?", "CSS .price selects elements with class price. Example: select price from a product card.", ["context", "web_scraping"]),
]

cards += [
    note("Payments 101", "Auth-capture timeline example?", "Authorize at checkout, capture on shipment. Example: hotel holds funds, charges at checkout.", ["context", "payments"]),
    note("Payments 101", "Chargeback flow example?", "Customer disputes, issuer debits merchant, merchant can respond. Example: provide receipt to fight.", ["context", "payments"]),
    note("Payments 101", "Tokenization example?", "Store a token instead of PAN. Example: token pm_123 used for recurring billing.", ["context", "payments"]),
]

cards += [
    note("Messaging + Email 101", "SPF/DKIM/DMARC example?", "SPF lists senders, DKIM signs, DMARC enforces policy. Example: reject unauthenticated mail.", ["context", "messaging"]),
    note("Messaging + Email 101", "Queue vs pub/sub example?", "Queue has one consumer per message; pub/sub delivers to many. Example: order processing vs notifications.", ["context", "messaging"]),
    note("Messaging + Email 101", "Deliverability best practice?", "Warm up IPs and honor opt-outs. Example: ramp sends over days.", ["context", "messaging"]),
]

cards += [
    note("Content Distribution 101", "Cache hit ratio example?", "If 900/1000 requests hit cache, ratio is 90 percent. Higher means lower origin load.", ["context", "content_dist"]),
    note("Content Distribution 101", "CDN vs origin example?", "CDN serves cached assets; origin serves the source. Example: CDN serves images, origin handles API.", ["context", "content_dist"]),
    note("Content Distribution 101", "Streaming segments example?", "HLS splits video into small files. Example: 6 second chunks adapt to bandwidth.", ["context", "content_dist"]),
]

cards += [
    note("99 Optional - Rust", "Why ownership matters?", "It enforces memory safety without GC. Example: values have a single owner.", ["context", "rust"]),
    note("99 Optional - Rust", "Borrowing example?", "Use references to read without ownership transfer. Example: &str passed to a function.", ["context", "rust"]),
    note("99 Optional - Rust", "When to use shadowing?", "Rebind a name with a new value or type. Example: parse a string into an int with let x = x.parse().", ["context", "rust"]),
]

cards += [
    note("99 External - N&T", "Context for this deck?", "These cards are product-specific; use only if you work in the N&T ecosystem.", ["context", "external"]),
]

added = add_notes(cards)
print(f"Added context notes: {added}")
