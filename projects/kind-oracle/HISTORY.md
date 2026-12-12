# kind-oracle — task history archive

Full `note:` prose for completed kind-oracle tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-004 — Reading engine and tests (kind_robots utils/)

<!-- note:begin t-004 -->
Pure seedable draw, orientation and reading assembly from a static content table; DB-free tsx tests proving every spread yields complete text.
Reading engine merged in kind_robots#3207: utils/oracle/{types,rng,spreads,reading,validate}.ts plus npm run test:oracle-engine (8 DB-free tests, wired into contract-tests.yml). Repo gates hit on the way: noUncheckedIndexedAccess and the Prettier ratchet (repo-pinned prettier 3.9.6).
<!-- note:end t-004 -->

## t-005 — Author the content: 78 card meanings, position texts and pair texts (majors first)

<!-- note:begin t-005 -->
Write every card meaning plus position and pair texts as static JSON. Read each reading style through; warm, kind, never fatalistic. All-ages.
2026-11-28 PT: authored for the live Kind Tarot reader. 78 card meanings, energy pairs and openings/closings shipped earlier (kind_robots#6003); kind_robots#6062 adds 396 bespoke position passages for all 22 majors (9 positions x upright/reversed) and brings special pairs to 20. Minors keep the position frame by the spec's design. Done once #6062 merges.
2026-11-28 09:40 UTC: kind_robots#6062 merged with all checks green (validateOracle over the full content reports 0 problems; test:tarot-reader asserts every major has both passages in every position). Done.
<!-- note:end t-005 -->

## t-012 — Reconcile open Kind Oracle tasks with the shipped Kind Tarot reader and recommend a fold-in

<!-- note:begin t-012 -->
2026-12-12 07:05 UTC: done. Verified against kind_robots main 0092c729; every open task (t-006, t-007, t-008, t-009, t-010, t-011) is already satisfied by Kind Tarot and none adds user-facing value. Recommendation to fold into tarot-studio: projects/kind-oracle/docs/FOLD-IN-RECOMMENDATION-2026-12-12.md. No task retired, no status changed. Original note follows. Filed by the 2026-12-02 site audit (projects/global-ui/AUDIT-REPORT-2026-12-02.md). Kind Tarot (tarot-studio, playtest since 2026-12-01) already ships a public reader at kind_robots pages/play/tarot.vue built on this project's utils/oracle engine (t-004) and content (t-005), with three public decks carrying full 78-card faces and backs (tarot-studio t-011, t-018, kind_robots#6003 and #6282). t-006's stated unblock condition (a design approved in the studio) looks met, and t-007 (/play/oracle), t-009 (admin preview) and t-010 (first playable slice) would build a second reader beside /play/tarot. Verify against kind_robots main, record which open tasks are already satisfied by Kind Tarot and which still add something, and write a short fold-in recommendation for Silas in projects/kind-oracle/. Do not build /play/oracle, retire tasks or change project status in this task; folding the project is his call (t-006 note).
<!-- note:end t-012 -->
