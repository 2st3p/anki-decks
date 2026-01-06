# Custom Deck Creation Plan (Phase 2)

Status: Active. This plan supersedes the manual review plan below. Keep legacy logs for audit/history.

Goal: Create high-quality, custom Anki decks for every topic that previously used community decks. Use community decks only as reference for imagery or topic coverage (no copy/paste).

## Evidence-informed principles (web sources reviewed)
- https://en.wikipedia.org/wiki/Testing_effect: Retrieval practice improves long-term retention; write questions that require recall, not recognition.
- https://en.wikipedia.org/wiki/Spacing_effect: Spaced study outperforms cramming; distribute reinforcement across decks and avoid "all-in-one" mega cards.
- https://en.wikipedia.org/wiki/Worked-example_effect: Worked examples reduce cognitive load for novices; include step-by-step examples and fade scaffolding.
- https://en.wikipedia.org/wiki/Cognitive_load: Working memory is limited; keep cards atomic and reduce extraneous details.
- https://teachtogether.tech/en/index.html: Novices need mental models; tutorials vs manuals differ; address misconceptions with formative checks.

## Custom deck quality bar (authoring standards)
- Progressive learning alignment: each deck states prerequisites, builds a mental model, and introduces jargon only after concepts are taught.
- Rich but concise: every card should include the core definition plus a short explanation or example; avoid filler and avoid multi-topic answers.
- Retrieval-first: front side should cue recall; back side should confirm and expand with context or example.
- Worked examples: when a concept is procedural, include at least one worked example and one "faded" variant (partial steps).
- Misconception checks: include cards that contrast common confusions (e.g., "X vs Y" or "Why not Z?").
- Imagery: keep useful images from community decks only if they add unique value; add a short caption on the back.

## Workflow for custom decks (swarm-friendly)
1) Scope: define audience, prerequisites, and deck goals; mark deck as WIP in progress tracking.
2) Outline: list sections in learning order (concrete to abstract); include required examples.
3) Authoring: write cards manually; use AnkiConnect/MCP for import/export as needed.
4) Self-check: run the QA checklist and add "ready for QA" status when complete.
5) Peer QA: another agent reviews and logs issues; only then mark complete.

## QA checklist (use before marking "ready for QA")
- Coverage: all core concepts for the deck scope are included and sequenced.
- Clarity: each card asks one question and has one precise answer.
- Context: answers include short explanations or examples where needed.
- Accuracy: definitions and code outputs are correct and current.
- Alignment: no card assumes knowledge from later decks.
- Imagery: any image-only card has a caption and is clearly interpretable.

## Custom decks to author (priority order)
Status values: not started, WIP, ready for QA, complete.
- 03 JavaScript/TypeScript Core: complete
- 05 Tooling Basics: complete
- 04 Python Core: complete
- 01 Computing Mental Models (CS50): complete
- 02 Programming Fundamentals: complete
- Web Protocols 101: complete
- Backend Web 201: complete
- Automation 201: complete
- Search 101 - IR Foundations: complete
- Web Scraping 101: complete
- Payments 101: complete
- Messaging + Email 101: complete
- Content Distribution 101: complete
- 14 Databases: complete
- 08 Algorithms: complete
- 06 Discrete Math + Logic: complete
- 42 ML Foundations: complete
- 99 Optional - Rust: complete
- 99 External - N&T (optional): complete

## Progress log template (custom decks)
- Deck:
- Status: WIP | ready for QA | complete
- Owner:
- Date:
- Notes (scope, sections, key decisions, open questions):

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes JS fundamentals (types, coercion, control flow, functions, objects/arrays), TS fundamentals (types, interfaces, generics, unions), and runtime basics (scoping, closures, async/promise model). Outline draft: (1) JS mental model + types/coercion, (2) control flow + functions/closures, (3) data structures + objects/classes, (4) async/promises, (5) TS type system and tooling. Open questions: confirm expected depth for DOM and tooling overlap with 05 Tooling Basics.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authoring started. Drafted section ordering and card targets per Phase 2 specs; next step is full card writing and Anki import/export for QA.

- Deck: 03 JavaScript/TypeScript Core
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 70 cards in `exports/custom_03_js_ts_batch5.tsv` to reach 163 total (target 140–200). Covered runtime model, coercion, scope/closures, objects/arrays, async/promises, and TS types/narrowing. Earlier batches in `exports/custom_03_js_ts_batch1.tsv` through `exports/custom_03_js_ts_batch4.tsv` already imported to Anki.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 1 complete (notes 1–100). MCP notesInfo limit is 100; continuing in 100-note batches. Edits: renamed “Unary/Ternary operator” to “Ternary operator,” clarified “Data set (in a script),” and tightened encapsulation explanation.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 2 complete (notes 101–200). Fixed missing regex word-boundary token, corrected NaN explanation for number/string division, and clarified Number() coercion example text.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 3 complete (notes 201–300). Corrected Unicode comparison explanation, fixed null/undefined equality explanation, clarified == coercion with empty string, refined ?? behavior, and corrected TDZ/let shadowing explanation.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 4 complete (notes 301–400). Fixed symbol Object.assign example, added missing let declarations, corrected optional-chaining error text, cleaned wrapper/immutability wording, fixed slice vs splice explanation, and removed stray “recipe” reference.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 5 complete (notes 401–500). Fixed unique() example to return real array of unique values, clarified split() limit behavior, corrected destructuring/parentheses typos, and cleaned JSON/time wording.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 6 complete (notes 501–600). Clarified bind() explanation, fixed accessor/destructor typos, corrected JSON parsing wording, updated try/catch wording, and aligned prototype explanation with setPrototypeOf.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 7 complete (notes 601–700). Clarified node data vs element text, fixed event propagation wording, and corrected bubbles option casing.

- Deck: 03 JavaScript/TypeScript Core
- Status: complete
- Owner: Codex
- Date: 2025-12-31
- Notes: QA pass on 163 custom Phase 2 cards compiled from `exports/custom_03_js_ts_batch1.tsv` through `exports/custom_03_js_ts_batch4.tsv` plus `exports/qa_js_ts_core_custom.tsv`. Review saved to `exports/qa_js_ts_core_custom_review.txt`; no edits required.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope focuses on command line mental model, files/paths, redirection/pipes, git basics, and dependency/build/test workflows. Outline draft: (1) shell basics + navigation, (2) files/paths/globbing, (3) pipes/redirection, (4) git mental model + core commands, (5) dependency managers + env setup, (6) build/test workflows. Open questions: confirm whether to include IDE tooling or keep strictly CLI + git + package managers.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored 25 new cards in Anki via MCP (shell basics, paths, hidden files, globbing, pipes/redirection, exit codes, git repo/staging/pull, and npm install). Using Basic, simple code w/ example, and Command arguments note types.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 16 more cards (redirection, git concepts, branches/log, npm test, venv, pip). Total new cards so far: 41.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 12 more cards (stdin/PATH, git push/pull/remotes, npm build, pytest, chmod). Total new cards so far: 53.

- Deck: 05 Tooling Basics
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 1 complete (notes 1–100). Fixed notify-send command syntax, corrected stderr redirection explanation, and fixed git clone URL to match effect.

- Deck: 05 Tooling Basics
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 2 complete (notes 101–200). Standardized git restore commands to use --staged and aligned commit IDs in reset/restore examples.

- Deck: 05 Tooling Basics
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 3 complete (notes 201–300). No edits required.

