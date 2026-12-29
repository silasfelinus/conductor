# critical-mass — task history archive

Full `note:` prose for completed critical-mass tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Pair current price and average cost, prioritize garden and collapse detail menus

<!-- note:begin t-001 -->
Use existing authoritative status values; retain all safety alerts and operational confirmations. Make funds accessible through compact navigation, including stopped funds. Verify on phone, tablet and desktop with mocked status; do not change trading logic.


Verified merged critical-mass PR #29 (160afe66), latest-head CI success; PR records Chrome fixtures at 390/768/1245/1440 px, adjacent authoritative prices, fund view menu and collapsed diagnostics/orders, visible safety alerts. No trade or deployment changes. Remaining sorting/tier/visual work belongs to t-002/t-003.
<!-- note:end t-001 -->
