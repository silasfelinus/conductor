# resonance-worlds — task history archive

Full `note:` prose for completed resonance-worlds tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-004 — Effect profiles and the world's tablet page

<!-- note:begin t-004 -->
The tablet's tabs and layout belong to the Holodeck project (t-152 to t-154). Owner on the gallery tablet: "15 pages is so unwieldy."

Implementation is up as a Holodeck pull request on branch worker/resonance-profiles, awaiting its checks. 1,332 unit tests, 39 room service tests, typecheck and build pass locally. Not tried in a physical headset.

Merged Holodeck #400 as 9f9fc676b36924ad1b534e684d8dcd227f1ebfb9 after latest-head bootstrap-tests and client-build (including browser smoke) passed. Profiles and account persistence implemented; world-specific controls are enabled when their effects exist. Physical headset testing remains unverified.
<!-- note:end t-004 -->

## t-007 — Chromatic color in the worlds: palettes, chords and a song's own look

<!-- note:begin t-007 -->
Built and pushed on holodeck branch worker/resonance-song-colors. Unit suite, typecheck and build pass; the browser check runs on the pull request.

Merged in holodeck pull request 399. Four world palettes with the twelve notes apart in each, chords of up to three notes mixed, low notes deep and broad and high ones bright and fine, and a look for each song (three colors and a twelve-petal flower), compared over fifteen pieces and the same on a replay. Colors cannot pass three flashes a second, by test. Note shapes and the flower carry it for color-blind visitors. Not tested on commercial recordings or a physical headset.
<!-- note:end t-007 -->

## t-003 — One shared music player that plays on between rooms

<!-- note:begin t-003 -->
Builds on docs/personal-music.md and docs/shared-media.md in Holodeck. Spotify cannot be a source.

Implementation is up as a Holodeck pull request on branch worker/resonance-music-player, awaiting its browser check. Unit tests, room service tests, typecheck and build pass locally. Not tried in a physical headset.

Merged into Holodeck. One player goes along from room to room, with artwork, favorites, queue, shuffle, repeat, crossfade and even loudness; see docs/music-player.md there. The physical player (t-005) should drive that same player. Every GitHub check passed. Not tried in a physical headset, on commercial recordings or on the real library. Kind Band's Music Manager is not built yet, so nothing is connected to it.
<!-- note:end t-003 -->

## t-013 — Dance and choreography that follow the phrase

<!-- note:begin t-013 -->
Uses the rigs of holodeck/t-082 and t-150 and existing animation clips; no second rig.

Dances built in holodeck pull request 402, waiting for its checks.

Merged in holodeck pull request 402. Both sisters dance on their existing rigs from 60 to 180 beats a minute, change with phrases, sections, rises and drops, and idle without a sure tempo. Size follows each person's music effects intensity. Not tried in a headset, in a browser with the real models dancing, or on commercial recordings. How it works is in holodeck docs/sisters-dance.md.
<!-- note:end t-013 -->

## t-005 — The physical music player every world builds on

<!-- note:begin t-005 -->
The player that stands in a world is built on holodeck branch worker/resonance-world-player, with the jukebox in the old hall as its plain body. Waiting for its checks.

Merged in Holodeck as 2037978 with every check green, the browser check included: the jukebox in the old hall is the plain body, and the Abyssal seashell console is the second. Clicked on the page, and pressed by trigger and fingertip in an emulated Quest 3. Not tried in a physical headset; that is a handoff note in docs/world-player.md.
<!-- note:end t-005 -->

## t-009 — The Abyssal Symphony opens: the sanctuary, its way in and its console

<!-- note:begin t-009 -->
The sanctuary is merged (Holodeck pull request 411, 2026-12-24): scenery, creatures, walking and swimming, five music effects, the six modelled pieces, and the way in. The entrance stands at the end of Slag Causeway in Slime City, not in The Long Drain, and on the Places list and tab. Still open: the seashell console as the working player, on holodeck branch worker/abyssal-console, which waits for t-005. Not tried in a physical headset; no frame time measured on a Quest 2.