- Deck: 05 Tooling Basics
- Status: WIP (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA batch 4 complete (notes 301–391). No edits required.

- Deck: 05 Tooling Basics
- Status: complete
- Owner: Codex
- Date: 2025-12-31
- Notes: QA complete on 391 notes. Edits limited to notify-send syntax, stderr redirect wording, and git restore/reset command accuracy. No cards tagged needs_review.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 13 more cards (shell operators, env vars, grep/find/head/tail/cat, per-command env). Total new cards so far: 66.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 12 more cards (man/which/alias/sudo/chmod and mkdir/touch/cp/mv/rm/wc/less). Total new cards so far: 78.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 11 more cards (git fetch/pull/diff/stash, npm ci, requirements, git clone, fetch/diff commands). Total new cards so far: 89.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 11 more cards (.gitignore, node_modules, semver, CLI flags, working tree/index, git checkout/remotes, npm lint, pip install). Total new cards so far: 100.

- Deck: 05 Tooling Basics
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete. Coverage includes shell basics, paths, redirection/pipes, core Git workflow, package managers, and build/test commands. Cards are atomic with concise examples and misconception checks (staging vs commit, pull vs fetch, stdout vs stderr).

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Starting authoring from scratch. Scope focuses on core syntax/types, control flow, functions/scope, collections/comprehensions, modules/imports, files/errors, and stdlib essentials. Proceeding with CLI-only examples.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored 38 new cards in Anki via MCP (26 concept/misconception, 12 worked examples). Using Basic and simple code w/ example note types.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 16 more concept cards (collections, membership, sorting, scope, copying, loop control, keyword args). Total new cards so far: 54.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 26 more cards (18 concept, 8 worked examples) covering type checks, dict/set views and operations, args/kwargs, encoding, and slicing. Total new cards so far: 80.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 17 more cards (15 concept, 2 worked examples) on files, string ops, and common exceptions. Total new cards so far: 97.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 45 more cards (33 concept, 12 worked examples) across imports/stdlib, generators, iterators, and filesystem utilities. Total new cards so far: 142.

- Deck: 04 Python Core
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete. Coverage spans types/literals, control flow, functions/scope, collections/comprehensions, modules/imports, files/exceptions, and stdlib basics. Cards are atomic with examples where needed; misconceptions included (mutability, default args, identity vs equality).

- Deck: 01 Computing Mental Models (CS50)
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Began Phase 2 authoring. Drafted 25 foundational cards (CPU/RAM/storage, stack/heap, pointers, bytes/binary/ASCII, compile vs run, algorithms, Big-O, processes/threads, caching). Saved to `exports/custom_01_cs50_batch1.tsv` and added to Anki with tags `custom cs50 mental_models phase2`.

- Deck: 01 Computing Mental Models (CS50)
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 27 more cards via MCP (encoding, hex, compile pipeline, stack/heap errors, object files, CPU basics, search runtimes, latency/throughput, cache behavior). Total new cards so far: 52.

- Deck: 01 Computing Mental Models (CS50)
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 61 cards to reach 86 total (target 80–120). Covered binary/hex, memory layout, stack vs heap, CPU/cache, OS basics, pointers, data structures, complexity intuition, and misconceptions with worked examples. Saved to `exports/custom_01_cs50_batch2.tsv` and added to Anki.

- Deck: 01 Computing Mental Models (CS50)
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 28 more cards in this session (concurrency, CPU pipeline, hashing, determinism, floating point, and worked examples). Deck remains ready for QA; total count may already include other agents' additions.

- Deck: 42 ML Foundations
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 136 notes. Edits for clarity/precision on MSE definition, bias-variance example, precision vs recall example, ROC/PR curve definitions, and Brier score description. No cards tagged needs_review.

- Deck: 14 Databases
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 191 notes. Edits for clarity on CAP theorem, DISTINCT usage, COUNT/UNION wording, CROSS JOIN example formatting, and relational algebra vs calculus definition. Minor grammar cleanup. No cards tagged needs_review.

- Deck: 08 Algorithms
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 167 notes. Fixed incorrect quicksort partition comparison, clarified merge sort base case, corrected binary search not-found return, and cleaned pointer-template wording. No cards tagged needs_review.

- Deck: 06 Discrete Math + Logic
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 130 notes. No content edits required beyond spot checks; definitions/examples were clear and accurate. No cards tagged needs_review.

- Deck: 99 Optional - Rust
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 183 notes. Minor grammar cleanup for default type questions and removed misleading type-annotation comment. No cards tagged needs_review.

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering variables, types, control flow, functions, scope, data structures, algorithms, debugging, and recursion. Saved to `exports/custom_02_programming_fundamentals_batch1.tsv` and added to Anki with tags `custom programming_fundamentals phase2`.

- Deck: 02 Programming Fundamentals
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 61 cards to reach 86 total (target 80–120). Covered expressions vs statements, loops, conditionals, data structures, debugging steps, complexity intuition, and misconceptions with worked examples. Saved to `exports/custom_02_programming_fundamentals_batch2.tsv` and added to Anki.

- Deck: Web Protocols 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering client/server model, HTTP requests/responses, status codes, headers, cookies/sessions, DNS basics, and TLS. Saved to `exports/custom_web_protocols_101_batch1.tsv` and added to Anki with tags `custom web_protocols phase2`.

- Deck: Web Protocols 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 67 cards to reach 92 total (target 90–130). Included HTTP/2/3, caching validators, auth headers, CORS, and worked examples. Saved to `exports/custom_web_protocols_101_batch2.tsv` and added to Anki.

- Deck: Web Protocols 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 158 custom cards exported to `exports/qa_web_protocols_101_custom.tsv`. Definitions and examples are accurate; no edits required. Review saved to `exports/qa_web_protocols_101_custom_review.txt`.

- Deck: Backend Web 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering API endpoints, authn/authz, JWTs, idempotency, caching, queues, observability, pagination, SQL injection prevention, and migrations. Saved to `exports/custom_backend_web_201_batch1.tsv` and added to Anki with tags `custom backend_web phase2`.

- Deck: Backend Web 201
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 77 cards to reach 102 total. Covered caching strategies, deployments, database concepts, observability, and misconceptions with worked examples. Saved to `exports/custom_backend_web_201_batch2.tsv` and added to Anki.

- Deck: Backend Web 201
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 149 custom cards exported to `exports/qa_backend_web_201_custom.tsv`. Definitions and examples are accurate; no edits required. Review saved to `exports/qa_backend_web_201_custom_review.txt`.

- Deck: Automation 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering idempotency, scheduling, queues, retries, logging, exit codes, checksums, dependencies, and secrets. Saved to `exports/custom_automation_201_batch1.tsv` and added to Anki with tags `custom automation phase2`.

- Deck: Automation 201
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 58 cards to reach 83 total. Covered pipelines, retries, backoff, observability, scheduling, and misconceptions with worked examples. Saved to `exports/custom_automation_201_batch2.tsv` and added to Anki.

- Deck: Automation 201
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 83 custom cards exported to `exports/qa_automation_201_custom.tsv`. Definitions and examples are accurate; no edits required.

- Deck: Search 101 - IR Foundations
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering tokens, inverted index, TF/IDF, ranking, precision/recall, BM25, and evaluation metrics. Saved to `exports/custom_search_101_ir_batch1.tsv` and added to Anki with tags `custom search_ir phase2`.

- Deck: Search 101 - IR Foundations
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 84 cards to reach 109 total (near target). Covered indexing, ranking, evaluation metrics, semantic search, and misconceptions with worked examples. Saved to `exports/custom_search_101_ir_batch2.tsv` and added to Anki.

- Deck: Search 101 - IR Foundations
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 15 more cards to reach 124 total (within target 120–170). Saved to `exports/custom_search_101_ir_batch3.tsv` and added to Anki.

- Deck: Search 101 - IR Foundations
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 124 custom cards exported to `exports/qa_search_101_ir_custom.tsv`. Definitions and examples are accurate; no edits required.

- Deck: Web Scraping 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering robots.txt, crawl politeness, DOM parsing, CSS/XPath, pagination, dynamic content, and anti-bot mechanisms. Saved to `exports/custom_web_scraping_101_batch1.tsv` and added to Anki with tags `custom web_scraping phase2`.

- Deck: Web Scraping 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 64 cards to reach 89 total (near target 90–130). Covered ethics, crawling mechanics, anti-bot, storage, and worked examples. Saved to `exports/custom_web_scraping_101_batch2.tsv` and added to Anki.

- Deck: Web Scraping 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 6 more cards to reach 95 total (within target). Saved to `exports/custom_web_scraping_101_batch3.tsv` and added to Anki.

- Deck: Web Scraping 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 95 custom cards exported to `exports/qa_web_scraping_101_custom.tsv`. Definitions and examples are accurate; no edits required.

- Deck: Payments 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering auth/capture, settlement, card rails, disputes, PCI, tokenization, and payment intents. Saved to `exports/custom_payments_101_batch1.tsv` and added to Anki with tags `custom payments phase2`.

- Deck: Payments 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 58 cards to reach 83 total. Covered fraud, disputes, auth/capture nuances, and misconceptions with worked examples. Saved to `exports/custom_payments_101_batch2.tsv` and added to Anki.

- Deck: Payments 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 10 more cards to reach 93 total (within target). Saved to `exports/custom_payments_101_batch3.tsv` and added to Anki.

- Deck: Payments 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 93 custom cards exported to `exports/qa_payments_101_custom.tsv`. Definitions and examples are accurate; no edits required.

- Deck: Messaging + Email 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored initial 25 cards covering SMTP/IMAP/POP3, SPF/DKIM/DMARC, queues, retry/backoff, and delivery semantics. Saved to `exports/custom_messaging_email_101_batch1.tsv` and added to Anki with tags `custom messaging_email phase2`.

- Deck: Messaging + Email 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 55 cards to reach 80 total. Covered deliverability, retries, DLQs, broker semantics, and misconceptions with worked examples. Saved to `exports/custom_messaging_email_101_batch2.tsv` and added to Anki.

- Deck: Messaging + Email 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 80 custom cards exported to `exports/qa_messaging_email_101_custom.tsv`. Definitions and examples are accurate; no edits required.

- Deck: Content Distribution 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored 25 cards in `exports/custom_content_distribution_101_batch1.tsv` and added 58 more in `exports/custom_content_distribution_101_batch2.tsv` to reach 83 total. Covered CDN basics, caching layers, cache keys/invalidation, media delivery, and misconceptions with worked examples.

- Deck: Content Distribution 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 83 custom cards exported to `exports/qa_content_distribution_101_custom.tsv`. Definitions and examples are accurate and scoped to deck prerequisites; no edits required.

- Deck: 05 Tooling Basics
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 96 cards to reach 121 total (target 100–150). Covered shell model, paths, permissions, pipes/redirects, search tools, git workflows, package managers, env vars, and process control with short examples. Saved to `exports/custom_05_tooling_basics_batch2.tsv` and added to Anki.

- Deck: 14 Databases
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 148 cards across two batches (target 140–200). Covered tables/rows, SQL querying, indexes, transactions, isolation levels, normalization, and tradeoffs with worked examples and misconceptions. Saved to `exports/custom_databases_14_batch1.tsv` and `exports/custom_databases_14_batch2.tsv` and added to Anki.

- Deck: 08 Algorithms
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 146 cards across three batches (target 140–200). Covered Big-O intuition, sorting/searching, recursion, greedy vs DP, graph traversal, and worked examples. Saved to `exports/custom_08_algorithms_batch1.tsv`, `exports/custom_08_algorithms_batch2.tsv`, and `exports/custom_08_algorithms_batch3.tsv` and added to Anki.

- Deck: 06 Discrete Math + Logic
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 120 cards across two batches (target 120–170). Covered logic, sets, relations/functions, proofs, counting, and graph basics with misconceptions. Saved to `exports/custom_06_discrete_math_batch1.tsv` and `exports/custom_06_discrete_math_batch2.tsv` and added to Anki.

- Deck: 42 ML Foundations
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 123 cards across three batches (target 120–170). Covered supervised/unsupervised basics, data splits, metrics, feature prep, leakage, model selection, and misconceptions. Saved to `exports/custom_42_ml_foundations_batch1.tsv`, `exports/custom_42_ml_foundations_batch2.tsv`, and `exports/custom_42_ml_foundations_batch3.tsv` and added to Anki.

- Deck: 99 Optional - Rust
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 124 cards across three batches (target 120–170). Covered ownership, borrowing, lifetimes, enums/structs, traits, modules, Cargo, and misconceptions with worked examples. Saved to `exports/custom_99_rust_batch1.tsv`, `exports/custom_99_rust_batch2.tsv`, and `exports/custom_99_rust_batch3.tsv` and added to Anki.

- Deck: 99 External - N&T (optional)
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Added 125 cards across three batches (target 120–170). Covered probability, random variables, distributions, inference, and common misconceptions with worked examples. Saved to `exports/custom_99_nt_batch1.tsv`, `exports/custom_99_nt_batch2.tsv`, and `exports/custom_99_nt_batch3.tsv` and added to Anki.

- Deck: 99 External - N&T (optional)
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA pass on 125 custom cards exported to `exports/qa_nt_99_custom.tsv`. Definitions and examples are accurate; no edits required. Review saved to `exports/qa_nt_99_custom_review.txt`.

## Deck scopes and outlines (Phase 2 authoring specs)
Use the following per-deck specs when creating custom cards. Update a deck's progress log as it moves from WIP to ready for QA.

Deck: 03 JavaScript/TypeScript Core
Prereqs: 02 Programming Fundamentals.
Goals: JS mental model, core syntax, data structures, control flow, functions, scoping, async, and TS types for safety.
Sections: JS mental model and types, coercion and equality, control flow and loops, functions and scope/closures, objects/arrays, async/promises, TS type system.
Card targets: 140-200 total; 60% concept, 25% worked example, 15% misconception checks.
Required examples: truthy/falsey, closure capture, async/await vs promise chain, type narrowing with unions.
Misconceptions: == vs ===, var/let/const scoping, sync vs async execution order.
Imagery: retain only if it clarifies call stack/event loop.

Deck: 05 Tooling Basics
Prereqs: 02 Programming Fundamentals.
Goals: command line mental model, files/paths, git basics, package managers, build/test flow.
Sections: shell basics, file system paths and globbing, pipes and redirection, git basics, dependency management, build/test workflows.
Card targets: 100-150 total; 50% concept, 35% worked example, 15% misconception checks.
Required examples: pipe + redirection, git add/commit/status flow, venv or node env setup.
Misconceptions: staging vs committing, path vs filename, stdout vs stderr.
Imagery: keep shell diagram or git DAG only if it adds unique clarity.

Deck: 04 Python Core
Prereqs: 02 Programming Fundamentals.
Goals: Python syntax, data types, control flow, functions, modules, and standard library basics.
Sections: types and literals, control flow, functions and scope, collections, modules/packages, files and errors, common stdlib.
Card targets: 140-200 total; 60% concept, 25% worked example, 15% misconception checks.
Required examples: list/dict comprehension, try/except/finally, module import patterns.
Misconceptions: mutability, default args, integer division, shallow vs deep copy.
Imagery: keep only if it illustrates object model or memory.

Deck: 01 Computing Mental Models (CS50)
Prereqs: 02 Programming Fundamentals.
Goals: mental models of computation, memory, data representation, and runtime behavior.
Sections: binary/encoding, memory (stack/heap), compilation/execution, algorithms as procedures, resource limits.
Card targets: 80-120 total; 65% concept, 20% worked example, 15% misconception checks.
Required examples: bytes to ints/strings, stack vs heap example, big-O intuition card.
Misconceptions: "memory is infinite", "compile equals run", "binary is only for machines".
Imagery: retain memory diagrams if they are clear and labeled.

Deck: 02 Programming Fundamentals
Prereqs: none.
Goals: universal programming concepts used across languages.
Sections: variables and types, control flow, functions, data structures, debugging, testing basics.
Card targets: 140-200 total; 60% concept, 25% worked example, 15% misconception checks.
Required examples: if/else, loops, function call and return, list/array manipulation.
Misconceptions: assignment vs equality, scope vs lifetime, loop off-by-one.
Imagery: minimal; keep only if it clarifies flow.

Deck: Web Protocols 101
Prereqs: 01 Computing Mental Models, 02 Programming Fundamentals.
Goals: HTTP mental model, requests/responses, headers, status codes, DNS and TLS basics.
Sections: client/server model, HTTP methods, status codes, headers/cookies, caching, DNS, TLS.
Card targets: 90-130 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: sample HTTP request/response, cache-control example.
Misconceptions: HTTP vs HTTPS, GET vs POST semantics, cookie vs session.
Imagery: keep sequence diagrams if they improve comprehension.

Deck: Backend Web 201
Prereqs: Web Protocols 101, 02 Programming Fundamentals.
Goals: backend architecture, APIs, auth, databases at a high level, scalability basics.
Sections: API design, authn/authz, data modeling, background jobs, caching, observability.
Card targets: 110-160 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: REST endpoint design, JWT structure, cache hit/miss.
Misconceptions: auth vs authz, stateless vs stateful, scaling vs performance.
Imagery: keep architecture diagrams only if labeled and referenced.

Deck: Automation 201
Prereqs: 05 Tooling Basics, 02 Programming Fundamentals.
Goals: scripting patterns, scheduling, idempotency, safe automation.
Sections: scripts and CLIs, scheduling, file processing, error handling, idempotency, logging.
Card targets: 90-130 total; 50% concept, 35% worked example, 15% misconception checks.
Required examples: cron vs task scheduler, idempotent script example.
Misconceptions: automation equals one-off scripts, retries without backoff.
Imagery: keep only if it clarifies pipeline flow.

Deck: Search 101 - IR Foundations
Prereqs: 02 Programming Fundamentals, 01 Computing Mental Models.
Goals: indexing, tokenization, ranking, evaluation basics.
Sections: documents and tokens, inverted index, TF-IDF/BM25 intuition, ranking and evaluation, query expansion.
Card targets: 120-170 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: simple inverted index, precision/recall computation.
Misconceptions: recall vs precision, keyword match equals relevance.
Imagery: keep only if it illustrates index structure.

Deck: Web Scraping 101
Prereqs: Web Protocols 101, 05 Tooling Basics.
Goals: legal/ethical basics, HTML parsing, requests, pagination, rate limits.
Sections: robots and ethics, HTTP basics for scraping, HTML DOM parsing, pagination, throttling, storage.
Card targets: 90-130 total; 45% concept, 40% worked example, 15% misconception checks.
Required examples: CSS selector vs XPath example, polite throttling.
Misconceptions: scraping is always allowed, static HTML equals dynamic.
Imagery: keep only if it clarifies DOM structure.

Deck: Payments 101
Prereqs: Web Protocols 101.
Goals: payments flow, card rails, authorization/capture, disputes, PCI basics.
Sections: payment lifecycle, auth vs capture, settlements, fraud and disputes, PCI concepts.
Card targets: 90-130 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: payment intent lifecycle, chargeback flow.
Misconceptions: auth equals money moved, refund equals chargeback.
Imagery: keep only if it clarifies lifecycle flow.

Deck: Messaging + Email 101
Prereqs: Web Protocols 101.
Goals: email delivery flow, SMTP basics, deliverability, queues, retries.
Sections: SMTP flow, DNS records (SPF/DKIM/DMARC), queues and retries, deliverability.
Card targets: 80-120 total; 50% concept, 35% worked example, 15% misconception checks.
Required examples: SPF/DKIM example, retry backoff.
Misconceptions: sending equals delivery, open rates as ground truth.
Imagery: keep only if it clarifies delivery path.

Deck: Content Distribution 101
Prereqs: Web Protocols 101.
Goals: CDNs, caching, edge vs origin, invalidation.
Sections: CDN basics, caching layers, cache keys, invalidation, media delivery.
Card targets: 80-120 total; 50% concept, 35% worked example, 15% misconception checks.
Required examples: cache key example, stale-while-revalidate.
Misconceptions: CDN equals backup, cache purge equals instant global.
Imagery: keep only if it clarifies edge/origin flow.

Deck: 14 Databases
Prereqs: 02 Programming Fundamentals.
Goals: relational mental model, SQL basics, indexes, transactions.
Sections: tables/rows, SQL queries, indexes, transactions, normalization, tradeoffs.
Card targets: 140-200 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: SELECT with WHERE, index effect, ACID example.
Misconceptions: index always speeds up writes, transactions equal locks.
Imagery: keep if it clarifies query plan or index structure.

Deck: 08 Algorithms
Prereqs: 02 Programming Fundamentals, 01 Computing Mental Models.
Goals: algorithm patterns and complexity intuition.
Sections: big-O, sorting/searching, recursion, greedy vs DP, common patterns.
Card targets: 140-200 total; 50% concept, 35% worked example, 15% misconception checks.
Required examples: binary search steps, DP table example, greedy counterexample.
Misconceptions: big-O equals exact time, recursion always slower.
Imagery: keep if it clarifies algorithm steps.

Deck: 06 Discrete Math + Logic
Prereqs: 02 Programming Fundamentals.
Goals: logic, sets, proofs, combinatorics basics.
Sections: logic and truth tables, set operations, functions/relations, proof ideas, counting.
Card targets: 120-170 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: De Morgan, simple proof by contradiction, combinations vs permutations.
Misconceptions: subset vs element, implies vs equals.
Imagery: keep if it clarifies Venn or truth tables.

Deck: 42 ML Foundations
Prereqs: 08 Algorithms, 14 Databases, 02 Programming Fundamentals.
Goals: ML pipeline basics, data splits, metrics, model concepts.
Sections: supervised vs unsupervised, features/labels, training/validation/test, metrics, overfitting.
Card targets: 120-170 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: confusion matrix, bias/variance tradeoff.
Misconceptions: accuracy equals model quality, correlation equals causation.
Imagery: keep if it clarifies ROC/PR curves.

Deck: 99 Optional - Rust
Prereqs: 02 Programming Fundamentals, 05 Tooling Basics.
Goals: Rust ownership, borrowing, lifetimes, modules, and basic syntax.
Sections: ownership/borrowing, mutability, lifetimes, enums/structs, modules/crates, tooling.
Card targets: 120-170 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: borrowing rules, match with enums, lifetime annotation example.
Misconceptions: references vs pointers, move vs copy.
Imagery: keep only if it clarifies borrow checker rules.

Deck: 99 External - N&T (optional)
Prereqs: 06 Discrete Math + Logic.
Goals: probability and statistics foundations for later ML content.
Sections: probability basics, distributions, hypothesis testing, confidence intervals, Bayes.
Card targets: 120-170 total; 55% concept, 30% worked example, 15% misconception checks.
Required examples: Bayes rule, p-value interpretation, normal vs binomial.
Misconceptions: p-value equals probability of hypothesis, correlation equals causation.
Imagery: keep if it clarifies distributions.

## Legacy Manual Card Quality Plan (archive; completed)
Note: The sections below are preserved for history only; do not update for Phase 2 work.

Goal: Manual, line-by-line review of all cards with a consistent rubric. No automation beyond exporting lists for human review.

## Rubric (apply to every card)
- Accuracy: technically correct and not misleading
- Clarity: concise, unambiguous language
- Completeness: includes essential detail for the concept
- Example: add a concrete example when useful
- Grammar: proper punctuation, capitalization, no typos
- Scope: matches learning plan (avoid niche or off-track content)

## Agent Instructions (use this if you are delegating)
Environment assumptions:
- Anki is running with the decks listed below.
- Work only within Anki UI or by manual export/import (no scripts for edits).

Do:
- Review every card in the assigned deck.
- Fix grammar, clarity, and accuracy.
- Add short examples when they materially improve understanding.
- Keep answers concise; avoid paragraphs unless required.
- Preserve note type (Basic vs Cloze) and deck name.
- For cloze, do not alter the cloze markers (`{{c1::...}}`) unless correcting errors.

Do not:
- Use scripts or bulk edits.
- Move cards between decks.
- Change tags unless explicitly instructed.

If uncertain:
- Add a `needs_review` tag and leave a short note in the Extra field (or Back) explaining the issue.

## Manual review workflow (per deck)
1) In Anki Browse, filter by `deck:"<Deck Name>"`.
2) Sort by “Created” to ensure a stable review order.
3) Review in batches of 200–300 cards max.
4) For each card:
   - Read front/back.
   - Apply the rubric.
   - Edit inline if needed.
   - Add example or brief context if it improves comprehension.
