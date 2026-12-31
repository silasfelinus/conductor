# alchemy-lab — task history archive

Full `note:` prose for completed alchemy-lab tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-004 — Register Kind Robots project and art-first browser laboratory

<!-- note:begin t-004 -->
Browser laboratory at /admin/alchemy-lab with an art room at /admin/alchemy-lab-art, kind_robots branch worker/alchemy-lab-t004-laboratory-7f3c. Includes the save endpoints and store for t-005.

Partial browser lab and save implementation merged in kind_robots#8067 at 0c68f3ba0c87898971133874dabb091891edb5a7; exact head d98cfab174917782d20c8bb53dd7115c0351360d passed TypeScript, Contract verifiers, verify, changed-file Prettier and GitGuardian. Worker reported 23 focused tests, component interaction and eight-size layout tests; real-browser visual, touch and sound verification remains. Admin lab and art room are implemented; verify the single conductorSlug Project record, launcher and presentation integration, actual browser/device acceptance and remaining original t-004 scope before completion. t-005 remains Ready with save endpoints/store already merged; verify shared account/browser/VR acceptance before closing. Source branches for #8067 and conductor#9570 confirmed absent. No release or deploy.

Public playtest at /play/alchemy-lab since 2026-12-31 (Silas: yes). kind_robots #8067,
#8069, #8070. Played live as a guest in a browser without WebGL 2; the drawn room was
checked offline only.
<!-- note:end t-004 -->
