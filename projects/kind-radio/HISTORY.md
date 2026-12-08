# kind-radio — task history archive

Full `note:` prose for completed kind-radio tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-003 — Global header dial: station registry, route families, remembered and pinned defaults, Spotify station

<!-- note:begin t-003 -->
kind_robots: utils/kindRadio/ (registry of 31 stations in 10 families, route-to-family tuning, per-family memory, pin everywhere, Spotify helpers), stores/kindRadioStore.ts, the header dial components/kind-radio/kind-radio-dial.vue beside the account hub, GET /api/kind-radio/tune (signed-in, finished entries for registry stations) and GET /api/kind-radio/spotify (embed card, Web API name and cover only when SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET are present). The Slime City in-game dial claims the airwaves while mounted. Contract test utils/scripts/verifyKindRadio.test.ts in Contract Tests. Done when merged with green checks.

Kind Robots #6848 merged as 87d9c3b4a56e07bb895cd29d298b1d449d8a97a3 after all sixteen final-head PR workflows passed. The global header dial, game-family stations, pinned defaults and Spotify integration landed.
<!-- note:end t-003 -->

## t-018 — Owner follow-up: free Spotify embed only, signed-out listening, chiptunes apart from off

<!-- note:begin t-018 -->
Silas 2026-12-08 PT follow-up (verbatim in notes_from_silas). Removes the Spotify Web API card route, opens the tune feeds and entry audio to signed-out listeners (on-air entries only, songs streamed through the server), and splits Slime City CHIPTUNES from OFF in the radio panel and quick settings. Also makes every ACE-Step song public ("Songs should all be public"): enqueue default, song request builders, and a data-only migration for existing song files. Done when kind_robots#6856 merges with green checks.

Kind Robots #6856 merged at 8b624ca14815e2dfddb004925509588c74a8ba07 after all 17 exact-head PR workflows passed. The change includes the free Spotify embed, signed-out radio, public song visibility migration and separate Chiptunes and Off settings.
<!-- note:end t-018 -->

## t-007 — Station art for all 31 stations and the ten family worlds

<!-- note:begin t-007 -->
Silas 2026-12-08 PT on the dial screenshot: "Don't know why it's so hard to get an art first design, these radio stations and worlds need images." Ledger art/STATION-ART-ROUND-1.yaml queued 41 public krea2 renders (ArtJobs 81954-81994): a square painting per station and a wide world banner per family. kind_robots#6871 makes the dial art-first and binds them by ArtJob id (utils/kindRadio/art.ts, public GET /api/kind-radio/art), so each painting shows when it lands. Done when #6871 merges and every render is DONE and loads from /api/art/images/<id>/file; re-roll any take that paints text or drifts off-brief by pointing its key at a new job. #6871 merged and all 46 renders are DONE. Re-rolls 81995-81999 (KSLM, Purr FM, Losers' Lounge, Bell Town, Swap Meet) are cleaner; kind_robots#6874 binds them. Seven more re-rolls queued (82000-82006: Bell Town again, Quarter Pocket, Attract Mode, Draft Day and the Slime City, Arcade and Superfamous worlds, where "World banner art" made the model paint the word WORLD); bind those once DONE, then done. #6874 merged. All seven re-rolls DONE and clean; kind_robots#6875 binds them, which completes every station and world. #6875 merged 2026-12-08: done.
<!-- note:end t-007 -->

## t-005 — Voice cards and radio effects for every new host

<!-- note:begin t-005 -->
One voice card per recurring host and caller named in DESIGN-BRIEF.md (AMIbot, the Night Archivist, Albina, the Projectionist, the Badge Desk trio, Padre Carrion, Deacon Clapper, Gale, the Wandering Narrator, Auctioneer Dillo, Initials AAA, the captive plumber, the C.A.T.S. desk, the Couch Crew, the Ship Computer, DJ Redshift, Fen, Juniper, Agnes, Remy, the Checkmate hosts), with canon checks for game characters. New procedural effects: wind, coin drop, laser, crowd, gavel, organ sting. Extend the radio tests for the new cards.

Implementation branch worker/kind-radio-t-005-f6c8b29e in kind_robots adds recurring host cards and six procedural effects with regression tests; awaiting CI and merge.

kind_robots#6877 merged; latest-head TypeScript, Contract Tests, formatting, layout and schema parity checks all passed; branch janitor succeeded. 29 recurring host cards and six effects delivered. Actual audio audition remains final QA.
<!-- note:end t-005 -->

## t-020 — Verify station readiness independently of a single finished track

<!-- note:begin t-020 -->
The design brief requires 8 finished songs and 4 finished segments per generated station; the current dial only checks whether any entry exists. Expose accurate per-station counts and readiness in studio/dial, clearly distinguish incomplete programming from a fully on-air station, and test empty, partial, complete and embed stations. Preserve existing Slime City listening during the transition; incomplete stations must never be reported as meeting the final content standard. No quota applies to the free Spotify embed.

Kind Robots worker/kind-radio-t-020-51ad47f8 implements shared per-station finished songs, scenes and programme format counts, readiness labels, preserves Slime City previews and Spotify, and adds regression checks. Pending CI.

PR silasfelinus/kind_robots#6885 merged with all recorded checks successful, including Contract Tests, TypeScript, formatting and layout. Readiness distinguishes empty, preview, complete and embed stations. Device and live playback remain covered by t-017.
<!-- note:end t-020 -->

## t-004 — Generalise the radio studio to every Kind Radio family

<!-- note:begin t-004 -->
Turn /admin/slime-city-radio into the Kind Radio studio without losing Slime City data or edits: station picker and family filter from utils/kindRadio/stations.ts, create/render for any registry station, per-family canon seeds that seed only missing slugs, admin channel tab renamed (keep the old route working). Per-family seed files replace the Slime City-only seed list for new families.

Kind Robots branch worker/kind-radio-t-004-b4e719 generalizes the studio to all generated stations, preserves Slime City seed slugs, adds family catalogs and API validation, and tests seed idempotency. Await CI and merge.

PRs silasfelinus/kind_robots#6882 and #6895 merged. Follow-up #6895 head 4fc96061b768c38f4f8cfe8afa39de8c0d762856 passed navigation, TypeScript, contract, formatting and other implementation checks. Universal studio, missing-only seeds, host resolution and job attribution implemented. Live media and device QA remain t-017.
<!-- note:end t-004 -->