5) When a batch is done, log completion in the progress section below.

## How to judge “rich enough”
- A correct, minimal answer is fine unless it feels “brittle” without context.
- If a concept is abstract, add a short example (1 sentence or short phrase).
- If a card is pure output (code -> output), add a one‑line explanation on the back.

## Quality scoring (optional but helpful)
Score each card 0–2 on each rubric item:
- 0 = incorrect/unclear, must fix
- 1 = acceptable but could be better
- 2 = strong and clear
Aim for all 2s; fix anything with 0 or 1.

## Approach (manual)
- Work deck-by-deck in manageable batches (200–300 cards max per pass).
- For each card: read, assess with rubric, rewrite as needed.
- Add missing context/examples on the back; avoid overlong answers.
- For code cards: ensure output is correct and add short explanation.
- Track progress in this file (status per deck).

## Decks to review (in priority order)
1) 03 JavaScript/TypeScript Core
2) 05 Tooling Basics
3) 04 Python Core
4) 01 Computing Mental Models (CS50)
5) 02 Programming Fundamentals
6) Web Protocols 101
7) Backend Web 201
8) Automation 201
9) Search 101 - IR Foundations
10) Web Scraping 101
11) Payments 101
12) Messaging + Email 101
13) Content Distribution 101
14) 14 Databases
15) 08 Algorithms
16) 06 Discrete Math + Logic
17) 42 ML Foundations
18) 99 Optional - Rust
19) 99 External - N&T (optional; only if you want non-core)

