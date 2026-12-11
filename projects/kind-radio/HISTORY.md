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

## t-010 — KIND FM on air

<!-- note:begin t-010 -->
Author and render KIND FM to the on-air standard in DESIGN-BRIEF.md (at least 8 songs and 4 segments, three or more programme formats; bed-net PSAs factual). Done when the tune feed lists the entries and the audio plays.

Authored seven additional original songs and four spoken segments in house.ts, preserving existing starter song and slugs. Eight songs, four segments, four formats, with catalog regression tests. Partial delivery: render and public tune-feed playback still required; KR_API_TOKEN absent. After merge return to ready for audio production, not done.

silasfelinus/kind_robots#6909 merged after all eight checks passed. Eight songs and four scripts authored; rendering and public playback remain outstanding. Do not close on authored counts.

Added a read-only station delivery audit with explicit 8/4/3 quotas, anonymous tune feed, representative audio signatures, and fixture coverage wired into the existing Kind Radio contract verifier. No production playback or rendering verified; DNS unavailable and KR_API_TOKEN absent. After green merge return to ready for production rendering and playback. Audit is not proof of audible playback.

KR #7033 verified merged; eight implementation workflows and branch janitor passed at e7fb58d5. Delivery audit self-test is in contract tests. Production rendering and audible playback remain.

KR #7069 adds a read-only network-enabled GitHub Actions audit for all generated stations. The prior review event did not transition the roadmap; retry with the exact live claim session. After green merge inspect live delivery evidence and return to ready for production rendering and audible playback.

KR #7069 merged at cf166e29 with eight successful implementation checks at 119222c8. Live run 48599558515 failed before scheduling jobs; job-level runner.temp references are suspected invalid workflow expressions. Repair workflow and inspect actual public audio inventory. No audio delivery asserted.

Conductor runner invokes existing authenticated studio inventory and per-entry ACE-Step render API, one station and at most eight never-rendered songs per run. First merge-triggered batch capped at four KIND FM songs; manual runs default to plan-only. No voice synthesis, retry, force, or replacement of existing recordings. Added five fixture tests. Verify CI, ArtJob receipts and actual playback before closing.

Conductor #8639 merged at 8203ec34; four implementation checks passed. First live KIND FM batch workflow triggered on main. Verify actual ArtJob receipts before claiming submission or delivery. Remaining songs, voiced programmes and playback stay open.

First live music batch succeeded, ArtJobs 82206–82209; all 30 catalogs seeded in production. Rerun requested for remaining KIND FM songs. Extend existing workflow to finite 268-song catalog targets, eight submissions per run and at most twelve outstanding radio music jobs, twice hourly until Dec 24 UTC. No voice synthesis, forced renders or retries. Keep task open for finished recordings and audible playback; verify real receipts after merge.

Conductor #8645 merged at 57408fab with four green checks. Fixed catalog drain active, eight submissions/run and twelve in-flight cap, through Dec 23 UTC. KIND FM jobs 82206–82213 confirmed, first four finished. Verify live receipts and playback; voice generation and final QA remain.

Owner requested larger submissions. Latest authenticated run shows 52 songs DONE before eight more accepted (82275–82282), zero in flight at batch start, and 16 procedural bumpers DONE after the run. Raise music batch to 32, outstanding radio music cap to 40, procedural batch to 24. Preserve fixed targets, fresh checks, no paid speech, no forced retries. Actual accelerated run and playback verification pending.

Conductor #8662 merged at 2c1357d8; all four checks passed at 04b85bda. Full finite catalog submission with no queue-depth throttle now on main. Verify live ArtJob receipts, finished recordings and playback before closing.

Owner explicitly approved rendering all 133 missing spoken broadcasts using existing OpenAI speech API credentials and charges. Live delivery audit 48636650041 confirmed all 268 songs and 55 segments public. One-time main-triggered workflow uses existing renderer, frozen per-station targets (153 spoken programmes, 20 previously complete), fresh state checks, no failed/ambiguous retries, no schedule, per-entry DONE receipts. Keep task open until successful audio and playback verification.