Merged in holodeck pull requests 411 (the sanctuary, its creatures, five music effects, the six modelled pieces and the way in) and 413 (the seashell console as the working player). The entrance stands at the end of Slag Causeway in Slime City, and it is on the Places list and tab. Two synthetic songs were played through the console on the page in a private test room: play, next, back and pause by its crystals, and the sea heard their notes. Widest view 66 draws and 284,000 triangles in a software renderer. Not tried in a physical headset, no frame time measured on a Quest 2, and not tried on commercial recordings.
<!-- note:end t-009 -->

## t-010 — Abyssal: twelve ways the ocean hears the music

<!-- note:begin t-010 -->
Sixteen effects, three presets and their tests are built and open as a pull request in Holodeck; the browser check is running.

Holodeck PR #417 merged (716a14a2143908d174b91aa5abe149ec2adf48fc); latest-head Holodeck CI 51613566018 passed client-build and bootstrap-tests, branch removed. Sixteen registry effects, ambient/immersive/rave profiles, reduced flashing and silence behavior tested; author reported headless WebGL visual checks. Physical Quest frame rate and deployment remain unverified, not claimed.
<!-- note:end t-010 -->

## t-014 — DJ booths, console work and the dance floor

<!-- note:begin t-014 -->
Holodeck branch worker/resonance-dj-booth, head bfed34e. Booth, console work, walking, sets and the dance floor in packages/choreography, first dressed in the Abyssal Symphony. Unit suites, room service, typecheck and build pass here; the browser smoke runs on GitHub. No physical headset.

Merged in holodeck as 08fb9c0 after the full browser check, which walks to the booth and asks Serendipity down on the page and in an emulated Quest. Not tried in a physical headset; frame time on a Quest 2 is not measured. How the next world dresses a booth is in docs/dj-booth.md there.
<!-- note:end t-014 -->

## t-006 — Motion emitters: hands, bodies and objects that make magic

<!-- note:begin t-006 -->
Waits also on Holodeck's hands work (holodeck/t-154 and the hands branch).

Built and pushed on holodeck branch worker/resonance-motion, with Sandbox Mode (t-008) in the same change. Unit suite, typecheck and build pass; the browser check runs on the pull request.

Holodeck PR #414 merged at ce97f71a9f9ac80d63de4ce49ca1b9eb03b3c31b after latest-head 1fc24844 CI run 51631080586 completed bootstrap-tests and client-build successfully. Motion recognizers, registry, hand/page controls and sandbox verified by automated tests; slow-frame regression covered at 8–900 ms. Physical headset and frame rate not verified; per-world Abyssal activation remains t-011.
<!-- note:end t-006 -->

## t-008 — Sandbox Mode

<!-- note:begin t-008 -->
Prerequisites t-006 and t-007 verified done. Holodeck #414 delivered Motion sandbox preset, configurable emitter switches, color, size, trail, symmetry and inner timing in shared profiles, with page and tablet controls. Latest head 1fc24844 passed CI 51631080586 including browser smoke selecting the sandbox; merged ce97f71a9f9ac80d63de4ce49ca1b9eb03b3c31b. Available where world lists motion support; individual world integration is tracked separately. Physical XR not verified.
<!-- note:end t-008 -->

## t-015 — Themed costumes for the first world, and how to add more

<!-- note:begin t-015 -->
Looks: projects/holodeck/CHARACTER-FOUNDRY.md.

Holodeck branch worker/resonance-costumes, head 052bbe9.

Holodeck #419 merged at 3088696219b67e4cfe96c8be2e6b055449cf07e2 after latest head 00dfcaf3 passed both bootstrap-tests and client-build (run 51648528713); browser smoke includes Abyssal booth and emulated Quest interaction. Modular Medusa and Siren outfits, bounded cloth and palette patterns, dressing on entry/restoration on exit, tests for both rigs and documented costume assembly. Dependency t-014 done. Two extra draws and about 4900 triangles; the full scene is over its target budget at finest detail. Actual Quest 2 frame rate not measured; existing performance task t-025 remains open. No live deployment or physical XR proof.
<!-- note:end t-015 -->