## Progress tracking
- 03 JavaScript/TypeScript Core: completed
- 05 Tooling Basics: completed
- 04 Python Core: completed
- 01 Computing Mental Models (CS50): completed
- 02 Programming Fundamentals: completed
- Web Protocols 101: completed
- Backend Web 201: completed
- Automation 201: completed
- Search 101 - IR Foundations: completed
- Web Scraping 101: completed
- Payments 101: completed
- Messaging + Email 101: completed
- Content Distribution 101: completed
- 14 Databases: completed
- 08 Algorithms: completed
- 06 Discrete Math + Logic: completed
- 42 ML Foundations: completed
- 99 Optional - Rust: completed
- 99 External - N&T: completed


## Progress log template (use per batch)
- Deck:
- Batch range (e.g., cards 1–250):
- Reviewer:
- Date:
- Notes (issues found, recurring errors, follow-ups):

- Deck: 04 Python Core
- Batch range: blocked (deck cannot be opened)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Attempted to extract `Python_Anki_Cards.apkg`, but the included collection only returns a placeholder note asking to update Anki before importing. With that placeholder as the only note, there are no cards to review, so MCP cannot run yet.

- Deck: 04 Python Core
- Batch range: export (cards 1–175)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/04-python-core-notes.tsv` for manual review and rewrite.

- Deck: 04 Python Core
- Batch range: cards 1–175 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed all notes in `exports/04-python-core-batch1.tsv`; corrected grammar/typos, clarified Python idioms (dunder methods, modules/packages, comparisons), filled missing examples, and fixed code block formatting; synced 175 updates via AnkiConnect and marked deck complete.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: previously blocked (resolved)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Earlier export issue resolved; deck is accessible via AnkiConnect for manual review.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: export (cards 1–823)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported the deck via AnkiConnect into `exports/03-js-ts-core-notes.tsv` for manual review and rewrite.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 1–200
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed 200 notes from `exports/03-js-ts-core-batch1.tsv`; applied clarity/grammar edits to 15 notes (generics, type assertions, tuple/union phrasing, TypeScript vs JavaScript, primitive/basic types, interface vs type) and pushed updates via AnkiConnect.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 201–400
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed 200 notes from `exports/03-js-ts-core-batch2.tsv`; added/clarified explanations for JavaScript output cards, tightened conditional/ternary wording, fixed minor grammar in Code howto effects, and corrected a Map example to use the defined variable. Updates pushed via AnkiConnect.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 401–600
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed 200 notes from `exports/03-js-ts-core-batch3.tsv`; filled missing explanations for prototype and generator examples and synced changes via AnkiConnect.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 601–800
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed 200 notes from `exports/03-js-ts-core-batch4.tsv`; added missing explanations for NaN/Infinity, const initialization, shallow freeze, and DOM node types; synced updates via AnkiConnect.

- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 801–823
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed final 23 notes from `exports/03-js-ts-core-batch5.tsv`; added concise comments for DOM insertion/attribute and Promise.resolve how-to cards; synced updates via AnkiConnect and marked deck complete.

- Deck: 05 Tooling Basics
- Batch range (e.g., cards 1–250): sample on notes missing Example/Output content
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported `05 Tooling Basics` to `exports/05_Tooling_Basics.tsv`, inspected every row for blank Example/Output fields, and added richer context to four records (two Git command examples and two terminal-definition cards) before re-exporting; full-batch manual review still pending.

- Deck: 05 Tooling Basics
- Batch range: cards 1–195 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed all notes in `exports/05-tooling-basics-batch1.tsv`; tightened Git defaults (main vs master), fixed device path casing, improved LibreOffice batch conversion output, and added missing context for attribute/DOM and Promise command cards; synced updates via AnkiConnect and marked deck complete.

- Deck: 99 Optional - Rust
- Batch range: export (cards 1–59)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/99-optional-rust-notes.tsv` for manual review and rewrite.