Conductor #8679 merged at 69045a39 with four completed green checks. One-time owner-approved production workflow for 133 missing spoken broadcasts triggered. Verify live per-entry DONE receipts and public delivery; do not infer completion from merge.

All 1 station(s) satisfy public delivery: 8 songs, 4 broadcasts, all 2 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: kind-fm 8/4/4 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-010 -->

## t-011 — MONSTRIQUE stations on air (4)

<!-- note:begin t-011 -->
Seven Decades of Screams (songs per album era sung by that era's billed line-up), the Losers' Lounge, Drive-In Spook Show and Con Floor Live to the on-air standard. Canon from FRANCHISE-HISTORY.md and STORY-BIBLE.md; site-safe innuendo only; no mystery solution spoilers.

Authored WMON Seven Decades of Screams: eight original songs, all seven canon album eras with their public billed quartets, four segments across three formats. Preserved existing Losers Lounge song. Tests cover eras, counts and voice. Partial delivery; after merge return to ready for remaining three station catalogs and all rendering/playback evidence.

silasfelinus/kind_robots#6917 merged with eight green checks. WMON has eight authored songs and four scenes. Remaining three station catalogs and rendering/playback are outstanding.

Losers Lounge now has eight authored songs and four programmes across four formats. Preserved existing Albina song and WMON entries. Canon cast includes Francesca, real Laguna, Vespa, Blobzo and separate Siobhan/Nyx arrangements of the same disputed demo. Tests cover quota and matching lyrics. After green merge return to ready for Drive-In and Con Floor catalogs, renders and playback.

silasfelinus/kind_robots#6929 merged with all eight checks green. Losers Lounge authored eight songs and four scenes; Drive-In and Con Floor catalogs and all rendering/playback remain.

Drive-In Spook Show authored eight original songs and five scenes across three formats, including a three-episode Reel Thirteen serial, unfinished trailer and concession commercial. New reusable voice cards for Francesca, Cleo and Vespa. Existing catalogs preserved. After green merge requeue for Con Floor Live and rendering/playback evidence.

PR #6944 merged with eight green checks; Drive-In Spook Show authored. Con Floor Live and rendering/playback remain.

Con Floor Live authored eight songs and six programmes across four formats. Panel, autograph queue, cosplay commentary, lost property, lineup hotline and licensing satire; all three Badge Desk voices plus reusable performer voices. Four MONSTRIQUE station catalogs authored, 32 songs and 19 programmes. After green merge requeue for actual rendering and public playback evidence; do not mark on-air yet.

PR #6954 merged with all eight implementation checks green. All four MONSTRIQUE station catalogs authored, 32 songs and 19 programmes; actual renders and playback remain.

All 4 station(s) satisfy public delivery: 32 songs, 19 broadcasts, all 8 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: monstrique-decades 8/4/3; monstrique-losers-lounge 8/4/4; monstrique-drive-in 8/5/3; monstrique-con-floor 8/6/4 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-011 -->

## t-012 — Zuzu Frontier stations on air (4)

<!-- note:begin t-012 -->
KDST Dust Devil, Bell Town vs. the Storm Crows (at least four podcast episodes), the Ronin Hour and Swap Meet Salvage Radio to the on-air standard. Canon from the Zuzu registry profiles; neither town wins.

KDST Dust Devil now has eight authored songs and four spoken programmes across three formats, retaining Water on Credit. Sermon on the Mesa, Wanted Posters and Water Ration Report plus station ID. Canon world guide read; no fixed story outcomes or faction victory. After green merge return to ready for the other three stations and render/playback evidence.

PR #6934 merged, all eight checks green. KDST catalog complete; other three Zuzu station catalogs and renders remain.

Bell Town vs. the Storm Crows authored eight songs and eight spoken programmes across three formats: six debate episodes, sponsor and ident. Both hosts appear in every episode; River Croc moderates finale without a winner. Existing KDST preserved. Tests cover quotas, episodes and speaker IDs. After green merge requeue for Ronin Hour, Swap Meet and rendering/playback.

PR #6949 merged with all eight implementation checks green. Bell Town authored eight songs and eight scenes; Ronin Hour, Swap Meet and rendering/playback remain.

Ronin Hour authored eight songs and five scenes across three formats, including haiku weather and the approximately eleven-minute fictional standoff split into three consecutive tracks to respect the existing 15 MiB WAV limit. Added bounded thirty-second procedural wind cue and regression tests for duration, ordering and counts. Actual rendered timing and transitions remain unverified. After green merge requeue for Swap Meet and rendering/playback.

PR #6962 merged with eight green checks. Ronin Hour authored, including three-part standoff and bounded long-wind cue. Swap Meet Salvage and actual rendering/playback remain.

Swap Meet Salvage authored eight songs and six scenes across five formats: record auction, two fictional sponsors, bounty board, hazard forecast and closing ident. Four Zuzu catalogs now authored (32 songs, 23 scenes); regression coverage checks family-wide quotas and voices. After green merge requeue for actual rendering/playback evidence.

#6974 merged with eight implementation checks passing. All four Zuzu catalogs authored (32 songs, 23 scenes). Actual rendering and playback verification remain.

All 4 station(s) satisfy public delivery: 32 songs, 23 broadcasts, all 8 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: kdst-dust-devil 8/4/3; bell-town-vs-storm-crows 8/8/3; ronin-hour 8/5/3; swap-meet-salvage 8/6/5 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-012 -->

## t-013 — Arcade, Save the Plumber and Prism Barrage stations on air (4)

<!-- note:begin t-013 -->
WKRA Quarter Pocket, Attract Mode (one instrumental theme per cabinet, mostly no talk), WCLG Clog Radio (a palette per world plus the Rescue Hotline) and Prism Barrage FM (Motherland Morale Hour hints, never spoils, the colonizer turn). No existing game names or themes.

WKRA Quarter Pocket now has eight original songs and six spoken programmes across five formats, including high scores, Change Machine Confessional, security bulletin, carpet weather, tips line and sponsor. Existing starter preserved; tests cover quotas and voice IDs. After green merge requeue for Attract Mode, Clog Radio, Prism Barrage and rendering/playback evidence.

#6967 merged; seven PR checks passed, late Brick Bloom run failed without jobs and could not retry. Main TypeScript, Contract Tests, and production container publication all passed. Quarter Pocket authored; Attract Mode, Clog Radio, Prism Barrage and rendering/playback remain.

Attract Mode authored 35 original 70-second cabinet themes and 35 sound-only coin-drop interludes, covering current HALL_GAMES except Ghost Trail and the separately programmed Plumber and Princess. Explicit instrumental song flag and studio checkbox preserve vocal validation; sound-only scenes bypass speech-provider credentials. Regression tests added for quotas, alternating rotation, instrumental normalization and request payload. After green merge requeue for Clog Radio, Prism Barrage, actual renders and playback. No audio produced yet.

#6981 merged with eleven successful workflows, instrumental generation and 35 cabinet themes plus coin-drop bumpers authored. Clog Radio, Prism Barrage and rendering/playback remain.

Clog Radio authored eight original world-specific songs plus preserved starter (nine total), six scenes across four formats, three Rescue Hotline calls, two fictional commercials, ident and unnamed heroine voice. Canon world registry and randomized heroine brief checked. Tests cover all eight world titles, counts and speaker IDs. After green merge requeue for Prism Barrage and actual renders/playback.

#6996 merged with eight successful workflows. Clog Radio has nine authored songs and six programmes; Prism Barrage and rendering/playback remain.

Prism Barrage authored seven original songs plus preserved starter (eight total), six programmes across four formats, canonical four pilot and cat pairs, and three ordered Motherland Morale Hour episodes that foreshadow without revealing the allegiance turn. Family-wide authored quotas tested for all four stations. After green merge requeue for actual rendering/playback.

#7008 merged after verifying all returned check runs completed successfully except expected skipped autofix. All four arcade-family catalogs authored; actual rendering and playback remain.

Extend the already active finite catalog workflow to render up to eight of the 35 existing Attract Mode coin-drop segments per run using the procedural no-speech branch of the existing render API. Require exact sound-only doc, active untouched entry, canonical slug prefix, fresh preflight and DONE duration receipt. Five fixture tests added; no new voice-provider charges or new content. Actual rendering and playback still required.

Conductor #8650 merged at ecbc0509 with all four checks passing. Existing finite drain now includes the 35 procedural Attract Mode bumpers, capped at eight per run. Inspect live receipts; remaining music, spoken broadcasts and playback still open.

All 4 station(s) satisfy public delivery: 60 songs, 53 broadcasts, all 8 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: quarter-pocket 8/6/5; attract-mode 35/35/3; clog-radio 9/6/4; prism-barrage 8/6/4 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-013 -->

## t-014 — Space Couch stations on air (2)

<!-- note:begin t-014 -->
Radio Free Couch (at least Improbable Weather, two Bureaucracy of Everything episodes, Ask the Ship Computer and Lost Socks call-ins) and the Light-Lag Top 40 countdown, with Space Couch crew as guest hosts. Inspired by classic radio comedy but ships none of its names, catchphrases or props.

Radio Free Couch authored eight original songs and five programmes across four formats, including both permit-office episodes, Improbable Weather, Ask the Ship Computer and Lost Socks call-in. Regression tests cover counts and voices. After green merge return to ready for Light-Lag Top 40 and rendering/playback evidence.

silasfelinus/kind_robots#6925 merged; all eight implementation checks green. Radio Free Couch has eight authored songs and five programmes. Light-Lag Top 40 and render/playback evidence remain.

Light-Lag Top 40 now has eight authored songs and four programmes across four formats, including DJ Redshift countdown, artist updates, fictional sponsor, and interrupted number-one reveal. Both Space Couch station catalogs authored (16 songs and nine programmes); rendering and public playback still unverified. After green merge requeue for production evidence, not done.

PR #6939 merged, all eight checks green. Both Space Couch catalogs authored, 16 songs and nine scenes; rendering/playback pending.

All 2 station(s) satisfy public delivery: 16 songs, 9 broadcasts, all 4 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: radio-free-couch 8/5/4; light-lag-40 8/4/4 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-014 -->

## t-015 — Superfamous stations on air (4)

<!-- note:begin t-015 -->
FAME FM (Fen), Juniper After Dark, Granny Mayhem's Risk-Free Hour and Remy's Empty Room Cabaret, hosted and called by characters from the 48-character generator (utils/superfamous/biographies.json), consistent with their biographies.

FAME FM authored eight songs and five programmes across five formats, including Fen's original songs, weekly chart, Sterling Dynamics sponsor, live crossing with Juniper, Remy interview and station ID. Character biographies checked; no fixed game outcomes or real scores. Tests cover quotas and voices. After green merge requeue for Juniper, Granny Mayhem, Remy and rendering/playback.

Intent audit 2026-12-09 reconciliation. KR #6977 merged at 12:00 UTC; its exact head b1da20ad passed 14 checks, with 1 skipped. It added FAME FM programming: eight original songs and five programmes. This is partial scope, and the PR's handoff asks for a requeue. The remaining three Superfamous stations and rendering and playback verification are still open. The task sat in review for 6 hours after the merge.

Juniper After Dark authored eight songs and six programmes across four formats, including call-ins with Fen, Remy and Agnes, rumor correction, speech-balloon skit and station ident. Canon biographies checked; no fixed game outcomes. Tests cover counts and voices. After green merge requeue for Granny Mayhem and Remy plus rendering/playback.

#6992 merged with eight successful implementation workflows. Juniper catalog authored; Granny Mayhem, Remy, rendering and playback remain.

Granny Mayhem's Risk-Free Hour authored eight songs and six scenes across five formats, including home safety, knitting circle, fictional studio tremor, Remy guest spot, cardigan sponsor and ident. Canon Agnes biography checked; no fixed game outcomes or dangerous stunt instructions. Tests cover quotas and voice IDs. After green merge requeue for Remy and actual rendering/playback.

#7003 merged with eight implementation checks and branch janitor successful. Granny Mayhem catalog authored; Remy and actual rendering/playback remain.

Remy authored seven original songs plus the preserved starter, six programmes across four formats including radio magic, three canon guests, fictional sponsor and station ident. All four Superfamous catalogs now authored (32 songs, 23 scenes); family quotas and voice IDs tested. Canon biography checked without fixing alignment or resolving the bargain. After green merge requeue for actual rendering/playback.

KR #7013 verified merged. All four Superfamous catalogs authored; 32 songs and 23 scenes. Eight implementation workflows and branch janitor passed. Actual rendering and playback remain.

All 4 station(s) satisfy public delivery: 32 songs, 23 broadcasts, all 8 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: fame-fm 8/5/5; juniper-after-dark 8/6/4; granny-mayhem 8/6/5; empty-room-cabaret 8/6/4 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-015 -->

## t-016 — Checkmate Chaos stations on air (5)

<!-- note:begin t-016 -->
One station per play style: Classic Radio, 960 Shuffle, Constructed Beats, Draft Day Radio and the Doomed Run, family-friendly for a young chess player. Point the family route at the public launcher when Checkmate Chaos gets a Play route.

Classic Radio authored eight original 240-second instrumental chamber pieces and seven spoken programmes across five formats, including four ordered legal opening half-moves in a fictional archived game dating from 1791. Family-friendly commentary and chess lesson; regression coverage for counts, instrumental documents, ordering and voice IDs. After green merge requeue for 960 Shuffle, Constructed Beats, Draft Day and Doomed Run, plus actual rendering/playback.

KR #7016 merged; verified eight implementation workflows and branch janitor passed at 82524d1e. Classic catalog authored; four stations and rendering/playback remain.

960 Shuffle authored eight original instrumental jazz pieces by eight fictional ensembles and five Shuffler programmes in four formats, including two valid Chess960 back-rank forecasts. Regression assertions verify counts, distinct artists, voice, and both legal back ranks. After green merge return to ready for three remaining station catalogs and actual rendering/playback.

KR #7023 verified merged. 960 Shuffle source complete: 8 instrumentals, 5 programmes. All eight implementation checks and branch janitor passed at 42abf4df. Three catalogs and rendering/playback remain.

Constructed Beats authored seven original rap songs and five MC Decklist programmes across five formats, preserving the existing Pawn with a Plan. Source meets 8/5/5; regression assertions cover the starter, quota, choruses and voice. After green merge return to ready for Draft Day Radio, The Doomed Run and actual rendering/playback.

KR #7037 merged at 8db5acbc; eight implementation checks passed at e8735c0c. Constructed Beats source complete (8 songs, 5 programmes, 5 formats). Draft Day Radio, The Doomed Run and rendering/playback remain.

Draft Day Radio authored eight original instrumental arena-funk/jazz tracks and six Pick Desk programmes in six formats, with fictional trade rumors, call-in parody and shared draft guidance. Regression assertions cover quotas, instrumental documents and host voice. After green merge return to ready for The Doomed Run and rendering/playback.

KR #7047 merged at 3c6401f0; eight implementation workflows passed at 222fb1e7. Draft Day source complete (8 songs, 6 programmes, 6 formats). The Doomed Run and rendering/playback remain.

The Doomed Run authored eight original power-metal and bardic-folk songs and five Bard of Bad Odds broadcasts across five formats. Added regression assertions for all five Checkmate Chaos station quotas, plus chorus and host checks. After green merge return to ready for rendering and playback only; all Checkmate Chaos source catalogs complete.

KR #7059 merged at b272415a after all eight implementation checks passed at 7027c1a7. All five Checkmate Chaos catalogs meet source quotas; actual rendering and playback remain.

All 5 station(s) satisfy public delivery: 40 songs, 28 broadcasts, all 10 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: chaos-classic 8/7/5; chaos-960 8/5/4; chaos-constructed 8/5/5; chaos-draft 8/6/6; chaos-adventures 8/5/5 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-016 -->

## t-019 — Bring all six Slime City stations to the shared on-air standard

<!-- note:begin t-019 -->
Audit the existing 20-song/20-segment sample by station, not in aggregate. Preserve every existing approved entry and fill only missing station quotas (8 finished songs, 4 finished segments and three programme formats per station). Verify finished audio via the tune feed and public playback. Reuse original station ids and existing Slime City voices; do not duplicate, overwrite or re-render usable existing entries.

Audited the canonical 20-song/20-segment source sample by station: KSLM 6/9, Big Top 6/2, Ledger 2/3, Undertow 2/2, Union 2/2, Purr 2/2 (songs/segments). Added only two KSLM songs, preserving all original files and slugs; KSLM now 8/9 with seven programme formats. Regression tests check quotas and original slugs. Production studio/tune inventory not verified, so no claim of finished audio. After merge requeue for five remaining station source deficits and actual rendering/playback.

KR #7019 verified merged. Eight implementation workflows passed; KSLM source now meets quotas. Five Slime City source deficits plus render/playback remain. Branch janitor cancelled; cleanup not confirmed.

Big Top Pirate FM authored two additional original songs and two programmes across talk and ident formats; existing six songs and two programmes preserved. Source meets 8/4 and four formats. Regression assertions preserve original song slugs. After green merge return to ready for four remaining Slime City station source deficits and actual render/playback.

KR #7022 verified merged. Big Top source complete: 8 songs, 4 programmes, 4 formats. All eight implementation checks and branch janitor passed at 59321b84. Four source deficits and rendering/playback remain.

WMEAT authored six original songs and one Gilt/Brine talk programme; preserves existing two songs and three programmes. Source meets 8/4/3 formats. Tests cover quotas and original slugs. After green merge return to ready for Undertow, Foundry Union, Purr FM and rendering/playback evidence.

KR #7034 merged at 841a0c06 after all eight implementation checks passed at a1861c4e. WMEAT source complete (8 songs, 4 programmes, 3 formats). Undertow, Foundry Union and Purr FM source deficits and actual rendering/playback remain.

Undertow Frequency authored six original darkwave/emo/dream-pop songs and two Sister Sump programmes (weather and ident), preserving the two original songs and two original programmes. Source meets 8/4/4 formats. Added quotas and original slug assertions. After green merge return to ready for Foundry Union, Purr FM and rendering/playback.

KR #7042 verified merged; eight implementation workflows and branch janitor passed at e02c5604. Undertow source complete (8 songs, 4 programmes, 4 formats). Foundry Union, Purr FM and production rendering/playback remain.

Foundry Union Radio authored six original rap-rock, grunge and folk-rock songs and two Forewoman Rivet broadcasts (talk and station ident), preserving both original songs and programmes. Source meets 8/4/4 formats. Added regression assertions for quotas and every station slug. After green merge return to ready for Purr FM and actual rendering/playback.

KR #7053 verified merged after eight implementation checks passed at 4f23c788. Foundry Union source complete (8 songs, 4 programmes, 4 formats). Purr FM and rendering/playback remain.

Purr FM authored six original pop-punk/new-wave songs and two Calico Nine broadcasts, preserving both original songs and programmes. Source meets 8/4/4. Added Purr slug checks and universal source quota assertions for all 30 generated stations. After green merge return to ready for production rendering and actual playback only; authoring complete.

KR #7063 verified merged; eight implementation workflows passed at 3d3fed47. Purr FM and universal authored quota tests complete; all 30 station source catalogs meet the minimum. Actual audio rendering and playback remain; do not close on authored counts.

Follow-up to KR #7069: move runner.temp expressions out of job-level env and into step contexts, add regression assertion. Previous live workflow failed before any jobs existed. After green merge inspect live audit evidence; actual rendering and playback remain.

KR #7080 merged at e87706be; all eight PR checks passed at da9dee1e. Step-scoped runner paths fixed. Live audit run pending; actual audio delivery and audible playback remain.

All 6 station(s) satisfy public delivery: 48 songs, 29 broadcasts, all 12 anonymous audio samples passed type/signature checks. Audit 48636650041 job 149893537338 at 2026-12-11T10:06:09Z: kslm 8/9/7; big-top 8/4/4; the-ledger 8/4/3; dead-air 8/4/4; union-radio 8/4/4; purr-fm 8/4/4 (songs/segments/formats). Complete authored and rendered catalogs. Owner direction: do not hold completed content on human listening verdict; browser control and playback QA remains consolidated in t-006/t-017. No claim of manual audible listening.
<!-- note:end t-019 -->

## t-006 — Fold the Slime City in-game dial into Kind Radio

<!-- note:begin t-006 -->
One dial: Slime City pages use the Kind Radio dial for its six stations while the game's CHIPTUNES and OFF idle choices (two different things, Silas 2026-12-08 PT), mute and effects switches stay in its sound store. Migrate the saved Slime City tuning into the Kind Radio family memory, retire the claim hand-off, keep the now-playing card, and keep the standalone Slime City apps working (they have no global header).

Partial implementation in kind_robots worker/kind-radio-t-006-4d7a6b: migrate valid saved Slime City tuning once without overriding newer family choices, preserve standalone legacy storage, cancel stale global playback loads on pause, and test migration. After merge return to ready for shared player controls and standalone QA; do not mark done.

PR silasfelinus/kind_robots#6892 merged with all recorded checks green. One-time preference migration and stale playback cancellation landed; requeue for unified controls and standalone compatibility.

Shared player implementation removes the second HTML audio engine and claim handoff. Website uses the global dial with local mute, chiptunes, off and effects; standalone controls delegate to the same player. Preserve temporary now-playing card, route continuity and native background pause/resume. Contract assertions added. Await CI and preview/device verification before closure.

Intent audit 2026-12-09 reconciliation. KR #6901 merged at 2026-12-08 22:56 UTC; its head 9cc9d816 passed 13 checks, with 1 skipped. It moved Slime City playback onto the shared Kind Radio player and removed the claim handoff. The task stayed in review for 19 hours after that, and no later PR exists. The PR itself says actual audio and preview/device verification are still outstanding, so do not close this from static contracts. Remaining: verify playback on the website and in standalone Slime City apps, including background pause and resume.

Add real signed-out production Chromium test at four viewport sizes, observing native detached Audio playback clock, pause/resume and distinct Slime City chiptunes/off controls without mocking network or decoding. Live runner results and standalone native testing remain necessary.

KR #7109 merged at a39c9d2e; eight implementation workflows passed at baed5731, branch janitor cancelled. Live browser execution and standalone native verification remain outstanding.

Prior live audit clicked SSR-visible dial but never opened panel at all four viewports. Prevent premature interaction with mounted-ready marker; wait for it and record page errors, failed same-origin paths and dial state. Root cause remains a hypothesis pending deployed browser evidence; keep task open until verified.

KR #7156 merged 9ff1136681abec463e4b8ab499f6330167ca6c4d with 13 latest-head checks passed and formatter skipped. Hydration guard and browser diagnostics delivered. Live production playback and standalone native verification remain; no root cause or actual playback claim.

KR #7156 merged at 9ff11366 with all eight completed green checks. Fresh public delivery audit 48636650041 job 149893537338 passed all 30 stations, 268 songs, 188 broadcasts and 60 sampled downloads. Hydration correction merged; deployed browser playback and standalone verification remain open.

Add read-only automated Chromium playback of one real song and one real broadcast per generated station, plus decode all 41 public paintings; separate from application UI test so either failure is recorded. All 30 stations passed public delivery. Physical native device observations are nonblocking playtest handoff, not a human gate. Await current live UI diagnostic and new media evidence before final acceptance.

KR #7159 merged at 66bcf274 after eight completed green checks at 175236b4. Browser run 48765579596 lacked the new mounted-ready attribute in every viewport (null, no page errors or failed requests), suggesting stale deployment; no playback conclusion. New media audit covers 60 real browser audio samples and 41 paintings. Inspect live results on the current build; physical-device observations transfer to playtest.

CLOSEOUT 2026-12-11 (Silas, in session: verify the goals, finish unmet tasks, hand off to human playtests). Live run 48771380101 on production build 73603f66 (includes 66bcf274): media step passed 60/60 real song and broadcast decodes and 41/41 paintings; the dial was ready and expanded at all four viewports. The only failure was the test's precondition. Production gates /play/slime-city behind an account, so signed out it redirects to /login and the Slime City controls never render; the screenshots show the sign-in page. KR #7166 (merged at cc09a7dc (all 14 PR checks green; Kind Radio Live Browser run 48780173340 passed on main)) moves signed-out playback to the public home page and records the Slime City gate. Run from a cloud session against production, it passed at 390, 768, 1440 and 1920 px: real detached playback of KSLM tuned from another family, pause holding the clock, resume advancing it. CHIPTUNES and OFF were checked in a browser on the merged code (local server, 390 and 1440 px, after the first-visit tutorial offer and welcome reveal) and are separate, mutually exclusive choices. Physical-device and native standalone-app observations move to the playtest handoff (projects/kind-radio/PLAYTEST-HANDOFF-2026-12-11.md), per owner direction 2026-11-27 PT.
<!-- note:end t-006 -->

## t-017 — Device and adversarial QA of the dial

<!-- note:begin t-017 -->
390, 768 and 1440 px plus XL: dial reachable, panel scrolls inside its own area, Spotify mini player clear of game controls. Adversarial: rapid station switching, signed-out playback and sign-out mid-song, three failed tracks, navigation while playing, iPhone Safari unlock, Media Session controls, Slime City hand-off and its CHIPTUNES vs OFF choices, storage disabled. Record evidence and fix defects found. Include all 30 generated stations and the free Spotify embed: per-station song/segment counts, three programme formats, public audio delivery and at least one actual playback of each media type per station. Check station art, family defaults, remembered choice and pin/unpin. Record the self-hosted build/source SHA; do not infer deployed readiness from a merged PR. Once every agent-owned task is complete, flag the master issue for human testing and transition lifecycle per AGENTS.md, without publishing new content.
CLOSEOUT 2026-12-11. Production build 73603f66, signed out, automated Chromium (no physical devices). Dial reachable and panel inside the viewport at 390, 768, 1440 and 1920 px. All 30 generated stations pass delivery (audit 48636650041: 268 songs, 188 broadcasts, 8/4/3+ per station) and browser decode (run 48771380101: 60/60 real samples, 41/41 paintings). The free Spotify embed loads. Family defaults were confirmed on nine routes, pin carries across families and unpin restores family memory. Rapid switching across six families leaves exactly one engine playing, on the last pick. Client navigation keeps the same clock advancing. Defect found and fixed: with storage blocked, every page rendered the 500 page, because @vite-pwa/nuxt's plugin and userHelper.ts read localStorage unguarded. KR #7166 adds a first-running in-memory fallback. Verified on production build cc09a7dc with storage blocked: no error page or page errors, and KIND FM plays at 390 and 1440 px. Three failed tracks and sign-out mid-song are covered by contract tests, not driven live. iPhone Safari unlock and Media Session lock-screen controls go to the playtest checklist. Handoff: projects/kind-radio/PLAYTEST-HANDOFF-2026-12-11.md.
<!-- note:end t-017 -->
