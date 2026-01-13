# Anki Deck Production Plan (Learning Plan Spec)

## Purpose
Define the method to produce final Anki decks from the learning plan docs with manual review and no slop.

## Scope
All topics listed in `learning-plan/anki-cs-map.md`.

## Sources of Truth
- `learning-plan/*.md` for card content
- `learning-plan/anki-cs-map.md` for the topic list and card counts

If there is any mismatch between a deck and a topic doc, the doc wins and the deck must be regenerated.

## Output Format (Phase 1)
- One deck file per topic (tab-separated; saved as `.csv` to match existing repo conventions and scripts).
- File location: `decks/`, one file per topic.
- Columns: `Front<TAB>Back<TAB>tags` (tags optional).
- One card per line, no header row.

## Quality Bar (Manual Doc Audit)
- Each card is atomic: one concept per card.
- Front prompts recall, not recognition.
- Back includes definition plus short explanation and example when useful.
- Sequenced for prerequisites (no forward references to later topics).
- Clear boundaries: in-scope vs out-of-scope content is explicit.

## Workflow (Phase 1: Docs + CSV)
1) Doc audit per topic
   - Coverage and sequencing are correct
   - Clarity, examples, and accuracy are checked
   - Card count is in the 50-100 range
   - Update the doc directly
2) Generate deck file from the audited doc
   - Preserve ordering from the doc
   - Keep formatting clean and import-ready
3) Pre-import QA
   - Count check: doc cards == deck cards
   - No empty fronts or backs
   - No accidental multi-line fields
   - Tabs are real tabs (not the literal characters `\\t`)

## Commands
- Generate decks: `python3 generate_learning_plan_decks.py`
- Pre-import QA: `python3 verify_learning_plan_decks.py`

## Workflow (Phase 2: Anki QA)
- Import into Anki
- Manual QA pass in Anki
- Fix in doc first, regenerate deck, re-import

## Acceptance Criteria
- Phase 1: Every topic in `learning-plan/anki-cs-map.md` has an audited topic doc and a generated deck file in `decks/`, and pre-import QA passes.
- Phase 2 (later): Decks are imported and QA'd in Anki, then topics are marked Complete.

## Status Definitions
- Not Started
- Doc Audit
- CSV Built
- Pre-Import QA
- Anki QA
- Complete

## Checklist
| Topic | File | Cards | Doc Audit | CSV Built | Pre-Import QA | Anki QA | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |

| 01 Computing Mental Models | 01-computing-mental-models.md | 82 | Doc Audit | CSV Built | Pre-Import QA | Not Started | Minor accuracy/clarity fixes applied. |
| 02 Programming Fundamentals | 02-programming-fundamentals.md | 67 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 03 JavaScript and TypeScript Core | 03-javascript-typescript-core.md | 73 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 04 Python Core | 04-python-core.md | 68 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 05 Tooling Basics | 05-tooling-basics.md | 65 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 06 Discrete Math and Logic | 06-discrete-math-logic.md | 64 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 07 Data Structures | 07-data-structures.md | 62 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 08 Algorithms | 08-algorithms.md | 62 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 09 Complexity and Performance | 09-complexity-performance.md | 57 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 10 Testing and Debugging | 10-testing-debugging.md | 57 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 11 Operating Systems | 11-operating-systems.md | 63 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 12 Networking Fundamentals | 12-networking-fundamentals.md | 60 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 13 Web Protocols | 13-web-protocols.md | 59 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 14 Databases | 14-databases.md | 66 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 15 Distributed Systems | 15-distributed-systems.md | 60 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 16 Cloud and Containers | 16-cloud-containers.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 17 Security and Crypto Basics | 17-security-crypto-basics.md | 63 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 18 Systems Design Patterns | 18-systems-design-patterns.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 19 Observability and Reliability | 19-observability-reliability.md | 56 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 20 Web Dev 101 | 20-web-dev-101.md | 58 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 21 Web Dev 201 | 21-web-dev-201.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 22 Backend Web 101 | 22-backend-web-101.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 23 Backend Web 201 | 23-backend-web-201.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 24 Web Security | 24-web-security.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 25 Automation 101 | 25-automation-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 26 Automation 201 | 26-automation-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 27 Automation 301 | 27-automation-301.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 28 Search 101 | 28-search-101.md | 55 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 29 Search 201 | 29-search-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 30 Search 301 | 30-search-301.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 31 Web Scraping 101 | 31-web-scraping-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 32 Web Scraping 201 | 32-web-scraping-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 33 Web Scraping 301 | 33-web-scraping-301.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 34 Content Distribution 101 | 34-content-distribution-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 35 Content Distribution 201 | 35-content-distribution-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 36 Content Distribution 301 | 36-content-distribution-301.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 37 Social Platforms 101 | 37-social-platforms-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 38 Social Platforms 201 | 38-social-platforms-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 39 Social Platforms 301 | 39-social-platforms-301.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 40 Probability and Stats for ML | 40-probability-stats-ml.md | 55 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 41 Linear Algebra for ML | 41-linear-algebra-ml.md | 55 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 42 ML Foundations | 42-ml-foundations.md | 57 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 43 NLP Basics | 43-nlp-basics.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 44 LLMs 101 | 44-llms-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 45 LLMs 201 | 45-llms-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 46 ML Systems | 46-ml-systems.md | 52 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 47 Recommenders | 47-recommenders.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 48 Experimentation | 48-experimentation.md | 51 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 49 Payments 101 | 49-payments-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 50 Payments 201 | 50-payments-201.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 51 Billing and Subscriptions | 51-billing-subscriptions.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 52 Email 101 | 52-email-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 53 Messaging 101 | 53-messaging-101.md | 50 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 54 Real-Time Comms | 54-real-time-comms.md | 67 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 55 iOS 101 | 55-ios-101.md | 67 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 56 iOS 201 | 56-ios-201.md | 63 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 57 Game Dev 101 | 57-game-dev-101.md | 71 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 58 Game Dev 201 | 58-game-dev-201.md | 69 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 59 Crypto 101 | 59-crypto-101.md | 64 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 60 Blockchain 101 | 60-blockchain-101.md | 66 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 61 Crypto 201 | 61-crypto-201.md | 63 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 62 Markets 101 | 62-markets-101.md | 71 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 63 Trading Systems 101 | 63-trading-systems-101.md | 65 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 64 Quant Basics | 64-quant-basics.md | 68 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 65 Risk Management | 65-risk-management.md | 67 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 66 Market Microstructure | 66-market-microstructure.md | 68 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 67 HFT Systems | 67-hft-systems.md | 68 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 68 Capstone: Full-Stack System | 68-capstone-full-stack-system.md | 67 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 69 Capstone: Automation Product | 69-capstone-automation-product.md | 66 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 70 Capstone: Search-Backed Product | 70-capstone-search-backed-product.md | 69 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 71 Computer Architecture | 71-computer-architecture.md | 61 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 72 Programming Languages + Compilers | 72-programming-languages-compilers.md | 61 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 73 Algorithms 201 | 73-algorithms-201.md | 65 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 74 Probability + Stats Core | 74-probability-stats-core.md | 69 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 75 Systems Performance | 75-systems-performance.md | 69 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 99 External: News + Trending | 99-external-nt.md | 78 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
| 99 Optional: Rust | 99-optional-rust.md | 78 | Doc Audit | CSV Built | Pre-Import QA | Not Started | |