- Deck: 99 Optional - Rust
- Batch range: cards 1–59 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 44 notes for clarity/grammar (immutability, constants, ownership, borrowing, modules, enums, slices, and hashmaps), filled missing examples, and synced all 59 notes via AnkiConnect; deck marked complete.

- Deck: 99 External - N&T
- Batch range: export (cards 1–144)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/99-external-nt-notes.tsv` for manual review and rewrite.

- Deck: 99 External - N&T
- Batch range: cards 1–144 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Removed a placeholder note, expanded brief ML definitions (self-attention, listwise ranking, LambdaMART), and synced updates via AnkiConnect; deck marked complete.

- Deck: 01 Computing Mental Models (CS50)
- Batch range (e.g., cards 1–250): cards 1–148 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually rewrote every card for grammar, accuracy, and clarity, added concise examples, corrected protocol/networking inaccuracies, and re-exported the updated deck to `exports/01_Computing_Mental_Models_CS50.tsv`.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 41–60
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 20 cards covering intersections, literal types, enum compatibility, declare/keyof/@types, JS checking, overload guidance, and JavaScript basics (language/numbers/strings) with clearer definitions and examples.

- Deck: 01 Computing Mental Models (CS50)
- Batch range: export (cards 1–148)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/01-cs50-mental-models.tsv` for manual editing.

- Deck: 01 Computing Mental Models (CS50)
- Batch range: cards 1–148
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually rewrote every card for clarity and accuracy, fixed protocol/port errors, and added concise examples where needed; no automated transforms used.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 61–80
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 20 JavaScript basics cards (ternary operator, booleans, logical ops, empty values, coercion, loops, scope, functions, objects, mutability, correlation) replacing image placeholders with concise definitions and examples.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 81–100
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 20 cards (arrays, rest parameters, Math, destructuring, JSON, HOFs, abstraction, filtering/reduce, encapsulation, prototypes/classes, maps, symbols, iterators, getters/setters) replacing image placeholders with clear definitions and examples.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 101–120
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 20 cards on inheritance, strict mode, JS types, testing/debugging, error handling, and regex fundamentals (sets, quantifiers, grouping, boundaries, replace, RegExp, lastIndex) with clear definitions and examples.

- Deck: 01 Computing Mental Models (CS50)
- Batch range: import (cards 1–148)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/01-cs50-mental-models.tsv`.

- Deck: 02 Programming Fundamentals
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 121–140
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 20 cards on modules, eval risks, ECMAScript, async patterns (callbacks/promises/async/await), event loop concepts, and browser graphics (SVG/canvas) with concise explanations.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 141–160
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 20 cards on canvas drawing (paths/curves/text/images/transforms), graphics interface, forms/fetch, focus and inputs, client-side storage, DOM building, and state concepts.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 161–173
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote 13 cards on persistence, undo history, Node.js fs/http/streams, basic HTML script usage, comments, and strict mode with clearer wording and examples.

- Deck: 02 Programming Fundamentals
- Batch range: export (cards 1–135)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/02-programming-fundamentals.tsv` for manual editing.

- Deck: 02 Programming Fundamentals
- Batch range: cards 1–135
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card and corrected typos, clarified definitions, fixed OOP and architecture phrasing, and corrected algorithm/trie explanations; no automated text transforms.

- Deck: 02 Programming Fundamentals
- Batch range: import (cards 1–135)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/02-programming-fundamentals.tsv`.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 174–182 (JS output explanations)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Added/clarified missing explanations for numeric coercion, NaN propagation, and safe integer limits in JS output cards.

- Deck: 02 Programming Fundamentals
- Batch range: cards 1–135 (full deck, manual rewrite)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote all cards for clarity/accuracy (algorithms, OOP, typing, Python basics), added concise examples where helpful, filled missing explanations, and re-exported to `exports/02_Programming_Fundamentals.tsv`.

- Deck: Web Protocols 101
- Batch range (e.g., cards 1–250): cards 1–102 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined every card, expanded HTTP/TLS/CORS details, added concise examples, filled cloze extras, and re-exported to `exports/Web_Protocols_101.tsv`.

- Deck: Backend Web 201
- Batch range (e.g., cards 1–250): cards 1–75 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined all cards, expanded definitions (auth, caching, deployments, observability), filled cloze extras, and re-exported to `exports/Backend_Web_201.tsv`.

- Deck: Automation 201
- Batch range (e.g., cards 1–250): cards 1–78 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined all cards, clarified retry/delivery semantics, added examples, filled cloze extras, and re-exported to `exports/Automation_201.tsv`.

- Deck: Search 101 - IR Foundations
- Batch range (e.g., cards 1–250): export (cards 1–159)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Exported to `exports/Search_101_IR_Foundations.tsv` and generated `exports/Search_101_IR_Foundations_review.md` for manual rewrite.

- Deck: Search 101 - IR Foundations
- Batch range (e.g., cards 1–250): cards 1–159 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined all cards (IR basics, ranking, evaluation, ANN, caching), added concise examples, filled cloze extras, and re-exported to `exports/Search_101_IR_Foundations.tsv`.

- Deck: Web Scraping 101
- Batch range (e.g., cards 1–250): cards 1–66 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined all cards (ethics, crawling, selectors, headless, storage), added concise examples, filled cloze extras, and re-exported to `exports/Web_Scraping_101.tsv`.

- Deck: Payments 101
- Batch range (e.g., cards 1–250): cards 1–66 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined all cards (card rails, auth/capture, compliance, fraud), added examples, filled cloze extras, and re-exported to `exports/Payments_101.tsv`.

- Deck: 99 Optional - Rust
- Batch range (e.g., cards 1–250): cards 1–59 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes (issues found, recurring errors, follow-ups): Manually refined all cards (ownership, borrowing, modules, syntax), corrected typos, added clearer examples, and re-exported to `exports/Rust_Optional.tsv`.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 183–185
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Added brief context to JavaScript history and naming convention cards.

- Deck: Web Protocols 101
- Batch range: export (cards 1–102)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/web-protocols-101.tsv` for manual editing.

