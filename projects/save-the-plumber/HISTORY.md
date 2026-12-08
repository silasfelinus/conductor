# save-the-plumber — task history archive

Full `note:` prose for completed save-the-plumber tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Gen-2 world design: eight world maps, node graphs, secret exits and level-type mix

<!-- note:begin t-002 -->
REWRITTEN 2026-10-22 PT for Silas's Gen-2 direction (projects/kr-arcade/GEN2-STANDARD.md).
Write projects/save-the-plumber/GEN2-WORLDS.md: for each of the eight worlds an overworld
node graph (6-9 nodes: levels, a fortress with a mid-boss, a Hush House haunted maze, bonus
cottage, shop or item house, the world castle), which levels have a secret exit and which path
each exit opens, where the Valve Chapel switch palaces sit and which blocks they make solid
campaign-wide, the Upstream Sky special zone and its secret entrances, and a per-level beat
sheet (3-6 minute first clear, midpoint, sub-areas, the secret, the skill test). Reuse the 32
Gen-1 stages as rooms and set-pieces where they fit. The node graph must be machine-readable
enough to become savePlumberOverworld.ts data (t-011 ships World 1's graph as the template).
Overworld map plates per world are queued in art/GEN2-ROUND-1.yaml.

Original (superseded) brief:
World-by-world authored maps/beat sheets from WORLD-ATLAS.md: 32 unique level objectives and diagrams, 40+ distinct enemy behaviors, eight readable boss movesets, four-stage pacing, secrets, rewards, original soundtrack motifs, intro, chapter and ending illustrations. Plan collision/exits before painting. Use internal art pipeline and verify delivered assets.

Prior production-bible session was interrupted by Silas's more specific four-princess cast direction. No Save the Plumber production-bible deliverable was committed in that session. Return this task to ready for the next agent to author its 32-stage and 40+ behavior design catalog; retain existing WORLD-ATLAS and DESIGN-BRIEF without overwriting.

DONE 2026-10-22: GEN2-WORLDS.md (eight worlds of 7-9 nodes, 81 nodes, 13 secret exits, four Valve Chapels, the Upstream Sky zone, a Wild Tap wonder moment per course, six powers plus the Spare Thermos reserve and Gurgle the newt companion, per-course beat sheets) and gen2Worlds.json with validate_gen2_worlds.py (PASS). Next: t-011 follow-up makes savePlumberOverworld.ts data-driven from gen2Worlds.json (unlock by node, nine node kinds, save v3 keyed by node id; migrate via each node's Gen-1 stage, never by id).
<!-- note:end t-002 -->

## t-003 — Build private /admin Arcade shell and original platforming physics

<!-- note:begin t-003 -->
Inspect existing Arcade platformer and its adapters before adding code. Create requiredRole ADMIN discoverable tab at /admin/save-the-plumber, isolated game state/score namespace, fixed-step jump/fall/coyote-time and buffered input, adjustable acceleration, camera/colliders, debug replay and mobile/gamepad control maps. No premature public /play route.

Private art-forward eight-world map and Bluebell movement lab wired to the shared Arcade cabinet, local input and private unlisted game registry; admin tutorial/sidebar, project placement and regression tests implemented. The 32-stage campaign and heroine generator remain subsequent roadmap tasks.

Merged kind_robots#3564 at a4e37feb4db759122ca2057d8a1145a4f2016c47. All 34 checks succeeded on 78e88f2d3c82eb49428a19acdad5f481c4221403; cancelled image build recovered on run 38200581045 attempt 2, job 114664187785. Complete diff, Main ruleset checks and reviews inspected. Combined arcade suite and isolated actual Vue-page/engine browser fixtures passed at 390/768/1440px. Tutorial.body and real tab resolver repair verified on main. Preserved both private previews during normal merge conflict resolution. No deployment/public launch; actual shared-cabinet integration and full 32-stage acceptance remain follow-up work. Conductor review handoff #6016 also merged.
<!-- note:end t-003 -->

## t-004 — Implement run-stable heroine generator, animations and opening

<!-- note:begin t-004 -->
Seed once-per-new-run a young-adult protagonist appearance and name from authored combinations; consistent collision bounds and silhouettes, optionally reroll during new-game setup. Represent the kidnapped plumber boyfriend as an original character with agency in the cutscenes. Persist seed across save/resume. 2026-10-13: the seeded generator (createHeroine, HEROINE_HITBOX, authored name/skin/hair/outfit palettes) and its persisted kept seed exist in kind_robots utils/arcade/games/savePlumberHeroine.ts and stores/savePlumberStore.ts, driving the front page. Remaining: use the kept seed in the game engine's sprite, New Game reroll in-cabinet, and the opening cutscene.
2026-10-16: the heroine is now chosen in the cabinet (silasfelinus/kind_robots#3735): title screen with New Game / Continue, an eight-heroine painted select (B picks at random), and the choice saved in the cabinet's resume save and starred on the front page. The engine draws the chosen roster heroine's sheets. Remaining: the opening cutscene (intro-discovery / intro-capture art exists) and the plumber's cutscene agency.
2026-10-16: the opening cutscene shipped and merged (silasfelinus/kind_robots#3756). A new game opens with three painted story panels: Teo sees the rivers rise, then brass claws snatch him; he jams his wrench in their gears and scatters brass tokens as the trail the heroine follows. A turns the page, START skips, and Continue goes straight to the saved stage. With the in-cabinet heroine select (#3735), the seeded roster and the rescue finale (#3754), t-004 is complete.
<!-- note:end t-004 -->

## t-006 — Build World 1: four complete garden/pipeworks levels and boss

<!-- note:begin t-006 -->
Four substantial and independently finishable authored stages with ramping jumps, enemy combinations, hidden alternate room and a fully attackable boss. This is the vertical slice quality bar: no reused 15-second procedural platform shuffle.
2026-10-16: merged silasfelinus/kind_robots#3735 at 7c160c17eb571c5520ee74905c96b5eab4489479. Four authored tile-map stages (1-1 Rainy Courtyard, 1-2 Copper Greenhouses, 1-3 Buried Meter, 1-4 The Pump Tower) with ledges, crates, valve-opened water gates, steam vents, springsteps, pistons, brass lifts, checkpoints, two pipe-door secret rooms, pumpbugs and rivet rollers (stun then kick), hearts and lives, and a three-hit Madame Pressure boss with a gauge tell and steam waves. A predictive autopilot clears every stage in verifySavePlumberLevels.test.ts. Powerup tracks remain t-005.
<!-- note:end t-006 -->

## t-007 — Build Worlds 2–3: eight new levels and two bosses

<!-- note:begin t-007 -->
Tideglass Marina and Lantern Orchard: water currents and floating platforms, overhead fruit levers and reversals; authored 2-1 to 3-4 levels, distinct foes, alternate exits and unique boss patterns, escalating checkpoint spacing.
2026-10-16: unblocked by t-006 (World 1 playable, silasfelinus/kind_robots#3735). The stage format, engine and autopilot playthrough test in savePlumberLevels.ts / savePlumberPreview.ts are ready for Worlds 2 and 3; tonight's art batch queues their ledge and block textures.
2026-10-16: Worlds 2 and 3 shipped and merged (silasfelinus/kind_robots#3746): eight stages, Captain Barnaclejack and the Overripe Baron, water, rafts, minnows, cork crabs, glass gulls, moss lanterns, spring hares and unlit stages; the autopilot test plays every stage through.
<!-- note:end t-007 -->

## t-008 — Build Worlds 4–5: eight new levels and two bosses

<!-- note:begin t-008 -->
Clockwork Fair and Cloudrail Commons: conveyor toys, parades, lift timing and airship movement, puzzle/combat variety, multiple secret routes, originally authored boss fights.
2026-10-16: Worlds 4 and 5 shipped and merged (silasfelinus/kind_robots#3748): eight stages, the Tick-Tock Duchess and Admiral Gust, conveyor belts, wind corridors, falling cargo, gasket golems, paper kites and umbrella mites; the autopilot test plays every stage through.
<!-- note:end t-008 -->

## t-009 — Build Worlds 6–7: eight late-game levels and two bosses

<!-- note:begin t-009 -->
Crystal Underworks and Night Market Rooftops: reflecting hazards, echo paths, mirrored doors, rooftop chase, vertical platform challenge with growing but fair mastery; challenge derives from telegraphed mechanics, not cheap hits.
2026-10-16: Worlds 6 and 7 shipped and merged (silasfelinus/kind_robots#3751): eight stages, the Prism Mole and the Umbrella Dragon, crystal bridges that are solid only while lit, echo gates, unlit caverns, puddle mimics, siphon sprites, chimney spirits and tea-kettle knights; the autopilot test plays every stage through.
<!-- note:end t-009 -->

## t-010 — Build World 8: four final levels, fortress and rescue finale boss

<!-- note:begin t-010 -->
Eight-world map culminates at the Stardrain Citadel; World 8 has its own four authored stages, multiple mechanical callbacks, legible final boss and real playable rescue. Distinct victory and continued-play/secret ending paths.
2026-10-16: World 8 and the rescue finale shipped and merged (silasfelinus/kind_robots#3754): four Stardrain Citadel stages calling back every earlier mechanic, Lady Spigot (the hissing valve marks the side her water jet fires from), and a finale over the painted finale-reversal art that saves the campaign as cleared. The autopilot test plays all 32 stages through. A secret or continued-play ending path is not built; that and the wider secrets work sit with t-011.
<!-- note:end t-010 -->

## t-011 — Finish map progression, lives, secrets, challenge and save system

<!-- note:begin t-011 -->
REWRITTEN 2026-10-22 PT for the Gen-2 bar (projects/kr-arcade/GEN2-STANDARD.md sections 1 and 3). Ship in Kind Robots: (1) a pure overworld module (node graph per world, paths with normal/secret unlock conditions, walking between revealed nodes, entering a level, revisits); (2) save v2 with three slots: map position, per-level clear and secret-exit flags, Golden Gear ids, switches, revealed paths, reserve item, lives, total time, deaths and completion percent, migrating a v1 save into slot 1 rather than dropping it; (3) a walkable World 1 map screen in the cabinet between stages, with completion marks per node, and a file-select screen with per-slot percent. Later worlds' graphs come from t-002. Account sync is kr-arcade/t-163.
Pre-Gen-2 note, kept for history: World map, exits/warps, collectibles, achievements, secret rooms, coin-equivalent reward economy, save/continue, difficulty assists, score and speedrun splits. Every planned secret is mechanically discoverable in a blind run; no impossible dead-end levels.
2026-10-16: unblocked. All 32 stages are playable (t-006 to t-010 done). Already in place: per-stage checkpoints, three hearts and lives, cabinet save/continue, secret pipe rooms in 1-1, 2-2 and 3-2, and tokens with an extra life every 100. Still to build: map exits/warps, achievements, difficulty assists, speedrun splits, a secret ending, and a blind-run secrets audit.
DONE 2026-10-22: kind_robots#4030 merged (17c094c) after 23/23 checks green. Eight walkable world maps (savePlumberOverworld.ts) with normal/secret-exit path unlocks, revisits and the castle road between worlds; save v2 with three files (map node, clears, secret exits, gears, deaths, time) migrating v1 saves; file select, map screen with locked stages dimmed and newly opened paths drawn in; verifySavePlumberOverworld test. Fortresses, Hush Houses, Valve Chapels and real secret exits arrive with t-002/t-020/t-021; painted map plates with t-024.
<!-- note:end t-011 -->

## t-015 — Prove the movement lab replay and real shared-cabinet controls

<!-- note:begin t-015 -->
Reviewer kaizen after kind_robots#3564: add deterministic input replays asserting coyote time, buffered jumps, landing/camera bounds and respawn; exercise real shared ArcadeCabinet keyboard/gamepad/touch controls and visible Admin help at phone/tablet/desktop widths. Use browser fixtures with actual consumers rather than source-field matches. Keep public registry and score exclusions. Initial isolated engine pixels are not shared-cabinet/auth integration or full campaign acceptance.

2026-11-02 PT: Input-guide slice on worker/save-the-plumber-t-015-input-guide-84c7: dedicated keyboard shortcuts, controller/keyboard help, menu labeling and regression assertions. Movement replay and cross-width browser fixtures remain on this task after the PR lands; do not close as done yet.

2026-11-02 PT: Merged user-reported controller and keyboard control guide fixes in kind_robots#4689 (merge 42b3e2ba68cf8063021c6820f18b3a74cec94467). All nine GitHub CI workflows passed, including TypeScript, Arcade viewport, Chromium cabinet browser contract, lint/format and contract test shards. Remaining t-015 scope is deterministic coyote-time, buffered-jump, landing/camera, and respawn replay plus real shared-cabinet keyboard/gamepad/ touch cross-width fixture coverage; do not mark this larger task done.

2026-11-05 PT, game-sprint adversarial slice: Added kind_robots
utils/scripts/verifySavePlumberMovementReplay.test.ts, wired into test:arcade-engine.
Deterministic lab-stage replays pin coyote time (7 frames), the jump buffer (5 frames
before touchdown), variable jump height, landing snap, edge and camera bounds, and
checkpoint respawn through game over. Across all 32 stages it checks that every start
and checkpoint respawn is open and solidly floored, and a vault battery shows no heroine
with Springstep can cross a closed valve gate or leave a locked boss arena. A seeded
581k-frame fuzz (8 heroines x 4 power states) asserts finite physics, in-bounds hero and
camera, no wall clipping, sane hearts and lives, and that deaths always resolve. The
fuzz found and fixed a real clip in 12 stages: jumping or being hit while crouched under
a one-tile gap (e.g. the 1-1 slide-under pillar) stood her up inside the block. She now
stays crouched in the air under a solid tile. Patch base kind_robots 02a1a83; the
coordinator applies it and opens the kind_robots PR. The Levels, Gears, Endless, Maker
and Overworld suites pass. verifySavePlumberPreview.test.ts was already red on main
(stale Screen regex). Remaining on t-015, do not mark done: real shared-ArcadeCabinet
keyboard/gamepad/touch browser fixtures and visible Admin help at 390/768/1440.

2026-11-04 PT: movement replay battery and crouch-jump ceiling-clip fix merged as
kind_robots #4775 (squash 89bba84); also repaired the stale verifySavePlumberPreview
Screen regex and an unused-var lint regression. Back to ready for the browser half:
shared-cabinet keyboard/gamepad/touch fixtures and Admin help at 390/768/1440. Pre-
existing: verifyArcadeEngine zuzu-pinball 2D-draw assertion still fails on main.

Partial movement-feel slice: sharpened opposite-direction ground braking while preserving running momentum, with deterministic reversal replay. Implementation branch worker/save-the-plumber-t-015-turn-response-m7q4. Remaining t-015 shared-cabinet cross-width/browser acceptance; do not mark done.

PR silasfelinus/kind_robots#5627 merged at 2026-11-23T03:46:24Z. The responsive-ground-turnaround movement replay slice shipped; the shared-cabinet real-device and camera-look-ahead acceptance remains, so return this nonrecurring task to ready rather than marking it done.

Added velocity-aware, bounded, smoothed bidirectional camera look-ahead with neutral centering, arena clamp, stage-start and pipe-teleport resets in worker/save-the-plumber-t-015-camera-lead-k7p9. Extended deterministic movement replays to prove visibility lead in both directions, smooth reversals, bounds, collision safety and restart reset. This is an incremental movement slice; real shared-cabinet keyboard/gamepad/touch and viewport browser fixtures remain required before the full t-015 task is done.

PR #5632 (bidirectional camera look-ahead) was verified merged at 2026-11-23T04:57:58Z and no Save the Plumber implementation PR remains open. Restoring the nonrecurring movement-lab task to ready for remaining shared-cabinet/browser verification and responsiveness tuning; no human gate.

Implemented immediate landing-tick buffered jumps in worker/save-the-plumber-t-015-landing-buffer-j6m8, preserving spring priority, eliminating redundant landing audio, and adding deterministic replay cases for 0-5 frame buffers and held-button nonrepeat. CI pending; shared-cabinet keyboard/gamepad/touch cross-width browser verification remains on t-015.

Merged kind_robots#5680 at c97fb087 after all eleven exact-head workflows passed, including the actual Chromium cabinet keyboard, gamepad and touch test (run 45275834533). Landing-tick jump buffering and replay regressions shipped. Remaining scope includes visible tutorial/help verification at all three widths and further movement acceptance; keep ready rather than claiming complete.

Implemented neutral-air momentum retention without changing ground or ice braking, speed caps or directional steering. Deterministic two-direction sprint-jump replay asserts retained speed, two-tile travel, reversal and collision safety. Branch worker/save-the-plumber-t-015-airflow-v4n9, head 7c839cf2. CI pending; task remains partial.

Verified kind_robots#5695 merged at efec50ae. Neutral-air momentum shipped; remaining movement and cross-width verification. Return to ready.

Independent movement-tuning slice: Springstep preserves momentum during held descent with normal drag restored on release, and deterministic bilateral comparison and counter-steering regressions. App branch worker/save-the-plumber-t-015-air-steering-p7m4 head 45a6a53d; full CI pending. Distinct Gen-2 glide power remains t-005 scope; shared-cabinet browser acceptance remains t-015 scope.

Verified kind_robots#5846 merged at 3273d5b3 after all 12 pre-merge exact-head workflows passed on 8d345d5b, including real cabinet Chromium run 45721357740 and movement replay contract run 45721357777. Deterministic movement, camera, respawn, keyboard/gamepad/touch and rendered tutorial at 390/768/1440 are complete for this task; physical-device and campaign acceptance remain t-013. Branch janitor in progress; production deployment unverified.
<!-- note:end t-015 -->

## t-016 — Art-led front page: title screen, overworld map, casting, cast and framed training run

<!-- note:begin t-016 -->
Silas 2026-10-13: "all of our projects need to have an impressive front end from the get go." Replaced the placeholder admin page with an animated SVG title scene (citadel, uphill rivers, heroine mid-leap), prologue panels, an interactive eight-island overworld map with per-world stage/boss detail, a seeded heroine casting call with reroll/keep, Teo and Lady Spigot, enemy toy box, powers and a framed training run. Painted world/cast vignettes queued in art-prompts.yaml (save-the-plumber-world-*, save-the-plumber-cast-*) and overlay only once delivered; queued is not rendered. Implementation: kind_robots#3624.
Merged kind_robots#3624 at 3434300ed807a8eba9841c915372904fc4dab7fa; all 34 checks green on 8108e3b (layout-contract fixed with container-width grids). Painted world/cast art is queued, not yet rendered; drawn SVG scenes stand in until delivered.
<!-- note:end t-016 -->

## t-017 — Wire delivered art into the movement lab: stage plates, tiles, keyed sprites, animated heroine

<!-- note:begin t-017 -->
Load the ART-PLAN.md assets in the engine with code-drawn fallbacks: the 1-1 stage plate as the far layer, the World 1 ground tile as the platform fill, pumpbug/token/pennant/goal-valve sprites keyed out of their white backgrounds at load time, and a canvas port of the front page's animated heroine (run/jump poses, scarf) using the kept heroine seed. Verify in a browser at phone and desktop widths, with and without delivered art.
Merged kind_robots#3650 at 76c34fda66bb67e1005fb01f128415352937e7a7. Engine draws delivered art with code-drawn fallbacks: 1-1 plate, World 1 ground tile, keyed pumpbug/token/goal-valve sprites, and an animated canvas heroine using the kept seed. Verified in Chromium with stand-in art and with none; the 84 queued assets render through Auto Art Generate.
<!-- note:end t-017 -->

## t-018 — Painted heroine roster: eight heroines with portraits and run/action sheets in casting and the engine

<!-- note:begin t-018 -->
Silas, 2026-10-14: "Love multiple heroines, with notable differences in body type, ethnicity, etc." The roster is in ART-PLAN.md ("The heroine roster"): Pip, Marisol, Tala, Ji-woo, Odette, Hodan, Priya and Nova, each with a character select portrait and six-pose run and action sheets. Waits on those renders. Then slice every sheet, re-roll any that fail, pick the heroine from the seed, replace the code-drawn casting with the painted portraits, and draw the chosen heroine's sheets in the engine, keeping the canvas heroine as the fallback.
2026-10-14: wired in silasfelinus/kind_robots#3676 (roster module, painted casting with an 8-heroine picker, painted Starring face, per-heroine sheets at her own height in the movement lab, code-drawn fallbacks in roster colours). Delivered sheets slice 6/6 except Marisol's run (figures overlap), re-rolled as heroine-marisol-run-v2. Hodan actions, Priya and Nova were still rendering. Done when #3676 merges and every roster sheet slices.
Reconciled 2026-10-14: PR kind_robots#3676 merged 2026-10-14T05:53:28Z.
<!-- note:end t-018 -->

## t-019 — Animate enemies and bosses from their painted sheets

<!-- note:begin t-019 -->
Waits on the 20 enemy and boss sheets queued in silasfelinus/conductor#6158 (reworded to drop "frame" in the roster PR). Slice each one and wire move/tell/attack/hurt/defeat poses into the engine as enemies and bosses appear, with the single keyed sprite as the fallback.
2026-10-14: front-page half merged in silasfelinus/kind_robots#3680 (e874c1dba26edb90374707155db9984e434af93d): the toy box shows all 14 enemy families looping their painted cycles with a hover/tap move, the world map's boss panel plays the attack sheet, and the slicer joins column-stacked shapes (spring hare above its spring). 13 of 14 enemy sheets and 2 of 8 boss sheets (Madame Pressure, Prism Mole) slice 6/6; tea-kettle knight and 6 boss sheets are still rendering. Remaining: put the other families into the playable level with their behaviours.
Reconciled 2026-10-14: PR kind_robots#3680 merged 2026-10-14T06:37:47Z.
<!-- note:end t-019 -->

## t-020 — Gen-2 level engine: sub-areas, vertical rooms, midpoints, secret exits, campaign-wide switches

<!-- note:begin t-020 -->
GEN2-STANDARD.md section 2. Doors, pipes and ladders into sub-rooms with their own camera bounds; vertical shafts and climbs; a midpoint checkpoint per level; a second, hidden exit type that reports `secret` to the overworld (t-011); Valve Chapel switch state read by every level so pressed switches make outlined blocks solid campaign-wide; auto-scroll and haunted-maze (Hush House) exit logic. Deterministic replay tests for each: secret exit reachable, sub-room return position, switch persistence across levels and save/reload.

Fixed x-only checkpoint activation: pennants now require physical proximity, preventing distant upper routes from silently changing respawn. Added a deterministic upper-route bypass/contact replay in verifySavePlumberMovementReplay.test.ts. This is a partial t-020 slice; subrooms, secret exits and campaign switches remain. CI pending.

Verified checkpoint contact PR #5635 merged at dfa809b2; no open Plumber PR found. Reopen remaining Gen-2 room and secret-exit work, not complete.

Implemented the first authored alternate exit on Buried Meter (1-3), requiring deliberate grounded Down on the upper gear route, recording secret clears independently and unlocking Verdigris Chapel on the overworld. Added campaign reachability and save/reload regression assertions. Commit a62c6930, worker/save-the-plumber-t-020-secret-exit-n4b7. CI pending; subrooms, additional secret exits, switches and the chapel course itself remain incomplete.

PR kind_robots#5705 merged at 7e8b705 after all 11 exact-head workflows passed, including secret route footing, overworld, movement and save regressions. First alternate exit works; further rooms and switches remain.

Authored six additional secret exits in existing courses 3-2, 3-3, 4-3, 5-2, 6-2 and 7-3, opening their existing map links to three chapels and three Upstream Sky entrances. Added real stage clear/save roundtrip assertions and existing reachability flood covers all six. Branch worker/save-the-plumber-t-020-orchard-exits-r8c4 head 60cc223. CI pending; destination courses, subrooms and switches remain.

Merged kind_robots#5732 at 5ad37ebb after 10/10 exact-head workflows passed. Seven secret exits implemented; remaining persistent switches, destination courses and subrooms. Return to ready.

Added a playable Verdigris Chapel branch course and per-slot persistent solid switch blocks in Rainy Courtyard and Copper Greenhouses, using the existing normal-clear node memory without changing campaign indices or save format. Added map, goal-contact, reload and slot isolation regression assertions. Branch worker/save-the-plumber-t-020-valves-6f8c head b485c045. Partial engine scope; CI and further chapels/subrooms remain.

Verified kind_robots#5769 merged 2026-11-24 PT. Verdigris Chapel and persistent switch blocks delivered; remaining chapels, subrooms and vertical stages. Return partial scope to ready.

Generalized optional chapel entry, respawn, completion and backdrop; authored Brass, Cobalt and Rose Chapel courses and persistent per-slot switch blocks in Worlds 3, 4 and 6. Added map, death-reload, clear, save and fresh-slot regression coverage. App branch worker/save-the-plumber-t-020-chapels-v5c1 head d1190ef3. Full CI pending. Subrooms, vertical traversal, auto-scroll and haunted mazes remain.

Verified kind_robots#5821 merged at cdd5acb4. All four Valve Chapels are implemented with persistent per-slot switches. Return partial engine scope to ready: subrooms, vertical routes, auto-scroll and haunted mazes remain.

Implemented sealed pipe chamber detection, independently bounded camera framing, exterior masking and pipe transition cleanup across all eight existing late-world chambers. Added replay coverage for entry, camera lock, collection and return. App branch worker/save-the-plumber-t-020-rooms-x4n8 head e617951d. Partial engine scope; new vertical courses, auto-scroll and haunted mazes remain. Full CI and rendered acceptance pending.

Verified kind_robots#5861 merged at 187ed4b6 after 11/11 implementation workflows passed on a5fe62e8; branch janitor queued. Eight independently framed pipe chambers delivered. Return partial scope to ready for vertical routes, auto-scroll and haunted mazes; production deployment unverified.

Added a checkpointed forced-scroll stretch to Cottongear Coaster (4-2), 1.15px/tick, independent heroine control, front movement cap, visible and audible rear warning, life-loss and checkpoint reset, and an authored rail release. Added replay tests for lag, sprint, bounds, recovery and campaign checkpoint. Extracted committed-method probe passed (175 idle ticks to death, 321 sprint ticks to release). App branch worker/save-the-plumber-t-020-autoscroll-m7q2 head 2a8d0367. Full CI pending. Partial scope; vertical courses and haunted maze exit logic remain.

Verified kind_robots#5865 merged at 5cd16eff after all 11 implementation workflows and branch janitor completed successfully on f856915f. Coaster auto-scroll delivered. Return partial scope to ready for vertical traversal and haunted maze exit logic. Production deployment unverified.

Extended Neon Tiles (7-1) with a 224px sealed vertical chamber, 128px rope descent/ascent, intermediate ledges and three lower tokens. Retained original pipe, gear, and normal route. Added real-input regression for pipe entry, descent, reward, climb and jump back to pipe. Source geometry checks passed including preserved 32px main-route headroom and unchanged exterior. Branch worker/save-the-plumber-t-020-vertical-v9k3 head a28c63e2. Full CI pending; partial scope, haunted maze remains.

Verified kind_robots#5872 merged at 7e886a9 despite failed Maker Gameplay Contract run 45744757369: movement replay line 1097 fails on ladder descent. Reopen for urgent repair before haunted maze. The 18px heroine overlaps the ledges immediately adjacent to the 16px ladder, blocking descent. Branch janitor succeeded; production unverified.

Fixed merged vertical shaft regression by opening tiles either side of rope so the 18px heroine does not land on adjacent ledges during descent. Extracted actual updateClimb/moveY/ladder methods reproduced original failure and passed repaired descent to y=224 and ascent to y=96 (76/75 ticks). Kept full replay and added geometry assertion. Branch worker/save-the-plumber-t-020-shaft-repair-r4m8 head dfdbda93. Full CI pending. Haunted maze remains.

Verified kind_robots#5876 merged at 207116fb after 10/10 implementation workflows and branch janitor passed on dfdbda93. Full shaft replay green. Return to ready for haunted maze exit logic, final t-020 integrated acceptance. Production deployment not verified.

Implemented Drip Parlour (1-h) playable Hush House: three sealed rooms, conditional door graph with directional clues and looping wrong choices, checkpoint, normal and elevated alternate exit, independent camera framing, map unlocks and save persistence. Added overworld input regressions for false doors, normal and secret clears. Isolated committed-source geometry and all six graph transitions passed, as did actual door method probe. Branch worker/save-the-plumber-t-020-haunted-h8z4 head b244c8d4. Full CI pending; engine baseline delivered subject to integration checks, expanded authored courses and visual art remain in t-021 and later tasks.

2026-11-26 PT: kind_robots#5881 merged after pr-medic fixed its TS2532 (optional slot
secrets in verifySavePlumberOverworld.test.ts, 81aec00); TypeScript and all contract
checks green. Engine baseline complete; expanded Drip Parlour art, attic/cellar and
world variants continue in t-021.
<!-- note:end t-020 -->

## t-029 — Save the Plumber achievement upgrade: 12 or more live achievements

<!-- note:begin t-029 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 0 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5050 (d2de843), all checks green: 15 live arcade-prefixed achievements via a PlumberRun feat queue and mastered list (cross-session backfill; Every Heroine accumulates), Level Designer from the Maker store. Catalog run 43142839846 succeeded. Not wired: the two secret-exit achievements, because SECRET_EXITS_READY is empty so they could never be earned.
<!-- note:end t-029 -->

## t-030 — Add one water-traversal fixture that runs every heroine and the speed-route pilot through Tidecoat swimming

<!-- note:begin t-030 -->
Kaizen from the t-005 Tidecoat review (kind_robots#5899, merged baa1b62c). The Maker regression only swims the default heroine on one custom pool. Build one shared pool fixture in test:arcade-engine that runs all eight heroines (each Y special, hitbox and float) and the autopilot/speed-route pilot through dive, buoyancy, surface breach and water exit, and asserts no death, no stuck-in-tile and that unsuited heroines still die in water. Reversible test-only change unless it uncovers a defect.

Tidecoat shared pool fixture exercises every heroine, both predictive pilots, collision clearance, unsuited death, and swim exit. Fixed pilot swimming steering and surface stroke in kind_robots commit f98adccc on worker/save-the-plumber-t-030-tidecoat-8f19c2. Exact-head CI required before done.

2026-11-26 PT: PR kind_robots#5908 merged at 823dee3100d84c2f26353ac11dca8624abc967a4. All eleven implementation workflows and branch janitor completed successfully on exact head f98adccc. Shared Tidecoat fixture and predictive pilot fix satisfy t-030; no publication or deploy claimed.
<!-- note:end t-030 -->

## t-005 — Implement enemy interaction, held objects and powerup systems

<!-- note:begin t-005 -->
Enemy interactions, meaningful movement powers and traversal: retain patrol/chase/ambush/flyer AI, held/throwable enemies and objects, moving platforms, slopes, ladders/lifts, switches/destructibles, damage/i-frames, lives/continues, checkpoint and softlock tests. GEN2-STANDARD.md section 4 requires 5–7 powers, reserve, map inventory and original ride companion. Recorded merges #3758, #4804, #5615, #5617, #5633, #5806, #5833, #5840, #5850, #5886, #5899 and #5910 cover six powers (Springstep, Bottled Storm, Pocket Lift, Sailwing, Ballast Boots, Tidecoat), ladder/key/ramp, carry/throw Rivet Rollers, reserve, map inventory/save isolation and regressions. Latest receipt #5910 at 835f9aca: 11 implementation workflows plus janitor passed. Remaining: ride companion, authored water courses and campaign traversal placement/reachability, painted Ballast/Tidecoat and other pending power props; verify full interaction and softlock regressions. Do not resubmit existing art requests (#8035/#8062) without checking delivery. Production deployment unverified. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-005.

Implemented Tidecoat submerged B-button kick burst, bounded cooldown, reverse cancellation and wall-safe collision. Added all-roster, both-direction replay, cooldown, wall and dry-land regressions. App branch worker/save-the-plumber-t-005-kick-46bc head ca88fed7; exact-head CI pending. Partial scope; Gurgle and authored water courses remain.

kind_robots#5915 merged at f724e64e after all eleven exact-head workflows passed on 0238b659. Tidecoat kick, collision/cooldown and all-roster tests plus guide and Maker labels shipped. Remaining companion, authored water courses and painted prop acceptance. Deployment unverified.

App branch worker/save-the-plumber-t005-gurgle-b6d4 head 21951354 implements Gurgle mounting, surface swimming, water-charge hop, hit/puddle recovery, park/remount and checkpoint return. Added actual-input pool regression and control guide. Dedicated art, slurp/spit, scale plates and inter-course persistence remain; no full task closure. CI pending.

Verified kind_robots#5926 merged at 9fac0f20; twelve implementation workflows and branch janitor completed successfully on a09f27ea. Gurgle mounting, swimming, water hop and recovery shipped. Remaining slurp/spit, scale plates, cross-course persistence, art and campaign acceptance. Partial scope; production deployment unverified.

Mounted X can slurp a nearby live or stunned normal Rivet Roller, then spit it using existing kicked-roller physics. Wall occlusion and dismount guard added; ordinary wrench and unmounted carry behavior retained. Existing real-input Gurgle regression extended for capture, spit, target hit and wall rejection. Branch worker/save-the-plumber-t-005-slurp-9af12d at 6416468ff918f9cd82b97bf72fef2824a7705848; runtime CI pending. Partial scope; other slurp targets, scale plates, cross-course persistence, art and authored water courses remain.

Verified kind_robots#5951 merged at 5d5b87a8; exact-head Maker and contract checks passed, but browser workflow failed without returned jobs. Subsequent descendant #5957 merged with both Maker and browser workflows successful (e6f2b08f is 12 commits ahead, zero behind #5951 merge). Slurp/spit partial scope; other slurp targets, scale plates, cross-course persistence, art and authored water courses remain. Production unverified.

Mounted Wrench now slurps one reachable power/heart pickup or replenishes the water hop charge from nearby water. Reuses standard pickup collection, prioritizes rollers, preserves course water and blocks supplies behind walls. Added real-input supply/occlusion regressions and control guide. Branch worker/save-the-plumber-t-005-sip-e92f at f33a3441c58282d6fa6dce4eb3c2fe8bfadaa0a0. CI pending; scale plates, further small enemies, cross-course persistence, art and campaign water course acceptance remain.

PR kind_robots#5965 merged at 16f8b926; twelve implementation workflows and all relevant individual checks passed on 61a86938. Gurgle supply slurp and wall occlusion delivered. Remaining other small enemies, scale plates, inter-course persistence, painted art and water-course acceptance. Production deployment unverified.

Branch worker/save-the-plumber-t-005-gurgle-travel-f5d81a at a0a4677839d88da6b9e75c81a6857673da177f83 adds per-slot companion travel after mounted course clears; restore on later courses and reload, park at checkpoint after death, no charge transfer, no Maker/demo/Endless leakage. Added mount/clear/save/restore and slot-isolation assertions. CI pending; scale plates, additional authored water courses, companion art and remaining acceptance still open.

PR kind_robots#5975 merged at b7892f8d; exact-head a0a46778 all 17 applicable checks passed (autofix skipped), including browser, viewport, TypeScript and contracts; branch janitor passed. Companion travels between compatible courses and saves; water charges reset. Remaining scale plates, small enemy interactions, authored water courses and painted companion/prop acceptance. Production deployment unverified.

Branch worker/save-the-plumber-t-005-small-foes-8c21 at bc60958e10dad04621cf49da51c0c846f320dbc0 adds mounted Gurgle slurp for ordinary pumpbugs and cork crabs (one token) and leaping minnows (spout-hop charge); one target per press, wall occlusion and roller priority retained. Added actual-input regression assertions and guide copy. CI pending. Partial scope: scale plates, authored water courses and painted companion/prop acceptance remain.

kind_robots#5980 merged at 9a5a07ae; exact-head 2dfa6ef5 returned twelve successful implementation workflows and successful branch janitor. Mounted small-foe rewards and occlusion regressions shipped. Partial scope: scale plates, authored water courses and painted companion/prop acceptance remain. Production deployment unverified.

kind_robots#5995 merged at 13b29666; all 17 exact-head checks on a549038f passed (autofix skipped). Scale plates (_) and sluice gates (Z): Ballast Boots hold a plate only while she stands on it, a parked Gurgle holds it for good, sluices lift while every plate is down and never drop onto her; both glyphs in the Maker; real-input regression verifyCabinetSavePlumberScalePlates runs in the Maker contract workflow. Partial scope: authored water courses and campaign plate placement, painted companion/plate/sluice props remain. Pre-existing: verifyCabinetSavePlumberGurgle fails locally at 'dry mount can sip nearby water', also at 2dfa6ef5 (manual soak only); needs separate follow-up. Production deployment unverified.

App branch worker/save-the-plumber-t-005-water-regression-3d7c91 at 29838fa2b13d1cc07a03b820a3ae5d855baa36f7 fixes the documented dry Gurgle sip regression: check the exposed waterline instead of tracing into the middle of a water tile through the intervening ground. Mirrored geometric probe confirmed both clear paths and wall occlusion. Add the existing complete companion replay to Maker contract CI. Runtime CI pending. Partial scope: authored water courses and campaign scale-plate placement, painted art acceptance remain.

Verified kind_robots#5997 merged at 0dd408f0; eleven implementation workflows and branch janitor successful on 29838fa2. Maker workflow includes passing complete Gurgle replay; viewport rerun succeeded after Microsoft apt mirror 403. Remaining authored water courses, campaign plate placement and painted art acceptance. Production deployment unverified.

App branch worker/save-the-plumber-t-005-wharf-9c2f7e at 24fcbba3deedd12d6b497006fa038d4e9c6efebd adds a shallow four-tile water practice pool immediately after the Floating Wharves Gurgle barrel and Tidecoat pickup, with real-input mount, swim, charge and safe bank traversal regression. Verified 24 by 355 rectangular grid, empty approach and solid bottom, scoped two-file diff. Full gameplay CI pending; partial scope, other authored traversal and art acceptance remain.

Merged kind_robots#6009 at 5a8b06e4 after all ten exact-head workflows completed successfully on 24fcbba3, including the actual Gurgle input replay and full contracts. Floating Wharves safe introductory swimming pool delivered. Partial scope: additional authored water courses, campaign plate placement and original art remain. Production deployment unverified.

App branch worker/save-the-plumber-t-005-rootcellar-5b8c21 at 207c596ccf056d00a8fbfbeea795f832182e4c3c adds a pipe-linked optional Rootcellar sluice tunnel with a companion scale plate, low gate, token cache and a safe exit for solo players. Real-input regression tests unweighted gate, Gurgle parking, reward collection, remount and exit using a test barrel to represent arriving with companion. Geometry verified rectangular and previously empty, two-file diff. CI pending; partial traversal scope.

Verified kind_robots#6020 merged at ee3bd413; all ten implementation workflows and branch janitor passed on exact head 207c596c. Rootcellar companion sluice tunnel and input replay delivered. Partial scope: remaining water courses, fruit weight interaction and original art acceptance. Production unverified.

App branch worker/save-the-plumber-t-005-boneyard-92f81a at 0eacf4f23e7ac90a10abfcf610c6c1b540e9467a adds optional Glassboat Boneyard pipe-linked swim chamber, six-tile pool, Tidecoat supply and token reward. Input regression exercises Tidecoat solo and Gurgle mounted routes, both banks and safe return. Verified rectangular geometry and two-file diff; runtime CI pending. Partial traversal scope.

Verified kind_robots#6033 merged at eaf0fda7; all ten implementation workflows and branch janitor completed successfully on exact head 0eacf4f2. Glassboat Boneyard optional swim chamber and Tidecoat/Gurgle input regressions delivered. Partial traversal scope; other authored water courses, fruit weight interaction and painted art remain. Production deployment unverified.

App branch worker/save-the-plumber-t-005-fruit-plate at 128bc846 makes carried weight count on scale plates: a Pocket Lift crate thrown or placed on a plate's cell holds it down; lifting it off releases the plate and drops the sluice. Real-input regressions (throw onto plate, overthrow miss, walk through, lift off) in verifyCabinetSavePlumberScalePlates. CI pending. Partial scope: springfruit itself, authored water courses and painted art remain.

kind_robots#6040 merged at bf34a52c; all 17 exact-head checks on 128bc846 passed (Prettier autofix skipped), including maker-contract, which runs the extended scale-plate regression. A Pocket Lift crate thrown or placed on a scale plate holds it down until lifted off. Partial scope: springfruit carry/bounce, other authored water courses, campaign plate placement and painted art remain. Production deployment unverified.

kind_robots#6048 merged at ee50ff94; all 16 applicable exact-head checks on 70a573db passed (Prettier autofix skipped), including maker-contract running the new verifyCabinetSavePlumberSpringfruit regression. Springfruit (glyph x, Maker tile): landing from above bounces her high, X lifts/tosses, Down+X sets down, a resting fruit weighs scale plates, a hit drops it, a fruit lost in a pit regrows home. Rootcellar tunnel now has a fruit so solo players can weigh its plate. Partial scope: Apricot Slope springfruit placement, other authored water courses, campaign plate placement and painted companion/plate/sluice/springfruit props remain. Production deployment unverified.

kind_robots#6051 merged at a5f019ef; all 16 exact-head checks on 7f5ebce6 passed (Prettier autofix skipped), including maker-contract running the extended verifyCabinetSavePlumberSpringfruit regression. Apricot Slope (3-1) now grows three springfruits on its climb (cols 60, 116, 166); the checkpoint fruit bounces her onto the row-14 terrace a plain jump cannot reach. Partial scope: other authored water courses, campaign scale-plate placement and painted companion/plate/sluice/springfruit props remain. Pre-existing on main: verifySavePlumberInteractions fails at '1-2 no platform by gate 23' (not in CI; needs separate follow-up). Production deployment unverified.

kind_robots#6052 merged at d50fdd37; all 16 exact-head checks on e6453686 passed (Prettier autofix skipped), including contract shards and maker-contract. Fixes the pre-existing verifySavePlumberInteractions failure '1-2: no platform by gate 23': the new Overgrowth pistons let the hero vault the closed valve gate over row 0 (local probe: 347 crossings, some without Wildwater). Copper Greenhouses gate moved col 23 to col 6 and valve col 17 to col 4, so pistons, pipes and pearl route lie past the gate; Potting Shed and Wildwater replays turn the valve with the wrench first. All 34 Save the Plumber suites pass locally. Partial scope: other authored water courses, campaign scale-plate placement and painted companion/plate/sluice/springfruit props remain. Pre-existing unrelated: runArcadeCabinetSuites fails at Glitch Garden 'each garden opens faster' on main. Production deployment unverified.

kind_robots#6054 merged at e8c193fe; all 16 exact-head checks on 5099abe5 passed (Prettier autofix skipped), including maker-contract running the extended verifyCabinetSavePlumberScalePlates regression. Echo Sluice (6-3) gains an optional pipe-linked chamber (ground pipe col 12): two springfruits, two scale plates and a full-height sluice guarding a seven-token cache; one weighed plate leaves it shut, both lift it; solo-solvable without powers or companion, safe pipe return. Real-input replay covers walk/jump blocking, one-plate rejection, two-plate open, cache and exit. Gears, Levels, MovementReplay, Interactions and Springfruit suites pass locally. Partial scope: other authored water courses and painted companion/plate/sluice/springfruit props remain. Production deployment unverified.
kind_robots#6056 merged at 190085a8; all 17 exact-head checks on 04bb8ba2 passed (Prettier autofix skipped), including maker-contract running the extended verifyCabinetSavePlumberScalePlates regression. Moonpool Locks (2-3) gains an optional pipe-linked lock chamber (ground pipe col 10) where the canal gate opens backwards: a full-height sluice seals a three-token cache behind the arrival pipe, the only plate lies across an eight-tile lock basin, Tidecoat supply inside; weigh the far plate with the chamber springfruit or a parked Gurgle, then swim back. Real-input replay covers solo and mounted routes, sealed cache, safe exit. Partial scope: painted companion/plate/sluice/springfruit props and art acceptance remain. Production deployment unverified.
App branch worker/save-the-plumber-t-005-painted-props at 6244677f adds keyed painted-sprite slots for springfruit, scale plates (up/down) and closed sluice gates with code fallbacks retained; Gurgle idle/puddle slots already existed. Conductor ledger projects/save-the-plumber/art/WATERWORKS-PROPS.yaml (auto_submit) queues six Krea 2 renders for those exact destinations. Springfruit, ScalePlates, Gurgle, Preview, Art and Interactions suites pass locally. CI pending. Partial scope: render review and media delivery of the keepers (no plumber delivery route exists yet) and art acceptance remain.

kind_robots#6082 merged at 6db5fe98; all 18 applicable exact-head checks on 6244677f
passed (Prettier autofix skipped), including TypeScript, contract shards, maker-contract
and cabinet-viewport. Springfruit, scale plates (up/down) and closed sluice tiles draw
keyed painted props when delivered, code fallbacks retained; art test pins all six
destinations. conductor#8173 merged WATERWORKS-PROPS.yaml (auto_submit, six Krea 2
renders incl. Gurgle idle/puddle). Partial scope: render review, media delivery (no
plumber delivery bridge; Tidecoat/Sailwing keepers still 404) and art acceptance remain.
Production deployment unverified.

Delivery bridge: round ledgers (TIDECOAT/SAILWING/WATERWORKS) only render private
ArtImages; the media-direct art-prompts.yaml lane is what writes Plumber files (steam-vent,
brass-token, stage plates return 200 on media.acrocatranch.com; all eight new keys 404).
Added eight pending kr-arcade rows targeting props/{tidecoat,sailwing,springfruit,
scale-plate-up,scale-plate-down,sluice-gate} and cast/gurgle-{idle,puddle}. Partial scope:
render, live-URL verification and art acceptance remain. Production deployment unverified.

Last open scope (render, live-URL verification, art acceptance) verified 2026-11-29: all eight keyed Plumber art destinations (props/tidecoat, sailwing, springfruit, scale-plate-up, scale-plate-down, sluice-gate, cast/gurgle-idle, gurgle-puddle) return 200 image/webp on media.acrocatranch.com and kindrobots.org. Reviewed every image: original painted cel-shaded props matching their prompts on flat white grounds that the keyed-sprite loader removes; PLUMBER_ART.prop/cast paths in savePlumberArt.ts match. Powers, companion, water courses, scale plates, springfruit and regressions merged earlier (#6009, #6020, #6033, #6040, #6048, #6051, #6052, #6054, #6056, #6082). Production app deployment status separate.
<!-- note:end t-005 -->

## t-028 — Main-game standard: audit and close the gaps for Save the Plumber

<!-- note:begin t-028 -->
Main-game standard: use STANDARD-AUDIT-2026-11-12.md and docs/agents/main-game-standard.md. Verify title, settings, persistent saves, 12+ achievements (separate task), scrapbook, multiple painted endings, customizable heroine and three replay hooks. Recorded merges #5722, #5772, #5773, #5832, #5843, #5883, #5884, #5890, #5896 and #5901 delivered settings/contrast, achievement browser, separate New Game/Continue, three endings/epilogues, reset, taunts, reading options, name entry and repaired engine tests. Latest receipt #5901 at 9debf882 reports all 17 exact-head checks passed. Remaining: global account-backed saves and permanent unlocks across devices (reload, account isolation and reset), actual earned/deduplicated achievement records and generated badges, complete scrapbook including run outcomes and locked counts, distinct delivered painted ending plates, rendered finale/gallery screenshots and accessibility against the current main-game standard; do not repeat shipped controls. No production deployment verified. Keep ready until actual visual/acceptance evidence. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-028.

Added strict canonical v3 Plumber file validation and enabled the existing authenticated revisioned Arcade save endpoint for the Plumber slug, retaining user-scoped CAS and size limits. Added regression coverage for migrations, malformed files, property ordering, and album retention after slot erasure. Branch worker/save-the-plumber-t-028-cloud-4e8c2d head b30a8cf031f2ce36967b827d0218683ea264e7fa. CI pending. Partial scope: client account sync, owner isolation/reset/conflict tests and other main-game acceptance remain.

Verified kind_robots#5957 merged at e6f2b08f; thirteen implementation workflows completed successfully on exact head b30a8cf0, including Maker, TypeScript and browser contracts. Janitor cancelled; check branch separately. Authenticated v3 save validation and revisioned endpoint delivered; client sync and remaining main-game acceptance still required. Production unverified.

Added three-way save reconciliation for independent slot changes, explicit same-slot conflicts, intentional slot erasure, monotonic album and Endless records. Added regression assertions for first sync, conflicting progress/erase, remote-only progress and independent slot edits. App branch worker/save-the-plumber-t-028-reconcile-2e67 at 783fe8ebbe453373bf74334cf3e4bcc99e7b2b66. CI pending. Partial scope; wire client account synchronization and conflict handling next.

PR kind_robots#5968 merged at 07336ae9; all ten implementation workflows and fifteen individual checks passed on c37da08e (autofix job correctly skipped). Conflict-safe three-way save reconciliation and slot/album regressions delivered. Partial scope: wire client account synchronization, isolation and explicit conflict handling; other main-game acceptance remains. Production deployment unverified.

Account-scoped client save integration on worker/save-the-plumber-t-028-client-b7f39a at 8c355f1b5236ba825fad087ac3ac796e92d1c178. Device caches isolate accounts and guests, pull before cabinet launch, PUT with expected revision, preserve local and server copies on conflict, expose sync status, and add account-switch/conflict regression coverage. CI and rendered acceptance pending; explicit conflict resolution and guest migration choice remain. Partial t-028 scope.

PR kind_robots#5974 merged at c46eede4; exact-head 27633a63 all 18 applicable checks passed (autofix skipped), including TypeScript, browser, viewport and contracts; branch janitor passed. Account-isolated client synchronization delivered. Remaining explicit conflict resolution, guest import decision, cross-device acceptance, scrapbook/ending art and final acceptance. Production deployment unverified.

App branch worker/save-the-plumber-t-028-album-83b1fa at 2c9454d24b66c2e6b41c615013c47265cc9b0354 archives first campaign finales and game-over outcomes before continue resets, preserving heroine name, outcome, node, score, falls, time and collectible counts across slot deletion and cross-device merges. Collection shows latest 12 memories (bounded for shared 8 KiB save envelope), correct account/guest copy and pearl counts. Added validation, deduplication, merge, bounded history and actual game-over regression. Four-file diff verified; runtime CI pending. Partial t-028; explicit account conflict resolution and remaining generated art/acceptance still open.

Verified kind_robots#6049 merged at cb4302f0. All eleven implementation workflows and branch janitor completed successfully on exact head 6798655c. Persistent recent adventure memories, cross-device deduplication and retention after slot erasure delivered. Partial scope: explicit conflict resolution, guest import and outstanding generated art remain. Production deployment unverified.

App branch worker/save-the-plumber-t-028-conflict-3d8af6 at a79b34fa7e63f5c4d07122a66915afbb04c01bb8 adds explicit settings-based device/account conflict selection with slot summaries, preserves independent changes and album history, validates fresh remote revision before accepting choice and uses CAS on writes. Regressions cover stale choices, owner isolation, both preferences, independent changes and missing-account recovery. Five-file diff reviewed; runtime CI pending. Partial scope: guest import and remaining art/acceptance.

Verified kind_robots#6060 merged at 58bc2c72 after all thirteen reported exact-head workflows succeeded on 6961c5e6. Explicit device/account conflict choices, preservation of independent slots and album, stale revision guard and missing-account recovery delivered. Guest import and remaining art/acceptance remain. Deployment unverified.

App branch worker/save-the-plumber-t-028-guest-d84b2f19 at ee7b0c350e463d26044352907f8187abc43f8cc2 adds explicit guest-to-account copying via Settings, empty-slot-only import, souvenir merge, size and owner guards, revisioned account sync and guest retention. Added actual cloud mock regression for account isolation, existing slot preservation, duplicate import, full slots and guest retention. Runtime CI pending; remaining art/acceptance partial scope.

Verified kind_robots#6070 merged at 4283bbd2; all eleven exact-head workflows and branch janitor succeeded on 774f5168. Explicit guest copy into empty account slots, retention and scrapbook merge delivered. Remaining original artwork and full acceptance. Deployment unverified.

2026-11-28 14:55 UTC production acceptance (kindrobots.org/play/save-the-plumber, Playwright, signed out): title menu, scrapbook Worlds, Achievements and Endings render at 390/820/1440 px with 0 page errors, 0 broken images and no horizontal overflow. Art gap closed: all 15 achievements return generated badge art (ArtImage 270282-270296) and all three ending plates (finale-reversal, finale-clockwork-gift, finale-open-tap) serve 1344px image/webp. A seeded guest album with all three endings shows 3 of 3 discovered with distinct painted plates and titles; locked state blurs the plates with hints. Defect found: phone footer wrapped TITLE MENU / ESC BACK; fix in kind_robots#6099. Remaining agent-verifiable gap: signed-in cross-device save acceptance (needs an account session) and an in-run finale cutscene render; then flag for human playtest.

2026-11-28 in-run finale acceptance via the real cabinet fixture (real arcade store, production art proxied): cleared 8-4 Valveheart with no gears, all 33 gears, and all gears plus all 8 secret exits at 390/820/1440 px. Defect found and fixed in kind_robots#6109: archiveOutcome called crypto.randomUUID(), absent outside secure contexts, so on plain HTTP the first campaign clear threw in the frame loop and froze on STAGE CLEAR. plumberRunId() now falls back to getRandomValues/Math.random with the validated 36-char shape, plus a regression. After the fix all 9 runs reached victory with 0 page errors and no overflow; the distinct painted plates finale-reversal, finale-clockwork-gift and finale-open-tap render with correct title, lines, epilogue, Teo and tally. Golden Gear prop art still 404 on production (fallback cog drawn; ArtJob 38620 pending). kind_robots#6109 merged at 31eaab15 after all 17 exact-head checks passed on e89cf32b. Remaining: signed-in cross-device save acceptance (needs an account session), then flag for human playtest. Production deployment of #6109 unverified.

2026-11-29 golden-gear art: the request row carried ArtJob 38620, which is the water-heart render (DONE), so the Golden Gear was never submitted and recovery could have adopted the water heart as its image. Kind Robots lookup by request key returns no golden-gear job. Cleared the bogus id so Auto Art Generate submits it, and added tests/test_art_request_job_ids_unique.py so two requests can't share an ArtJob again. Remaining: the golden-gear render, then signed-in cross-device save acceptance. Under the 2026-11-27 main-game direction that check is nonblocking and goes to the playtest handoff.

2026-11-29 close: Golden Gear prop now served on production
(kindrobots.org/images/arcade/save-the-plumber/props/golden-gear.webp, HTTP 200
image/webp, ArtJob 79029, art-prompts status done); visually inspected as the gold cog
with sapphire hub, not the water heart. With badges, ending plates, scrapbook, settings,
account saves/conflict/guest import and in-run finale all delivered and verified, the
main-game audit scope is complete. Nonblocking playtest handoff per main-game-standard
2026-11-27 owner direction: signed-in cross-device save acceptance not run (no account
session); production deployment of #6109 not separately verified. Game-level playtest
flag still waits on the open Gen-2 tasks.
<!-- note:end t-028 -->

## t-041 — Gen-2 3-c: Brass Chapel

<!-- note:begin t-041 -->
Canonical beat sheet: GEN2-WORLDS.md 3-c; new authored course, not a reused placeholder. 3-c Brass (gold) | 3-2 ⇢ sealed root tunnel | High-road stairs to upper routes | Upper routes in 4-1, 5-1, 7-1, 8-2; cache in 3-3 | | 4-c Cobalt (blue) | 4-h ⇢ inside the mirror | Dams, underwater floors, current breaks | 2-2, 2-4, 6-3, 8-1, sky-1 | | 6-c Rose (pink) | 6-2 ⇢ the dead glowpipe | Crystal bridges that stay solid unlit; chase rails | 6-2, 6-4, 7-2, 7-4, 8-3, sky-4 | Verify switch and permanent saved effect, cache revisit and chapel-free routes; target 60–90 seconds. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-041-brass-9f6c3e at 2617845e adds a three-key gallery Brass Chapel nave, immediate switch activation, outlined gold stairs in four later courses and a Firefly Canopies token cache. Actual-input full nave and cross-course saved switch assertions added; scoped three-file diff, runtime CI pending. Remaining cache revisit gameplay, original art, and device evidence must be verified before done.

Verified kind_robots#6186 merged at af06b7fb; all 19 applicable exact-head checks passed on 77c40ea4 (Prettier autofix skipped), including maker, browser, viewport, TypeScript and branch janitor. Expanded Brass Chapel nave, three key galleries, immediate gold switch and persistent high-road stairs delivered. Remaining cache revisit gameplay, original art and device evidence. Partial scope; production deployment unverified.

App branch worker/save-the-plumber-t-041-cache-f19c7a at 6d61bf91 implements the separate post-clear cache room, one-time 20-token/1-up/Springstep vial reward, six-slot saved power-vial roll, map X equip, full-roll retry without reward loss, and real-input save/return regression. Four-file scoped diff verified; CI pending. Original art and device/route acceptance remain; no human gate.

2026-11-29 PT: kind_robots#6195 merged at cd82028c after all 18 applicable exact-head checks on aca550b3 completed successfully (Prettier autofix skipped). Post-clear cache room, one-time reward, six-slot saved power-vial roll, map equip and save/return regression delivered. Remaining: original art and device/route acceptance. Partial; returned to ready.

Conductor branch worker/save-the-plumber-t-041-art-77e52b at 84bfaed0 stages one dedicated Krea 2 Brass Chapel nave background via the existing media pipeline; no ArtJob ID or render claimed. Generic reviewed job 43440 is a small valve-room concept, not the authored long nave. App branch worker/save-the-plumber-t-041-acceptance-77e52b at 9f29acde binds the exact media path with headless fallback and contract tests. Partial: artwork render, media delivery, decoded visual and route acceptance remain. CI pending.

App #6208 merged c771e1ca; all 16 applicable exact-head checks passed (autofix skipped). Conductor #8246 merged 20f82584; latest handoff succeeded, earlier handoff check failed and processor cancelled. Art request save-the-plumber-stage-3-c-brass-chapel now DONE, job 79536 recorded on main. Media decode not independently verified; connector shell DNS unavailable. Remaining chapel-free route acceptance and decoded visual proof. Return to ready.

Complete under the owner-directed finite acceptance standard. Merged kind_robots#6186, #6195, #6208 and conductor#8246; latest applicable gameplay, TypeScript, viewport and browser checks passed. Maker-contract job 141622952562 verifies the 61.8-second actual-input nave, three keys, persistent switch effects and cache replay. Secret-exit footing verifier passed; Rootcellar's authored secret exit opens Brass. Independent graph traversal of current savePlumberGen2Worlds.json with no secret exits or chapel clears reaches all eight castles and all five Brass target stages; unpowered stairs add no collision. Dedicated Krea 2 ArtJob 79536 submitted in run 46363392310; run 46363399109 job 141678221561 explicitly verified its exact media path already present and marked it done. Stage plate binding merged. Independent live image decode unavailable in this harness; nonblocking playtest observation, not a human gate. No production deployment claimed.
<!-- note:end t-041 -->

## t-012 — Produce illustrated world art, enemy animation, sound and cinematics

<!-- note:begin t-012 -->
Rich original illustrated world/background/foreground layers, heroine animation states, bosses and props; evocative palette families and art-readable collision planes, original music/sfx, skippable intro and world transitions, rescue/ending credits, subtitles and reduced-motion support. Track ArtJob IDs and delivered asset URLs, never call queued art done. 2026-10-13: 84 in-game assets queued (32 stage plates, 8 ground tiles, 14 enemies, 8 bosses x idle/tell, Teo sprites, 8 items, 4 cutscenes); see ART-PLAN.md. Queued, not yet verified delivered.

Original per-world chiptune score (eight distinct motifs) and a boss theme, using the existing gesture-unlocked Arcade cabinet mixer, are committed to worker/save-the-plumber-t-012-music-20261123T0404-au7m. Added score and scene-transition assertions to the existing preview test. Scope is partial: rendered soundtrack, unique effects, remaining art, cinematics and integration verification still require work.

Verified original world and boss music PR #5630 merged at 75e06c20; jump and landing cues are delivered. Return remaining original effect and audio integration work to ready, not done.

Implemented 15 original action cues for pickups, keys, bolts, checkpoints, health, powers, gears, springs, portals, tools, boss hits, damage, death and extra lives. Added actual interaction replay, cue fallback and non-stacking damage tests in cabinet CI. Commit 5763d97e, worker/save-the-plumber-t-012-effects-b8m6. CI pending; remaining cinematic, rendered asset and full audio acceptance remain.

2026-11-23 PT: PR kind_robots#5708 merged at 86ca2f4 after all 11 reported exact-head workflows completed successfully, including Arcade Cabinet Browser Contracts run 45333362973. Fifteen original responsive cues and deterministic trigger regression shipped. Music settings, device audition and remaining cinematic/art delivery still need verification; this is partial t-012 work.

Added real Pinia cabinet browser coverage for cold audio unlock, actual mixer mute and volume, and preference reload. App branch worker/save-the-plumber-t-012-audio-browser-e7k3, commit 9eb607c. CI pending; remaining art and device audio acceptance stay open.

PR kind_robots#5711 merged; real cabinet audio unlock and persistent settings browser coverage added. Remaining cinematics and asset verification stay open.

Partial t-012: kind_robots#6190 merged at 3979b2a3 after all latest-head checks completed successfully. Calm motion (still camera, defaulted from prefers-reduced-motion) now holds story cinematic panels still and stops the boss tell shake; cabinet Motion switch and Settings "Calm motion" toggle added, with assertions in verifySavePlumberReading. Rendered asset delivery verification and device audio acceptance remain open.

2026-11-29 PT asset-delivery verification: all 180 save-the-plumber-* requests in projects/art-prompts.yaml return HTTP 200 at their kindrobots.org source_url. 30 done rows (9 heroine motion sheets, 16 world ledge/block tiles, 5 props) had no ArtJob ID; unique prompt matches recorded ArtJobs 39532-39568 (all DONE with ArtImages). Every request now has a tracked ArtJob and live URL. Remaining: device audio acceptance and in-game integration review of the delivered art; partial, stays ready.

2026-11-29 PT partial t-012: the in-game art integration review found the delivered cutscenes/credits-vista.webp was never drawn and the game had no rescue/ending credits. kind_robots#6213 merged at ce4dfbe after all 21 latest-head checks completed successfully (one autofix skipped). After the final finale the run now rolls skippable credits over credits-vista (heroine, Teo, all eight bosses and their worlds). Calm motion shows still pages and slow reading lengthens the roll. Covered by verifySavePlumberCredits.test.ts, and a Chromium render was checked with the live art. Review result: boss -tell plates and legacy heroine-a* sheets are intentionally unused (attack and roster sheets replace them). Every other delivered asset has a runtime slot. Remaining: device audio acceptance.

Finite original art/audio/cinematics scope complete under Nov 27 owner direction. #5630 music and #5708 original 15 cues merged; #5711 actual Pinia cabinet browser audio unlock/mute/volume/reload regression merged; #6190 reduced motion and #6213 skippable illustrated credits merged. #6213 exact head 30293a04: 21 applicable checks passed, autofix skipped, including browser, viewport, maker and production image. Previous worker verified 180 original asset URLs and recorded missing ArtJob IDs in conductor#8238; #6213 integration audit confirms all except deliberately superseded boss tell/legacy heroine sheets have runtime slots. Physical device audition not performed here and transfers to playtest under the existing standard; no concrete audio defect reported. Gen-2 motion expansion remains separately owned by t-024/025/026 and world courses. No deployment or publication claimed.
<!-- note:end t-012 -->

## t-021 — Gen-2 World 1: re-author Bluebell Pipeworks as a full SMB3/SMW-class world

<!-- note:begin t-021 -->
Build World 1 to the GEN2-WORLDS.md graph: 6-9 nodes including a fortress, a Hush House, the first Valve Chapel and at least one secret exit, each level 3-6 minutes with sub-areas and a real secret. Wire the GEN2-ROUND-1 overworld plate and far-sky plate. Record first-clear times. This is the agent-verified production template for Worlds 2-8; human verdict is not a prerequisite. Completion checkpoints: 1-1, 1-2, 1-h and cottage, 1-3 and chapel, 1-f including Foreman Flange, 1-4 and 1-castle. Verify each authored beat, original art and route timing against GEN2-WORLDS.md.
Authored Rustbolt Keep (1-f) key chambers with two full-height bolts, a midpoint checkpoint, optional piston/steam token routes and a normal exit gating the main road. Added actual-input overworld replay for both keys, locks, checkpoint, clear and persisted map unlock. Committed geometry probe passed; full gameplay CI pending. App branch worker/save-the-plumber-t-021-rustbolt-k9v2, head 7d7e5fdc. Partial t-021; Foreman Flange, remaining fortress beats and expanded World 1 still required.
Verified kind_robots#5889 merged at b6121a1a after all ten implementation workflows passed on exact head 6db6c157. Rustbolt Keep key chambers and persisted map unlock shipped. Branch janitor queued. Partial World 1 scope; Sluicegate Steps, Foreman Flange, expanded rooms, art and full acceptance remain. Production unverified.
Implemented the first playable Sluicegate Steps dam climb (76 columns), rope, spring and elevated token routes, spillway checkpoint and exit gating the castle. Kept the legacy castle code 1-4 distinct from the dam runtime code 1-sluice and node 1-4, with regression coverage for map entry, input-driven climb, camera ascent, checkpoint respawn, clear and persistence. Geometry probe passed. App branch worker/save-the-plumber-t-021-sluice-s7m3, head 7e82d59f. Full gameplay and TypeScript CI pending; partial World 1 scope.
PR kind_robots#5893 merged at 5903f437; all eleven implementation workflows and branch janitor passed on 8c786ef9. Sluicegate Steps baseline delivered. Remaining World 1 scope stays ready.
Authored Rainy Courtyard's first optional sealed pipe chamber, with a token trail, Springstep reward, bidirectional travel and camera framing. Added cabinet replay covering actual movement, both portals and no duplicate pickups. App branch worker/save-the-plumber-t-021-cellar-a7f3 head 9991e8fa. Partial World 1 scope; CI pending, further authored rooms and Foreman Flange remain.
2026-11-26 PT: kind_robots#5913 merged at e67d7a81; all ten reported exact-head workflows passed. Rainy Courtyard's optional pipe chamber and input-driven reward replay shipped. Partial scope: remaining World 1 rooms, Foreman Flange, Wildwater, art and full route timing. Deployment unverified.
Authored Copper Greenhouses potting shed with paired pipe access, Pocket Lift, a practice crate and token trail; deterministic real-input regression checks carry, throw, reusable step, return and pickup isolation. App branch worker/save-the-plumber-t-021-potting-4b7e head 3a1e86a4. Geometry checked; runtime CI pending. Partial World 1 scope; Foreman Flange and Wildwater remain.
[Earlier history (34,289 chars) archived verbatim to projects/save-the-plumber/T021-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
App commit 8a6f5da0b424cd3f4efb35bffad4cd2604a98e30, planned branch worker/save-the-plumber-t021-tower-47cb91. Adds seven pressure-system traversal sectors and 1400 columns before original Pump Tower boss approach: vertical staircases, inspection ducts, exposed gusts, condenser descent, spring/piston gallery, forced-scroll emergency exhaust and final landings with four checkpoints. Original boiler room, Gear, Tower Tilt and arena unchanged. Adds rail release, elevation, belt, gust, gate and full-route/no-death regression. Exact scoped diff inspected; gameplay CI and timing pending. Boss phase-two and phase-three mechanics remain separate acceptance work, as do original art/device checks. Partial t-021.
KR #6453 merged 3784ba4e3becfcc4347a7d3c40da49fd5070e725. Exact head a36e6863b3d43fa4795bcef14e912de5d1756a8c: 19 successful checks (including prune), autofix skipped. Maker job 144156481204 measured Pump Tower 242s, full route no-death regression passed. World 1 broad pacing targets reached. Remaining Madame Pressure authored phase mechanics, alternate/first-clear evidence, art and device acceptance. Production unverified.
App commit 4871bf48514d49d3ae66e0346ebc504495b9bacf, planned branch worker/save-the-plumber-t021-pressure-4b6ec9. Madame Pressure now has gauge tell, second-phase steam float zones and third-phase ordered Storm-only relief valves, repeatable local refill, wrong-order reset, pressure waves, numbered visual cues and pilot input logic. Arena threshold and actual projectile-input fixture plus full cold clear regression added. Scoped diff inspected; gameplay CI and timing pending. Remaining alternate/first-clear evidence, art, device and world integration acceptance. Partial t-021.
KR #6460 merged ac8837c0863a32117fea266d25405527a0a19e79; exact head c9367795147dc7a713a8c75b8b02f671c0b14540, 19 successful checks including prune, one autofix skipped. Three-phase boss, actual Storm inputs, dialogue shield and cold route passed. Remaining integrated World 1 normal and alternate-route acceptance, first-clear proxy, delivered original art and device checks. No further broad length expansion.
App commit f85d6d92568f685c754b229a5f58740ecf9134c3, planned branch worker/save-the-plumber-t021-integrated-31fd8b. Replaces synthetic castle-clear fixture with a seven-course normal saved-adventure replay using shared real-input route drivers, unlock checks after every clear, no-death assertions, measured per-course first-visit agent timings, World 2 warp and reload. No direct stageClear calls or prefilled completion flags in this integrated test. Existing secret and chapel tests retained. Scoped diff inspected; CI pending. Remaining actual original art/device evidence and any replay failures. Partial t-021.
KR #6466 merged d3eb3671b5eb8ebbdea19c7e9cacc6d1f68bde6b, exact head 09812416ef99ebc635c7f8ab32bfe741dd6bf0e4 all 17 substantive checks successful including prune, autofix skipped. Maker 144591452226 integrated normal saved campaign to World 2: 124.0/140.0/111.9/276.9/138.8/147.0/233.4s, one Copper checkpoint recovery, all other courses deathless; reload and prior paths pass. #6465 device/control and synthetic interior integration merged. Five principal Bluebell plates previously delivered/hash verified; outstanding live media for three sprites and two Foreman poses. Keep t-021 open for remaining media acceptance only, no further construction. Production access unavailable in connector sandbox; read-only runner evidence next.

COMPLETE: World 1 Bluebell Pipeworks authored courses, secrets, Wildwater, chapel, fortress, boss and castle, integrated normal saved adventure, device controls, and original media acceptance. Prior #6466/#6465 and current maker run 47265583022 verify seven-course progression (124.0/140.0/111.9/276.9/138.8/147.0/233.4s, one Copper checkpoint recovery), secret/chapel checks and viewport/input evidence. Expert allocation previously verified, scripted first-visit evidence is not human novice timing. Five principal keepers previously delivered/hash verified; audit 47225828733 job 144679745239 verified teacup 80663/284402, wallpaper 80666/284424, bloom 80664/284403. Its only failed destinations were the two Foreman poses, now written and independently checksum verified by approved installation run 47269553295 job 144828643864 after conductor#8407 merged. Both verified=true, complete=true, HTTP 200. Actual-art Foreman viewport evidence in KR #6481/#6482; no remaining original World 1 blocker. Owner authorization restricted to these files, no public release or human playtest verdict claimed. Proceed with World 2; t-024 remains separate whole-campaign art scope.
<!-- note:end t-021 -->

## t-097 — Gen-2 1-1: Rainy Courtyard

<!-- note:begin t-097 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-097 -->

## t-098 — Gen-2 1-2: Copper Greenhouses

<!-- note:begin t-098 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-098 -->

## t-099 — Gen-2 1-h: The Drip Parlour

<!-- note:begin t-099 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-099 -->

## t-100 — Gen-2 1-3: Buried Meter

<!-- note:begin t-100 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-100 -->

## t-102 — Gen-2 1-f: Rustbolt Keep

<!-- note:begin t-102 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-102 -->

## t-103 — Gen-2 1-4: Sluicegate Steps

<!-- note:begin t-103 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-103 -->

## t-104 — Gen-2 1-castle: The Pump Tower

<!-- note:begin t-104 -->
Retrospective subdivision of the already accepted t-021 scope, not new work or a new playtest verdict. Kind Robots #6466 and maker run 47265583022 verified the seven-course saved adventure; t-021 completion receipt verifies authored beats, secret/chapel routes, original media and device evidence. Original acceptance evidence: projects/save-the-plumber/HISTORY.md#t-021 and projects/save-the-plumber/T021-HISTORY.md.
<!-- note:end t-104 -->

## t-105 — Gen-2 2-s: Chandler's Shop gameplay and persistence

<!-- note:begin t-105 -->
Extract the already-required Chandler's Shop implementation from t-038 so it can proceed independently of course art delivery. GEN2-WORLDS.md defines token purchases of Tidecoat, Springstep, Gurgle Whistle and Spare Heart; Captain Barnaclejack keeps the till after clearing 2-castle. Implement a real visitable shop at existing node 2-s with readable prices, affordable and unaffordable purchase outcomes, persistent token and reward changes, post-castle NPC replacement, and safe return to the map. Test actual input, revisits and save restoration; preserve all existing course unlocks and do not require shop visits for the main route. Use existing art/fallbacks; no new art requests, production media writes or publication. This task is gameplay implementation only. Final world integration, art receipts and complete device acceptance stay in t-038.

KR 14d0f5926838121c278e6ad834ae9c2549e4d760 implements Chandler shop mode with map access, four token purchases, shared six-slot Tool Roll, save decoding, item use including Gurgle recall and extra starting heart, post-castle keeper swap, full/poor rejection and map return. Shop excluded from course completion. Existing inventory contract extended with real-input purchase, map walk, save reload, capacity and post-castle fixtures. Chosen provisional prices 20/20/15/15. Scoped four-file diff inspected; runtime CI pending. Planned branch worker/save-the-plumber-t105-shop-d7a3e9. No art generation or production write.

KR #6751 merged b573fd58f78add861d4665765630737386331017; final head 3567ce4275bc86507d0116e40fe2c88276b487dd. Twelve workflows passed including dedicated Maker run 47788155747 job 146523430857 step 8, log Save the Plumber map inventory and Chandler shop: OK. Actual-input map visit, four purchases, insufficient funds/full tool roll, save round trip, whistle and extra heart, return and post-castle keeper verified. Browser run 47788155821 cancelled after all three Plumber-specific steps passed; branch janitor cancelled but branch absence verified. Scope is gameplay only; final world device/visual and artwork delivery acceptance remains t-038. No production deployment verified.
<!-- note:end t-105 -->

## t-031 — Gen-2 2-1: Floating Wharves

<!-- note:begin t-031 -->
Canonical beat sheet: GEN2-WORLDS.md 2-1; extend Gen-1 spine 2-1 without confusing it with node ID 2-1. 2-1 Floating Wharves (level, Gen-1 2-1, 4 min). Introduce currents and bobbing piers in a first half without a companion. Mid: the fish market, where Gurgle hatches from a rain barrel. The second half teaches slurp, spit and spout hop over open water. Sub: an under-pier tunnel. Secret: the Gear is on a buoy chain that only a spout hop reaches. Wildwater, "High Tide": the sea rises and the wharves become a swim course, with crane tops as islands. Test: a run of sinking piers in a cross-current, with clockwork minnows leaping. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

kind_robots#6147 merged at 995c508e after all 19 exact-head checks passed on f911f73d (Prettier autofix skipped). Delivered the 2-1 Wildwater "High Tide": the pierhead Wild Tap floods cols 47-124 from row 19 into a swim course, old blocks stand as crane tops, Pearl on a crane-top ledge above high water; only a Tidecoat/Gurgle swimmer may turn the tap; drains on Pearl or death. Real-input regression covers guard, flood, swim-and-leap to Pearl, drain, spent tap and drowning reset. Partial scope: fish-market Gurgle hatch (barrel still at col 5), under-pier tunnel, buoy-chain spout-hop Gear, sinking-pier test run, first-clear timing and device evidence remain. Production deployment unverified.

Authored the 2-1 under-pier tunnel sub-area: a pipe (D col 190 row 16) in the wharf dip past the midpoint drops into a sealed tunnel beneath the far pier (cols 213-239, rows 15-22) with a five-token floor trail, two one-way catwalks with three-token clusters and a water heart; High Tide (cols 47-124) never reaches it. Real-input regression verifyCabinetSavePlumberUnderPier covers entry, both catwalks, return, no token farming and zero deaths. Local: new suite plus Levels, Gears, Wildwater, Gurgle, WorldOneRooms, Maker, Overworld, MovementReplay and ScalePlates suites pass. App branch worker/save-the-plumber-t-031-market-a4c1 head 9b6861b8; runtime CI pending. Partial scope: fish-market Gurgle hatch, buoy-chain spout-hop Gear, sinking-pier test run, first-clear timing and device evidence remain.

kind_robots#6151 merged at ebcd6f1d after all 17 applicable checks passed on exact head 9b6861b8 (Prettier autofix skipped). Delivered the 2-1 under-pier tunnel sub-area: a pipe in the wharf dip past the midpoint, a sealed tunnel beneath the far pier with a floor token trail, two one-way catwalks, a water heart, and a real-input regression (verifyCabinetSavePlumberUnderPier). Partial scope, so t-031 goes back to ready. Remaining: fish-market Gurgle hatch (the barrel is still at col 5), the buoy-chain spout-hop Golden Gear, the sinking-pier test run, first-clear timing and device evidence. Production deployment unverified.

kind_robots#6163 merged at 55b4aa4a after all 18 applicable exact-head checks passed on ff6d0b1c (Prettier autofix skipped). Delivered the 2-1 secret: the Golden Gear now hangs on a buoy chain (col 257 row 12, rendered chain and buoy) above plain-jump reach over the far bank; only a charged Gurgle spout hop reaches it. New buoyGear stage flag; the plain-move gear check now proves this Gear is out of plain reach. Real-input regression verifyCabinetSavePlumberBuoyGear covers dry miss, pool charge, single launch out keeping the charge, spout-hop pickup, no deaths. Local Playwright canvas render of the chain verified with 0 page errors. Partial scope, back to ready. Remaining: fish-market Gurgle hatch (barrel still at col 5), sinking-pier test run, first-clear timing and device evidence. Production deployment unverified.

kind_robots#6167 merged at 733be6c9 after all 18 applicable exact-head checks passed on 69556a98 (Prettier autofix skipped). Delivered the 2-1 fish-market Gurgle hatch: the rain barrel moved from the start (col 5) to the midpoint market plateau (col 168 row 13, just before the col-176 checkpoint), so the first half is crossed without a companion. A canvas rain barrel brims with Gurgle peeking out and stays empty after the hatch (extra cue). Respawn fix: a death before the market keeps Gurgle in his barrel instead of parking him at the start checkpoint. Real-input Gurgle regression covers no companion at start, death-before-market, walk-and-hatch, and death-after-checkpoint remount. BuoyGear mountedAt now starts on the plateau. Locally Gurgle, BuoyGear, UnderPier, Wildwater, ScalePlates, WorldOneRooms, Levels, Gears, Preview, MovementReplay, Overworld and Maker passed, and a headless canvas render showed 0 errors. Partial scope, back to ready. Remaining: sinking-pier cross-current test run with leaping clockwork minnows, painted market art, first-clear timing and device evidence. Production deployment unverified.

kind_robots#6168 merged at ce1199d0 after all 18 applicable exact-head checks passed on efefb1ac (Prettier autofix skipped). Delivered the 2-1 Test: the last channel before the goal (cols 307-324) is open water crossed on four sinking piers (cols 309/313/317/321) that settle under her and bob back up, a westward cross-current pushes pier riders and swimmers, and four clockwork minnows leap through the gaps on staggered beats; gap tokens reward short hops. New StageDef.sinkingPiers and pier platform with plank, bubble and current-foam rendering; autopilot/demo ride fixed decks. Real-input regression verifyCabinetSavePlumberSinkingPiers covers open channel, idle drown, current push, render, a timed crossing riding every pier with no hits, resurfacing and goal clear; a naive full-speed run crosses from 34/170 start phases. All Save the Plumber cabinet and verify suites passed locally. Partial scope, back to ready. Remaining: painted market art, measured first-clear timing and device evidence. Production deployment unverified.

kind_robots#6171 merged at d1ee5e79 after all 15 applicable exact-head checks passed on
71ba9a4e (Prettier autofix skipped). Added reproducible measured clear times: npm run
report:plumber-clear-times (utils/scripts/reportSavePlumberClearTimes.ts) plays each
stage with the autopilot at the fixed 60 Hz tick. Measured 2-1 Floating Wharves expert
route: 35.4 s (2126 ticks), 355 cols, 0 deaths. That is a floor, not a human first
clear: it skips the under-pier tunnel, buoy Gear and High Tide, and rides fixed piers.
It is still far below the 4 min beat-sheet target. Every campaign stage routes in 34-99
s, so the 3-6 min level length is unmet campaign-wide (also relevant to t-021 World 1).
Partial scope, back to ready. Remaining: level length or route expansion toward the 4
min target, painted market art and device evidence. Production deployment unverified.

Conductor branch worker/save-the-plumber-t-031-market-6c83af at 011d8d3e2ad7d828eac1ffb6de7fd20ca79d5343 adds auto-submit Krea 2 market art ledger with a painted fish stall and full/empty Gurgle barrel poses, exact runtime destinations. Kind Robots same branch at 0c627b312e9b945f22008b42977f447168cedd84 draws the stall behind gameplay (omits it in high contrast) and swaps barrel sprites on hatch, preserving fallback and live bubble cue. Audited existing ledger keys and scoped diffs. Render, keeper review, delivery, CI and device evidence pending; no ArtJob IDs yet. Partial t-031; duration and art acceptance remain. Both PRs must be reconciled before returning to ready.

Verified both paired PRs merged: conductor#8323 at 72508cbd4ab2eff48bdcb140d714fad60dc92196, head e8b1071773295b596378d8c38612c5868a2a4773 (24 success, 3 skipped); kind_robots#6332 at 616d205a7c32d8589aeeaea6cc83f5b461840182, head 4a9377d80e28e24f35f206524706048dc8835b89 (19 success, 1 skipped). Market and barrel art ledger and runtime hooks delivered; render/keeper/delivery receipts, duration and device evidence remain. Production unverified.

2026-12-03 PT: Reviewed the FLOATING-WHARVES-MARKET renders (stall 80365/284029, full barrel 80366/284030, empty barrel 80367/284031); all three KEEP, verdicts in the ledger. kind_robots#6458 pins them as opt-in art-deliver keys (marketStall, rainBarrelFull, rainBarrelEmpty) and mirrors the empty barrel so the spigot stays on the left at hatch. Remaining: after deploy, art-deliver those keys (dry-run first) and verify in-stage; level length toward the 4 min target; device evidence. No new scope.

App commit 0739a3fb3dfaf81aa66b26bb4a979ea5dfde4c74, planned branch worker/save-the-plumber-t031-wharves-a71e5c. Expands Floating Wharves 355 to 1315 columns via six harbour/cargo sectors, 480 columns on either side of market. Breakwater ramps, moving lifts/pistons, sheltered crawl belts, exposed wind and short jumpable swim slips. Original High Tide, Gurgle hatch, under-pier room, buoy Gear and final sinking-pier channel preserved by coordinate remap. Four existing actual-input regressions adapted and cold no-death expert timing asserted. Scoped five-file diff inspected; gameplay CI and actual duration pending. Partial t-031; no new art jobs, market art delivery and device evidence remain.

KR #6483 expansion and #6485 test coverage/minnow-phase repair merged (e9deb3a31b364a7b2e41fe58bde8fe60108c33c6); exact #6485 head 36470909f3f9c73b3aba6d18e6726eb61b2338de passed all 19 substantive checks, autofix skipped. Maker run 47265583022 proves buoy Gear, under-pier tunnel, sinking-pier no-hit crossing and deathless full route 127.6s. Meets revised medium expert allocation. Remaining market/barrel art delivery and actual-art device checks; not completed. No new construction needed merely to match superseded uniform duration.

Conductor commit fb5b3ca8610bf368975246446e923ecdfb86168b adds a scoped read-only trusted-main dry run and hash-verified manual delivery workflow for the three already reviewed KEEP Wharves originals (80365/284029, 80366/284030, 80367/284031), matching existing pinned app keys. No duplicate rendering, no overwrite, no production write. CI and live preflight pending. Actual delivery requires scoped owner approval; original-art device verification remains. Course gameplay and 127.6s expert pacing already verified in #6485.

Conductor #8429 merged at c1a76ff64c08028db1bc09eef6533a2ac5639893 after all five exact-head workflows and 24 applicable checks passed on fb5b3ca8610bf368975246446e923ecdfb86168b. Read-only audit and explicitly gated delivery mechanism are installed. Partial: live preflight, scoped owner approval for media write, receipt verification and actual-art device evidence remain. No production media write authorized or executed.

Conductor preflight run 47431929722 job 145387154973 completed successfully: all three pinned KEEP images would-write, SHA-256 verified at source, no conflicts, no production write. KR commit af7ecb6636354648858577375afcd88af151da20 adds private original-byte read-only device acceptance for 390/768/1440 actual cabinet, tracing keyed stall/full/empty mirrored barrel draws to visible canvas, and a credential-free synthetic PR smoke test. Trusted main only fetches exact original IDs; no publication or media mutation. Scoped diff inspected; CI and actual-art acceptance pending. Remaining scoped delivery approval and independent live hash receipt.

KR #6531 merged at a916811bd6efcdd86d6c5853b0055b2d0e47eb52 after 15 applicable exact-head checks passed on 69115deff47ed082b2f7a1b1a9c6929524d8470d. Credential-free synthetic browser check passed. Read-only original-art trusted-main check installed; actual original-art result, scoped delivery approval and independent live hash receipts remain. No production media write authorized or executed.

Trusted-main original-art workflow 47445494993 failed on the authenticated file route redirect; handler intentionally sends offloaded originals to versioned media paths. KR 0cacbda5a7357f583c57f967850aaaf772ed6e87 follows bounded same-origin /images/ redirects only, refuses external hosts, login paths and downgrade, tests redirects and loop behavior, preserves pinned DONE IDs and private read-only workflow. CI pending. No production write or new art. Remaining real-art audit and scoped installation approval/hash receipt.

KR #6542 squash-merged as 422acee0; all nine PR workflows passed. Safe same-origin redirect handling landed; trusted-main original-art cabinet workflow 47460776264 queued. Live original verification and approved delivery remain; return ready.

Reconciled KR trusted-main original-art cabinet run 47460776264, job 145485497477, completed success. Authenticated read-only fetch verified originals 80365/284029 (1024x512), 80366/284030 and 80367/284031 (512x512). Chromium drew the original stall, full barrel and mirrored empty barrel at 390x844, 768x1024 and 1440x900. Existing Conductor preflight run 47431929722 was SHA-verified would-write for all three. Device evidence is now verified against the actual original bytes, not placeholders. Remaining explicit production media delivery approval, execution and live hash receipts; no production write or publication performed. Do not rerender or repeat the completed original-art cabinet audit.

STOP repeated development: authored gameplay, 127.6s expert route, original-art cabinet checks and exact media preflight are complete. Remaining only production media installation of the three reviewed KEEP originals and served hash receipts; no authorization for write in this session. Blocked, not done. Resume only when scoped delivery is authorized/available; do not rerender or create more substitute checks.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all three Floating Wharves keepers: run 47949577040 succeeded, written and live SHA-256 verified. Last remaining scope met; done.
<!-- note:end t-031 -->

## t-032 — Gen-2 2-2: Kelpglass Shallows

<!-- note:begin t-032 -->
Canonical beat sheet: GEN2-WORLDS.md 2-2; new authored course, not a reused placeholder. 2-2 Kelpglass Shallows (level, new, underwater, 4 min). Introduce the Tidecoat: glass-kelp forests, with currents as rivers. Mid: an air-bell pocket. Sub: a wreck's hold. Secret: the Gear is behind a current only the Tidecoat can swim against. Cobalt blocks later add a resting floor. Wildwater, "Low Tide": the water drains in two seconds and every fish flops as a bouncy platform, so she runs where she swam. Test: a current slalom past cork crabs that unplug vents in bursts. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

kind_robots#6169 merged at 3c77339d after all 18 applicable exact-head checks passed on dee88526 (Prettier autofix skipped). Delivered the first authored Kelpglass Shallows course (code 2-kelp) at map node 2-2, which was previously coming soon: Tidecoat on the dry harbour shelf, a glass-kelp slalom (stalks rising from the seabed and trailing from the surface), a seabed river current carrying her east, a dry air-bell mid checkpoint entered through its floor with tokens and a spare oilskin for respawns, the Golden Gear at the dead end of a sealed channel whose outflowing current she must swim against, and a shore goal. New StageDef.flooded, glassKelp and currents (with silt-streak rendering); node-bound Gen-2 courses share one NODE_COURSES map. Real-input regression verifyCabinetSavePlumberKelpglass (in the Save Plumber contract workflow) covers wiring, layout, slalom, river drift, bell checkpoint, current push-back, the Gear behind the current, shore clear and air-bell respawn. Measured real-input clear with Gear: 1521 ticks (25.4 s), well short of the 4-minute target. Partial scope, back to ready. Remaining: wreck's-hold sub-area, Low Tide Wildwater and Pearl, cork-crab vent current slalom test, Cobalt resting floor, Tidecoat-only gating against Gurgle, course length toward 4 min, painted kelp/bell art and cues, device evidence. Production deployment unverified.

Wreck's-hold sub-area for Kelpglass Shallows on kind_robots branch worker/save-the-plumber-t-032-wreck-q7r2 head ed5cbb3a; PR opening, CI pending.

kind_robots#6180 merged at 136ab6d9 after all 18 applicable exact-head checks passed on ed5cbb3a (Prettier autofix skipped). Delivered the 2-2 wreck's-hold sub-area: the course widens to 200 cols and a sunken wreck (cols 136-172) sits on the seabed past the kelp. A deck hatch (cols 140-141) drops into a flooded hold, three bulkheads (148, 156, 164) weave low, high, low past seven cargo tokens and a water heart, and a stern porthole leads out. The main road swims over the deck past a mast stump and four tokens, with a trailing kelp stalk (col 178) before the moved shore (col 184, goal 195). Exported KELP_WRECK. The real-input Kelpglass regression covers hatch entry, the weave, cargo and heart pickup, the porthole exit, the shore clear and the optional over-deck road. Measured real-input clear with Gear and hold: 1959 ticks (32.6 s, up from 25.4 s). Every Save the Plumber suite passed locally. Partial scope, back to ready. Remaining: Low Tide Wildwater and Pearl, the cork-crab vent current slalom test, the Cobalt resting floor, Tidecoat-only gating against Gurgle, course length toward 4 min, painted art and cues, and device evidence. Production deployment unverified.

Low Tide Wildwater for Kelpglass Shallows opened as kind_robots#6202 (branch claude/youthful-faraday-0lrzhf, head 90b1f7bd). Air-bell Wild Tap drains the eastern basin in two seconds (sealed Gear channel kept), five stranded fish flop as spring pads at every too-tall wall, a barnacle ledge is bared on the shore, and the Pearl crowns the wreck's mast; the sea refills on Pearl or death. Real-input regression verifyCabinetSavePlumberLowTide added to Maker CI; local dry run bell to goal 813 ticks (13.6 s), 0 deaths. CI pending.

Verified merged kind_robots#6202 at abbd961f; exact head e84c86bf has 19 success checks and skipped autofix, including maker-contract and Chromium. Low Tide Wildwater delivered. Partial scope: current slalom, Tidecoat gate, course length, art and device acceptance remain. Reviewer reconciliation; production deployment unverified.

Reconciled (2026-12-01): kind_robots#6256 merged at 55db5461 (2026-11-30T22:23Z); exact head 1bcecbb4 has 19 success checks and one skipped. Delivered the cork-crab vent current slalom Test: course widened to 250 cols, reef-shelf checkpoint and spare oilskin, westward vent channel, four trailing/three rising kelp stalks, stompable cork crabs bursting vents on staggered beats; real-input regression verifyCabinetSavePlumberVentSlalom. Full real-input clear with Gear and hold now 3273 ticks (54.5 s).

Tidecoat gate: a slot traveling with Gurgle from 2-1 entered 2-2 mounted and skated the surface to the goal in about 1185 ticks with zero deaths, skipping slalom, bell, wreck and vent Test (Gear stayed unreachable). kind_robots#6269 (branch worker/save-the-plumber-t-032-gurgle-waits-om8a, head f1b39b64) adds StageDef.gurgleWaits on Kelpglass: Gurgle waits asleep on the harbour shelf, cannot be mounted, survives deaths and rejoins her after the clear. Real-input regression verifyCabinetSavePlumberKelpGurgle added to maker-contract; 20/21 maker-contract commands passed locally (Preview test needs installed yaml package). After a TypeScript narrowing fix, all 18 applicable exact-head checks passed on 1e373977 (Prettier autofix skipped), including maker-contract and TypeScript; PR mergeable clean. Merge was not performed in this session (merge permission denied), so it awaits a reviewer merge. Partial scope, back to ready. Remaining: course length toward 4 min, painted art and cues, device evidence.

Reconciled (2026-12-02): kind_robots#6269 merged at e3690047 (2026-12-01T02:30Z); exact head 1e373977 has 18 success checks and one skipped. Tidecoat gate delivered: Gurgle waits on the Kelpglass harbour shelf and cannot carry her past the slalom, bell, wreck or vent Test. Partial scope, stays ready with no active claim. Remaining: course length toward the 4 min target, painted art and device acceptance. Production deployment unverified.

2026-12-03 PT: Conductor art/KELPGLASS-SHALLOWS.yaml queues three auto-submit Krea 2 subjects (glass-kelp texture, wreck hull planks, air-bell interior) for the paired runtime hooks in kind_robots#6464 (head 7d4caa67): kelp stalk cells and the wreck's own blocks fill with the painted textures, the bell interior draws behind its dry pocket, high contrast and missing art keep the code fills. No ArtJob IDs, review or delivery yet. Remaining: render review and delivery, course length toward 4 min, device evidence. Partial scope.

App commit e3a7a1391cac87e4f31941be0aeca2c84f5f1779; planned branch worker/save-the-plumber-t032-reef-84f2b. Expands Kelpglass from 250 to 790 columns with three reef passages, alternating current lanes, kelp gates and a drowned stone arcade. Existing bell, wreck, vents, Gear and Low Tide remain coordinate-stable. Shared real-input course route traverses all added gates; asserts minimum 90-second measured traversal as partial pacing improvement. CI pending. Three art jobs 80947/80948/80949 are DONE, awaiting actual review and delivery. No completion claimed.

KR #6486 merged d0a84962e527df1419e5da8c15d4b265a7fd81d3; exact head 82ac308e930f540a196e945a7b78fe12770da9b1 all 19 substantive checks successful, autofix skipped. Maker run 47255668278 reports 6542 ticks / 109.0 s real-input clear with Gear (previously 54.5 s), 74.2 s shelf-to-goal, 12.8 s Low Tide dry segment. Three reef passages now verified in gameplay. Partial scope; remaining pacing allocation, original art delivery and actual-art device evidence. Production unverified.

2026-12-04 PT roadmap/art sync: KELPGLASS-SHALLOWS renders 285239-285241 are DONE. The
code already points at tiles/kelpglass-* and props/kelpglass-air-bell, but those return
404 until they are reviewed and delivered.

2026-12-05 PT: Reviewed KELPGLASS-SHALLOWS originals at full size and at the 32px runtime tile scale: glass kelp 80947/285239, wreck planks 80948/285240 and air bell 80949/285241 all KEEP (verdicts in the ledger). kind_robots#6601 pins them as opt-in art-deliver keys (kelpglassKelp, kelpglassWreckPlanks, kelpglassAirBell) on the exact KELPGLASS_ART paths. Remaining: approved production art-deliver of those keys with live hash receipts, course pacing toward the 4 min target, device evidence. No media written; partial t-032.

Conductor commit 3694582d7aacecc69120153dff8e46ca2aa29256, branch worker/save-the-plumber-t032-kelp-delivery-x4q9. Adds approval-gated export path for the three reviewed KEEP Kelpglass cues (jobs 80947/80948/80949, images 285239/285240/285241) pinned in kind_robots KELPGLASS_DELIVERY_ART; read-only preflight on main, write only by manual dispatch with APPROVED_CURATED_ART_DELIVERY, independent live hash check. Reuses Gen-2 backdrop checks via a table parameter. Local live preflight: all three would-write with source SHA-256. No production write. Partial t-032: approved delivery, live receipts and device evidence remain.

Conductor #8476 merged faabb21edc4061859395e3124abb28df3171d1e5; all six exact-head workflows passed on 3694582d7aacecc69120153dff8e46ca2aa29256. Read-only preflight and approval-gated delivery workflow installed; actual installation, live hashes and actual-art device QA remain.

KR commit 30e34a8d24dccbd6d0c4130c39ae12472d73726d on planned worker/save-the-plumber-t032-devices-e39b71 adds Kelpglass trusted-main read-only original-art acceptance for existing KEEP 80947/285239, 80948/285240 and 80949/285241. Credential-free synthetic PR smoke, real cabinet at 390/768/1440, trace canvas patterns through actual visible fills and air-bell draw, stage-node fixture verified by source inspection. Scoped three-file diff inspected; CI and trusted-main original-byte receipt pending. No new renders or production writes. Partial t-032; approved installation and live hash receipts remain.

Kind Robots #6652 merged as 83b277195db53abed16bd84c1f6e50a0396d34f5; all 10 PR workflows passed on bfcc152f0c08b184084f9ea5f5cdff9ea0363b0b. Kelpglass browser and source contracts passed. Trusted-main original-byte and approved delivery/hash receipts remain.

Reconciled trusted-main run 47615688355 job 145975198658: originals 80947/285239, 80948/285240, 80949/285241 rendered at 390x844, 768x1024 and 1440x900. All steps passed; approved delivery/live hashes remain.

Pacing reconciliation against CONTROL 2026-12-02: maker run 47255668278 measured actual-input 109.0s including Gear, not a clean expert main-route time. Fits the short-course allocation provisionally; do not expand toward superseded uniform four-minute floor. Record clean expert time separately before closure.

KR ed689935f0e362705ec50cfee8910cf82c8da1bd adds a separate continuous real-input clean main-road replay from fresh course spawn, retaining air-bell and shelf checkpoints, vent and reef crossings, asserting no deaths, Gear or Pearl and reporting total ticks/seconds independently of the existing completionist route. No geometry or gameplay modifications. Scoped one-file diff inspected; runtime timing pending. Planned branch worker/save-the-plumber-t032-clean-route-6c81fe. Partial scope; approved original-art delivery/live hashes remain.

KR #6734 merged 44194e6d148ce1dadfb980ff33a9626ea665ab06 after all nine substantive final-head workflows passed. Maker run 47744644454 job 146383678031 clean actual-input main route 5981 ticks / 99.7s, zero deaths, no Gear or Pearl. Branch absence verified. Gameplay timing complete. Blocked solely on approved media installation and served hash receipts; do not repeat tests.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all three Kelpglass keepers: run 47949580693 succeeded, written and live SHA-256 verified. Last remaining scope met; done.
<!-- note:end t-032 -->

## t-036 — Gen-2 2-f: Barnacle Bulwark

<!-- note:begin t-036 -->
Canonical beat sheet: GEN2-WORLDS.md 2-f; new authored course, not a reused placeholder. 2-f Barnacle Bulwark (fortress, new, 5 min). Water levels rise and fall inside a sea fort. The Tidecoat helps but is optional. Mid: the powder room. Sub: a flooded magazine. Secret: the Gear is in a cell that opens only at low water. Wildwater, "Barnacle Bloom": barnacles sprout across the walls as handholds, giving a wall-climb section. Mid-boss Bosun Brine: plugs the arena drains so the water rises. His claws clack twice before he lunges. A thrown crate pops him out of a drain and the water rushes out with him. Test: a rising-water shaft escape. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.
kind_robots#6469 merged at c2e14afabaffe2f96f0bdd1f91f317f53eae32a8 after all 18 applicable exact-head checks passed on 6fa7a24c9cc747512e93f8bf5ddf96c873656d8f (Prettier autofix skipped; repair session added the 2-f completion-fixture line). Delivered the first authored Barnacle Bulwark at map node 2-f (previously unbuilt; it now gates 2-castle): new StageDef.fortTide floods and drains three tide basins on a 10 s cycle (dry runners cross at low water; the optional Tidecoat on the bastion lookout swims them any time), powder-room midpoint checkpoint, two keyed locks, a sealed flooded magazine via a yard pipe, the Golden Gear in a cell under the yard sill that floods at high tide, and Bosun Brine named in the arena with clack-then-lunge taunts (existing world-2 boss behaviour). Real-input regression verifyCabinetSavePlumberBulwark added to maker-contract. Partial scope, back to ready. Remaining: Bosun Brine drain-plug/crate-pop mechanic, Barnacle Bloom Wildwater and Pearl, rising-water shaft Test, course length, original art and device evidence. Production deployment unverified.

KR commit 48974f7bc1ac031ce6954a081f5cb16742d97f96 on worker/save-the-plumber-t036-bloom-f8c62d delivers Barnacle Bloom Wildwater: a dry bastion tap grows temporary climbable barnacle handholds, a high Wild Pearl, clean retract on Pearl/death and save whitelist. Existing Bulwark input regression extended for pre-tap, climb, collection, safe return, spent tap and reset. Three-file diff inspected; CI pending. Partial t-036; boss drain/crate mechanic, rising-water shaft, pacing, original art and device acceptance remain.

KR #6514 merged at a74f0ccd47a830c20a7bcb019530c9f1d9275ebb after 18 exact-head successes on d7bf18729cb2164278ddbd9836133bf887df794c and skipped autofix. Maker run 47331348443 logs confirm actual-input tap, climb, Pearl and safe return, with death reset and existing fort tide contracts passed. Partial scope: remaining boss drain/crate pop, rising-water shaft, pacing, original art and device acceptance. Production unverified.

KR commit fac8f3365b348ee0179502077c7cfb3e39f6fbc2 on worker/save-the-plumber-t036-bosun-d2b7c9 adds two-clack lunge, plugged drain with three rising water rows, dry crate supply and crate-only recovery damage, drain on hit, and fortress-not-world-boss progression distinction. Existing real-input fort replay extended through three crate hits and no-power clear. Scoped diff inspected; runtime CI pending. Partial: rising-water shaft, pacing, art and device acceptance remain. Predictive autopilot keeps existing boss path pending actual-input timing evidence.

KR #6520 merged at 42a440667373284abe468e46a489b31c6af4b609; exact head a7e82ecd961e93279437b88fb344254cdcb8e6ce had 18 successful checks and skipped autofix, including maker job 145076867443 with actual-input Bulwark contract green. Boss drain and crate fight delivered. Partial; shaft escape, pacing, original art and device acceptance remain. Production unverified.

KR commit b1b6e71a0e43593cb3b9bb6c0b396c6671bbac95 on worker/save-the-plumber-t036-shaft-85ba3e adds mandatory rising-water rope shaft before the arena: one-second warning, progressively flooding cells, dry climb opens gate and drains water, idle drowning and death reset. Existing actual-input fortress route now includes shaft ascent before Bosun; separate idle/reset regression. Three-file diff inspected; runtime CI pending. Partial task: course pacing and original-art/device acceptance remain. Autopilot does not exercise runtime shaft.

KR #6524 merged at 07f1f4d77580c1aa033c83dffcaa9abda87c89cd; 18 successful applicable exact-head checks on b1b6e71a0e43593cb3b9bb6c0b396c6671bbac95, one autofix skipped. Actual-input shaft ascent and drowning/reset covered. Partial: pacing, original art and actual-art device acceptance remain. Production deployment unverified.

KR 4a999d4fff69a545d039dc4bc118dd8df72cfb30 on worker/save-the-plumber-t036-fortress-b9e72f extends the fort from 200 to 1280 columns with six authored rampart wings, stepped floors, conveyors, two crouch corridors, moving decks, optional token shelves and an intermediate recovery checkpoint. Existing basins, Gear, powder room and magazine stay fixed; shaft and arena move east with their shared constants. Full real-input regression now requires every wing, both crawls, checkpoint, shaft and boss clear, no deaths, and records elapsed time. CI pending; no local runtime. Partial scope: pacing measurement, art and device acceptance remain.

KR #6582 merged 4db304be2141aee23d4732593eaab59ce6b4edd5; all 12 exact-head workflows and branch janitor passed on 4c4273f13801e2f80df6d5eb52ac1801acba85d5. Full input route 163.7s in maker contract run 47510671117, shaft and boss verified. Partial: authored pacing target, original painted art and actual-art device acceptance remain.

Conductor commit f8bdcbd4cb7c5101c490cdd9e5f24a139bc9ad0e adds four private auto-submit requests: sea fort interior, Barnacle Bloom handholds, Bosun Brine idle/tell. Kind Robots commit 1e0f60cbdf38c144cb0de1b3e76a6b6c0795c4ed integrates course-scoped interior and climb art with high-contrast and missing-art fallback, verifies existing boss-still paths. Planned paired worker/save-the-plumber-t036-art-f84b3c branch. Scoped diff inspected; runtime CI, rendered keeper review, delivery and actual-art device QA pending. Partial t-036, no production writes.

Conductor #8486 merged at 3fb7dda (squash of 90d65595a541e0043288d29bdd1453234f8a2986) after all 17 exact-head checks succeeded. Four private original Krea 2 requests (sea-fort interior, Barnacle Bloom holds, Bosun Brine idle and attack tell) are on main with auto_submit. Partial: ArtJob receipts, runtime binding of the four paths, pacing target and actual-art device acceptance remain.

2026-12-06 PT: All four BARNACLE-BULWARK originals are DONE and were reviewed at full size and with a simulated runtime white key: interior 81556/286967, Barnacle Bloom holds 81557/286968, Bosun Brine idle 81558/286969 and tell 81559/286970 are all KEEP, with verdicts in the ledger. kind_robots#6676 pins them as opt-in art-deliver keys (bulwarkInterior, bulwarkBarnacleHolds, bosunBrineIdle, bosunBrineTell) on the exact runtime paths. Remaining: approved production delivery with live hash receipts, the authored pacing target and actual-art device acceptance. No media written; partial t-036.

KR 4db4eb7d1e88580dd8b7923be5c64daa2e671ab9 adds a trusted-main read-only audit for four reviewed KEEP originals 81556/286967 through 81559/286970, plus cabinet checks for visible interior, keyed Barnacle Bloom and Bosun idle/tell art at phone, tablet and desktop widths. Credential-free PR smoke; scoped source reviewed, runtime CI pending. Planned branch worker/save-the-plumber-t036-devices-8e39afc2. Partial scope; approved production installation and live hash receipts remain. No production writes.

KR #6704 merged ffb6d07b1fcf589d1c3b489315b40a1770620c6d after all ten workflows and sixteen checks completed green or legitimately skipped. Credential-free Barnacle Bulwark device fixture and trusted-main read-only original audit delivered. Actual original-byte acceptance, approved delivery, hash receipts and pacing target remain. Return ready.

Trusted-main run 47709268254 job 146270887458 succeeded: all four pinned KEEP originals 81556/286967, 81557/286968, 81558/286969, 81559/286970 visibly drawn at 390x844, 768x1024 and 1440x900. Device acceptance is verified, not delivery. Partial: approved media installation/live hashes and pacing reconciliation remain.

CONTROL 2026-12-02 supersedes uniform five-minute expert floor; Moonpool is the long centerpiece and Drydock the four-minute finale. Barnacle Bulwark actual-input full fort route 163.7s with no deaths (maker run 47510671117), including all rampart wings and shaft/boss, fits medium 2–3min allocation. Do not pad to five minutes. Approved art delivery/live hashes remain.

Conductor c9dfbbcfb5863f4dd734449518dd641738dd38e9 adds four exact reviewed Bulwark media pins, shared non-mutating preflight, KEEP and explicit approval-gated manual delivery, and live hash verification tests. Matches existing KR #6676 pins and ledger. Planned branch worker/save-the-plumber-t036-media-9bf1d2; scoped diff inspected, CI and read-only preflight pending. No production writes or new art; actual approved installation and live receipts remain.

Conductor #8510 merged 75514ed0f12a3a1a43de1c735bd664d2d0c34d98 with all five substantive workflows green and branch absence verified. Trusted-main preflight 47728837020 job 146333260074 passed 10 tests, HTTP 200, exact four reviewed sources would-write with SHA-256 receipts. Gameplay, medium pacing and original-art device checks already complete. STOP duplicate development: remaining only scoped approved installation and served hash receipts. Blocked, not done; resume on delivery authorization/availability.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all four Bulwark keepers: run 47949583677 succeeded, written and live SHA-256 verified. Last remaining scope met; done.
<!-- note:end t-036 -->

## t-033 — Gen-2 2-3: Glassboat Boneyard

<!-- note:begin t-033 -->
Canonical beat sheet: GEN2-WORLDS.md 2-3; extend Gen-1 spine 2-2 without confusing it with node ID 2-3. 2-3 Glassboat Boneyard (level, Gen-1 2-2, 4.5 min). Combine throwing and riding driftwood with Gurgle. Glass gulls steal tokens and drop all of them when caught. Mid: inside a beached hull. Sub: hull rooms through doors, and a mast climb. Secret: the Gear is in the crow's nest, reached by riding a thrown driftwood log up a waterspout. Wildwater, "Ghost Fleet Sails": the wrecks refloat and sail across the screen in a ship-to-ship auto-scroll. Test: a raft ride under gull dive-bombs. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

kind_robots#6170 merged at c5f6f5ec after all 18 applicable exact-head checks passed on 7ba5993e (Prettier autofix skipped). Delivered the 2-3 Test: the last stretch of Glassboat Boneyard (Gen-1 stage 2-2, cols 274-339) is open water crossed on a drifting driftwood raft that waits moored until she boards, then drifts east to the far dock (0.9 px/tick, measured 1120 ticks / 18.7 s) while four glass gulls dive-bomb her; dives lead a rider on the drifting deck, stealing tokens (hearts once she has none) unless she jumps as each gull dives and stomps it. New StageDef.raftRide and drift platform (lashed logs, sea-glass sail, foaming wake); autopilot/demo hop fixed piers. Real-input regression verifyCabinetSavePlumberRaftRide (in the Save Plumber contract workflow) covers layout, mooring, cast-off and wake render, an undefended ride robbed and hit, a defended ride stomping all four gulls with no hits to the goal, stern-leap drowning with the raft re-moored on respawn, and autopilot piers; all 27 Save the Plumber suites passed locally and a headless canvas render showed 0 errors. Partial scope, back to ready. Remaining: driftwood throw/ride with Gurgle, beached-hull midpoint, hull rooms and mast-climb sub-area, crow's-nest waterspout Gear, Ghost Fleet Sails Wildwater and Pearl, course length toward 4.5 min, painted art and device evidence. Production deployment unverified.

kind_robots#6215 merged at e86f481c after all 17 applicable exact-head checks passed on f796607d (Prettier autofix skipped). Delivered the 2-3 sub-area: a hatch pipe just past the midpoint checkpoint (col 102) drops her onto the deck of a sealed beached hull (cols 50-96, rows 1-11) whose cargo hold, galley and mast well open into each other through doorways (token trail, shelf tokens). The mast's rope ladder climbs to a crow's nest (5 tokens and a water heart) above plain-jump reach. Real-input regression verifyCabinetSavePlumberHullRooms (in the Save Plumber contract workflow) covers entry, every room, the jump falling short, climbing up and down the mast, the exit and no token farming. Partial scope, back to ready. Remaining: driftwood throw/ride with Gurgle, the crow's-nest waterspout Gear (Gear not yet moved), Ghost Fleet Sails Wildwater and Pearl, course length toward 4.5 min, painted hull art and device evidence. Production deployment unverified.

kind_robots#6217 merged at b3fa1dbe after all 18 applicable exact-head checks passed on 38c83e51 (Prettier autofix skipped). Delivered the 2-3 secret: the Golden Gear moved from a plain-reach ledge (col 168) into a wreck's crow's nest over the lagoon (col 114 row 6, nest ledge cols 112-116 row 7). A driftwood log rests ashore (col 100). X lifts it, mounted or not, and X throws it. A log thrown into the waterspout (cols 108-110) bobs until she boards, then rises to row 8, holds 240 ticks and sinks. Thrown-elsewhere or dropped logs wash ashore, leaving no crate tile. New StageDef.waterspout and spout deck, with canvas log, plume, mast and nest. The plain-move Gears check now proves the Gear out of reach. Real-input regression verifyCabinetSavePlumberWaterspout (in the Save Plumber contract workflow) covers short jump, lift, wash-ashore, throw, wait, board, ride, nest Gear, sink, reset and autopilot. Gears, Interactions, Levels, Maker, MovementReplay, Preview and all other local Plumber suites passed, and a headless canvas render showed 0 errors. Partial scope, back to ready. Remaining: driftwood throw/ride combined with Gurgle, Ghost Fleet Sails Wildwater and Pearl, course length toward 4.5 min, painted hull/nest art and device evidence. Production deployment unverified.

App branch worker/save-the-plumber-t-033-gurgle-log-6f1a9c at 170fd3120bb6ada040558e3efd7945338339acb6 protects mounted deck support from water detection and removes repeatable log pickup score farming. Existing gameplay regressions now exercise the mounted throw, waterspout ride, nest Gear and saved companion, plus boarding the moving raft, staying aboard over three bob cycles and swimming after leaving it. Scoped diff inspected; CI pending. Partial t-033: Ghost Fleet Sails Wildwater, duration, painted art and device acceptance remain.

Verified kind_robots#6303 merged at c177eef532689a6dd983c5fe0921ec19791ec2bc, exact head 169aef0dccc5a79e0d459198f3664253cdcd629d. Mounted driftwood/raft route and anti-farming fix merged; 19 successful exact-head checks including prune, one skipped. Remaining Ghost Fleet Sails, course length, painted art and device evidence. Partial scope; production deployment unverified.

Verified kind_robots#6438 merged at 405c037edb4bd7ddfc8973c2a065dc0b18f737bf; exact head c4cc0d9c4df9d7843a156c47857318e46585c474 had 18 successful completed checks and one skipped. Delivered the 2-3 Wildwater "Ghost Fleet Sails": the Wild Tap in the crow's nest refloats four ghost ships that sail east in a ship-to-ship auto-scroll (camera rail), each sinking in turn; the flagship carries her under the Wild Pearl (col 190 row 1). Missing the fleet ends Wildwater unspent and re-armable; a fall from it is not a death. New real-input regression verifyCabinetSavePlumberGhostFleet in the Save Plumber contract workflow. Same PR raised the achievements suite pilot budget to 240 s because #6425's longer 1-1 (124.6 s) had turned it red on main. Partial scope, back to ready. Remaining: course length toward 4.5 min, painted hull/nest/fleet art and device evidence. Production deployment unverified.

Paired commits: Kind Robots 90a9fd6ffabc380946399e3c20ce9cd7ad4e681d, Conductor ecd4d35943d3e7a9fa36847682a9db90fb2adb2e; planned branch worker/save-the-plumber-t033-boneyard-art-84f2b. Adds three private original material requests for beached hull, crow's-nest wicker and spectral ship hull; runtime uses exact matching texture paths with existing geometry/high-contrast fallbacks. Tests assert path isolation and no unreviewed delivery keeper. Scoped diffs inspected; CI, render, review, delivery and device evidence pending. No new gameplay or completion claimed.

Recovered the stranded handoff 20261204T042200Z-plumber-boneyard-art-84f2b (its two
commits were on no branch and had no PR). kind_robots#6494 merged at
d3a81eba70eee140707ed27dc062c18b245c112c (exact head
743e710663425ef6e8a3172430760cc212af6469, a clean cherry-pick of 90a9fd6f: 18 success, 1
skipped): hull, crow's-nest and ghost-fleet texture hooks with code-fill fallbacks.
conductor#8410 merged at 65e7ed20f052d6ece6452c60fa7f3afa824d786b with art/GLASSBOAT-
BONEYARD.yaml (cherry-pick of ecd4d359; three auto-submit Krea 2 tiles, live contract
passes). No ArtJob IDs yet. Partial scope, back to ready. Remaining: render review and
delivery of the three textures, course length toward 4.5 min and device evidence.
Production deployment unverified.

KR 04c6f0197e772ae8cfb7000555c21288acdc6a93, planned branch worker/save-the-plumber-t033-wrecks-5e71b. Extends Glassboat Boneyard 357 to 1197 columns: two wreck decks with mirrored slope profiles, shelves and wind, central salvage yard belts, low beams and narrow water slips. Shifts final gull/raft and goal together; original hull, waterspout Gear and Ghost Fleet coordinates remain stable. Actual-input raft regression remains, adds full cold pilot timing assertion (minimum 120s) and shifted geometry. Scoped two-file diff checked, runtime CI and timing pending. Three textures 80990/285736, 80991/285737, 80992/285738 now DONE, review/delivery/device evidence outstanding. Partial scope, no completion claimed.

KR #6503 merged ba6e372b1976c9aaf97cfb2805a6b8ab47786213 at exact head f0d7a479befb66a0c82c79f587e94e2243f7e0e1, 17 substantive checks successful, autofix skipped. Four wreck/salvage/rigging sectors extend 357 to 1477 columns. Maker run 47314774427 reports 145.9s zero-death cold predictive clear; real-input raft finale separately verified. Meets revised medium 2-3 minute allocation. Remaining original-art review/delivery and actual-art device acceptance; production unverified. Partial scope, not done.

2026-12-04 PT roadmap/art sync: GLASSBOAT-BONEYARD renders 285736-285738 are DONE. The
code already points at tiles/boneyard-*, which returns 404 until they are reviewed and
delivered.

2026-12-05 PT (05:49) art review: fetched 285736-285738 and checked each as a 2x2 tile. Hull
planks 80990/285736 KEEP, pinned as opt-in delivery key boneyardHull in kind_robots#6599.
Nest wicker 285737 REDO (photoreal, hard wrap seam) and ghost hull 285738 REDO (square
glass tiles, not planks); redo requests boneyard-nest-wicker-redo and
boneyard-ghost-hull-redo queued in GLASSBOAT-BONEYARD.yaml. Remaining: render review of
the two redos, media delivery after deploy and actual-art device acceptance. Partial
scope; production unverified.

Conductor commit e7a9dece279800763186dbfb197f80d200d0b3cd, branch worker/save-the-plumber-t033-hull-delivery-k7q2. Adds read-only preflight and approval-gated export path for the one reviewed KEEP Boneyard hull tile (job 80990 / ArtImage 285736), pinned in kind_robots BONEYARD_DELIVERY_ART (#6599); shares Gen-2 backdrop checks (krea2 KEEP, exact identity, no overwrite, independent live hash). Nest wicker and ghost hull REDOs are not deliverable. 11 synthetic tests pass locally. No production write. CI pending; partial t-033.

Conductor #8477 merged 28e988fd37714e0f455b56e89036decff05dc9cc; all five exact-head workflows passed on e7a9dece279800763186dbfb197f80d200d0b3cd. Hull keeper delivery path installed; ledger now shows both replacement renders DONE (81362/286618 and 81363/286619), awaiting visual review. Delivery and actual-art device QA remain.

KR commit 0ad050b08d9474aaf8e1df45ac42f421dda4d73d planned worker/save-the-plumber-t033-devices-c41b7f adds read-only Boneyard cabinet artwork acceptance. Pinned KEEP hull 80990/285736 and candidate REDO replacements 81362/286618, 81363/286619, never the rejected originals. Traces visible hull and nest texture fills and ghost ship polygon fills at 390/768/1440, synthetic credential-free PR smoke and private originals on trusted main. Scoped three-file diff inspected; runtime CI pending. No keeper verdict for candidates, delivery, new render or production write. Partial t-033; actual original-byte device run, candidate visual review and approved installation/hash receipts remain.

Kind Robots #6661 merged as a313e02c8dd1a5e155631f8106f3d0f5377eb229 after all ten final-head workflows passed. Glassboat Boneyard device acceptance harness landed. Original-byte trusted-main evidence, candidate review and approved installation/hash receipts remain.

Reconciled trusted-main run 47626758255 job 146009877301: original hull KEEP 80990/285736 and replacement candidates 81362/286618, 81363/286619 drawn at all three cabinet sizes. Candidate visual review and approved delivery/live hashes remain.

STOP repeated development: 145.9s cold expert clear and original-byte device rendering are recorded. Remaining visual review of replacement candidates 81362/286618 and 81363/286619, then scoped delivery/live hashes. Private pixels unavailable to this connector session. Blocked, not done; resume on actual review/delivery availability, no duplicate renders or substitute checks.

2026-12-07 PT: Visual keeper review done. Nest wicker redo 81362/286618 and ghost hull redo 81363/286619 are KEEP, pinned to the original nest and ghost hull slots; delivery via the extended deliver_plumber_boneyard.py (now three tiles). Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed the hull planks tile directly through the pinned route (written, live hash 20021a96... matches). Nest and ghost hull redos install once kind_robots#6801 is merged and deployed (dispatch the Boneyard workflow with mode=deliver).

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: Boneyard run 47970110244 succeeded; hull, nest wicker and ghost hull written and live SHA-256 verified (all three paths HTTP 200). Gameplay, device and art scope complete; done.
<!-- note:end t-033 -->

## t-034 — Gen-2 2-h: The Lighthouse Hush

<!-- note:begin t-034 -->
Canonical beat sheet: GEN2-WORLDS.md 2-h; new authored course, not a reused placeholder. 2-h The Lighthouse Hush (Hush House, new, 4 min). Exit logic: rooms exist only while the beam lights them. Hitting the lens with Bottled Storm turns the beam and changes which rooms exist. Mid: the keeper's study. Sub: the spiral stair and the oil cellar. Secret (⇢ sky-1): on the beam's third turn, climb past the lamp onto the outside gallery. The Bypass Valve in the lens housing turns the beam into the first updraft spout. Wildwater, "Lamp Out": the house goes dark, only her scarf glows, and wallpaper shades show only as outlines. Test: a lens-timed staircase that exists for two seconds per turn. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App branch worker/save-the-plumber-t-034-lighthouse-b8e31f at 7d6fe0905870197eb881c8817f85a3276ee84dd5 authors playable 2-h Lighthouse Hush: four distinct rooms, keeper study midpoint, gust-rotated beam selects accessible door, unlit doors refuse entry, oil cellar hatch/ladder/Gear, Gurgle waits, map and save Gear registration. Real-input normal route regression added to existing overworld CI; rectangular geometry and scoped diff checked, runtime CI pending. Partial t-034: secret third-turn gallery/upspout, timed staircase, Lamp Out Wildwater, full duration and original art/device acceptance remain.

Verified kind_robots#6305 merged at 2c84cb4ced4bfa991250d46010168afd6ca91e71, exact head c1d59a42a007c5c85e85e6ed8093f69c15e4fefb. Lighthouse normal-route chambers merged; 18 successful exact-head checks, one skipped. Remaining third-turn secret, timed staircase, Lamp Out, duration and art/device acceptance. Partial scope; production deployment unverified.

App branch claude/youthful-faraday-4dp8xp at db4fabb34c6dc635b8ed4029e5a1b5d6bc407be0 delivers the 2-h third-turn secret: the Lantern Gallery's third storm-lens turn unseals a roof hatch (rungs at col 92 continue through row 7), she climbs past the lamp onto a railed outside gallery with a two-token trail, and pressing down at the Bypass Valve (col 85) takes the secret exit; 2-h joins SECRET_EXITS_READY so the existing 2-h => sky-1 map path opens. Real-input regression covers sealed hatch, two-turn refusal, third-turn opening, climb, roof tokens, deliberate secret clear and zero deaths. Locally Overworld, Collection, Levels, Gears and Maker suites pass. Partial t-034: timed lens staircase, Lamp Out Wildwater, duration and art/device acceptance remain. Runtime CI pending.

kind_robots#6320 merged at 5f3911d1dcde75b2d6c3d08544b07390ef06b418 after all 18 applicable exact-head checks passed on db4fabb34c6dc635b8ed4029e5a1b5d6bc407be0 (Prettier autofix skipped). Delivered the 2-h third-turn secret: the Lantern Gallery's third storm-lens turn unseals the roof hatch, the rungs climb past the lamp to a railed outside gallery, and the Bypass Valve takes the secret exit; 2-h is in SECRET_EXITS_READY, so the 2-h => sky-1 path opens. Real-input regression covers sealed hatch, two-turn refusal, opening, climb, roof tokens and deliberate secret clear. Partial scope, back to ready. Remaining: lens-timed two-second staircase Test, Lamp Out Wildwater/Pearl, duration, original art and device evidence. Stray branch worker/save-the-plumber-t-034-secret-k4q8 (same commit) could not be deleted through the proxy. Production deployment unverified.

App branch worker/save-the-plumber-t-034-stair-39adf1 at 80e4177f7fc78e6f84da897b5931c778732d19a7 implements Lantern Gallery's normal exit via two solid-light steps refreshed by each storm lens turn for 120 ticks. Elevated door cannot be used from the floor, only while lit; steps expire and reset on room travel/reload, roof secret remains independent. Adds visible countdown and real-input expiry/retry/two-hop normal exit regression. Scoped three-file diff inspected; runtime CI pending. Partial t-034: Lamp Out Wildwater, oil cellar acceptance, duration, original art and device evidence remain.

Reconciled merged kind_robots#6353 at d4d08682378d94c7da6273237a21ea2d3202b341; exact head ab0fd74dc2629a177caaa455f71d59ab71a2f8de reported 19 successful completed checks and one skipped Prettier autofix. Partial authored course scope, not full duration/art/device acceptance. Production unverified.

App commit 07e89a31c634a06167d94d7522b080cff16819b9, planned branch worker/save-the-plumber-t-034-lampout-a91f3c. Implements Lamp Out Wildwater in the oil cellar, scarf-centered darkness, outline-only moving wallpaper shades, ladder-accessible Pearl and save whitelist. Existing normal and secret lighthouse exits preserved. Added actual-input oil-cellar entry, tap, shade motion, ladder climb, Pearl, restoration and return regression. Static route geometry and scoped diff inspected; runtime CI pending. Remaining duration, original art and device acceptance stay open.

Verified kind_robots#6391 merged at 56a0bebfc53f63e163a9691b069819fd8bc769d2; 19 successful exact-head checks on a69b4117fa3f75c6f49fae06010ce3af82c74275, one skipped. Lamp Out shipped; remaining duration, art/device acceptance. Production unverified.

KR 8a44baf0388bef987780d54e3b6df5144e2ffc2c, planned branch worker/save-the-plumber-t034-lighthouse-6fa1. Expands Lighthouse Hush 120 to 800 columns, inserts Fresnel Workshop eastbound and Stormwatch Passage westbound wings with mandatory furniture hops and optional different-height token shelves. Preserves the four original rooms, cellar, Lamp Out, timed staircase and third-turn secret coordinates; updates hatch/stair room indices. Actual-input normal and secret routes now use width-aware doors and obstacle traversal, report scripted duration and assert meaningful wing traversal. Scoped two-file diff inspected; CI/timing pending. Partial t-034; original art and actual-art device acceptance remain.

KR #6502 merged as f4188e0c2e46bb94788ccd849a0b1aa1f534d92d after all 12 applicable exact-head workflows passed on 2c7445e0bf31b217e7a18c6a1388d180a520e0c3, including maker gameplay and Chromium cabinet coverage. Expanded lens galleries and width-aware normal and secret input routes landed. Partial t-034 remains ready for original art and actual-art device acceptance; deployment unverified.

Original Lighthouse Hush art pass: Conductor commit 5c3bc9523dd7f3c9a9a09ec1fd3034864a87d789 adds private auto-submit Krea 2 request for painted lighthouse interior and Fresnel lens, runtime paths props/lighthouse-hush-interior.webp and props/lighthouse-fresnel-lens.webp. Kind Robots commit b14c1e9748c88e7d3abc529bc2f1cca8f1741b10 adds course-scoped backdrop and keyed lens hooks, preserving live beam, darkness, high contrast and missing-art fallback; tests verify paths and scope. Planned paired branch worker/save-the-plumber-t034-art-c7e19b. Scoped diff inspected; CI, render, keeper review, delivery and actual-art device QA pending. Partial task only, no production writes.

Conductor #8484 merged ef9faa526f261931589aa031644ec35299ade82b after 17 green checks; original ArtJobs 81552 and 81553 now PENDING. KR #6631 merged e408a5a96ee596a437f6db532c9491f00c37e501 via another worker; exact head 40a18d45545dc7a6f98f858dfa867b99ac08ca0b passed maker gameplay, TypeScript, viewport and contract tests, but shared Arcade Cabinet Browser Contracts run 47597462814 failed Hedgehog Crossing special crossing 13. Branch janitor passed. Do not claim all CI green or course complete. Remaining art renders, keeper review, delivered art/device verification and shared cabinet retest. No production writes.

KR commit 9d5e2b3bf4f1ad51fe516a39dd9245991014e987 planned worker/save-the-plumber-t034-devices-b712d9 adds read-only Lighthouse original-art cabinet acceptance. Fetches existing DONE candidates 81552/286963 and 81553/286964 only; traces direct backdrop and keyed Fresnel lens visible canvas draws at 390/768/1440. Credential-free synthetic PR smoke and trusted-main originals; scoped three-file diff inspected, runtime CI pending. No keeper verdict, new renders or production writes. Partial t-034; visual review and approved delivery/live hash receipts remain.

KR #6705 merged 694a6f2731951bb55efa6908d4f039e5b63cd42d; all ten final-head workflows passed on e25a6f781a0ace5f777a5f05cad60f0c2520c581. Branch absence verified. Trusted-main original-art run 47711130006 job 146276795640 success: exact candidates 81552/286963 (1344x768) and 81553/286964 (512x512) visibly drawn at 390x844, 768x1024, 1440x900. Partial: visual keeper verdict and approved delivery/live hashes remain.

Maker run 47634849471 job 146035660704 measured Lighthouse Hush scripted clear with cellar 99.4s, wings 64.7s. This supports the short-course allocation; no human timing claimed.

STOP repeated development: scripted clear 99.4s and original-byte device rendering already recorded. Remaining actual visual review of 81552/286963 and 81553/286964, then scoped delivery/live hashes. Private pixels unavailable to this connector session. Blocked, not done; resume on actual review/delivery availability.

2026-12-07 PT: Visual keeper review done. Interior 81552/286963 and Fresnel lens 81553/286964 are KEEP; delivery via new deliver_plumber_world2_finish.py. Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) Lighthouse keepers install once kind_robots#6801 is merged and deployed (dispatch the World 2 Lighthouse, Moonpool and Drydock workflow with mode=deliver); approval already recorded.

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: World 2 finish run 47970114134 succeeded; Lighthouse interior and Fresnel lens written and live SHA-256 verified. Gameplay, device and art scope complete; done.
<!-- note:end t-034 -->

## t-035 — Gen-2 2-4: Moonpool Locks

<!-- note:begin t-035 -->
Canonical beat sheet: GEN2-WORLDS.md 2-4; extend Gen-1 spine 2-3 without confusing it with node ID 2-4. 2-4 Moonpool Locks (level, Gen-1 2-3, 5 min). Subvert the canal gates: filling a lock lowers the water above her, and she climbs by draining. Mid: the lock-keeper's hut. Sub: three lock chambers, each a room with its own water level. Secret: the Gear is in a flooded lock that only the right order of valves drains. Wildwater, "Moonpool Inversion": water and air swap places, so the water hangs as a ceiling band and she swims in the "sky". Test: the three-lock sequence against a tide timer, with minnows. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

App commit c9c440ef1760ae4bc5778371e2e79e9287447b08, planned branch worker/save-the-plumber-t-035-locks-1c7a92. Adds two sealed optional pipe chambers with different water depths, Tidecoat and far-bank token rewards. Existing scale-plate lock, checkpoint and Golden Gear preserved. Added actual-input chamber entry, crossing, return and pickup-isolation regression. Static grid/door pairing/enclosure checks passed; runtime CI pending. Partial scope: valve inversion, Gear puzzle, Wildwater/Pearl, three-lock timer, duration, art and device acceptance remain.

Verified kind_robots#6381 merged at f511028a6eb2d3bd9bd848e4489ad6be95bf4650; exact head af0cc1053fce3204cd5273c6e59016913cd18b60 has 18 successful checks including branch prune and one skipped Prettier autofix. Authored chamber scope shipped; remaining original beats, duration and art/device acceptance stay open. Production unverified.

App commit 04d2b7dbc33c3a563f0457df4a477319f70fd373, planned branch worker/save-the-plumber-t-035-inversion-f83b12. Adds Moonpool Inversion Wildwater in the deep lock: Tidecoat-only tap swaps 36 basin water cells with 36 ceiling air cells, swim-up Pearl, underside waterline cue, and restoration on clear/death. Actual-input swimming, return, no repeat and save whitelist regression plus reset check; static geometry verified. Runtime CI pending. Remaining ordered-valve Gear, lock timer, duration, art and device acceptance stay open.

Verified kind_robots#6395 merged at 00660078c64ae4ff16f718f51b96c129a7222714; 19 successful exact-head checks on 25969c78cc2de84145d632a82feaae8ff25d28dd, one skipped. Moonpool Inversion shipped; remaining ordered valve Gear, lock timer, duration, art/device acceptance. Production unverified.

kind_robots#6421 merged at 085e255c4b270030a432f1be0aa763ca3eaca9ca; exact head d26cf5a260381df12950971a47b35c5df22a4ee3 has 18 successful checks and one skipped. Delivered the ordered-valve Gear secret: the 2-3 Golden Gear moved into a sealed flooded valve lock on the high road (cols 118-131); three moon-marked wheels on a one-way walkway must be turned crescent, half, full (wrong wheel resets all); the lock drains row by row and its gate opens. Plain-move Gears check proves it out of reach; real-input regression verifyCabinetSavePlumberValveLock added to maker-contract. Partial scope: three-lock tide-timer Test, duration, painted art and device evidence remain. Production unverified.

kind_robots#6463 (branch worker/save-the-plumber-t-035-tidelocks-k3v9, head
0eef5a7d64a18bdcde0c4e9e5271b8238a32ea1e) delivers the 2-4 Test: Moonpool Locks' final
stretch is a climbing flight of three tide locks, each lock pool with a leaping
clockwork minnow and a checkpoint before it. Crossing col 315 starts an 11 s tide clock
(HUD TIDE/LOCKS, rising tide band); each wheel opens only its own water-sheet gate; at
zero the tide sweeps her away and the flight reseals. Gates are runtime-only for player
runs, so static gear checks and autopilot see an open flight (autopilot 2-3 clear, 0
deaths). Real-input regression verifyCabinetSavePlumberTideLocks (clean run 260/660
ticks) added to maker-contract. All 18 exact-head checks green, one skipped autofix;
mergeable clean. Merge was refused by this session's permission classifier, so the PR is
open and awaiting merge. Pre-existing on main: verifySavePlumberLevels autopilot fails
on 1-3 (not in CI). Remaining after merge: measured human first-clear duration, painted
art, device evidence. Production unverified.

kind_robots#6463 merged at 03d0676671e467f09343c238f5308169bdad9405 after all 18
applicable exact-head checks passed on 0eef5a7d64a18bdcde0c4e9e5271b8238a32ea1e
(Prettier autofix skipped). Delivered the three-lock tide-timer Test with minnows.
Partial scope, back to ready. Remaining: measured human first-clear duration, painted
art and device evidence. Production deployment unverified.

KR ee3be3476ec1445252522dbe21a327ec6d0605b2, planned branch worker/save-the-plumber-t035-moonpool-9b71e. Extends 365 to 2765 columns via ten canal galleries with staggered stairs, crawlways, counterweight platforms, cargo belts and checkpoints. Original three pipe chambers, valve Gear and Inversion Pearl remain coordinate-stable; final tide-lock coordinates remap, original eleven-second timer retained. Existing real-input tide flight regression remapped, added cold predictive end-to-end timing minimum 240 seconds as step toward approximately five-minute centerpiece. Two-file scoped diff inspected, runtime CI/timing pending. Partial scope; original art and actual-art devices remain.

KR #6509 merged at 90adf8085ee640b57a69b3d9fd0e3f1cc632c0b8; exact head 84a3f6ae1724ca13939832af21688e44016cece8 has 18 successful checks and skipped autofix, including branch prune. Maker run 47321976035 measured 272.9s zero-death predictive expert clear and actual-input tide-lock flight 260/660 ticks. Revised long centerpiece pacing met. Remaining painted art, delivery, first-visit evidence and actual-art device acceptance; partial scope only. Production unverified.

Conductor commit 97be62f0e5f6b20412db8beebfb99eb2349148b8 adds private auto-submit Moonpool masonry and valve-wheel requests. Kind Robots commit 6d6332a20ef8643cabed81ce94eaedf2b6855d17 integrates course-scoped masonry and wheel art while preserving solid geometry, water, moon plates, numbered tide locks, state and contrast fallbacks; adds path tests. Planned paired worker/save-the-plumber-t035-art-3af91d branch. Scoped diff verified; CI, actual renders, keeper review, delivery and device QA pending. Partial task, no production write.

Reviewer merged silasfelinus/kind_robots#6635 (squash d8190e42) after all latest-head checks passed: Moonpool masonry tile pattern and keyed valve-wheel hooks with null fallbacks plus path contract assertions. Partial scope; returned ready. Remaining: render and deliver the matching artwork, then device acceptance.

KR 4297fdf3b3de8ff477a918e37a6c9ffec6fff562 adds credential-free PR smoke and trusted-main read-only cabinet verification of DONE Moonpool candidates 81554/286965 and 81555/286966, tracing masonry pattern and keyed valve wheels in both the ordered puzzle and timed tide-lock contexts at 390/768/1440. Scoped diff inspected; runtime CI pending. Planned branch worker/save-the-plumber-t035-devices-a970dc41. No keeper verdict or production writes; partial scope.

KR #6712 merged de6808693a310e886554ee8e96ec34cc142bf11b after ten successful workflows and sixteen completed checks. Synthetic device smoke and trusted-main read-only original art verification delivered. Actual original-byte audit, keeper review and approved delivery remain. Return ready.

Trusted-main run 47719513094 job 146303635403 success: actual candidates 81554/286965 and 81555/286966 (512x512 each), visible original masonry plus both ordered and timed valve wheels at 390x844, 768x1024, 1440x900. No production delivery or keeper verdict. Remaining keeper review, approved delivery/live hashes and continuous first-visit proof.

KR 041c0ea3892746ef6585313376c72c0520cc710d adds continuous player-physics route from normal spawn to final checkpoint and three live timed gates, using the existing pilot solely for input generation and existing wheel sequence without position fixtures. Asserts clear, no deaths and all gates opened before timeout, reports elapsed seconds. Scoped one-file diff verified; runtime CI pending. Planned branch worker/save-the-plumber-t035-first-visit-4d8a9c. Partial scope; art review/delivery remains blocked, do not add substitute art checks.

KR #6735 merged e65b32d68b11b6754d5a89e478aa3efe854fe466 after all nine substantive final-head workflows passed. Maker run 47746151382 job 146388318003 continuous actual-input clear 283s, zero deaths, 267 tide ticks, all three gates opened; expert pilot 272.9s. Branch absence verified. Gameplay timing complete. Blocked on actual keeper review of 81554/286965 and 81555/286966 plus approved installation/live hashes; no more substitute verification.

2026-12-07 PT: Visual keeper review done. Masonry 81554/286965 and valve wheel 81555/286966 are KEEP; delivery via new deliver_plumber_world2_finish.py. Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) Moonpool keepers install once kind_robots#6801 is merged and deployed (same World 2 finish workflow); approval already recorded.

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: World 2 finish run 47970114134 succeeded; Moonpool masonry and valve wheel written and live SHA-256 verified. Gameplay, device and art scope complete; done.
<!-- note:end t-035 -->

## t-037 — Gen-2 2-castle: Tidal Drydock

<!-- note:begin t-037 -->
Canonical beat sheet: GEN2-WORLDS.md 2-castle; extend Gen-1 spine 2-4 without confusing it with node ID 2-castle. 2-castle Tidal Drydock (castle, Gen-1 2-4, 6 min). Board the dry-docked ship. Mid: the gangway. Secret: the Gear is under the keel. Wildwater, "Hull Roll": the ship rolls over, and she runs along the keel while the deck becomes the ceiling. Boss Captain Barnaclejack: his anchor glows before it swings, and the tide always pulls the same way. In phase two the tide tilts the whole arena. In phase three the dock floods. Gurgle waits outside, but the Tidecoat shines here. Test: the boss. Complete every authored beat, checkpoint, room, Gear, Wildwater/Pearl, and listed exits; actual-input replays for clear, secrets, respawn, return, and shared-moveset reachability. Record measured first-clear time, original art/cues and device evidence; no human verdict required. Small scoped PRs are expected; return to ready after partial delivery. Audit existing code and art before adding or requeueing anything.

KR commit 45ae83cf3fc5dc3b50132134fc9e66971f389a0a on worker/save-the-plumber-t037-keel-7d9ae1 moves the Golden Gear from the upper ledge to a sealed under-keel pipe room near the existing gangway checkpoint, with two cargo tokens and paired return. Gurgle waits outside the castle when traveling with Pip. Adds dedicated real-input secret replay from checkpoint fixture, token repeat protection, companion waiting/death regression, and CI wiring. Static geometry and three-file diff inspected; runtime CI pending. Partial task; authored Hull Roll, full castle boss phases, pacing, original art and device acceptance remain.

KR #6518 merged at 1f55964178b24e647e5824ecf63d5a9ffc0607d9; exact head 45ae83cf3fc5dc3b50132134fc9e66971f389a0a had 18 successful checks including branch prune and skipped autofix. Maker job 145052563036 confirms under-keel pipe, Gear, return and Gurgle wait. Partial; Hull Roll, full boss phases, pacing, original art and device acceptance remain. Production unverified.

KR 746d8b29653cf062648b17a09441201cfd685904 adds a sealed pipe-linked Drydock Hull Roll chamber below the raised deck, reverse gravity and upside-down heroine rendering, ceiling-walk Pearl, restoration and safe exit. Existing keel Gear room retained. Extends real-input Drydock regression for paired rooms, activation, upside-down traversal, Pearl save whitelist and return. Three-file diff inspected; CI pending. Partial task: full captain boss phases, pacing, art and actual-art device acceptance remain.

KR #6570 merged 1b523864512e6bf8b5576c29233c0f359f8a3dd1; thirteen exact-head workflows passed. Hull Roll chamber and real-input regression shipped; full boss phases, pacing, original art and device acceptance remain.

KR c253c88f6896403af7478988f7e7cd508488f339 implements Captain Barnaclejack's fixed-home anchor warning, raised ramp deck and westward drift in phase two, flooded eastern arena and renewable Tidecoat on the dry shelf in phase three, draining on victory. Actual-input wrench and recovery phase regression uses positional fixtures; not a continuous first-clear replay. Existing Hull Roll and Gear regressions retained. CI pending; remaining pacing, original art and actual-art device acceptance.

KR #6581 merged e03f277b5da1c8282d9905b3fb0953712a54b7f5; all 13 exact-head workflows passed on 6aa804b0f1becba61ef05b29deb099890fd0ef6e. Maker job 145650972082 confirms anchor, tilted deck, flood, Hull Roll and under-keel Gear regressions. Partial: continuous first-clear timing, painted art and actual-art device evidence remain. No production deployment verified.

Kind Robots commit 682a3f7b449156c8b49f0943def8dc2db3a9beaf, planned worker/save-the-plumber-t037-decks-8f2ad917, extends Tidal Drydock by eight shipyard decks with different floor profiles, hoists, belts, two crawlways and two recovery checkpoints. Existing under-keel Gear and Hull Roll rooms stay fixed; captain arena coordinates are remapped. Adds actual-input deck traversal and cold predictive full-route timing assertions, retaining three-phase boss tests. Scoped three-file diff inspected; runtime CI pending. Partial t-037: continuous actual-input first clear and original art/device acceptance remain. No production writes.

KR #6620 merged b00130fc97853fcfee11460ddb7996063d0d9d28; all exact-head workflows and applicable checks passed. Eight-deck approach and input replay merged; continuous first-clear, original art and device acceptance remain.

Conductor commit e3075393fb3335b6766f64e0ce3815fc451e7f0f requests hull timber texture and Hull Roll cabin interior. Existing stage and Captain Barnaclejack jobs 38624, 38661, 38662, 38961 are already marked done in art-prompts; do not regenerate. KR commit c77592aa0317f12c31784f3e02dc57347c7ac2d1 scopes hull texture to the two secret rooms and rotates the cabin backdrop with actual gravity reversal, preserves fallback and high contrast, tests exact room bounds and art paths. Planned paired worker/save-the-plumber-t037-art-a1c7e9 branch. Scoped diff inspected; runtime CI, render review/delivery, actual-art device QA and continuous first-clear replay remain. Partial t-037, no production write.

Kind Robots #6657 merged as 41fb0d670ca7cdc8bcab81f41e922756c825fe33 after the final-head PR workflows passed. The Drydock artwork hooks preserve Moonpool and Lighthouse integrations. Original art delivery, device acceptance and continuous first-clear replay remain.

KR commit 507e99c7776898c7880316bcd0d5d79bdc9ddeab planned worker/save-the-plumber-t037-first-visit-e512a7 adds continuous real-input first-visit Drydock replay from normal campaign spawn with traveling Gurgle. Autopilot and demo disabled; predictive input generation on the approach and phase-aware captain controller feed ordinary input frames without teleportation, immunity or direct boss damage. Asserts clear, all four phase values, Tidecoat acquired during flood and final checkpoint. Reports ticks, deaths, furthest/final coordinates and phase evidence. Existing local fixture tests preserved. Scoped one-file diff inspected; runtime CI pending, no measured continuous result yet. Partial t-037; original artwork review, delivery and device evidence remain.

Kind Robots #6670 merged as 0e559967230b61a18bcff79e12135eec73f664a0 after all nine final-head workflows passed. Continuous Tidal Drydock campaign replay is covered by the green contract suite. Original-art keeper review, installation and device acceptance remain.

KR cd026470c27ef2f3ae7ba45f9a42a0836469deab adds credential-free PR smoke and trusted-main read-only cabinet verification of DONE Drydock candidates 81594/286971 and 81595/286972, tracing visible hull timber pattern and cabin backdrop upright and inverted during Hull Roll at 390/768/1440. Scoped diff inspected; runtime CI pending. Planned branch worker/save-the-plumber-t037-devices-c718f09a. No keeper verdict or production writes; partial scope.

KR #6721 merged f9b237cf99e2b34e1040dd5f225431d8a76df712 after all ten final-head workflows passed on 3c631ec3cffca15dd27c9ab6191d3c5e45ca2e5d; branch absence verified. Trusted-main run 47723652095 job 146316829412 success: original candidates 81594/286971 (512x512) and 81595/286972 (768x768) visibly drawn upright and inverted at all three cabinet sizes. Maker run 47634849471 job 146035660704 independently confirms continuous actual-input first visit 243.8s, zero deaths, all four phases, Tidecoat during flood, clear; expert pilot 246s, meets revised four-minute finale. Partial: keeper review and approved delivery/live hashes remain.

STOP repeated development: continuous 243.8s zero-death clear with all four boss phases and original-byte upright/inverted device rendering verified. Remaining actual visual review of 81594/286971 and 81595/286972, then scoped delivery/live hashes. Private pixels unavailable to this connector session. Blocked, not done; resume when actual review/delivery is available.

2026-12-07 PT: Visual keeper review done. Hull timbers 81594/286971 and Hull Roll interior 81595/286972 (checked upright and rotated 180 degrees) are KEEP; delivery via new deliver_plumber_world2_finish.py. Fetched with the session KR token and reviewed at full size, as 2x2 wraps and 32px repeats for tiles, and keyed over a dark field for magenta props. KR branch claude/pensive-edison-hicxk8 (957fd288) pins them on the runtime paths the course already loads; Conductor ledgers record the verdicts. Remaining only: owner-approved installation and served hash receipts. No production write.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) Drydock keepers install once kind_robots#6801 is merged and deployed (same World 2 finish workflow); approval already recorded.

2026-12-08 PT: Approved delivery (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) after kind_robots#6801 deployed: World 2 finish run 47970114134 succeeded; Drydock hull timbers and Hull Roll interior written and live SHA-256 verified. Gameplay, device and art scope complete; done.
<!-- note:end t-037 -->

## t-106 — Gen-2 Tideglass Marina: connected saved-adventure gameplay replay

<!-- note:begin t-106 -->
Extract the existing full-world gameplay replay requirement from t-038; no new scope. All seven World 2 courses have merged gameplay and measured course-level evidence; their remaining blockers are artwork review/delivery. There is no connected World 2 actual-input adventure comparable to the existing World 1 replay in verifySavePlumberOverworld.test.ts. Reuse the proven course input routes as callable drivers; begin from a legitimate World 1-completed save at Harbour Steps, walk the real connected map, earn every normal exit in order, verify each newly unlocked path and persisted progress, visit Chandler's Shop if useful without requiring it, clear Bosun Brine and Captain Barnaclejack, and walk the real warp to World 3. Verify normal route requires no secret or optional shop, reload/revisit retains progress, and measure elapsed gameplay per course and total. Do not invoke clear internals, teleport, inject completion flags during the replay, or repeat isolated course QA. This is a gameplay-only acceptance slice: existing art/fallbacks suffice. Preserve t-031 through t-037 and t-038 requirements; no art generation, delivery, publication or duplicate device audits. Final acceptance still depends on all course art receipts and the delivered-build check in t-038.

KR e8ab2399f945fb3ea8e8bb9eb3d3940821bc62c7 extracts existing Kelpglass, Moonpool and Drydock input-only routes into importable functions shared with their existing regression suites, preserving the fixture-free campaign path and explicit workflow path triggers. Scoped diff inspected; CI pending. Planned branch worker/save-the-plumber-t106-route-drivers-a9e5c2. Partial scope: connected map replay and remaining routes still required, return ready after merge, do not close t-106.

KR #6779 merged 85330efdc2306d2328e7698f46bcf64923ec4d1b after all nine substantive final-head workflows passed; branch janitor succeeded and branch absence checked. Shared Kelpglass, Moonpool and Drydock input drivers are merged. Partial only: connected saved-adventure replay remains; do not open additional roadmap fragments or repeat isolated course checks.

KR 70c33d984b032c43028613115d33891240101ded connects all seven normal-route courses from a World 1-completed save via actual map inputs, actual-input course drivers, earned boss clears, save reloads and World 3 warp. Extracts existing Lighthouse and Bulwark drivers, adds dedicated Maker CI step. No stage-clear injection or teleport in integrated replay. Runtime acceptance is unverified; fix actual replay failures before closing. Planned branch worker/save-the-plumber-t106-connected-87cf25. No roadmap expansion or art delivery.

KR #6794 merged 09be7e9be65dd1c2916c978b224a78f444ec082b at 22:21:58Z before Maker run 47931416565 job 147020928692 failed at 22:23:01Z. Connected replay failed 2-3 at col 1394, exactly raftRide.from (274 + BONEYARD_WRECK_LENGTH 1120). Generic predictive pilot cannot wait aboard moving raft; cold autopilot substitutes fixed piers. Reuse the real-input raft crossing controls in verifyCabinetSavePlumberRaftRide.test.ts for the connected live run, entering naturally from the approach, keeping actual moving raft and enemies, no teleport, fixture, or clear injection. Do not close until connected Maker workflow passes. Auto-merge allowed an unverified gameplay workflow; required protection endpoint returned 403, do not enable on repair until all relevant checks pass. No art delivery performed.

2026-12-07 PT: KR silasfelinus/kind_robots#6801 commit ddb57f0c adds savePlumberBoneyardRoute.ts: the live pilot plays to the west dock, then real raft controls board, stomp each diving gull, ride to the far dock and walk to the goal (no teleport, fixture or clear injection). It also stops Moonpool walkTo once play ends (the next failure, 2-4 col 3). Local connected replay passes: 2-1 127.6s, 2-2 99.2s, 2-3 158.7s, 2-h 90.5s, 2-4 274.1s, 2-f 163.6s, 2-castle 243.2s; total 1156.7s, zero deaths, reload after each course, World 3 warp. Close only after the Maker contract workflow passes on the PR head and it merges.

2026-12-08 PT: kind_robots#6801 merged (d7e5c4af) after the Maker contract workflow passed on head ddb57f0c: connected World 2 saved-adventure replay from a World 1-complete save, real map input and actual-input course drivers, all seven normal-route courses cleared (2-1 127.6s, 2-2 99.2s, 2-3 158.7s, 2-h 90.5s, 2-4 274.1s, 2-f 163.6s, 2-castle 243.2s; 1156.7s total), zero deaths, reload after each course, World 3 warp. Done.
<!-- note:end t-106 -->

## t-038 — Gen-2 Tideglass Marina: world integration and acceptance

<!-- note:begin t-038 -->
Verify every Tideglass Marina course task and the full connected map; verify the completed Chandler's Shop implementation from t-105, rewards and post-boss NPC behavior; verify all authored paths, persistent clears, collectibles and revisits, map art, motion, secret routes and world travel. Verify normal route without secret/chapel dependency, all alternate exits, mid-boss and castle outcome, next-world warp, interlude and world-completion recognition. Verify the integrated real-input replay and full-world timing from t-106 against the final delivered build; record phone/tablet/desktop captures and art delivery receipts; no human approval gate.
2026-12-08 PT acceptance against production builds aca69e16 and 82f07c88 (both include kind_robots#6801 d7e5c4af). Art receipts: all 33 approved World 2 and Gen-2 sky/vista images (art/approvals/2026-12-07-world2-and-gen2-backdrops.json) delivered and live SHA-256 verified; runs 47949577040, 47949580693, 47949583677, 47949586856, 47970110244, 47970114134. Device captures (Playwright, live kindrobots.org, seeded device save on each node, real keyboard map entry): desktop 1440x900, phone 390x844 and tablet 768x1024 each enter all seven courses (2-1 Wharves, 2-2 Kelpglass, 2-3 Boneyard, 2-h Lighthouse, 2-4 Moonpool, 2-f Bulwark, 2-castle Drydock), painted Tideglass Marina map and course art; every Save the Plumber art request HTTP 200 except the expected anim/bosun-brine-attack.webp 404 probe (Bosun Brine's ledger commissions idle/tell stills only, both live and used as the fallback); zero page errors apart from one chunk fetch during the mid-run redeploy (chunk now 200). Gameplay: t-106 connected real-input replay passed in CI (1156.7s, zero deaths, World 3 warp). Local sim on main: Bulwark mid-boss clears straight to the map (clear>map, no world-clear scene); Drydock castle plays the world-clear scene (clear>victory>map), reveals w3-start, worldCompletion(2) 7/7 stages, shopkeeper turns Chandler to Captain Barnaclejack, the real walk reaches World 3 (w3-start), and a cleared 2-1 replays from the World 3 save. Suites: 53 of 56 Save the Plumber tests passed locally, including Inventory (Chandler's Shop, t-105) and the World 2 replay; Overworld (secret exits incl. Lighthouse roof to sky-1, save round trips) passes after kind_robots#6822 (Node 22 parse fix only, CI on Node 24 unaffected); Gears --secret-exits-only (the CI mode) passes, the full Gears run exceeds 15 min locally. Out of scope, found: verifySavePlumberLevels (not in CI) fails because the World 1 demo autopilot no longer clears 1-3 within 180s. Done.
<!-- note:end t-038 -->

## t-024 — Gen-2 art round 1: overworld maps, far skies, arrival vistas, level types, Pip key poses

<!-- note:begin t-024 -->
art/GEN2-ROUND-1.yaml (36 subjects x krea2/zimage = 72 cells) submitted 2026-10-22 through scripts/sweep_art_ledgers.py (auto_submit). Done when every cell is DONE, reviewed in the ledger (keep/reroll with a reason) and the keepers are exported to the media host for t-011/t-021.
2026-10-22 review of the first 14 renders: the Z-Image overworld maps are excellent (SMB3-style painted maps with empty clearings, a fortress, cottage and waterfall trail); far skies and arrival vistas also keep. Next: when the round is DONE, review the rest in the ledger, export keepers to the media host, and author per-map node coordinates matched to each plate's clearings so savePlumberOverworld.ts draws the painted map instead of the code-drawn land.
2026-10-22: map plates shipped in silasfelinus/kind_robots#4034 (merged e1aa28c). The eight Krea 2 maps are public/save-the-plumber/maps/world-N.webp, every GEN2-WORLDS node is placed on its painted clearing, and the overworld runs on the GEN2-WORLDS graph with save v3. Remaining in this task: review the far-sky, vista, level-type and Pip-pose renders as they finish; the poses feed t-025.
2026-11-02 PT: GEN2-ROUND-1 curated; each subject's verdict is in the ledger. Krea 2 wins the far skies for worlds 1, 3, 5, 6, 7 and 8, all eight arrival vistas, the fortress, Upstream Sky and the whole Pip pose set (on-model, facing right, steady proportions). Z-Image wins Hush House and Valve Chapel. Redo is queued in GEN2-ROUND-1-FIXES.yaml (auto_submit, 8 cells): skies 2 and 4 (foreground boats, piers and floats in both lanes) and Pip's skid and hurt poses (the Krea 2 takes read as walking). Vistas paint the heroine brown-haired, so future vista prompts must name Pip's magenta bob. Nothing is exported yet: the game has no slot for skies, vistas or level- type plates, and the poses feed t-025.

App commit 197261df49825c42b546fe55d9863e4c69f26812; planned branch worker/save-the-plumber-t024-bluebell-sky-7d2c8f. Independent World 1 art requirement while t-021 galleries are in CI. Wires five curated GEN2-ROUND-1 keepers: sky job 43389/image 251324, vista 43391/251325, fortress 43435/251347, Hush House 43438/251373, chapel 43440/251374, with explicit destination paths. Exterior sky pans at one third speed with feathered upper backdrop; interior plates and first-stage intro vista use loaded-media fallback; high contrast unchanged. Adds path selection, missing-asset fallback, parallax blend and canvas state tests. Scoped three-file diff inspected; runtime CI and visual evidence pending. Art delivery not claimed: connector session KR_API_TOKEN absent and media DNS unreachable; do not rerender selected keepers. Remaining media export and verification, other worlds, poses and clips stay open. No new roadmap scope.

Verified kind_robots#6403 merged at e41704976d623b1348350f1f04d4d372fb833cb7; 19 successful exact-head checks on 197261df49825c42b546fe55d9863e4c69f26812, one skipped. Five Bluebell art runtime slots, parallax and fallback tests shipped; media export/delivery and rendered verification, remaining worlds and poses stay open. Three missing sprites queued in art-prompts.yaml at 74e4be746fcb16d9594266b3f45e266ac04a282c. Production unverified.

2026-12-02 PT: Bluebell keepers delivered through POST /api/admin/save-the-plumber/art-deliver (dry-run first, then write+curated): sky 43389/251324, vista 43391/251325, fortress 43435/251347, Hush House 43438/251373, Valve Chapel 43440/251374 all "written". Each /images/arcade/save-the-plumber/{skies/world-1,vistas/world-1,level-types/fortress,hush-house,valve-chapel}.webp serves 200 image/webp with SHA-256 matching the endpoint digest. Production render checked with Playwright: stage 1-1 Rainy Courtyard draws the painted World 1 sky and the vista loads; fortress/interior plates are served but not yet seen in-stage. Remaining: other worlds' skies/vistas, Pip poses (t-025) and GEN2-ROUND-1-FIXES keepers. No new scope.

2026-12-02 PT: kind_robots#6409 merged at 5240a6355b13d845697347a5fe6e9b08f38cdbd5 wires the pinned keepers sky3/5/6/7/8 (jobs 43401/43413/43419/43425/43431) and vista2-8 (43397/43403/43409/43415/43421/43427/43433); skies 2 and 4 wait on GEN2-ROUND-1-FIXES review. Production art-deliver dry-run for those 12 keys: all would-write (1344x768, pinned DONE job/image pairs valid). Media URLs still 404, so the write+curated call is the next step; this session's sandbox refused the production write, so it was not run. No new scope.

App commit 0e0b9255bd5bc2742d9f58d94b6953d11e5331ff, planned branch worker/save-the-plumber-t024-sprites-7a9c2e. Integrates completed teacup haunt (80663), wallpaper shade (80666) and bluebell bloom (80664) painted sprites into actual World 1 gameplay rendering, with missing-art fallbacks, existing platform collision cue and Lamp Out silhouette behavior preserved. Foreman Flange already resolves named idle/tell assets. Scoped single-file source change checked; runtime CI and asset delivery verification pending. Media host DNS unavailable from this sandbox. Partial t-024, not full art acceptance.

kind_robots#6417 merged at e3c201f63b67cb8989c79bc7a07e64d2d8602082; 18 successful completed exact-head checks and one skipped autofix on 0e0b9255bd5bc2742d9f58d94b6953d11e5331ff. Original haunt and bloom art wired; media URL and actual rendered acceptance remain unverified. Partial t-024.

App commit 17009c36129974a065d92b17095d579baa41c472; branch worker/save-the-plumber-t024-foreman-delivery-3f7c91. Extends pinned admin media delivery for Foreman Flange idle/tell candidates (77542/280876, 77543/280877). Explicit key selection only; defaults unchanged; existing curated-write, admin, no-overwrite, mature-content and DONE job/image checks retained. Tests assert runtime paths, pinned IDs, explicit selection and prototype-key rejection. No claim of visual curation or delivery: media DNS unavailable and KR_API_TOKEN absent in sandbox. Partial World 1 art acceptance; CI pending.

KR #6423 merged 08010da44b03fee9ba73899dc3e8acd688498cae, all 19 substantive exact-head checks passed. Explicit pinned candidate jobs 77542 and 77543, images 280876 and 280877; default approved delivery unchanged. Return ready: visual curation and actual media delivery remain unverified. No production write or deployment claimed.

App commit ed2c68b7e5c1898fbdddf7220ad3ccf05bf6c715, planned branch worker/save-the-plumber-t024-interior-qa-6d3e17. Adds Chromium cabinet fixture for decoded interior plates on four World 1 courses at 390, 768 and 1440px widths. Intercepts pinned paths with synthetic browser-decodable images, observes actual canvas draws and bounds, not production artwork quality or delivery. Scoped diff inspected, CI pending. Partial t-024.

KR #6465 merged 18174d2369a12aefab7ab903e331d7a80020d2ce; 14 successful exact-head checks on 562b8abb01a26e9f1a3a2e2b4eeadc29f35796e3, autofix skipped. Chromium job 144581477974 verified decoded synthetic interior plates drawn in-stage at 390/768/1440px, real keyboard/touch/gamepad and audio controls. Original source imagery and production delivery are not verified by synthetic images. Remaining original art delivery; partial t-024.

Conductor commit 4bd92991389de9437995b511278bccbf2a0c9190, planned branch worker/save-the-plumber-t024-media-proof-5d4a8f. Read-only trusted-main CI audit uses existing ArtJob credential to obtain the exact five existing DONE job/image receipts, verifies identity and public runtime WebP response, timestamp, decoding, dimensions and hash, records artifact and reports failure if any unverified. No render, write, curation or public launch; destination proof alone does not establish pixel identity. Synthetic tests for success, stale, wrong job and corrupt media. Partial t-024. CI and live receipts pending.

Conductor #8399 merged 582df1da70f8c48d54e1260ccd69145e726deb2a, 22 exact-head checks successful, 2 skipped. Actual production audit run 47225828733 job 144679745239 artifact 15782049567: teacup haunt 80663/284402, wallpaper shade 80666/284424, bloom 80664/284403 all destination_verified (768x768 decoded WebP, SHA-256 receipts). Foreman idle 77542/280876 and tell 77543/280877 DONE, runtime media_unverified; ledger still pending visual review. Audit exited 2 for those two only. No duplicate generation, no production write. World 1 gameplay fully merged; two pose delivery proofs remain, other worlds' art still open.

Conductor commit 37e5c095cdea5ad7dedb91ac64b86d71209b65f6, planned branch worker/save-the-plumber-t024-foreman-export-c79f41. Exact pinned two-pose admin endpoint export path, automatic dry-run preflight on trusted main, manual dispatch only for write with explicit approval and actual ledger KEEP verdicts, independent final URL WebP decode and source digest match. No new jobs or overwrites; no actual source verdict or production mutation claimed. Synthetic fixtures verify no writes on pending review, exact request IDs, read-only defaults and reviewed dispatch guard. Actual export remains blocked until the two original private poses can be visually reviewed and authorized for delivery. Partial t-024; #8399 proved three remaining sprites already live.

Conductor #8401 merged 1a530678618a28a13f4d46668cd239e4cec596e9, exact head 37e5c095cdea5ad7dedb91ac64b86d71209b65f6, 22 successful and 2 skipped checks. Actual preflight run 47232460991 job 144702829137: both exact originals (77542/280876 and 77543/280877) return would-write, valid source checksums, HTTP 200, not delivered. No media write or false curation. Source poses still need private visual review and export approval; connector sandbox has no token and cannot resolve production host. Other art-round items remain; partial t-024.

Recovered interrupted visual-review evidence from kind_robots#6481 and #6482. Both code fixes merged on green exact-head checks (b3ab0959 and 61f26c18). Prior reviewers inspected the exact two ArtImages and kept both; actual cabinet test at 390/768/1440 with those source images reported no page errors and visible backdrop through wheel spokes. Record the prior reviewer verdicts in the ledger; delivery and hash proof remain, not a completion. No new render or publication.

Conductor #8404 merged fad462929f6e87f8a51e92839dd8e46a1c2673d2; all 22 substantive exact-head checks passed, two skipped. Both prior-agent KEEP verdicts are now canonical. Remaining delivery requires existing manual export workflow explicit approval and actual source/destination hash verification; no production write performed. Other art-round items remain. Partial scope.

Conductor commit ae3658d4a946364d1e13ea2b9ea00b74e6033315, planned branch worker/save-the-plumber-t024-export-review-4f9ce7. Root cause: exporter requires nonexistent top-level verdict rather than canonical review.krea2; synthetic tests invented verdict and preflight never checked write eligibility. Read exact lane review, reject malformed/rejected reviews or bogus verdict, test real committed ledger, restore full YAML-safe KEEP receipts. Existing manual explicit approval, exact private job/image IDs, no overwrite and hash checks unchanged. CI pending, no production write performed. Partial t-024.

Owner explicitly replied Yes to installing only the existing reviewed Foreman idle 77542/280876 and tell 77543/280877 (kind_robots#4873 comment 7401264830). Recovered the staged validation repair and opened conductor#8407 at 2ecf7a841d76701b91c612d0f2d30c8862e0cdc7. Exact dated approval receipt and trusted-main-only installation workflow added because connector cannot dispatch manually. Existing approval checks, no-overwrite semantics, source pins and independent destination hashes retained. No public launch or broader production authorization. CI pending; merge only on green and inspect Approved Foreman Flange installation workflow; close t-021 only on both verified=true, then return t-024 to ready for unrelated art round scope.

Conductor #8407 merged 94e11ce6d4dd85844aed29393605051bb1aaa0d4 from exact head 2ecf7a841d76701b91c612d0f2d30c8862e0cdc7, 23 successful and 2 skipped checks. Approved Foreman Flange installation run 47269553295 job 144828643864 succeeded: foremanIdle 77542/280876 written and verified, sha256 92bba38882f36b970c01decc127529ba6cd9507d2ec6384ca6242fc11607400a; foremanTell 77543/280877 written and verified, sha256 7fb7ac481dc536947167a047fcd01304d6215698f7ff14b91569661549c54f0c. Reviewer independently fetched both live WebP URLs (HTTP 200) and matched the same digests. Foreman sprite delivery is complete; no other production change. Partial t-024: remaining art-round scope stays open. t-021 not closed here, its other World 1 checkpoints were not verified in this review.

2026-12-04 PT roadmap/art sync: Kind Robots #6409 already references 12 Gen-2 keepers,
but none were delivered, so they return 404 on both kindrobots.org and the media host:
skies 3, 5, 6, 7 and 8 (ArtImage 251330, 251336, 251339, 251342, 251345) and vistas 2-8
(251328, 251331, 251334, 251337, 251340, 251343, 251346). Only the dry run ever ran; the
production write and curated step did not. The FIXES round (260693-260700: skies 2 and
4, Pip skid and hurt) is rendered but unreviewed, and GEN2_SKY_STAGES has no world 2 or
world 4 entry. The Upstream Sky keeper 251350 has no slot in the code. Deliver these
first: players are seeing missing backdrops now.

2026-12-05 PT private visual review of the FIXES round (canonical review.krea2 in
art/GEN2-ROUND-1-FIXES.yaml). KEEP sky 2 Tideglass Marina 53866/260697 and sky 4
Clockwork Fair 53863/260694: open air, faint horizon only, no foreground boats or piers.
Twin seeds 260693 and 260698 rejected as duplicates. Pip skid (260695, 260699) and hurt
(260696, 260700) rejected again: skids read as a forward sprint, hurts as a calm upright
float. Queued art/GEN2-ROUND-1-FIXES-2.yaml (auto_submit, Krea 2, two seeds each) with
silhouette-first prompts and negatives naming those failures. Remaining: GEN2_SKY_STAGES
world 2 and 4 entries for the two new keepers, the Upstream Sky 251350 slot, approved
production delivery of the 12 undelivered keepers plus these two, skid/hurt review, and
other art-round items. No production write or delivery performed. Partial scope.

Conductor #8440 merged 541c3312 (exact head 2033cbf0, 17 success, 1 skipped). Kind
Robots #6552 merged af712d5e (exact head c26e1e1f, 16 success, autofix skipped):
sky2 53866/260697 on 2-1..2-3 and sky4 53863/260694 on 4-1..4-2; fortresses and
Mirror Ticket Hall keep plates. Media delivery still pending (paths 404, fallback draws).
Remaining: Upstream Sky 251350 slot, approved delivery of 14 keepers, fix-2 pose review.

Conductor #8469 merged a5ec9ef5b7f837bdda9e2e4973e3a205d23e6b74 from exact head 2ab19177a374e61ea0186ded640e8478a1915964, 22 successful checks. Trusted-main read-only preflight run 47533045289 succeeded: all fourteen reviewed Gen-2 backdrops (sky2-8 incl. FIXES 260697/260694, vista2-8) would-write with pinned job/image IDs and krea2 KEEP verdicts. No media written; worlds 2-8 skies/vistas still 404. Next: dispatch "Save the Plumber Gen-2 backdrop media acceptance" with mode=deliver and approval=APPROVED_CURATED_ART_DELIVERY (needs a context permitted to make the production write), then confirm verified=true. Pip skid/hurt still REJECT; Upstream Sky 251350 has no code slot. Partial t-024.

2026-12-05 PT private visual review of GEN2-ROUND-1-FIXES-2 (Krea 2 jobs 81181-81184): all four REJECT,
recorded in review.krea2. Skids 286312/286314 are smiling upright walking strides; hurts 286313/286315 are
upright smiling floats with a palm pushed forward (stars and chest burst present). Queued
art/GEN2-ROUND-1-FIXES-3.yaml (auto_submit, Krea 2 + Z-Image, one subject each) reframing both poses around
physical analogies with expression first. No production write or delivery. Remaining unchanged: approved
delivery of 14 backdrop keepers, Upstream Sky 251350 slot, skid/hurt keepers. Partial t-024.

2026-12-06 PT private visual review of GEN2-ROUND-1-FIXES-3 (canonical review in the ledger): Pip skid and
hurt finally land on Krea 2. KEEP skid 81364/286759 (torso leaned back, boots planted forward, dust and skid
streaks) and hurt 81366/286760 (airborne backward tumble, impact star, star ring). Z-Image rejected: skid
286761 paints a literal tow rope, hurt 286762 is near-frontal. GEN2-ROUND-1 stand-in verdicts now point to
the keepers, which feed t-025 clips. No production write or delivery. Remaining: approved delivery of the 14
backdrop keepers, Upstream Sky 251350 slot. Partial t-024.

KR #6690 squash-merged d36e14c04d1e76d00d2c36a3967f34fe724f907e from exact head 42088ae5a77f02c174801b13e75c711ed533bcd2; 17 checks succeeded, Prettier autofix skipped, and the non-required Chromium cabinet job was cancelled when the PR merged. The Upstream Sky keeper (Krea 2 job 43441 / ArtImage 251350) is now pinned as the opt-in delivery key upstreamSky at /images/arcade/save-the-plumber/level-types/upstream-sky.webp. It is also the special world 9 overworld map plate, and the code-drawn land shows until it loads. Local tsx verifySavePlumberArt and verifySavePlumberOverworld passed. Nothing was delivered or written to production, so the path returns 404 until an approved art-deliver run includes upstreamSky. Still needed: the approved delivery of the 14 backdrop keepers plus upstreamSky. Partial t-024.

2026-12-06 PT: every remaining in-repo step of t-024 is done (FIXES-3 skid/hurt keepers reviewed, sky2/sky4 wired by KR #6552, Upstream Sky 251350 slot by KR #6690). The only remaining scope is the production write of fourteen reviewed KEEP backdrops onto the live media share. Latest trusted-main read-only preflight (run 47579937734, head faabb21e) reports all fourteen as would-write with pinned job/image IDs and source SHA-256: sky2 53866/260697, sky3 43401/251330, sky4 53863/260694, sky5 43413/251336, sky6 43419/251339, sky7 43425/251342, sky8 43431/251345, vista2-8 43397/251328, 43403/251331, 43409/251334, 43415/251337, 43421/251340, 43427/251343, 43433/251346. Worlds 2-8 still draw the fallback backdrop. Owner decision needed, by the same pattern as the Foreman Flange install (kind_robots#4873 comment 7401264830): do you approve installing exactly these fourteen existing reviewed images (no new renders, no overwrite, no public launch)? On a Yes, dispatch "Save the Plumber Gen-2 backdrop media acceptance" with mode=deliver and approval=APPROVED_CURATED_ART_DELIVERY (or add a dated approval receipt like 2026-12-03-foreman-flange.json), verify the destination hashes, then close t-024 if the Upstream Sky key is delivered too. No approval inferred; no production write performed.

Gate re-checked 2026-12-06 (gate-triage NO_GATE_BASIS): the gate is real. Remaining scope is the owner-approved production install of fourteen reviewed KEEP backdrops (see the 17:30Z needs-human note for pinned job/image IDs). Recorded gate_reason creative-approval, matching the Foreman Flange curated-delivery precedent. No approval inferred; no production write performed.

2026-12-07 PT: Silas explicitly approved installing the 33 reviewed keepers (19 World 2 course images plus 14 Gen-2 skies/vistas); receipt projects/save-the-plumber/art/approvals/2026-12-07-world2-and-gen2-backdrops.json. Approved delivery dispatches (wharves 47939625166, bulwark 47939637342, gen2-backdrops 47939640467, kelpglass 47939628805, boneyard 47939633579) reached the KR art-deliver route, which returned status unavailable; a direct single-key retry showed the reason: ENOSPC, no space left on device, on the production media share (/app/.output/public/images). Nothing was written. Blocked on freeing production media disk space (owner infrastructure), then re-dispatch the delivery workflows with mode=deliver and the recorded approval; do not re-review art or re-run gameplay checks.

2026-12-08 PT: Media share has space again. Approved delivery (receipt art/approvals/2026-12-07-world2-and-gen2-backdrops.json) installed all fourteen Gen-2 skies and vistas (sky2-8, vista2-8): run 47949586856 succeeded, written and live SHA-256 verified. Remaining only the Upstream Sky key 251350, which was not in this approval.

2026-12-08 PT: Done. Silas approved the Upstream Sky plate (receipt art/approvals/2026-12-08-upstream-sky-plate.json, conductor #8557). Delivery run 48010208912 (save-plumber-upstream-sky-media, mode deliver) succeeded; /images/arcade/save-the-plumber/level-types/upstream-sky.webp is live (200, 93624 bytes) and its SHA-256 932a513fd62aef2871bc936f74c28eee089defeaa35e6ac15a26bc8e0829f12f matches the approved preflight. With the 33 keepers installed 2026-12-08, every GEN2-ROUND-1 keeper is reviewed, wired and delivered.
<!-- note:end t-024 -->