## t-012 — Abyssal: the Leviathan and two more events

<!-- note:begin t-012 -->
Building the event director, the Leviathan and two more events of the ocean in Holodeck.

The event director, the Leviathan, the great spiral and the coral moon are built and tested on branch worker/abyssal-rare-events in Holodeck; its pull request follows.

Holodeck PR #418 merged at 78d8ca3356364b31250062f98f5ba84199a155e2 after current-head bootstrap-tests, client-build (browser smoke), and GitGuardian completed successfully. The three musical rare events, cooldowns and rarity tests are present; physical Quest performance remains separate.
<!-- note:end t-012 -->

## t-011 — Abyssal: six things your hands and body do

<!-- note:begin t-011 -->
Six local visual gestures; 26 focused tests, client typecheck/build and actual Chromium fish current passed. Physical Quest and rollout unverified.

Holodeck #425 reached main as 57820157 with all GitHub checks green including the browser suite. Six underwater gestures passed focused tests and the actual desktop school current regression. Physical Quest comfort, frame rate and production rollout were not verified.
<!-- note:end t-011 -->

## t-020 — Theatre screens for any world

<!-- note:begin t-020 -->
silasfelinus/holodeck#420 is open and waits for its browser check. Theatre screens hang in the Abyssal Symphony, one, three or all round, set from the tablet and the page. Tried in Chromium with software rendering, not in a physical headset.

Merged as silasfelinus/holodeck#420 on 2026-12-24. Screens hang in the Abyssal Symphony; a world gets them by naming its places (docs/theatre-screens.md). The browser run on #420 itself stopped at an old count in the media grid, corrected in #430; the full regression run 51748340011, which includes both, passed on 2026-12-25, with the tablet, film, next video and emulated Quest steps. Not tried in a physical headset, and frame rate on a Quest 2 is not measured.
<!-- note:end t-020 -->

## t-019 — The Abyssal Symphony meets the finished-world list

<!-- note:begin t-019 -->
Checked line by line against section 10 of the design; the table and the list for somebody with a headset are in Holodeck docs/abyssal-finished-world.md. The hand effects were plain stand-ins and are made properly now, the Motion sandbox preset can be chosen, the console's sheet comes down for whoever sits or is small, and the headset card explains swimming. Two Holodeck branches wait on the full browser regression.