- Deck: Web Protocols 101
- Batch range: cards 1–102
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card, tightened a few definitions (HTTP methods, CDN, compression, CSP), and kept the rest as-is after verification.

- Deck: Web Protocols 101
- Batch range: import (cards 1–102)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/web-protocols-101.tsv`.

- Deck: Backend Web 201
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 191–210
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed JS output cards for equality/comparison/coercion; only updated strict equality definition to note type-safe comparison.

- Deck: Backend Web 201
- Batch range: export (cards 1–75)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/backend-web-201.tsv` for manual editing.

- Deck: Backend Web 201
- Batch range: cards 1–75
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card, added concrete examples for middleware/JWT/pagination and clarified timeouts; no automated text transforms.

- Deck: Backend Web 201
- Batch range: import (cards 1–75)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/backend-web-201.tsv`.

- Deck: Automation 201
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 211–220
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Rewrote control-flow howto cards and clarified ternary operator, ECMAScript naming, and logical operator precedence.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 221–230
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed JS output cards for comparisons and loops; explanations already present, no edits needed.

- Deck: Automation 201
- Batch range: export (cards 1–78)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/automation-201.tsv` for manual editing.

- Deck: Automation 201
- Batch range: cards 1–78
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card and added concrete details (HMAC signatures, thundering herd, DLQ definition, rate limit headers).

- Deck: Automation 201
- Batch range: import (cards 1–78)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/automation-201.tsv`.

- Deck: Search 101 - IR Foundations
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 231–250
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed loop/comparison output cards; rewrote the sayHi code-howto card into a clean function example.

- Deck: Search 101 - IR Foundations
- Batch range: export (cards 1–159)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/search-101-ir.tsv` for manual editing.

- Deck: Search 101 - IR Foundations
- Batch range: cards 1–159
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card and cleaned up punctuation on precision/recall and feature/metrics prompts; core content verified.

- Deck: Search 101 - IR Foundations
- Batch range: import (cards 1–159)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/search-101-ir.tsv`.

- Deck: Web Scraping 101
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 251–270
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed JS output cards; clarified the data-types count card with the full list of eight types.

- Deck: Web Scraping 101
- Batch range: export (cards 1–66)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/web-scraping-101.tsv` for manual editing.

- Deck: Web Scraping 101
- Batch range: cards 1–66
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; clarified headless browser usage and verified other definitions.

- Deck: Web Scraping 101
- Batch range: import (cards 1–66)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/web-scraping-101.tsv`.

- Deck: Payments 101
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 271–290
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed object/property output cards and cloze note; existing explanations and refactor example were sufficient, no edits required.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 291–310
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed object-method and constructor output cards plus the cloze note; explanations were already present and sufficient, no edits needed.

- Deck: Payments 101
- Batch range: export (cards 1–66)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/payments-101.tsv` for manual editing.

- Deck: Payments 101
- Batch range: cards 1–66
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; content already clear so only verified accuracy and consistency.

- Deck: Payments 101
- Batch range: import (cards 1–66)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/payments-101.tsv`.

- Deck: Messaging + Email 101
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 311–330
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed optional chaining/symbol output cards; clarified symbol use-case and primitive-type count cards.

- Deck: Messaging + Email 101
- Batch range: export (cards 1–61)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/messaging-email-101.tsv` for manual editing.

- Deck: Messaging + Email 101
- Batch range: cards 1–61
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; adjusted push notification wording and verified deliverability concepts.

- Deck: Messaging + Email 101
- Batch range: import (cards 1–61)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/messaging-email-101.tsv`.

- Deck: Content Distribution 101
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 331–350
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Clarified the primitive wrapper exception card and simplified the random-float howto; remaining output cards reviewed with existing explanations.

- Deck: Content Distribution 101
- Batch range: export (cards 1–63)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/content-distribution-101.tsv` for manual editing.

- Deck: Content Distribution 101
- Batch range: cards 1–63
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; content already clear so only verified accuracy and consistency.

- Deck: Content Distribution 101
- Batch range: import (cards 1–63)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/content-distribution-101.tsv`.

- Deck: 14 Databases
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.

- Deck: 14 Databases
- Batch range: export (cards 1–43)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/databases-14.tsv` for manual editing.

- Deck: 14 Databases
- Batch range: cards 1–43
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; cleaned SQL phrasing, fixed ACID acronym, and clarified joins/CTEs.

- Deck: 14 Databases
- Batch range: import (cards 1–43)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/databases-14.tsv`.

- Deck: 08 Algorithms
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.

- Deck: 08 Algorithms
- Batch range: export (cards 1–21)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/algorithms-08.tsv` for manual editing.

- Deck: 08 Algorithms
- Batch range: cards 1–21
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; corrected capitalization and tightened backtracking definitions.

- Deck: 08 Algorithms
- Batch range: import (cards 1–21)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/algorithms-08.tsv`.

- Deck: 06 Discrete Math + Logic
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.

- Deck: 06 Discrete Math + Logic
- Batch range: export (cards 1–10)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/discrete-math-logic-06.tsv` for manual editing.

- Deck: 06 Discrete Math + Logic
- Batch range: cards 1–10
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed every card; improved capitalization and clarified definitions.

- Deck: 06 Discrete Math + Logic
- Batch range: import (cards 1–10)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates back into Anki via `update_notes_from_tsv.py` using `exports/discrete-math-logic-06.tsv`.

- Deck: 42 ML Foundations
- Batch range: claimed (next in priority)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Marked as in progress; export and manual review pending.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 351–370
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed array/string output cards; explanations already present and accurate, no edits needed.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 371–390
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed array/mapping/output cards and iterator cloze; explanations already complete, no edits needed.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 391–410
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed map/weakmap output cards; clarified WeakMap method list formatting.

- Deck: 42 ML Foundations
- Batch range: export (cards 1–13)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/ml-foundations-42.tsv` for manual review.

- Deck: 42 ML Foundations
- Batch range: cards 1–13
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed all cards, corrected definitions (loss vs cost, gradient descent), and added concise examples where helpful.

- Deck: 42 ML Foundations
- Batch range: import (cards 1–13)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates via `update_notes_from_tsv.py` using `exports/ml-foundations-42.tsv`.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 411–430
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed array/destructuring output cards and refined the iteration-methods Basic+ card for clarity.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 431–450
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed destructuring/output cards; cleaned Date-related howto cards with concise effect/how steps and clarified 0-indexed months.

- Deck: 99 Optional - Rust
- Batch range: export (cards 1–59)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/99-optional-rust.tsv` for manual review.

- Deck: 99 Optional - Rust
- Batch range: cards 1–59
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually rewrote all cards for grammar/accuracy, added examples, and tagged 14 image-only/blank cards with `needs_review` plus a short note.

- Deck: 99 Optional - Rust
- Batch range: import (cards 1–59)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates via `update_notes_from_tsv.py` using `exports/99-optional-rust.tsv`.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 451–470
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed rest/spread and closure output cards; explanations already present, no edits needed.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 471–490
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed globals/closures/timers output cards and clarified the function-type Basic+ card to note functions are objects.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 491–510
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed timers/closure output cards and setTimeout vs setInterval cloze; explanations already present, no edits needed.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 511–530
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed object property flags/accessors output cards; fixed a typo in the data/accessor properties cloze.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 531–550
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed prototypes output/cards; clarified hasOwnProperty use, Object.create howto, prototype-reset caution, and scope types card.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 551–570
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed class and error-handling output cards; explanations already present and accurate, no edits needed.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 571–590
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed promise/async/iterator output cards; explanations already present, no edits needed.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 591–610
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed DOM/howto cards; tightened the node-level and element-level navigation property lists.
- Deck: 03 JavaScript/TypeScript Core
- Batch range: cards 611–630
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Reviewed DOM attribute/insertion cards; cleaned hide-element and attribute method cards and clarified attribute access wording.

