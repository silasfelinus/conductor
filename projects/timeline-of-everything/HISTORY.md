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

## t-005 — Deep-time atlas content and geotemporal rendering

<!-- note:begin t-005 -->
Partial delivery: 29 source-backed deep-time records, 62 canonical + two retained prototype drafts, three migrated illustrated records, dated map samples and explicit no-interpolation caveat. Twenty focused tests passed. Branch worker/timeline-of-everything-t-005-4f8c at b88a283df7253f31652f6ebec4e0e83531facb25. Remaining: individual licensed picture delivery and review, exact upstream rotation revision, pre-540 Ma reconstruction and better chronology-specific geometry where evidence exists. Return to ready after merge rather than claiming full acceptance.

Partial PR kind_robots#7901 merged at a2d256810842c9a8d0282663e2692bb639fb465b; 29 new records and map sample provenance, all latest checks green. Still needs source picture delivery, precise reconstruction coverage and editorial review. Reopen for remaining acceptance, not done.

Closed 2026-12-29: 93 Earth, Moon, climate and plate events and 9 of the cosmos before 540 million years ago, each checked against Wikipedia, with an illustration instead of a map where no sourced map exists (kind_robots#8015). Known limits, stated in the atlas and in research/corpus-audit.md: no map before 540 million years ago, and the exact revision of the plate model is not known.
<!-- note:end t-005 -->

## t-007 — Disasters, wars and discoveries

<!-- note:begin t-007 -->
2026-12-28: wars and disasters part done. 209 wars and 168 natural disasters are in the private atlas (kind_robots#7952), 1,354 events in all, 78 of the new ones with a dispute line, on a new Wars layer beside Disasters. Thin so far: Africa and the Americas before 1500, and Oceania.
2026-12-28: discoveries and inventions part done. 275 are in the private atlas (kind_robots#7958), 1,629 events in all, 34 of the new ones with a dispute line, all on the Ideas layer. Thin so far: Oceania, the Americas before 1500, and Africa outside Egypt.
2026-12-28: cultural events part done. 323 are in the private atlas (kind_robots#7959), 1,952 events in all, 30 of the new ones with a dispute line, on a new Culture layer. Thin so far: Oceania, South America and Africa.
2026-12-28: culture pictures part done. All 323 cultural events have a freely licensed Wikimedia Commons picture, looked at and credited, and the card shows it (kind_robots#7961). Pictures load from Wikimedia. Still open: pictures for discoveries, wars, disasters and the other layers, and more events. Cards not yet seen on a real screen.
Closed 2026-12-29: 274 disasters, 351 wars, 391 discoveries and ideas and 457 cultural events, spread over every era and region, with pictures, credits and dispute lines (kind_robots#8013).
<!-- note:end t-007 -->

## t-011 — Autoplay and reproducible private video export

<!-- note:begin t-011 -->
Closed 2026-12-29: three repeatable tours of 76, 246 and 5,034 stops with pause, skip, seek, four speeds, chapter cards and captions; missing pictures never hold them up. The 76-stop tour was played from the Big Bang to today in a browser; the full one was run by a test. A private 20-stop sample video with captions and credits was made with scripts/timeline_tour_export.ts. Nothing was uploaded (kind_robots#8016).
<!-- note:end t-011 -->

## t-012 — Whole-atlas performance, accessibility and private handoff

<!-- note:begin t-012 -->
Closed 2026-12-29: 5,034 events and a synthetic 20,000 were timed with and without a screen, crowded pins and the ruler were fixed, and an automatic accessibility check found no faults left on eight screens (kind_robots#8017). Not checked, because it can't be done from an agent session: a slow phone, a screen reader, and the live page while signed in. Compressed buckets were not needed at this size; split by chapter past about 10,000 events. Limits, cost and next steps are in PLAYTEST-HANDOFF-2026-12-29.md. No public release.
<!-- note:end t-012 -->

## t-013 — Notable people across eras and regions

<!-- note:begin t-013 -->
First set merged in kind_robots PR #7924: 374 people from Wikipedia's level 4 list of 1,908, balanced by region and era, 48 with a dispute line, 744 real events in the atlas. Still open: the rest of the list, starting with South America (15) and Oceania (6), which are thin. Method and date rules are in kind_robots docs/design/timeline-of-everything-data.md, People.
Pictures 2026-12-29: kind_robots#7968 (a731eee3) gives all 374 people a freely licensed, credited Commons picture, each one looked at. Still open: the rest of Wikipedia's level 4 list, South America and Oceania first.
Closed 2026-12-29: 930 people events across eras and regions, with pictures and credits. Wikipedia's level 4 list is covered in part, by choice (kind_robots#8008).
<!-- note:end t-013 -->

## t-014 — Animal species, origins and extinctions

<!-- note:begin t-014 -->
First set merged in kind_robots#7939: 233 animal events checked against Wikipedia (123 evolution, 55 extinction, 27 discovery and rescue, 23 domestication, 5 human evolution), 37 with a dispute line. Still open: pictures and their rights for every animal record, more species, and domestications with no date in their own article (yak, reindeer, Bactrian camel, rabbit, ferret, honey bee).
Closed 2026-12-29: 438 events on life, from sponges to modern rescues, with fossil ranges given as ranges, 37 domestications and recorded extinctions, and pictures. Reindeer, carp, ferret and yam are missing because their articles give no date (kind_robots#8013).
<!-- note:end t-014 -->

## t-017 — Show time-appropriate historical polity borders by default

<!-- note:begin t-017 -->
Direct owner report 2026-12-30: expected national boundaries by default once viewing human history. Independent of stand-alone event visual work.

Kind Robots 98aadf5d413187dd299f33cb483435e77270176e draws licensed approximate boundaries for the selected source year from 51 bounded sharded files. 37 focused tests and two Chromium fixtures through the actual admin page with synthetic auth passed, including 1500 and 1991 canvas pixels and prehistory/2025 no-data behavior. Upstream v0.2.2 CC BY notice, pinned archive checksum and modifications recorded. No deployed or physical device test.

Kind Robots #8037 merged to main as 66c8b6ca74300418fa525ac28e5a71b3ac8b565b after all applicable hosted checks passed. 37 focused tests and synthetic-auth desktop/mobile browser fixtures verified the default licensed historical outlines, distinct 1500 and 1991 map pixels, and no-data messages before 3400 BCE and after 2024 CE. Production rollout and physical devices were not part of this code handoff.
<!-- note:end t-017 -->

## t-018 — Make Timeline entries art-first and editorial at every orientation

<!-- note:begin t-018 -->
Owner-directed entry presentation. Make existing art prominent and left-aligned in landscape, art first in portrait, and improve caption typography without rewriting facts or changing dates, credits, sources, map, or entry controls. Verify real phone, tablet and landscape browser views. No new art jobs or rollout.

Exact integrated Kind Robots app passed 39 focused tests and the actual admin route in isolated Chromium at four orientations. Verified big left artwork, portrait first, credited same-entry fallback after 404, no overflow, map flip, save and source affordances. No live edits.

Kind Robots #8038 merged with required hosted checks green. Actual entry passed isolated Chromium at four orientations and 39 focused tests; no direct rollout or replacement of missing originals.
<!-- note:end t-018 -->

## t-019 — Restore four missing Timeline event illustrations with archival sources

<!-- note:begin t-019 -->
Four credited, reviewed archival WebP previews verified on the isolated existing admin Timeline route in Chromium at 390×844, 768×1024 and 1440×900. All 41 focused Atlas tests and formatting passed; no event text, layout, credentials or live changes.

Kind Robots #8041 merged f33959373f67b90c4ebb1980c1f25b772db80587 after four hosted checks succeeded. The four credited, source-linked WebPs were verified on the existing admin route in isolated Chromium at phone, tablet, and desktop sizes. 41 focused tests passed. No live host action or deployment.
<!-- note:end t-019 -->
