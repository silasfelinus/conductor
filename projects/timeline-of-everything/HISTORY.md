# timeline-of-everything — task history archive

Full `note:` prose for completed timeline-of-everything tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-003 — Event schema, content validation and versioned fixtures

<!-- note:begin t-003 -->
Dependency audit: t-001 is done (Conductor #9411/#9413 merged). Promote t-003 from waiting to ready; no implementation claim is being made by this transition.

Implemented versioned private pilot fixture (33 events), runtime JSON/geometry validation, deterministic import/export, duplicate checks and Gregorian date tests on kind_robots branch worker/timeline-of-everything-t-003-92cf, head db214e8dadcd11240a0761ac8d3455f1d5589d4f. Five local behavioral tests passed. Thirteen source-checked image-ready candidates remain eligible for internal editorial preview; no release approval. The illustrated prototype stays in place pending t-004 integration. Reviewed work will be PR-backed.

Kind Robots #7893 merged at 87f71f1deae6ea1fc34a76f2bd7ff7fdce27dee4 with latest head 9b2101c875d9865a14c7231b607de59e474ea422. All required CI checks completed successfully, and five behavioral tests reran green after the formatter; fixture semantic equality verified. Versioned 33-record baseline, validation and import/export delivered. No release or deployment verification implied; t-004 owns the canonical atlas integration.
<!-- note:end t-003 -->

## t-004 — Map, timeline and cosmic-to-earth vertical slice

<!-- note:begin t-004 -->
Canonical pilot atlas and time navigation implemented on worker/timeline-of-everything-t-004-e2a7 at a0a483a3cef5777ec3c6927d247d4c54ca7c8c52; 18 focused local tests passed; map assets verified in GitHub. CI and PR review pending; private preview only, deployed browser verification unavailable.

Merged #7898 at 1774e49cf8dffd86e765c0d21399e83cc3f0d2f1 after all latest required checks succeeded; formatter diff reviewed and branch deleted. 38 provisional records, independent timeline/map controls, adaptive navigation, regional focus and cosmic scenes. Browser/device and full corpus verification remain t-012 and subsequent content tasks; no public release.
<!-- note:end t-004 -->

## t-015 — Totally Fake News: a switchable section of made-up events, with art

<!-- note:begin t-015 -->
Switch in the Layers menu, 18 invented events in their own file and 18 queued pictures. The kind_robots PR opens from worker/timeline-of-everything-t-015.

Totally Fake News merged in kind_robots#7923, with matching descriptions in #7927. A switch at the end of the Layers menu, off by default and remembered, adds 18 invented events to the map, ruler, search and playback. They live in utils/timelineOfEverything/fakeNews.ts, outside the fixtures, counts and Wikipedia checks. All 18 pictures were delivered and looked at, five of them redrawn. Seen in a preview build at 1440, 500 and 390 pixels wide, not on the signed-in live page.
<!-- note:end t-015 -->