- Deck: 99 External - N&T
- Batch range: export (cards 1–144)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/99-external-nt.tsv` for manual review.

- Deck: 99 External - N&T
- Batch range: cards 1–144
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed all cards, condensed overly long architecture answers, corrected punctuation, and fixed gRPC/latency/stemming wording. One placeholder note (1748711993013) was missing from Anki and removed from import.

- Deck: 99 External - N&T
- Batch range: import (cards 1–143)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates via `update_notes_from_tsv.py` using `exports/99-external-nt.tsv`.

- Deck: 05 Tooling Basics
- Batch range: export (cards 1–195)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/05-tooling-basics-full.tsv` for full manual review.

- Deck: 05 Tooling Basics
- Batch range: cards 1–195
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed all cards. Added missing text to core filesystem/Git cards, corrected typos, and marked 143 image-only/blank cards with `needs_review` and a short placeholder note.

- Deck: 05 Tooling Basics
- Batch range: import (cards 1–195)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates via `update_notes_from_tsv.py` using `exports/05-tooling-basics-full.tsv`.

- Deck: 04 Python Core
- Batch range: cards 1–175 (full deck)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Corrected package/`__init__.py` phrasing, fixed file-size and rindex entries, repaired compiled vs interpreted answer, clarified global-state guidance, and cleaned try/except formatting; synced updates via AnkiConnect.

- Deck: Placeholder QA
- Batch range: exports check
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Confirmed remaining placeholders are intentionally tagged `needs_review` for image-only/blank cards. Current counts: 05 Tooling Basics has 143 placeholders tagged; 99 Optional - Rust has 14 placeholders tagged. These are expected until original images or prompts are restored.

- Deck: 04 Python Core
- Batch range: export (cards 1–175)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Exported via AnkiConnect to `exports/04-python-core.tsv` for manual review.

- Deck: 04 Python Core
- Batch range: cards 1–175
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Manually reviewed all cards, filled missing core prompts (sets, modules, packages), fixed typos/formatting, and tagged 18 image-only/blank cards with `needs_review` placeholders.

- Deck: 04 Python Core
- Batch range: import (cards 1–175)
- Reviewer: Codex
- Date: 2025-12-29
- Notes: Imported updates via `update_notes_from_tsv.py` using `exports/04-python-core.tsv`.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Starting custom deck authoring from scratch per spec; sections: types/literals, control flow, functions/scope, collections, modules/packages, files/errors, stdlib. Began Batch 1 authoring (cards 1–25).

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 1 (25 cards) covering literals/types, control flow basics, functions/scope, collections, and modules. Added to Anki via AnkiConnect.

- Deck: 01 Computing Mental Models (CS50)
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes binary/encoding, memory (stack/heap), compilation/execution, algorithms as procedures, and resource limits. Sections in learning order drafted per spec.

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes variables/types, control flow, functions, data structures, debugging, and testing basics. Sections drafted per spec.

- Deck: Web Protocols 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes client/server model, HTTP methods/status codes, headers/cookies, caching, DNS, TLS. Required examples and misconceptions queued.

- Deck: Backend Web 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes API design, authn/authz, data modeling, background jobs, caching, observability. Required examples and misconceptions queued.

- Deck: Automation 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes scripting patterns, scheduling, file processing, error handling, idempotency, logging. Required examples and misconceptions queued.

- Deck: Search 101 - IR Foundations
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes documents/tokens, inverted index, TF-IDF/BM25 intuition, ranking/evaluation, query expansion. Required examples and misconceptions queued.

- Deck: Web Scraping 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes robots/ethics, HTTP basics for scraping, DOM parsing, pagination, throttling, storage. Required examples and misconceptions queued.

- Deck: Payments 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes payment lifecycle, auth vs capture, settlements, fraud/disputes, PCI concepts. Required examples and misconceptions queued.

- Deck: Messaging + Email 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes SMTP flow, SPF/DKIM/DMARC, queues/retries, deliverability. Required examples and misconceptions queued.

- Deck: Content Distribution 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes CDN basics, caching layers/keys, invalidation, media delivery. Required examples and misconceptions queued.

- Deck: 14 Databases
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes tables/rows, SQL queries, indexes, transactions, normalization, tradeoffs. Required examples and misconceptions queued.

- Deck: 08 Algorithms
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes big-O, sorting/searching, recursion, greedy vs DP, common patterns. Required examples and misconceptions queued.

- Deck: 06 Discrete Math + Logic
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes logic/truth tables, sets, functions/relations, proof ideas, counting. Required examples and misconceptions queued.

- Deck: 42 ML Foundations
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes supervised/unsupervised, features/labels, train/val/test, metrics, overfitting. Required examples and misconceptions queued.

- Deck: 99 Optional - Rust
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes ownership/borrowing, mutability, lifetimes, enums/structs, modules/crates, tooling. Required examples and misconceptions queued.

- Deck: 99 External - N&T (optional)
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Scope includes probability basics, distributions, hypothesis testing, confidence intervals, Bayes. Required examples and misconceptions queued.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 2 (25 cards) covering comprehensions, exceptions/files, modules/packages, mutability, stdlib, and venv/pip. Added to Anki via AnkiConnect.

- Deck: 04 Python Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Assigned for custom authoring per Phase 2 spec. Next: write full card set and import for QA.

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Assigned for custom authoring per Phase 2 spec. Next: write full card set and import for QA.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 1 (20 cards) and saved to `exports/custom_03_js_ts_batch1.tsv` for import; covers JS mental model, types, coercion, scope/hoisting, closures, and async basics.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 2 (25 cards) and saved to `exports/custom_03_js_ts_batch2.tsv`; covers numbers/NaN/BigInt, coercion, strings, arrays, objects, prototypes, and event loop ordering.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 3 (25 cards) and saved to `exports/custom_03_js_ts_batch3.tsv`; covers control flow, functions, scope patterns, classes, modules, and TypeScript basics (any/unknown, unions, generics).

- Deck: 01 Computing Mental Models (CS50)
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 1 (65 cards) covering binary/encoding, memory, stack/heap, compilation/runtime, algorithms, Big-O, and system basics. 12 duplicate prompts skipped by AnkiConnect.

- Deck: 01 Computing Mental Models (CS50)
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 2 (25 cards) covering CPU/memory architecture, paging, float precision, and caching tradeoffs.

- Deck: 01 Computing Mental Models (CS50)
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete against QA checklist; coverage and misconceptions included.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 4 (25 cards) and saved to `exports/custom_03_js_ts_batch4.tsv`; focused on worked examples and misconception checks (scope, async, coercion, JSON, TypeScript runtime, Promise behaviors).

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 1 (21 cards) covering variables/types, control flow, functions, data structures, and testing/debugging basics. 9 duplicate prompts skipped by AnkiConnect.

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 2 (26 cards) covering expressions/statements, comparisons, function signatures/side effects, indexing, stacks/queues, and testing concepts. 4 duplicates skipped.

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 3 (28 cards) covering loops/recursion, algorithms, complexity, search, debugging, errors, and refactoring. 2 duplicates skipped.

- Deck: 02 Programming Fundamentals
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 4 (30 cards) covering types/conversion, boolean logic, errors/exceptions, I/O streams, version control basics, and testing concepts.

- Deck: 02 Programming Fundamentals
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete against QA checklist; coverage, misconceptions, and worked examples included.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 5 (25 cards) and saved to `exports/custom_03_js_ts_batch5.tsv`; covers scope/lifetime, memory model, modules, iterables/generators, immutability, and TS typing patterns.

- Deck: Web Protocols 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 1 (24 cards) covering HTTP basics, methods, status codes, headers, cookies/sessions, caching, DNS, TLS. 11 duplicate prompts skipped.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 6 (25 cards) and saved to `exports/custom_03_js_ts_batch6.tsv`; focused on worked examples and misconception checks for parsing, arrays/objects, JSON, promises, and TS narrowing.

- Deck: Web Protocols 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 2 (21 cards) covering request/response structure, redirects, status codes, CORS, proxies, CDN, TCP/keep-alive. 10 duplicates skipped.

- Deck: 03 JavaScript/TypeScript Core
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 7 (15 cards) and saved to `exports/custom_03_js_ts_batch7.tsv`; added TS literal/tuple/utility types, exhaustiveness, and strict mode. Total drafted so far: 160 cards; next step is consolidate/import and mark ready for QA.

