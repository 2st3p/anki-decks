# Anki CS Library Map (Topic Ladder + Spiral)

This map is ordered for progressive learning. Each topic can be split into 101/201/301 decks for spiral depth as you build a larger library.
Download status: files present in `~/Desktop/anki-decks-apkg` are downloaded. Others are pending due to AnkiWeb rate limits and can be pulled later.

## Foundations (prereq ladder)
01. Computing mental models: bits/bytes, memory, CPU, storage, OS overview, processes vs threads, filesystems, the web at 10,000 ft
    Decks: Combined Anki deck: `01 Computing Mental Models (CS50)` (source: [CS50 Harvard Introduction to Computer Science](https://ankiweb.net/shared/info/1020811104) — `~/Desktop/anki-decks-apkg/CS50_Harvard_Introduction_to_Computer_Science.apkg`)
02. Programming fundamentals (language-agnostic): variables, control flow, functions, state, recursion, errors, debugging mindset
    Decks: Combined Anki deck: `02 Programming Fundamentals` (source: [a meta deck for programming and computer science](https://ankiweb.net/shared/info/30407963) — `~/Desktop/anki-decks-apkg/a_meta_deck_for_programming_and_computer_science.apkg`)
03. JavaScript/TypeScript core: runtime model, event loop, async, modules, types, standard library, common pitfalls
    Decks: Combined Anki deck: `03 JavaScript/TypeScript Core` (sources: [JavaScript fundamentals](https://ankiweb.net/shared/info/1467076527) — `~/Desktop/anki-decks-apkg/JavaScript_fundamentals.apkg`; [Eloquent JavaScript](https://ankiweb.net/shared/info/1280841250) — `~/Desktop/anki-decks-apkg/Eloquent_JavaScript.apkg`; [Typescript](https://ankiweb.net/shared/info/944729936) — `~/Desktop/anki-decks-apkg/Typescript.apkg`)
04. Python core: data model, iteration, comprehensions, functions/classes, packaging basics, standard library
    Decks: Combined Anki deck: `04 Python Core` (sources: [Python Anki Cards](https://ankiweb.net/shared/info/1474795388) — `~/Desktop/anki-decks-apkg/Python_Anki_Cards.apkg`; meta-deck Programming::Python)
05. Tooling basics: CLI, git, dependency management, build/run/test cycles, environments
    Decks: Combined Anki deck: `05 Tooling Basics` (sources: [Git fundamentals](https://ankiweb.net/shared/info/1891426471) — `~/Desktop/anki-decks-apkg/Git_fundamentals.apkg`; meta-deck Programming::Command Line, Programming::linux; [Bash fundamentals](https://ankiweb.net/shared/info/382357513) — pending download; [LPI Linux Essential](https://ankiweb.net/shared/info/459654739) — pending download)
06. Discrete math and logic: sets, relations, boolean logic, induction, combinatorics
    Decks: Combined Anki deck: `06 Discrete Math + Logic` (sources: meta-deck Programming::Math_vocabulary, Programming::Math in Code; [DISCRETE MATH | AMIR](https://ankiweb.net/shared/info/2020752249) — pending download; [Logic Gates Improved](https://ankiweb.net/shared/info/1912549694) — pending download)
07. Data structures: arrays, lists, stacks/queues, hash maps, trees, graphs, tries, heaps, bloom filters
    Decks: [Data Structures & Algorithms (DSA) - FAANG Prep](https://ankiweb.net/shared/info/1941530701) — pending download; [Data Structures & Algorithms](https://ankiweb.net/shared/info/1521919915) — pending download
08. Algorithms: sorting/searching, traversal, DP, greedy, graph algorithms, hashing, string algorithms
    Decks: Combined Anki deck: `08 Algorithms` (sources: meta-deck Programming::Algorithms; [MIT 6.006 Intro to Algorithms](https://ankiweb.net/shared/info/1198757921) — pending download)
09. Complexity and performance: Big-O, time/space tradeoffs, amortized analysis, caching, memory locality
10. Testing and debugging: unit/integration, property testing, observability basics, failure modes

## Core Systems (shared infrastructure)
11. Operating systems: processes/threads, scheduling, memory management, filesystems, syscalls, concurrency primitives
    Decks: [Operating System Concepts](https://ankiweb.net/shared/info/1394749108) — pending download
12. Networking fundamentals: OSI/TCP/IP, DNS, HTTP/HTTPS, sockets, latency/throughput, load balancers, CDNs
    Decks: [Computer Networking (A Top-Down Approach)](https://ankiweb.net/shared/info/1867834795) — pending download; [TCP/IP Ports and Protocols](https://ankiweb.net/shared/info/2135537724) — pending download
13. Web protocols: HTTP semantics, caching headers, TLS, cookies/sessions, CORS, auth basics
    Decks: Custom deck: `custom_deck_02_web_protocols.csv`, `custom_deck_02_web_protocols_cloze.csv`.
14. Databases: relational model, indexes, query plans, transactions/ACID, isolation levels, NoSQL basics
    Decks: Combined Anki deck: `14 Databases` (sources: meta-deck Programming::Databases, Programming::Databases::SQL; [Ultimate SQL](https://ankiweb.net/shared/info/53827622) — pending download)
15. Distributed systems: consistency, replication, CAP, queues/streams, caching layers, fault tolerance
    Decks: [Designing Data Intensive Applications](https://ankiweb.net/shared/info/2050240694) — pending download; [Computer Systems ETH HS 2022 - Distributed Systems](https://ankiweb.net/shared/info/1132746727) — pending download
16. Cloud and containers: virtualization, containers, orchestration basics, serverless, cost/perf tradeoffs
    Decks: No high-quality community deck found (candidate search unsuccessful).
17. Security + crypto basics: authn/authz, hashing, symmetric/asymmetric crypto, TLS, common vulns
    Decks: [Cyber Security Fundamentals](https://ankiweb.net/shared/info/1389326137) — pending download; [Intro to Cryptography](https://ankiweb.net/shared/info/481413336) — pending download
18. Systems design patterns: scaling, sharding, backpressure, rate limits, idempotency
    Decks: [System design (Algo expert, GTSI, system primer)](https://ankiweb.net/shared/info/1267325437) — pending download
19. Observability + reliability: logging, metrics, tracing, SLOs/SLIs, incident response

## CS Depth Extensions (optional but high leverage)
71. Computer architecture: CPU pipeline, caches, memory hierarchy, instruction sets, performance counters
    Decks: No high-quality community deck found (candidate search unsuccessful).
72. Programming languages + compilers: parsing, ASTs, type systems, interpreters, garbage collection
    Decks: No high-quality community deck found (candidate search unsuccessful).
73. Algorithms 201: correctness proofs, NP-completeness, randomized algorithms, advanced graph algorithms
    Decks: No high-quality community deck found (candidate search unsuccessful).
74. Probability + stats core: expectation, variance, distributions, CLT, Markov chains
    Decks: No high-quality community deck found (candidate search unsuccessful).
75. Systems performance: profiling, cache locality, contention, scalability limits
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Web Development Track
20. Web dev 101: browser model, DOM, HTML/CSS, HTTP, REST/GraphQL, client/server architecture
    Decks: Combined Anki deck: `20 Web Dev 101` (sources: [Web development](https://ankiweb.net/shared/info/1934098573) — pending download; [HTML and CSS](https://ankiweb.net/shared/info/712210246) — pending download)
21. Web dev 201: framework fundamentals, state management, bundling, performance, accessibility
22. Backend web 101: routing, middleware, auth, sessions, file uploads, API design
    Decks: [NodeJS Javascript](https://ankiweb.net/shared/info/1471627040) — pending download
23. Backend web 201: caching, queues, background jobs, pagination, search integration
    Decks: Custom deck: `custom_deck_04_backend_web_201.csv`, `custom_deck_04_backend_web_201_cloze.csv`.
24. Web security: OWASP, XSS/CSRF, injection, SSRF, secrets handling
    Decks: [OWASP Top 10 Security Vulnerabilities](https://ankiweb.net/shared/info/1760020495) — pending download

## Automation Track
25. Automation 101: scripting patterns, cron, simple workflows, CLI tooling
    Decks: [(Python) Automate the boring stuff](https://ankiweb.net/shared/info/2142501408) — pending download
26. Automation 201: API integrations, webhooks, idempotent jobs, retries
    Decks: Custom deck: `custom_deck_03_automation_201.csv`, `custom_deck_03_automation_201_cloze.csv`.
27. Automation 301: event-driven systems, workflow engines, reliability patterns

## Search Track
28. Search 101: inverted index, tokenization, stemming, basic ranking concepts
    Decks: No high-quality community deck found (candidate search unsuccessful). Custom decks: `custom_deck_01_search_ir_foundations.csv`, `custom_deck_01_search_ir_foundations_cloze.csv`.
29. Search 201: BM25, relevance metrics, evaluation, query understanding
    Decks: No high-quality community deck found (candidate search unsuccessful).
30. Search 301: semantic search, vector indexes, ANN, hybrid retrieval
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Web Scraping Track
31. Web scraping 101: HTTP clients, parsing, robots/ethics, rate limits
    Decks: Custom deck: `custom_deck_05_web_scraping_101.csv`, `custom_deck_05_web_scraping_101_cloze.csv`.
32. Web scraping 201: headless browsers, anti-bot mitigation, data quality
    Decks: No high-quality community deck found (candidate search unsuccessful).
33. Web scraping 301: distributed crawlers, scheduling, storage pipelines
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Content Distribution Track
34. Content distribution 101: CDNs, edge caching, cache invalidation
    Decks: Custom deck: `custom_deck_08_content_distribution_101.csv`, `custom_deck_08_content_distribution_101_cloze.csv`.
35. Content distribution 201: media pipelines, streaming basics, encoding
    Decks: No high-quality community deck found (candidate search unsuccessful).
36. Content distribution 301: personalization, AB testing, analytics feedback loops
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Social + Large-Scale Platforms Track
37. Social platforms 101: graph models, feeds, notifications, growth loops
    Decks: No high-quality community deck found (candidate search unsuccessful).
38. Social platforms 201: ranking, moderation, safety, spam/abuse detection
    Decks: No high-quality community deck found (candidate search unsuccessful).
39. Social platforms 301: scale patterns, partitioning, experimentation
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Data + ML + LLM Track
40. Probability and stats for ML: distributions, Bayes, hypothesis testing
    Decks: [STAT0003: Further Probability and Statistics](https://ankiweb.net/shared/info/734548613) — pending download
41. Linear algebra for ML: vectors, matrices, eigen basics, geometry
    Decks: [Linear Algebra S1](https://ankiweb.net/shared/info/591260962) — pending download
42. ML foundations: supervised/unsupervised, bias/variance, evaluation
    Decks: Combined Anki deck: `42 ML Foundations` (sources: meta-deck Programming::Machine Learning; [Machine Learning AAIC Anki](https://ankiweb.net/shared/info/611022655) — pending download)
43. NLP basics: tokenization, embeddings, sequence models
    Decks: No high-quality community deck found (candidate search unsuccessful).
44. LLMs 101: transformers, context windows, prompting
    Decks: No high-quality community deck found (candidate search unsuccessful).
45. LLMs 201: RAG, fine-tuning, evaluation, alignment basics
    Decks: No high-quality community deck found (candidate search unsuccessful).
46. ML systems: pipelines, feature stores, monitoring, drift
47. Recommenders: collaborative filtering, content-based, ranking
    Decks: No high-quality community deck found (candidate search unsuccessful).
48. Experimentation: A/B tests, power analysis, sequential testing
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Payments Track
49. Payments 101: card rails, ACH, auth/capture, chargebacks
    Decks: Custom deck: `custom_deck_06_payments_101.csv`, `custom_deck_06_payments_101_cloze.csv`.
50. Payments 201: fraud, risk scoring, compliance (PCI), disputes
    Decks: No high-quality community deck found (candidate search unsuccessful).
51. Billing/subscriptions: invoicing, proration, dunning, taxes
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Mail + Messaging Track
52. Email 101: SMTP, deliverability, SPF/DKIM/DMARC
    Decks: Custom deck: `custom_deck_07_messaging_email_101.csv`, `custom_deck_07_messaging_email_101_cloze.csv`.
53. Messaging 101: queues, pub/sub, fanout patterns
    Decks: Custom deck: `custom_deck_07_messaging_email_101.csv`, `custom_deck_07_messaging_email_101_cloze.csv`.
54. Real-time comms: WebSockets, push notifications, presence
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Mobile iOS Track
55. iOS 101: Swift basics, UIKit/SwiftUI, app lifecycle
    Decks: No high-quality community deck found (candidate search unsuccessful).
56. iOS 201: networking, persistence, performance, background tasks
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Game Dev Track
57. Game dev 101: game loop, physics basics, rendering pipeline
    Decks: No high-quality community deck found (candidate search unsuccessful).
58. Game dev 201: engines, assets, networking, multiplayer
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Crypto Track
59. Crypto 101: hashing, signatures, wallets, key management
    Decks: [Intro to Cryptography](https://ankiweb.net/shared/info/481413336) — pending download
60. Blockchain 101: consensus, smart contracts, gas, tooling
    Decks: No high-quality community deck found (candidate search unsuccessful).
61. Crypto 201: security pitfalls, scaling, DeFi primitives
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Trading + HFT Track
62. Markets 101: order types, exchanges, liquidity, market data
    Decks: No high-quality community deck found (candidate search unsuccessful).
63. Trading systems 101: backtesting, execution, slippage
    Decks: No high-quality community deck found (candidate search unsuccessful).
64. Quant basics: time series, stats, signal processing
    Decks: No high-quality community deck found (candidate search unsuccessful).
65. Risk management: VaR, drawdowns, position sizing
    Decks: No high-quality community deck found (candidate search unsuccessful).
66. Market microstructure: order book dynamics, latency effects
    Decks: No high-quality community deck found (candidate search unsuccessful).
67. HFT systems: low-latency networking, hardware basics, colocation
    Decks: No high-quality community deck found (candidate search unsuccessful).

## Capstone Integration (optional, later)
68. Build a full-stack system: frontend + backend + database + search
69. Build an automation product: integrations + workflows + reliability
70. Build a search-backed product: ingestion + indexing + ranking + eval

## External/Optional (not in core plan)
- `99 External - N&T`: product-specific deck kept for reference.
- `99 Optional - Rust`: Rust language deck if you want to branch later.
