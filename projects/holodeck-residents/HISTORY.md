# holodeck-residents — task history archive

Full `note:` prose for completed holodeck-residents tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Put the existing Debbie in the cat-room launch hub

<!-- note:begin t-001 -->
Use the exact existing Break a Leg! Debbie mesh, rig and animation loader. Integrate with the existing cat-room launch path and retain normal hub fallback if it is unavailable. Resolve the hub's configured movement area, or a small virtual square for stationary or unset mode; the square constrains Debbie only and is not a headset safety boundary. Verify one Debbie, no extra room, and no resident on the fallback hub.

Owner updated direction: she is the player's familiar, not a room record. Ship the first wired Familiar tablet controls with the existing Debbie, taking over or returning to follow within supported spaces. Separate persistent account preferences, object behaviors and game progression.

Pushed 7ff4339c52b5332f8ba7bd75ac98661090baa1a1. One local Debbie follows the player on supported virtual floors. The shared Familiar tablet enables her, pauses follow for four directional steps, resumes follow, or disables. 108 focused tests, client typecheck/build, and actual desktop tablet cross-room test passed. Simulated headset check in progress; no deployment. Prop behavior, AR placement and authenticated persistence remain separate.

Holodeck PR #579 merged as 06c6784ea26fea1c4d57f3ca46b00546cfc862ce after all three checks passed. Verified browser and simulated Quest tablet controls and cross-room follow in supported virtual rooms. AR placement, prop reactions and persistence remain separate; no deployment or physical Quest pass.
<!-- note:end t-001 -->