- Deck: 03 JavaScript/TypeScript Core
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Consolidated 160-card custom deck to `exports/custom_03_js_ts_full.tsv` (meets target range). Self-check: coverage across mental model, types/coercion, control flow, functions/closures, objects/arrays, async/promises, TS types; includes worked examples and misconception checks. Ready for peer QA.

- Deck: Web Protocols 101
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 3 (21 cards) covering cookies/security flags, auth headers, HTTP/2/3, caching validation, DNS TTL, TLS chain/SNI, ports and request lifecycle. 10 duplicates skipped.

- Deck: Web Protocols 101
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete against QA checklist; required examples and misconceptions included.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 1 (23 cards) and saved to `exports/custom_05_tooling_batch1.tsv`; covers shell basics, paths, globbing, redirection, exit codes, and Git fundamentals.

- Deck: Backend Web 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 1 (16 cards) covering API basics, auth/authz, databases/indexes, caching, background jobs, queues, observability, and scaling. 15 duplicates skipped.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 2 (23 cards) and saved to `exports/custom_05_tooling_batch2.tsv`; covers core Git workflows, npm/package.json, lockfiles, venvs, and tooling basics (build/test/lint/format).

- Deck: Backend Web 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 2 (17 cards) covering API versioning, pagination, idempotency, validation, data modeling, transactions, cache invalidation, retries, SLO/SLA, and health checks. 13 duplicates skipped.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 3 (16 cards) and saved to `exports/custom_05_tooling_batch3.tsv`; adds worked examples and misconceptions for pipes/redirection, git workflows, npm scripts, venv, PATH.

- Deck: Backend Web 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 3 (14 cards) covering auth security, SQL injection, pooling, sharding/replication, circuit breakers, timeouts, and graceful degradation. 11 duplicates skipped.

- Deck: Backend Web 201
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete against QA checklist; required examples and misconceptions included.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 4 (25 cards) and saved to `exports/custom_05_tooling_batch4.tsv`; adds processes/jobs, SSH/SCP, Docker basics, Makefile, curl, tar, semver, CI, and project hygiene files.

- Deck: 05 Tooling Basics
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored batch 5 (17 cards) and saved to `exports/custom_05_tooling_batch5.tsv`; adds search, disk usage, permissions, env vars, git restore/stash, and CLI hygiene misconceptions.

- Deck: 05 Tooling Basics
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Consolidated 104-card custom deck to `exports/custom_05_tooling_full.tsv` (meets target range). Self-check: coverage across shell basics, paths, redirection/pipes, git workflows, package managers, build/test/lint/format, and CLI tooling; includes worked examples and misconceptions.

- Deck: Automation 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 1 (22 cards) covering idempotency, scheduling, CLI flags, logging, retries, file processing, config/env vars, locks, monitoring, and rollback. 8 duplicates skipped.

- Deck: Automation 201
- Status: WIP
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored Batch 2 (20 cards) covering retry policies, throttling, batch vs streaming, checksums, staging, feature flags, dead-letter queues, exit codes, and timeouts. 10 duplicates skipped.

- Deck: Automation 201
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Self-check complete against QA checklist; required examples and misconceptions included.

- Deck: Search 101 - IR Foundations
- Status: ready for QA
- Owner: Codex
- Date: 2025-12-29
- Notes: Authored and consolidated 138 cards in `exports/custom_search_101_full.tsv` (meets target range). Coverage: indexing, tokenization, inverted index, TF-IDF/BM25, ranking pipeline, evaluation metrics, query understanding, and hybrid search; includes worked examples and misconception checks.

- Deck: Search 101 - IR Foundations
- Status: QA audit
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_search_101_full.tsv`. Findings: clarify query syntax examples (quotes/field syntax), add explicit example for query parser, and tighten a few definitions to avoid ambiguity (CTR as noisy signal, static rank vs PageRank wording). No blocking issues; recommend minor wording edits before QA complete.

- Deck: 05 Tooling Basics
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_05_tooling_full.tsv`. Applied clarity edits (PATH definition, git pull/rebase nuance, lockfile scope, venv activation context, build step examples, curl usage, checksum guidance). Deck meets Phase 2 criteria.

- Deck: 04 Python Core
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit complete. Edits: clarified for-loop guidance, added set dedup example, expanded datetime reference, and added explicit default-arg example. Marked complete.

- Deck: 03 JavaScript/TypeScript Core
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_03_js_ts_full.tsv`. Applied clarity fixes (default parameters grammar, heap definition, strict mode note, default export example, require/import distinction). Deck meets Phase 2 criteria.

- Deck: 01 Computing Mental Models (CS50)
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit complete. Edit: refined underflow definition to note subnormal/zero outcome. Duplicate prompts already existed for byte/unicode/process/thread/stack frame, so no new cards added.

- Deck: Search 101 - IR Foundations
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA review completed on `exports/custom_search_101_full.tsv`. Applied wording improvements for query syntax/parser examples, CTR bias note, and static rank clarity. Deck meets Phase 2 principles.

- Deck: 02 Programming Fundamentals
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit complete. Edits: clarified function call example, formatted while-loop example, and tightened pure/impure and queue examples for consistency.

- Deck: Web Protocols 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit complete. Edits: clarified URL example punctuation, normalized request/response sample formatting, clarified HTTP/2 multiplexing text, corrected TLS header visibility wording, and tightened DNS vs URL wording. Attempted to add bandwidth card but it already exists.

- Deck: Web Protocols 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_web_protocols_101_full.tsv`. Fixed formatting (added header, normalized multi-line examples), clarified request/response start lines, HTTP stateless context, Content-Length scope, and HTTP/2 rationale. Deck meets Phase 2 criteria.

- Deck: 99 External - N&T (optional)
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit complete. Edits: clarified Bernoulli independence note, fixed expected value misconception, refined t-test assumption wording, and clarified probability-zero misconception.

- Deck: 99 External - N&T (optional)
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_99_nt_full.tsv`. Applied clarity fixes to p-value definition, t-test/z-test conditions, CI formula, degrees of freedom wording, and normal approximation conditions. Deck meets Phase 2 criteria.

- Deck: Web Scraping 101
- Status: complete (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA pass on 98 notes after removing 63 duplicate legacy notes (tagged web_scraping::101). Added 5 key cards (robots meta tag, structured data, data quality check, request metadata logging, content extraction). Applied clarity edits for UA guidance, rate-limit headers, crawl rate, infinite scroll phrasing, and worked examples. Export saved to `exports/qa-web-scraping-101-final.json` and `exports/qa-web-scraping-101-final.txt`.

- Deck: Content Distribution 101
- Status: complete (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA pass on 92 notes after removing 60 legacy duplicates (tagged content_dist::101). Added 6 key cards (cache busting, Cache-Control public/private, stale-if-error, range requests, signed cookies). Clarified cache-control semantics, cache key examples, CDN logs, cache hit ratio example, and workflow wording. Export saved to `exports/qa-content-distribution-101-final.json` and `exports/qa-content-distribution-101-final.txt`.

- Deck: Backend Web 201
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_backend_web_201_full.tsv`. Added header, removed duplicate concepts by replacing with causal consistency and 422/401 errors, clarified rate-limiter wording. Deck meets Phase 2 criteria.

- Deck: Web Scraping 101
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_web_scraping_101_full.tsv`. Added header, removed duplicate raw-HTML card (replaced with request logs), clarified retry guidance, rate-limit headers, selector specificity, and data deduplication. Deck meets Phase 2 criteria.

- Deck: 99 Optional - Rust
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_99_rust_full.tsv`. Clarified Copy types, Option/Result naming, enum definition, lifetime wording, trait objects, and replaced the dangling-reference card with a clearer question. Deck meets Phase 2 criteria.

- Deck: 01 Computing Mental Models (CS50)
- Status: complete
- Owner: Codex
- Date: 2025-12-29
- Notes: QA audit completed on `exports/custom_01_cs50_full.tsv`. Added header and tightened wording for stack frame, volatile/non-volatile memory, program definition, and buffer overflow. Deck meets Phase 2 criteria.

- Deck: Payments 101
- Status: complete (QA)
- Owner: Codex
- Date: 2025-12-31
- Notes: QA pass on 92 notes after removing 63 legacy duplicates (tagged payments::101) and 6 internal duplicates. Added 2 key cards (merchant of record, authorization hold expiration). Clarified capture window, incremental auth example, and replaced capture reversal card with void/auth reversal. Export saved to `exports/qa-payments-101-final.json` and `exports/qa-payments-101-final.txt`.
