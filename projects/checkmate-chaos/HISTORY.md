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