Merged: the hands (silasfelinus/holodeck#440) and the headset card with the written check (silasfelinus/holodeck#441). The full browser regression passed on the head of each. The line-by-line table and seven things only a person in a headset can settle are in Holodeck docs/abyssal-finished-world.md. No physical headset has been tried; measured speed is t-025.
<!-- note:end t-019 -->

## t-016 — The Faerie Frequency opens: the glen, its way in, its altar and its music

<!-- note:begin t-016 -->
Proposed entrance: Overflow Wood, shared with Finders Keepers. Start from the gallery's Bioluminescence pieces.

Holodeck branch worker/resonance-worlds-t016-faerie-dot at b5694fe1 adds Overflow Wood access, an altar for authorized existing playback, twelve visual responses and three presets. 57 targeted tests, typecheck, build and signed-out Chromium rendering passed. Full browser CI, physical Quest performance and real authorized track playback remain unverified.

Reviewed on Holodeck main a2416b3 after PR 427 merged. The way in, the altar's player, twelve channels, three presets and the return work, and the full browser regression passed on 7e811c9. Rendered, the first version stands in for what the acceptance names: the flowers are a ring of sixteen solids that grow by 7 percent, the canopy is one flat hoop, the trees stretch by 3 percent, and the altar has no runes. Returned to ready so that the same session can finish the glen together with t-017.

Holodeck branch worker/resonance-faerie-alive rebuilds the glen in code (sixteen effects, runes and crystals on the altar, three presets) and adds t-017 (seven interactions, the Fairy Gathering and two more events, booth, both costumes, theatre screens). 1,668 unit tests, typecheck and build pass; the full browser regression is running on the branch. Not tried on a physical headset.

Merged in Holodeck main as fce01ab (PR 437). The glen is rebuilt in code, with sixteen effects, runes and crystals on the altar, three presets and the way in from Overflow Wood. The full browser regression passed on 40ec1ca (run 51857165626); after joining three later changes on main, 1,522 unit tests, typecheck and build pass. Not tried on a physical headset or with commercial recordings.
<!-- note:end t-016 -->

## t-017 — Faerie: hands, the Fairy Gathering, costumes and booth

<!-- note:begin t-017 -->
Built and merged together with t-016 in Holodeck main fce01ab (PR 437). Seven interactions, three events (the Fairy Gathering, the lantern migration and one more), the booth with both costumes (The bellflower and The autumn queen), and theatre screens as an option. Full browser regression passed on 40ec1ca (run 51857165626), with the hands tried in the emulated headset. Not tried on a physical headset; its speed on a Quest is unmeasured.
<!-- note:end t-017 -->

## t-018 — Neon Neko Underground opens: the club, its way in, its decks and its music

<!-- note:begin t-018 -->
Proposed entrance: Chimera Heights, the Gene Riot Catgirls' turf.

Holodeck worker/resonance-worlds-t018-neon-dot at 03c32473 implements the Chimera Heights doorway, shared DJ decks, three presets and twelve bounded effects. 86 focused tests, Vite build/typecheck and local signed-out Chrome entry, return and Places passed. Full CI, authorized-library playback from the deck and physical Quest 2 remain unverified.

Reviewed on Holodeck main a2416b3 after PR 428 merged. The doorway, the way back, the decks as the shared player, twelve bounded channels, three presets and the flash limit hold, and the full browser regression passed on 7e811c9. Rendered, two things the acceptance names are only stood in for. A drop makes no particle formation (24 loose cubes rise by 0.8 m), and the holographic dancers are six boxes each that slide sideways. The buildings answer with a few flat bars. Returned to ready so that one session can finish the club together with t-022, on one branch.

What the first version lacked is built on Holodeck branch worker/resonance-neon-cat-god (PR 438), together with t-022: dancers and cats in place of boxes, pixels and beams that form pictures on drops, a skyline of fifteen band towers, three presets. All unit tests pass; the full Holodeck Browser Regression runs on the head, and on it joined with the Faerie Frequency (PR 437), before merge. Session 2026-12-25T202000Z-neon-cat-god-6b1d.

Neon Neko code from Holodeck #438 is fully present in merged #439, d30f4b57, with no remaining diff from the reconciled branch. Integrated desktop and Quest-emulated browser regression 51872249891 passed the club, dressed DJ, cat trigger and exits. Unit tests cover effects, presets and flash limits. Physical headset performance and rollout are separate.
<!-- note:end t-018 -->

## t-021 — The Dream Theatre

<!-- note:begin t-021 -->
The Dream Theatre is built on Holodeck branch worker/dream-theatre (packages/dream-theatre, five seats, screens on from the first visit, seventeen music effects, the hi-fi as the world player, its front on Fuse Street). Unit tests pass, an emulated Quest sits down and walks out in a local browser; the full Holodeck Browser Regression is running on the head before merge. Session 2026-12-25T200513Z-dream-theatre-.

Holodeck #439 merged at d30f4b57. Exact integrated browser regression 51872249891 verified the hi-fi, desktop sofa, entry and Fuse Street re-entry, and an emulated Quest using a seat and exiting. Combined build and unit checks passed. Physical headset and rollout were not verified.
<!-- note:end t-021 -->

## t-022 — Neon Neko: hands, the Neon Cat God, costumes and booth

<!-- note:begin t-022 -->
Dependencies t-015, t-018 and t-020 are done. Six club interactions, three rare events including the Cat God, both sisters' costumes, the working booth and two optional screen placements are already in d30f4b57 via Holodeck #439 (superseding #438). Verified on exact combined browser regression 51872249891 including Lucky Cat and asking the resident DJ down in emulated Quest. Focused unit tests cover the special events, costume geometry and screen sight lines. This does not verify a physical headset or deployment.
<!-- note:end t-022 -->

## t-025 — Speed on Quest 2 and desktop, measured

<!-- note:begin t-025 -->
silasfelinus/holodeck PR 445 is in main (c501940). One press on the tablet goes through all four music worlds at every preset and names what to turn down; docs/music-speed-test.md. The full browser check (Actions run 51883903437) passed on the same tree. The Quest 2 defaults that the acceptance asks for are NOT set: they need one run on the owner's Quest 2 and Quest 3, and no number was made up. After that, `node tools/speed-results.mjs` on his PC prints the rows for DEVICE_STARTS in packages/resonance/worldStart.ts. Nothing in t-026 waits on those numbers.
<!-- note:end t-025 -->

## t-024 — Visiting together: one song, one world, one Leviathan

<!-- note:begin t-024 -->
Silas asked to continue the Soundscape roadmap. Build shared visits on the existing authorized shared-media session; send event IDs and timing only, not audio or analysis.

Shared visits synchronize song-section colors and rare world events through the existing opt-in room media clock. The 41 room-service tests pass, including simultaneous events, authorized late joins, seek and room isolation. Browser regression and headset listening are separate checks; no live services were changed.

Note from another session, which leaves this claim as it is. A fuller version of this task exists as draft silasfelinus/holodeck PR 448 (branch worker/resonance-together, begun 02:25Z before the claim). It plays through the music player instead of shared media, and also lets visitors see each other in the four music worlds, whose places were refused as too far off. Silas has been asked which of PR 447 and PR 448 to keep. Please merge neither until he has answered.

Silas was shown both versions on 2026-12-26 and chose the one in holodeck PR 448, which is merged as d92c138 after its full browser regression passed; PR 447 is closed unmerged and its branch is kept. Two real headsets, commercial recordings and headphone delay were not tried. Films shared through Watch together do not share sections or rare events.
<!-- note:end t-024 -->

## t-029 — Find your way: picture links, a map with the player on it, screens you cannot miss

<!-- note:begin t-029 -->
Guide boards with picture links and a map, a mark over each music player, a sign and a bar for each theatre screen, and the four worlds with pictures on the tablet's Places tab. Holodeck branch worker/resonance-wayfinding; the pictures are Kind Robots PR 7877, merged.

silasfelinus/holodeck PR 455 is in main (f4fe5bc); the four pictures are silasfelinus/kind_robots PR 7877, live. Each music world has a guide board with a picture link to each other one and a map, a mark over its music player, a sign where its theatre screen opens and a bar of controls under it; all four are on the first Places page with pictures. The full browser check (Actions run 51901825197) passed on e8c0191; with the refreshed worlds merged in after it, the headset test of every world and the unit suite passed. Not tried in a real headset. docs/finding-your-way.md.
<!-- note:end t-029 -->

## t-030 — Livelier, lusher worlds: a sky that answers, stronger reactions, more to play with

<!-- note:begin t-030 -->
In Holodeck's main: the shared sky show, louder reactions and lights to send up (PR 452), the Abyssal Symphony (PRs 456 and 458), the Faerie Frequency (PR 454), Neon Neko Underground (PR 457) and the Dream Theatre (PR 459, 4e1856c). The full browser check of main at 4e1856c passed (Actions run 51947499961), 98 of 98, with new things of each world used by trigger and by hand in an emulated Quest; unit tests and types pass there too. Before and after pictures of each world were looked at. The glen and the theatre are heavier to draw than before. Not tried in a real headset; frame rates there belong to the speed test (t-025). docs/sky-show.md.
<!-- note:end t-030 -->

## t-031 — Party items: sparklers, rainbows painted in the air, and more to hold on a dance floor

<!-- note:begin t-031 -->
Holodeck PR 461 (worker/party-items). Six party items on a second shelf of the Assets tab: sparkler, rainbow brush, fire poi, confetti cannon, bubble fish, pocket disco. Unit tests and Holodeck CI green; the full browser check is running. Not tried in a physical headset.

Holodeck PR 461 merged as a1aff87 after its own green full browser check. Six party items on a Party shelf of the Assets tab: sparkler, rainbow brush, fire poi, confetti cannon, bubble fish, pocket disco. Not tried in a physical headset or with commercial recordings; others in a room do not see them yet.
<!-- note:end t-031 -->

## t-028 — The tablet: a double tap opens it, a Media tab, the room's effects up front

<!-- note:begin t-028 -->
Built and in its last full browser check, Holodeck PR 453 (worker/tablet-media). The double tap is in main by Holodeck PR 450.

Two clicks of a stick open the tablet in that hand (Holodeck PR 450). A Media tab starts and runs music, films and slideshows with the strength of the place's effects and its screen beside them, an Effects tab has the rest, and the player stays with whoever leaves a music world (Holodeck PR 453, ed6a071). Two full browser checks green on the branch; the version joined with PRs 461 and 462 passed the ordinary checks and the tablet's headset steps by hand. Not tried in a real headset.
<!-- note:end t-028 -->

## t-026 — Resonance Studio: see what the engine hears, and tune it

<!-- note:begin t-026 -->
Holodeck branch worker/resonance-worlds-t-026-92zb7604 at de43a32abdb9dffdefa6db2a062efc159db3b799: multiple independently editable bindings, world-specific channels, bounded maximum swing, enhanced live meter and targeted reset. Six focused Node tests passed. Browser fixture extended but not run; separate Kind Robots admin entry and dedicated visual/device verification remain.

Holodeck PR 466 merged at 8cd62ac15bda18f758f8d29ba4f18b1666a98904; all current PR checks green and 61 focused regression tests passed locally. Companion Kind Robots PR 7895 adds the ADMIN-only entry to the same live workbench and remains open for CI. Keep t-026 in review until the companion is merged. Physical headset and full browser regression not verified; no deployment performed.

Studio implementation complete: Holodeck #463 and #466 (8cd62ac15bda18f758f8d29ba4f18b1666a98904), plus Kind Robots #7895 (3733d4cafa5cf426dcdc0debcddff0b7197da0a5). Both companion PRs merged on verified latest-head green CI; 61 focused resonance/profile/sky/layout tests passed and both branches cleaned up. Admin entry opens the existing authorized live workbench rather than a second engine; tablet and browser use one profile with independently bounded bindings, palette, undo and named saved versions. Original flash and resource caps are unchanged. Implementation acceptance is complete; deployment, broad browser regression and physical headset playtest are separate verification, and have not been claimed as completed.
<!-- note:end t-026 -->

## t-027 — Custom effects and new worlds without code

<!-- note:begin t-027 -->
Review bounded no-code effect composer, web and tablet editing, portable recipes, rack renderer and 66 passing focused tests. Standalone proof-world integration remains after this PR; browser and headset verification are not claimed.

Holodeck #468 merged at eef1b1c5e003cf5ac3fa3a4c7372893c08398af8 on actual green latest-head client-build, bootstrap-tests, and GitGuardian; 66 focused tests passed. Composer, profile reuse and portable household recipe transfer implemented. Remaining scope: discoverable Studio proof world assembled using the recipe and verification of its entry, profile defaults and reset.

Follow-up review for Constellation Garden as a new visitable world using the same Garden recipe, with entry from Places, isolated defaults/reset, a bounded reusable stage and instructions. 39 focused composer, profile, Studio and space-layout tests passed, including the existing four music worlds' zone isolation. Full CI and browser/headset verification remain separate.

Holodeck #468 (eef1b1c5e003cf5ac3fa3a4c7372893c08398af8) and #469 (5d0dedfb3bb51e3a06649ffe3bc736321e812670) merged on verified green latest-head client-build, bootstrap-tests and GitGuardian. Constellation Garden is a separate visitable Studio-composed proof world, with desktop/tablet Places entry, reusable account recipe/default/reset and portable household transfer for authorized Studio users. The new stage is registered in the real world speed benchmark. 94 local focused tests passed; official CI 52167342686 passed 1849 tests (9 skipped, zero failures), plus 43 Python checks. Source in main and branch cleanup verified. Documentation explains creating, saving, transferring and visiting the proof world. This is a predefined configurable stage rather than a freeform world-layout editor. Browser regression covering the new Garden and physical headset testing have not been run; deployment was not performed here. Separate draft #465 remains blocked by the shared-listening private-to-authorized transition browser regression (52096503481); it is not represented as fixed or merged by this task. Actual regression is now tracked separately as t-032; this event may be applied without falsely retiring the active project.
<!-- note:end t-027 -->

## t-032 — Fix shared listening after the host returns to a permitted track

<!-- note:begin t-032 -->
Evidenced defect in Holodeck draft #465: official browser regression run 52096503481 failed again at together.mjs:120. The room stayed connected, but the listener reported audio slow to start and was about 88 seconds behind after returning from private to authorized media. The single fresh-grant retry is not sufficient in the full scenario. Diagnostic details posted on #465. Do not merge draft or weaken the fixture. Existing feature roadmap t-027 is independently implemented and green.

Focused actual browser fixture and sanitized audio startup traces committed to Holodeck worker branch at 7c6a5c3cebe7d83d4033a9303e627a4cd127069a; opening draft regression PR. Syntax and YAML parse pass; browser evidence pending, no product fix or completion claimed.

Holodeck #470 merged at 9994224fd647c0ec7795e666a4ccc288ac28d88a from exact tested head 172da0b0c4cbabea5357a29d06e9019bc5b870c6. Regular CI 52205565202, focused two-account browser run 52205559184 and full browser regression 52205562050 all passed. Shared playback now keeps the authorized stream alive during slow startup and catches up to the room clock after returning from a private track without requesting a new grant. No live rollout, physical Quest test or private-media playtest was performed.
<!-- note:end t-032 -->

## t-033 — Nuclear Sunset: a music world on an irradiated 1950s beach, and a beach for Slime City

<!-- note:begin t-033 -->
Holodeck PR 483 (branch worker/nuclear-sunset, head 151d29b) has the whole world: the beach, its way in on foot from Slag Causeway in Slime City, sea monsters, band, bingo, cabanas, lifeguard, twelve televisions with 21 broadcasts, and everything the other music worlds have. All 1,920 unit tests, typecheck and build pass, and its walks on the page and in the emulated Quest pass. The full browser regression runs on that head before merge. Its picture for the guide boards is in Kind Robots (PR 7966). Not timed on a physical headset.

Nuclear Sunset is in Holodeck main as ba22b78 (PR 483), and the official browser regression passed on its exact head 68d3cca (run 52437749525): the page and the emulated Quest both walk the beach. Its picture for the guide boards is in Kind Robots (PR 7966). After t-034 and the first part of t-035 landed on top, the unit tests, the beach's page walk and its emulated Quest walk were run again on main, and two small faults seen in pictures of the new corner were fixed in PR 487 (b6b1377). Not tried on a physical headset, for frame rate on Quest 2, or with commercial recordings.
<!-- note:end t-033 -->

## t-034 — Deepen Nuclear Sunset: irradiated garden and atomic waterfront scenery

<!-- note:begin t-034 -->
Owner requested expansion and deeper implementation of the full Nuclear Sunset outline, not another baseline world. Existing procedural scene and access remain authoritative.

Holodeck branch worker/resonance-worlds-t034-8b9e, head f2527b24c6a19ef7b876d212f78156c3525b22ad: twelve-note mutant garden, faceted crystals, Last Resort listening seats, distant atomic ruins, music-tinted Mercury Sea. All 12 sunset unit tests passed locally at exact source, including existing scene mesh budget and new placement tests. Browser regression and physical headset evidence outstanding.

Holodeck #485 and #487 are merged. Exact integrated c6b29def desktop and emulated Quest 2 walked the mutant garden corridor and selected working seats at Last Resort. The optional official run 52616236304 passed the desktop Nuclear Sunset scenario before an unrelated-scope saved playlist timeout; exact focused browser coverage verified the garden acceptance. No full-suite success or physical headset claim.
<!-- note:end t-034 -->

## t-035 — Deepen Nuclear Sunset: music-led sky phases and rare spectacles

<!-- note:begin t-035 -->
Partial implementation: Holodeck branch worker/resonance-worlds-t035-phases-8b9e, head a1d8551b7bb410143db158137a9d0bd5e3fb1914. Six atmospheric phases with sustained musical thresholds, cooldown, gradual bounded color overlay, and off/reduced fade; preserves existing cabanas and rare events. New deterministic phase test passed locally. Remaining spectacle expansion is not implemented, return to ready after merge. Official browser verification outstanding.

Holodeck #486 merged at 18928e5605a2284f5c27703876973e674d435d00; phases shipped, remaining rare spectacles and official browser regression outstanding.

Partial scope in Holodeck branch worker/resonance-worlds-t035-spectacles-ff7820, head ce12299cca53eaf17184cafaede20b7969bc6018: Atomic Bloom, Crystal Rain, Reverse Fallout and Monument Awakening using the shared rare director, existing mote budget, gentle envelopes and spatial cues. Original three calls preserved. 17/17 targeted tests pass; syntax check on all six edited files passes after TypeScript transformation. Migration, Last Broadcast and Supernova Garden still outstanding (Second Sun already exists as Green Flash). Official desktop/emulated XR browser regression remains outstanding; return to ready after merge.

Holodeck #505 merged at 90a56e432aad9a0b32fa14abda9b9d6a58a1a99e; client-build and bootstrap-tests both completed success at PR head. Four new spectacles implemented and tested. Migration, Last Broadcast, Supernova Garden and official browser regression remain. Deployment of this commit not yet verified.

Holodeck candidate 5b6532269e2ae0db7083c6ca6e988bbaf9fab84c: Migration horizon rays, Last Broadcast on idle CRT channels only, and Supernova Garden shared chromatic bloom swell. Preserves all previous events and adjustable gentle envelopes, adds no particles or media, and keeps protected film channels. 19 focused tests and client typecheck/build passed; browser verification to be reported separately.

Holodeck #507 merged at 6d22d1c180cf4201054dd5abb66f0c7138b1be16. Six phases and all requested spectacles are implemented; Green Flash already supplies Second Sun. Exact c6b29def hosted checks and 28 focused tests passed. Actual desktop Chrome and emulated Quest 2 rendered Migration, Last Broadcast, Supernova Garden in normal and reduced modes and preserved a playing synthetic CRT. Optional broader earlier-head run passed desktop Sunset, then timed out in a separate playlist-restore scenario; no full-suite pass or hardware/deployment claim.
<!-- note:end t-035 -->

## t-039 — Nuclear Sunset Kaiju Dance pilot: shore puppetry

<!-- note:begin t-039 -->
Direct owner request for playable or puppeteered Kaiju, starting with Dance.

Kaiju Dance candidate 0291db1e brings an optional stationary shore console and four separate procedural roles with local head/hand input, desktop buttons and automatic ambient restoration. Thirty focused Sunset tests (including all four rigs and zero changes to the other actors), client typecheck and build pass. Browser route verification is separate, no physical headset, live, Brawl or monster viewpoint claim.

Holodeck #513 merged at c74562b57ff3e541f0c4ed7e9e54df404713b52a with all exact hosted checks green. Thirty focused tests; desktop reached the real shore console, selected all four roles, waved and released without moving the camera; IWER Quest 2 verified Crabigail followed a tracked controller and Release restored ambient dancing. No deployment or physical headset. Brawl and monster viewpoint are separate tasks.
<!-- note:end t-039 -->
