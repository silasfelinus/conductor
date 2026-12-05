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
