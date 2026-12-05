# checkmate-chaos — task history archive

Full `note:` prose for completed checkmate-chaos tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Audit Chessweeper and shared infrastructure

<!-- note:begin t-001 -->
Inventory original theme art, three worlds, story/ending content and chess engine; map concrete asset IDs and rights, preserve Chessweeper and saves; verify shared multiplayer, quests, saves, admin, dashboard and Project bootstrap paths.

Source audit committed on worker/checkmate-chaos-t001-9d4b72e1 at b87bcde2348927fa1f5d7466830f7f4ff76c8954; mapped art receipts, original story, engine constraints and shared integration paths. Live delivery verification remains downstream.

PR #8446 merged c0a5a6b99991f5187820675fc32b18e7a652496f; Worker PR CI, Security Audit and handoff template all completed successfully. REUSE-AUDIT.md maps concrete source assets and shared systems. Live art verification belongs to downstream art QA.
<!-- note:end t-001 -->

## t-002 — Define original rules and simple card timing

<!-- note:begin t-002 -->
Specify deterministic turn phases, play at most one of three OR discard any number, refill to three, reshuffle/exhaustion, chess move interaction, check/mate/draw, card point budget and draft fairness. Defaults adjustable in data; no opponent-turn reaction stack. Use age-friendly original names and text; distinguish playtest tuning from final requirements. Define instant versus ongoing/temporary effect types, explicit replacement and expiry, visible per-player slots (default two) and independent scenario modifier cap (default one). Permanent swaps/transforms into standard chess pieces consume no ongoing slot.

t-001 is done. Onboarding incorrectly used blocked instead of waiting for dependency-only tasks; resolve_deps.py only releases waiting tasks. No other gate or blocker exists for t-002.

RULES.md v1 committed at 6942fb777a8d1acd925ae16ce174fa2d74e1f9ae; deterministic turn, deck and draft, effect cap/expiry/replacement, king safety, terminal outcomes and test fixtures. Numeric defaults provisional. Documentation only.

PR #8457 merged at 643a616849a55c75a1569b9ce34f43769f6ef691 after Worker PR CI, Security Audit and handoff template passed. RULES.md v1 covers the complete task scope. Runtime engine and fixtures remain downstream.
<!-- note:end t-002 -->

## t-005 — Author original balanced card catalog

<!-- note:begin t-005 -->
Design accessible one-sentence effects and clear targets with point costs, categories, stable IDs and original art briefs. Classify cards as instant or ongoing; disclose duration, target and slot use; favor simple instant effects over persistent exceptions. Include starter deck options, counters, avoid unavoidable instant wins; target 160 distinct original cards with meaningful tactical differences; use reusable effect families and maintain roughly 75% instant effects.

Kind Robots commit e79cad3318a7eb407ca93c32cc55a8e3b307dc21 adds 24 original typed cards, art briefs, two starters costing 26 and 28 points, 30-card draft pool, rules mapping and catalog validation fixtures. Numeric balance provisional; simulation and actual effect execution belong to t-004/t-007. CI pending.

PR #6580 merged with all latest-head checks green. Owner now explicitly requests a substantially larger card library; target 160 distinct originals with about 75% instant, unique art briefs and executable typed effect families. Keep t-005 ready for expansion rather than closing at 24 cards. Existing starter decks and 30-card draft offers must remain valid.

Kind Robots commit 05b0fc41a89ee4b89c8225f02200bc5d240476cd expands typed catalog to 160 definitions (120 instant, 36 temporary, 4 continuous), preserving original 24 and fixed draft pool. 136 unique new effect descriptors and art briefs checked during generation. Catalog fixtures updated; CI pending. Variant execution, full-pool draft, individual legality, actual balance and art delivery remain downstream. Scope PR conductor#8467.

PR #6590 merged 8fc2a58831aa075a7aa5fac7ffbc74bfafc53a93; all latest-head CI succeeded including catalog/engine, formatting and TypeScript. 160 original typed definitions and art briefs delivered. Actual effects, balance tests and artwork remain assigned to t-004/t-007/t-019/t-020; collection rarity and economy to t-023.
<!-- note:end t-005 -->
