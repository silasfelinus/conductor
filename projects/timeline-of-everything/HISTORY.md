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

## t-006 — Migration, civilization, states and historical territories

<!-- note:begin t-006 -->
Partial delivery 2026-12-28: kind_robots#7918 adds 206 country records and 100 border- change records, each written from its Wikipedia article with the revision recorded. With Haiti from the pilot, all 193 UN members, Vatican City, Palestine and ten places with limited recognition or free association have a founding event. 96 records carry a dispute line and no verdict. The atlas now holds 370 events. Remaining for this task: migration and trade routes, Indigenous and non-state histories, historical regions, and the start of each named Cliopatria territory. No pictures are chosen for the 306 new records, and the busier map has not been seen on a real screen. Returned to ready rather than claiming full acceptance. Merged at 63f200b85c27ca4729ebd05725c56a78a92690b6.
Closed 2026-12-29. kind_robots#7990 (855 states and Indigenous events) and kind_robots#7993 (467 European states, 170 migration and trade events) join the 306 country and border records of #7918. The private atlas holds 3,444 events. Name matching finds an event for 1,208 of the 1,327 named Cliopatria territories in Conductor's list; the other 119 are in research/cliopatria-coverage.md, and some of those are in the atlas under another name. Dates and claims come from Wikipedia with the article revision recorded, live disputes are shown and not decided. Points mark a place, not a territory: no historical border shapes are drawn. The busier map and the new cards have not been seen on a real screen (t-012).
<!-- note:end t-006 -->

## t-009 — Layers, search and personal bookmarks

<!-- note:begin t-009 -->
Closed 2026-12-29 with kind_robots#7995: filters by layer, region, era and kind, better search, stable event addresses, saved events that follow the account and play in order, empty states, and keyboard and touch controls. Seen in a browser at 390, 768, 1180 and 1440 px in a test build of the components. Account sync uses the shared game-save path and has not been tried against a live signed-in account (t-012).
<!-- note:end t-009 -->

## t-010 — Missing-event and event-flag moderation

<!-- note:begin t-010 -->
Closed 2026-12-29 with kind_robots#7996: an event report and a missing-event report with a receipt, own reports that can be changed or taken back, database-counted limits (10 new reports a day, 20 changes an hour), and an administrator queue on the moderation page with accept, reject, ask for more and reopen, each with a trail. Reports never change the atlas. Additive migration 20261229080000_timeline_reports. The queue has not been opened against a live database (t-012).
<!-- note:end t-010 -->
