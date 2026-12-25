# kr-arcade — task history archive

Full `note:` prose for completed kr-arcade tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Curate the cabinet and launch art once it renders

<!-- note:begin t-002 -->
The scaffolding session queued the launch art as `requests:` in projects/art-prompts.yaml (ids prefixed `kr-arcade-`), targeting kind_robots public/images/arcade/. auto-art-generate.yml drains them on push and every 6 hours. This task: confirm each request reached status done and its file landed in kind_robots; view every image; re-stage (status: pending, force: true, corrected prompt) any that carry lettering, a garbled cabinet, the wrong palette, or a collage. If a request is still pending, close as a no-op re-arm rather than waiting. Generated art is pre-approved (AGENTS.md "Project art"). Also check the project icon/card/hero in projects/images/.
DONE 2026-10-06: reviewed all launch art on kindrobots.org (hall backdrop, marquee, bezel, control panel, side art, attract splash, three game title pieces) -- on-palette, lettering-free, logo androids recognisable. Re-staged two: butterfly-blaster-title (AMI rendered as the Android mascot lookalike) and cabinet-hero (garbled marquee lettering; image not yet used by the UI). Future cabinets' art is curated inside t-009 cycles.
<!-- note:end t-002 -->

## t-003 — Arcade tab + cabinet front end (hall, cabinet select, cabinet chrome, attract shell)

<!-- note:begin t-003 -->
kind_robots. Add the Arcade tab to the Projects channel: a content/channels/projects tab document, a PROJECT_PLACEMENTS entry 'kr-arcade' -> { channelKey: 'projects', tabKey: 'arcade', route: '/play/arcade' }, and the page. The page is the arcade hall (art: /images/arcade/arcade-hall-backdrop.webp) with a row of cabinets; picking one opens it in a shared <arcade-cabinet> frame (marquee, bezel around the canvas, control panel, FREE PLAY coin door) built from /images/arcade/cabinet-*.webp with a CSS fallback when art is missing. All text rendered in a pixel font over the art. Show "coming soon" cabinets for queued games. Optional CRT scanline overlay (off under prefers-reduced-motion). Then set liveUrl / channelKey / tabKey on kr-arcade in project-overrides.yaml to match. Read docs/agents/frontend-verification.md: verify phone (portrait, touch), tablet and desktop before merging. Can land before any game exists.
DONE 2026-10-06 (kind_robots#3265, merged, all 40 checks green incl. Replay migrations on MariaDB): Arcade tab (content/channels/projects/arcade.md, route /play/arcade, sort 115), cabinet + hall components, kr-arcade placement in kind_robots utils/projectPlacements.ts. Cabinets open at /play/arcade?game=<slug> because the shell header matches tabs by exact route. Correction to the original note: per kind_robots AGENTS.md, presentation fields (liveUrl/channelKey/tabKey) live in kind_robots, NOT in conductor project-overrides.yaml -- none were added there. Verified with nuxi dev + Playwright at 390/820/1440 widths.
<!-- note:end t-003 -->

## t-004 — Shared arcade engine kit (loop, input, attract/initials state machine, HUD, sound, registry)

<!-- note:begin t-004 -->
kind_robots utils/arcade/ per DESIGN-BRIEF.md "Engine kit contract": fixed-timestep loop, integer canvas scaling, unified keyboard/gamepad/touch input, BOOT->TITLE->ATTRACT->PLAYING-> GAME_OVER->INITIALS->SCORES state machine, pixel font + sprite helpers, difficulty-curve helper, WebAudio chiptune helper (muted until first interaction, persisted mute), and the games.ts registry. Unit-test the pure parts (curve, state machine, input mapping). Pure client-side; no LLM. Independent of t-003 -- either can land first.
DONE 2026-10-06 in kind_robots#3265 alongside t-003: utils/arcade/ engine kit (fixed- timestep loop, keyboard/gamepad/touch input, flow reducer, curves, 5x7 bitmap font, WebAudio sound, initials filter, registry) + utils/scripts/verifyArcadeEngine.test.ts wired into Contract verifiers.
<!-- note:end t-004 -->

## t-005 — Leaderboard: additive ArcadeScore model + scores API + initials entry

<!-- note:begin t-005 -->
kind_robots. Additive Prisma model ArcadeScore (id, gameSlug, initials char(3), score, level, userId optional FK, createdAt; index gameSlug+score desc). GET /api/arcade/scores/[game]?range=all|today (top 10) and POST /api/arcade/scores with validation: initials A-Z0-9 x3 plus a small blocklist, gameSlug in the registry, score <= maxPlausibleScore, per-IP rate limit, userId attached when signed in. Local-storage fallback board when the API fails. The migration must be CREATE TABLE / CREATE INDEX only -- Reviewer audits migration.sql line by line before merge (AGENTS.md Reviewer CAN). If the registry from t-004 has not landed yet, stub the slug list for the two launch games.
DONE 2026-10-06 in kind_robots#3265: ArcadeScore model + additive migration 20261006120000_add_arcade_scores (schema-affecting; live after the normal Alexandria deploy), GET /api/arcade/scores/:game, POST /api/arcade/scores, store-owned per-browser fallback board.
<!-- note:end t-005 -->

## t-006 — Launch game 1: Battery Maze (maze chase, riff on Pac-Man)

<!-- note:begin t-006 -->
See games.yaml battery-maze. A small kind robot gathers energy sparks through a maze while four glitch gremlins with distinct personalities (chaser, ambusher, patroller, wanderer) hunt it; a power cell turns them sleepy-blue and bumping one "reboots" it back to the charging dock. Levels raise speed and shorten power time, with a bonus item per level and an intermission every few levels. Original maze layouts. Must meet the per-game checklist in DESIGN-BRIEF.md (splash, attract, ramp, leaderboard, touch/gamepad/keyboard, sound, cabinet frame). Title-card art: /images/arcade/games/battery-maze-title.webp.
REVIEW 2026-10-06: Battery Maze built in kind_robots#3268 (maze chase, four gremlin personalities, power cells, bonus items, coffee-break intermission, maze-integrity test).
DONE 2026-10-06: kind_robots#3268 merged (all 28 checks green). Battery Maze is live at /play/arcade?game=battery-maze after the next deploy.
<!-- note:end t-006 -->

## t-007 — Launch game 2: Rescue Rally (twin-stick arena, riff on Robotron)

<!-- note:begin t-007 -->
See games.yaml rescue-rally. Move with one stick and fire a kindness beam with the other. The beam reboots glitched drones into friendly ones. Rescue wandering humans, pets and little bots for a rising multiplier. Waves add spawners, seekers and slow tanks on the difficulty curve. Touch gets dual virtual sticks. Keyboard is WASD to move and arrows to fire. Must meet the per-game checklist in DESIGN-BRIEF.md. Title-card art: /images/arcade/games/rescue-rally-title.webp.
DONE 2026-10-06: kind_robots#3269 merged (all checks green). Rescue Rally live at /play/arcade?game=rescue-rally after the next deploy. One-stick adaptation: move aims, A fires, hold B strafes; curves tuned so a perfect-aim pilot dies on wave 4-5.
<!-- note:end t-007 -->

## t-008 — Launch check, then hand the arcade to the continuous game factory

<!-- note:begin t-008 -->
Verify the whole launch on main at phone, tablet and desktop widths. Check: the hall, both cabinets, attract loops, a full game to the initials screen, the score appearing on the board, gamepad, and mute. Fix what breaks. Then carry out Silas's 2026-10-06 instruction: once the front end, leaderboard and two games exist, the arcade becomes standing "make this when you have no other task" work. Flip kr-arcade to `status: continuous` in project-overrides.yaml and add it to CONTROL.md's continuous fallback order (animation-manager, then kr-arcade, then dream-cycle). Set milestone m2 done; t-009 then unblocks through resolve_deps.py.
DONE 2026-10-06. Launch check on kind_robots main (local nuxi dev + Playwright; production deploy is still pending, so the live-site check rides the first t-009 cycle): hall shows 3 live cabinets at 390/820/1440 widths; Butterfly Blaster, Battery Maze and Rescue Rally each start and play by keyboard and by the on-screen touch controls; full loop played Butterfly Blaster to game over with 1680 points, entered initials, submitted, and (no DB in the sandbox) the score landed on the per-browser fallback board with initials remembered; the initials filter rejected XXX; no page errors, no horizontal overflow. Gamepad not exercised (no device). Flipped kr-arcade to continuous and added it to CONTROL.md's fallback order after animation-manager, per Silas's 2026-10-06 instruction.
<!-- note:end t-008 -->

## t-010 — Launch game 0: Butterfly Blaster (Asteroids riff, rainbow butterflies vs mosquitoes)

<!-- note:begin t-010 -->
Silas, 2026-10-06 (verbatim): "add one more: an Asteroids riff, but using rainbow butterflies to kill mosquitoes, a la our malaria project". See games.yaml butterfly-blaster. A rainbow butterfly rotates, flutters (thrust), drifts and wraps the screen and fires sparkles; mosquito swarms split large -> small -> single. AMI drops a bed net that works as a shield. A malaria cloud hunts the player from wave 3. Each cleared wave counts as a village protected, and game over links to https://againstmalaria.com/amibot. Must meet the per-game checklist in DESIGN-BRIEF.md. Art: /images/arcade/games/butterfly-blaster-title.webp.
DONE 2026-10-06 in kind_robots#3265: Butterfly Blaster shipped as the first live cabinet (/play/arcade?game=butterfly-blaster). Title art request queued via conductor#5638.
<!-- note:end t-010 -->

## t-011 — Global leaderboard for every game: hall of fame + guaranteed uploads

<!-- note:begin t-011 -->
Silas, 2026-10-06 (verbatim): "global leaderboard is a high priority for all games". The per-game boards were already global and live (ArcadeScore + /api/arcade/scores, checked in production). DONE in kind_robots#3277: GET /api/arcade/leaderboard (hall of fame for every registered cabinet: top 3, today's best, scores on the board; new cabinets join automatically), a Hall of Fame section in the hall, and a pending-upload queue so a score that fails to post retries until it reaches the global board instead of staying in one browser. The per-game checklist in DESIGN-BRIEF.md now requires every cabinet to post through the arcade store. zuzu-lair/t-009 reuses the same board.
<!-- note:end t-011 -->

## t-012 — Resolution system + render styles for every cabinet (pixel / HD / fun extras), pinball first

<!-- note:begin t-012 -->
Silas, 2026-10-06 PT (verbatim): "as a note: our original arcade uses a very slimmed down resolution...we should both be able to upgrade that anyway (pixel is a style choice, users should be able to select pixel or hd or others if they are fun), but after working with pinball, it's clear we also need a much better resolution system for the higher quality games". Today: each game declares a small logical size (320x240 is the most common; the largest are 480x360 and 288x488), arcade-cabinet.vue sizes the canvas to its box at up to 2x DPR and scales the logical drawing up. Vector drawing is sharp, but art, pixel fonts and pre-rendered layers are authored at the logical size, so nothing can gain detail, and a game cannot be "HD". Build one display layer the cabinet (and the stand-alone games: Zuzu Showdown, pinball) share: (1) logical world size stays per game, separate from the render target; (2) render styles chosen by the player -- Pixel (logical size x the largest integer scale that fits, nearest filtering, pixel font), HD (device resolution, smooth filtering, HD art, a vector font), and room for fun extras (CRT scanlines, the pinball DMD look); (3) assets keyed by style, so a game ships HD masters and a derived pixel set (zuzu-showdown t-007's pipeline does the derivation); (4) one arcade display preference in a Pinia store (the store owns localStorage), with a per-game override; (5) DPR cap raised or made per-style so HD is crisp on 3x phones without melting low-end ones. Pinball is the motivating case and the first heavy consumer; port two existing cabinets as proof. Done when the cabinet shows the style picker, two cabinets plus pinball render in Pixel and HD, a contract test covers the transform math (logical to canvas at DPR 1/2/3, integer pixel scale, letterboxing), and DESIGN-BRIEF.md's engine-kit contract documents it.
DONE 2026-10-09: shared display layer (utils/arcade/display.ts: Pixel/HD fit, MAX_DPR 3), cabinet style picker with per-game override in arcadeStore (kind_robots#3386, #3350), pinball takes dpr 1 in Pixel and device ratio in HD, contract test verifyZuzuShowdownDisplay covers fit at DPR 1/2/3, engine-kit contract documented (#5808). CRT scanlines already a separate cabinet toggle.
<!-- note:end t-012 -->

## t-013 — Ghost Trail art references: inspect nine ArtJobs and produce playable Zuzu/enemy sprite atlases

<!-- note:begin t-013 -->
2026-10-10: Silas accepted the moonlit town, haunted ravine, and Bell Heretic mockups as the new finish line. Use ghost-trail/CAMPAIGN-BLUEPRINT.md. Nine reference requests queued in projects/art-prompts.yaml (kr-arcade-ghost-trail-*). Check actual ArtJob IDs, delivered URLs and visual quality, repair bad art, create Zuzu and bone-coyote animation atlases with pivots and the intact/exposed poncho states using the Zuzu Showdown rig pipeline. Keep vector fallback until assets work in-game.
DONE 2026-10-10: all nine ArtJobs verified delivered at their final URLs (6 plates 1280x960, 3 concepts 1024x1024; inspected, quality good). Instead of rigging atlases from the single-pose concepts, Zuzu, the foes and bosses are drawn by code at high density (utils/arcade/ghostTrail/heroArt.ts, foeArt.ts) via bake.ts, with full animation sets incl. intact/exposed poncho states; the plates are used directly as the far layer (stageArt.ts). The Zuzu Showdown rig was inspected and not reused: its fighter stance and headband do not match Ghost Trail's kasa/poncho canon. silasfelinus/kind_robots#3466.
<!-- note:end t-013 -->

## t-014 — Ghost Trail visual vertical slice: large sprites, parallax town and detailed HUD

<!-- note:begin t-014 -->
Replace tiny vector hero/enemies and repetitive color blocks in stage 1 with 40–48px readable Zuzu, real sprite animation, three-layer parallax, hand-built gameplay tiles, clear collision silhouettes, boss telegraph animations, coordinated Pixel/HD masters and HUD. Keep the accepted title splash, cabinet and leaderboard. Verify real screenshot renders at phone/tablet/desktop widths and pixel/HD modes.
2026-10-10: vertical slice in silasfelinus/kind_robots#3466 -- delivered plates as panned far layers + procedural parallax midground, fog and animated lights; hand-built terrain matching collision per stage; canon Zuzu with idle/walk/jump/fall/throw/iai-cut in both poncho states (~30 px, matching mockup scale and hurtboxes); bone coyotes, ghosts, storm crows, Dust Devil and Bone Bull with clear telegraphs; mockup HUD with bottom boss bar and banners. Render only. Verified engine/farm/campaign tests, vue-tsc, HD 4x and Pixel renders. Device widths: the cabinet's display layer only changes the whole-number scale, and renders were checked at 1x/2x Pixel and 4x HD; a hands-on phone pass in the live cabinet is still worth doing in t-020. The Bell Heretic itself is a t-018 boss.
<!-- note:end t-014 -->

## t-015 — Ghost Trail authored encounter and campaign systems: secrets, progress, checkpoints and victory

<!-- note:begin t-015 -->
Implement data-defined finite encounters (no idle score farming), two acts per stage, authored branches, unique loot/secret keys, checkpoint semantics, saved/resumable progress and real credits/victory instead of endless loops. Preserve seed-deterministic updates, input abstraction, hit/poncho mechanic and score API.

First incremental campaign-system slice: four one-time stage relic discoveries with checkpoint-safe rewards, a finite victorious preview ending, and deterministic tests. The six-stage Act I, authored encounters, save/resume and full ten-hour campaign remain follow-up work.

PARTIAL SLICE SHIPPED 2026-10-10 PT: kind_robots#3450 merged after 29/29 completed CI workflows passed. Four reachable one-time relics now survive checkpoint retries, the HUD tracks relics, and the fourth current trail has a visible three-second PREVIEW CLEARED victory before leaderboard handoff. New tests added to test:arcade-engine and passed. conductor#5900 merged after all CI, recording Silas's ten-hour five-book north star in CONTROL.md and ghost-trail/TEN-HOUR-ROADMAP.md. REMAINING t-015: data-driven authored encounters, two acts per stage, branches, save/resume/checkpoint persistence and a six-stage Act I ending. Do not mark done or unblock dependent tasks yet.

DONE 2026-10-10: the campaign engine shipped in silasfelinus/kind_robots#3469 and #3470. Data-defined acts (ghostTrail/world.ts, campaign.ts, acts/stage1-6.ts) with ground/pits, ledges, solid blocks, movers, timed hazards, updrafts and a tide; finite authored squads with stable member ids and a run-wide defeated ledger (death and checkpoint retries never revive them; ambush camera locks); the progress-gated ambient budget kept (farm test still passes); 2-3 acts per stage with multiple checkpoints and authored branches (rooftop vs street, tide passages, high routes); unique relic ids; title cards, stage pages, credits and a real victory. Save/resume: saves at each act start through the arcade store (utils/arcade/saves.ts), CONTINUE / NEW RUN card, continues after a game over keep relics but not score. New Game+ unlocks on a clear, and finding every relic earns the true ending. Tests: verifyZuzuGhostTrailCampaign.test.ts.
<!-- note:end t-015 -->

## t-016 — Ghost Trail stage 1: Silver Gulch authored encounter graph and Grave Marshal boss

<!-- note:begin t-016 -->
Ship two long real gameplay acts, hidden saloon crawlspace, rooftop/street split, Grave Marshal multi-tell boss and level complete/return path. Verify encounter budgets, secret accessibility and 9–11 minute target before declaring stage done.
DONE 2026-10-10 (content): Stage 1 shipped in silasfelinus/kind_robots#3473 -- s1a1 MAIN STREET (tutorial street, 6400 px, 13 squads) and s1a2 THE COURTHOUSE (7000 px, 15 squads, rooftop/street split, saloon crawlspace relic) ending at the Grave Marshal (#3471: cover, two telegraphed bullet lanes, dynamite, deputies; boss test). Bot (endless lives) clears both acts. NOT VERIFIED: the 9-11 minute human target -- bot times are not human first-clear times; the timed playtest is carried by t-020.
<!-- note:end t-016 -->

## t-017 — Ghost Trail stages 2–3: Bone Yard, Drowned Watering Hole and unique bosses

<!-- note:begin t-017 -->
Bone Yard vertical haunted ravine/crypts with Bone Bull and bell sigil; water-level/raft/secrets at the Drowned Watering Hole and Drowned Ferryman boss; River Croc cameo/conditional ally. Distinct authored geometry, enemies and backgrounds, not colored copies of Stage 1.
DONE 2026-10-10 (content): Stage 2 (Bone Yard: crypts with spikes and tomb ambushes; the Broken Bridge with 24 pits, terraces, beams and bell lifts; first bell sigil relic; Bone Bull) in silasfelinus/kind_robots#3473, and Stage 3 (Drowned Watering Hole: telegraphed tide cycles, rafts, a crypt passage walkable only at low tide, ferry escape run; Drowned Ferryman with two water phases, #3471) in #3479. River Croc does not appear as an enemy (the cameo/ally idea is not built). Painted roster for the new foes in #3471. Bot clears every act. NOT VERIFIED: human stage times (t-020).
2026-10-11: River Croc built as the blueprint's conditional ally (silasfelinus/kind_robots#3496): in s3a2 he surfaces only once the squad bothering him is down and ferries Zuzu across a pool too wide to jump; he never hurts Zuzu.
<!-- note:end t-017 -->

## t-018 — Ghost Trail stages 4–5: Storm Crow Pass and Mission Bell Tower

<!-- note:begin t-018 -->
Wind, updrafts, lightning tells, canopy passage and Storm-Crow Matriarch boss; stone bell lifts/rope puzzle/burning braziers and giant Bell Heretic fight. Match accepted screen concepts without breaking readable hitboxes.
DONE 2026-10-10 (content): Stage 4 Storm Crow Pass (updraft columns tuned to settle, rope lifts, canopy, cave cache, Dust Devil mid-boss, Storm-Crow Matriarch with perches, summons and armed lightning) in silasfelinus/kind_robots#3479; Stage 5 Mission Bell Tower (stairways, bell lifts, timed braziers, falling-masonry ambushes, the Bell Order relic climb) in #3474 and the Bell Heretic (chained bell swing, slam waves, ritual circles, masonry, robe-fire phase) in #3476. New stormpass art world in #3473. Lightning as a stage hazard (separate from the Matriarch) is not built. NOT VERIFIED: human stage times (t-020).
2026-10-11: lightning as a Storm Crow Pass stage hazard with a 40-tick tell, and a second vertical act, THE CLIFF ROAD (Stage 4 act 3, ~956 px of climb), in silasfelinus/kind_robots#3497. Stage 5 also gained the vertical act THE BELL STAIR (#3488).
<!-- note:end t-018 -->

## t-019 — Ghost Trail final stage: Abbey undercrypt, Abbess finale and alternate ending

<!-- note:begin t-019 -->
Connect the cosmic-horror ritual plot to the established Zuzu canon. Build two final boss phases, ending and credit sequence, optional rescue, relic-dependent secret ending and unlockable New Game+. The first clear must end the campaign rather than silently wrap back to Ghost Town.
DONE 2026-10-10 (content): Stage 6 The Abbey Beneath the Bell (three acts, 8000-9000 px, ritual tunnels, wind shafts, ambushes in series, six lore relics) in silasfelinus/kind_robots#3474; the Abbess final boss with two real phases (a refusal of death, transformation and refilled bar) in #3476; ending page and credits roll in #3474; the run ends the campaign (no wrap to Ghost Town); relic-dependent true ending and New Game+ in #3470; abbey art world in #3473. Not built: the optional rescue. NOT VERIFIED: human stage times (t-020).
2026-10-11: the optional rescue is built (silasfelinus/kind_robots#3496): a caged novice in s6a1 freed by breaking the lock and clearing the ambush it springs; a freed novice adds lines to the ending and is saved with the run.
<!-- note:end t-019 -->

## t-021 — Upgrade the next cabinet to the 16-bit (Super NES) style (recurring, ahead of new games)

<!-- note:begin t-021 -->
Silas, 2026-10-10 (verbatim): "for now, we have a lot of arcade games, and I appreciate the variety. I want to make one excision. the request timber falling game is questionable ethics, and I think we should kill it. beyond that, rather than focusing on building new games (though I do want knew games to come in, I want games to get style upgrades. Right now they all look like they could have come from an atari, and I want Super nes."
STANDING CONTRACT: fallback work for kr-arcade, taken BEFORE t-009's new-game cycles. Each cycle upgrades one shipped cabinet whose games.yaml row has no `style: snes`, in games.yaml order (skip `retired` rows and the WebGL pinball table). Rebuild its render pass on kind_robots utils/arcade/snes.ts to meet every point of DESIGN-BRIEF.md "16-bit style bar"; extend the kit when a cabinet needs something shared (parallax for a scroller, Mode-7 floors) rather than drawing a one-off. Render only: gameplay, the seeded rng, scores and difficulty curves stay as they are (cosmetic effects roll their own dice, as Sink Suds' sparkles do). Verify with test:arcade-engine, eslint/prettier, vue-tsc, and before/after screenshots of the attract demo, checking both Pixel and HD styles; attach them to the PR. Then set the row's `style: snes` and `style_in: <PR>` and re-arm here with a RAN <date> line. Big cabinets (Kindness Gauntlet, Station Sweep, Zuzu Ghost Trail) may take two cycles; Ghost Trail's visual work lives in m5 (t-013/t-014), so it counts as upgraded when t-014 lands. Done when every non-retired 2D cabinet is `style: snes`; then flip to done and close m6.
RAN 2026-10-10: kit built (snes.ts: 15-bit ramps, HDMA bands, outlined pixel sprites, orbs, bevels, glows, sparkles, parallax, HUD panels, cached layers; font outline) and Sink Suds upgraded first, in silasfelinus/kind_robots#3438, which also retires Timber Bot. Next in order: butterfly-blaster.
RAN 2026-10-10: batch 1 (Silas: "keep going, upgrade each until completed") -- Butterfly Blaster, Battery Maze, Rescue Rally, Pipe Pals, Butterfly Joust, Gloom Invaders, Hedgehog Crossing upgraded in silasfelinus/kind_robots#3451 (render only; seeded play verified unchanged). Batches 2-4 in flight in the same session.
RAN 2026-10-10: batch 2 -- Ribbon Riders, Burrow Buddy, Repair Rampage, Prize Show Panic, Rain Catcher, Brick Bloom, Seed Lander upgraded in silasfelinus/kind_robots#3453 (render only; three verified tick-for-tick against origin/main).
RAN 2026-10-10: batches 3-5 -- Pixel Hop, Glitch Garden, Quilt Quest, Cocoa Counter, Seed Burst, Lantern Swarm (silasfelinus/kind_robots#3454); Rover Ramble, Cable Crawler, Petal Post, Bumper Bubbles (#3455); Kindness Gauntlet, Station Sweep (#3456). Render only, with tick-for-tick parity runs against origin/main on eight cabinets.
DONE 2026-10-10: every 2D cabinet the contract covers is `style: snes` (27 of them, Sink Suds included). Two carry-outs, per the contract: Zuzu: Ghost Trail's visual upgrade is m5 t-013/t-014; Kind Pinball's WebGL table was never in scope, and its rarely seen 2D no-WebGL fallback is follow-up t-022. New cabinets (t-009) ship at the 16-bit bar.
<!-- note:end t-021 -->

## t-022 — 16-bit pass for Kind Pinball's 2D fallback table (devices without WebGL)

<!-- note:begin t-022 -->
Follow-up from t-021 (2026-10-10). The hall plays Kind Pinball as the WebGL 3D table; utils/arcade/games/kindPinball.ts (Canvas 2D, ~2300 lines) is only served where WebGL is missing, and still has the flat early look. Give it the DESIGN-BRIEF.md "16-bit style bar" render pass on utils/arcade/snes.ts, render only, the same way the other 26 cabinets were done (the session's brief and screenshot harness are described in t-021's notes). Low priority: few players ever see this table. Then set kind-pinball's games.yaml row `style: snes` and close m6.

2026-10-11 PT: SNES render-only pass for the Canvas pinball fallback is committed on worker/kr-arcade-t-022-20261011T211248Z-3m8n, alongside the games.yaml style marker. Companion PRs will follow after this review transition is verified.

2026-10-11 PT: Canvas Kind Pinball fallback SNES render-only pass merged in silasfelinus/kind_robots#3538 (commit 43a4c137), followed by catalog style marker silasfelinus/conductor#5993 (commit 78f20a76). Initial Prettier ratchet identified the modified file; formatting follow-up passed. Final implementation CI: 27 of 27 checks completed successfully. No production deployment or human visual acceptance is claimed.
<!-- note:end t-022 -->

## t-023 — Pipe Pals depth slice 1: bigger actors, recovery tiers, chains, kick bowling, turnaround and the tool belt

<!-- note:begin t-023 -->
ASSESSMENT.md section 1, "Systems that run through the whole campaign" plus the first new threats. Bigger actors (hero ~24-28 px, critters ~18-22 px, 3+ walk frames, flip/kick squash); calm/cross/furious recovery tiers and a last-critter rush; walkers turn round when they meet; kick chains 800/1600/2400/3200/5000; kick bowling; a coin out of a pipe on every kick; the Tool Belt pickups (Wide Wrench, Kick Boots, Bubble Wand, Magnet Cap); the spring flea, shell knight and the ember spark / lurker ember pair, used in the current board until t-024 brings districts. Pipe Pals goes first: Silas called it the weaker riff. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
DONE 2026-10-11: silasfelinus/kind_robots#3512 merged after all 30 CI checks passed. Bigger actors (pal ~24 px, critters ~20 px, 3 walk frames + squash), calm/cross/furious tiers and last-critter rush, walker turnaround, kick chains 800..5000, kick bowling, a coin on every kick, spring flea and shell knight, ember sparks and lurker embers snuffed from below, the tool belt (Wide Wrench, Kick Boots, Bubble Wand on B, Magnet Cap), KIND block refills, new utils/scripts/verifyPipePals.test.ts in test:arcade-engine. Pilot probe with endless lives: phases 11-16 in 20 min, every mechanic exercised.
<!-- note:end t-023 -->

## t-024 — Pipe Pals depth slice 2: Day Shift -- Rooftop Reservoir, Greenhouse Mains, Suds Works, the Big Shell and the Workshop

<!-- note:begin t-024 -->
ASSESSMENT.md section 1, Shift 1. The data-defined district engine (board segments incl. vine/sagging and soapy ledges, lifts, backdrop, tiles, roster, curves, special phase, bonus twist, title card); 5 phases + bonus per district; the special phases First Fix, Seedling Rescue and Lost Socks; lint moth, sock puppet and bubble traps; the Big Shell boss (tip-and-kick, shed crawlers, rolling final phase); the Workshop between districts (coin-priced extra pal, KIND charge, starting tool, Lucky Pipe, valve hint); golden valve handles placed for districts 1-3. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
DONE 2026-10-11: silasfelinus/kind_robots#3514 merged after all CI passed. Data-defined districts (utils/arcade/pipePals/districts.ts, scenes.ts): Rooftop Reservoir, Greenhouse Mains (sagging vines, top-gap trolley lift), Suds Works (soapy ledges blow trapping bubbles); First Fix, Seedling Rescue and Lost Socks special phases earning golden valves; static/sprinkler/bubble bonus twists; lint moth and sock puppet; the Big Shell boss; the Workshop (coin-priced extra pal, KIND charge, starting tool, Lucky Pipe, valve hint); district title cards. Probes fixed an unbumpable leak, a greenhouse layout that dropped critters to the bottom floor, and fleas that never left the bottom floor.
<!-- note:end t-024 -->

## t-025 — Pipe Pals depth slice 3: Swing Shift -- Cold Storage, Boiler Works, Clockwork Water Tower and the Thermostat

<!-- note:begin t-025 -->
ASSESSMENT.md section 1, Shift 2. Icy low-friction ledges, icicles, frost bot, snowball roller, Thaw Run; steam vents, crumble ledge, Pressure Valves; gear and conveyor ledges, gear bug, cuckoo, Valve Routing (switchable pipe routes); the Thermostat boss (FREEZE/HEAT dial, bump the lit ledge, three phases); golden valves for districts 4-6. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
DONE 2026-10-11: silasfelinus/kind_robots#3515 merged after all CI passed. Swing Shift: Cold Storage (ice ledges, icicles, frost bots, snowballs, Thaw Run), Boiler Works (steam vents, crumble ledge, thicker embers, Pressure Valves), Clockwork Water Tower (conveyors, gear ledges, gear bugs, the cuckoo, Valve Routing); ice/steam/gear bonus twists; the Thermostat boss. Difficulty now keyed to district+phase; walker speed capped at 2.5 px/tick.
<!-- note:end t-025 -->

## t-026 — Prize Show Panic depth slice 1: season map engine, authored rooms and modifiers, Episode 1 Opening Night, golden tickets

<!-- note:begin t-026 -->
ASSESSMENT.md section 2, "Structure", room types and modifiers, and episode 1. Data-defined episodes of 12-14 rooms on a grid; the map screen (visited rooms, what each door leads to, danger rating and reward icons, chosen route; a safe and a rich branch side by side); room scripts replacing the random spawn stream; all ten room types incl. sponsor challenges and secret rooms; the six modifiers; golden ticket placement. Episode 1 Opening Night fully authored with the Parade Float (now two phases) as its mid-boss; the Big Wobble lands in t-029. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
DONE 2026-10-11: silasfelinus/kind_robots#3516 merged after all CI passed. Data-defined season (utils/arcade/prizeShow/season.ts) with Episode 1 Opening Night: 13 rooms on a 5x3 grid with safe/rich forks and an off-map Backstage secret; map screen between rooms (prizeShow/mapScreen.ts); all ten authored room types incl. mine sets, light rig, camera wall, vault, sponsor challenge; six modifiers; golden tickets (12 in the season, 10 open the vault later); Parade Float second phase; Encore loops so runs end. New verifyPrizeShowPanic.test.ts.
<!-- note:end t-026 -->

## t-027 — Prize Show Panic depth slice 2: the 19-crasher roster, the 10-item arsenal and true twin-stick aim

<!-- note:begin t-027 -->
ASSESSMENT.md section 2, roster and arsenal tables, the boom mic hazard and the twin-stick bullet. All new crashers with their tells, the seven new power-ups with stacking HUD timers. Engine: an optional aim vector on InputFrame (gamepad right stick axes 2/3, a second touch stick, split keyboard), shared through utils/arcade/input.ts so Kindness Gauntlet and Rescue Rally can adopt it; hold-B lock stays for single-stick players; input contract tests. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3518: the 19-crasher roster with tells and answers (poppers through fluffballs, mascot mini-boss, camera cranes unified with the camera wall), the boom mic, the 10-item arsenal with stacking timed powers, and opt-in twin-stick aim (InputFrame.aim, right stick, on-screen aim stick, WASD+arrows). Touch aim stick still needs an on-device look.
<!-- note:end t-027 -->

## t-028 — Prize Show Panic depth slice 3: the host and co-host, the ratings meter, cheer chains, prize tally, Prize Swap and the studio audience

<!-- note:begin t-028 -->
ASSESSMENT.md section 2, "The show". Host portrait with original speech-panel lines and style reactions, the dry co-host from episode 3, WebAudio bleep-speak (no speech synthesis, no LLM); the four-tier ratings meter with multiplier, sponsor care packages and plot twists; cheer chains; the end-of-episode prize tally screen and the season haul on game over; the Prize Swap (in-game prizes only); APPLAUSE sign, audience band and camera-flash juice. Host art can be a pixelSprite portrait; if generated art is used, queue it as a kr-arcade- request and verify the delivered URL. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3520: host TINSEL and co-host LENS cut-ins (15 cues, original lines, bleep-speak, own cosmetic rng), the four-tier ratings meter with care packages and Off Air plot twists, cheer chains to x4 with the APPLAUSE sign, the studio audience, the between-episode prize tally and Prize Swap, and the game-over season haul.
<!-- note:end t-028 -->

## t-029 — Prize Show Panic depth slice 4: Episodes 2-3 -- Cooking Showdown and Countdown Concert, their sets, mid-bosses and bosses

<!-- note:begin t-029 -->
ASSESSMENT.md section 2, episodes 2-3 and bosses 2-6. Hot-plate tiles, flour clouds, conveyor counters; beat-synced speaker bass rings, strobes and mosh pits; the Big Wobble (episode 1 boss), the Pie Cart, the Soufflé Supreme (rise/fall, cupcake split), the Mosh Mascot and the Jumbotron. Each set with its own palette, props and music loop. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3522: Episode 2 Cooking Showdown and Episode 3 Countdown Concert with their sets, hazards (hot plates, flour clouds, conveyors; bass rings, strobes, mosh pits) and music loops; bosses the Big Wobble, the Pie Cart, the Souffle Supreme, the Mosh Mascot and the Jumbotron; LENS now joins on Episode 3. Real-run bound raised to 75 min for three episodes.
<!-- note:end t-029 -->

## t-030 — Pipe Pals depth slice 4: Night Shift -- Flooded Mains, Storm Drain, the Clog King and the flush, the Golden Main, endings, save/resume

<!-- note:begin t-030 -->
ASSESSMENT.md section 1, Shift 3, finale and secret district. Rising/draining water with underwater movement and bobbing flipped critters, pipe eel, bubble jelly, Pump Station; the dim board with lamp pools and lightning tells, grease beetle, mimic coin, Lights Out; the Clog King in three phases plus the rooftop escape climb; golden valves 7-8 and the Golden Main secret district with the true ending; credits and Overtime NG+; saves at each district start via utils/arcade/saves.ts (Ghost Trail is the reference). Target: first clear 45-60 minutes. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3517: Flooded Mains and Storm Drain at Midnight (tide, eels, jellies, dark board, lamps, beetles, mimics), Pump Station and Lights Out, the three- phase Clog King and the flush, endings, the Golden Main and true ending, and district- start saves with CONTINUE/NEW RUN.
<!-- note:end t-030 -->

## t-031 — Pipe Pals depth slice 5: two pals with their own feel, co-op and Versus, Overtime and Time Trial modes, medals

<!-- note:begin t-031 -->
ASSESSMENT.md section 1, last bullets of "Systems". Teal pal (longer bump reach) and pink pal (higher, floatier jump), selectable solo; same-device co-op through the cabinet players frames; Versus with playful bump-steals; Overtime endless score attack as the leaderboard main event; per- district Time Trial; Clean Sweep / Chain Master / Swift Fix medals with a medal board. Then update games.yaml (drop the old co-op/icy-platform follow-up comment) and the registry howTo. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3519: teal (longer bump reach) and pink (higher, floatier jump) pals chosen on a mode menu; same-device co-op (maxPlayers 2, shared pool of 6, partner bonks); Versus (one district, own tallies, STEAL!, fall costs points, winner card); Overtime endless score attack; per-district Time Trial with saved best times; Clean Sweep / Chain Master / Swift Fix medals (135) with a medal board, all kept in the save. Completes the Pipe Pals depth pass.
<!-- note:end t-031 -->

## t-032 — Prize Show Panic depth slice 5: Episode 4 Galaxy Parade, the Live Finale, the Grand Prize Vault, endings and save/resume

<!-- note:begin t-032 -->
ASSESSMENT.md section 2, episode 4, the Live Finale and bosses 7-9. Low-gravity momentum rooms, the rotating ring room, teleport doors; the Saucer Cam Mothership and the Conga Dragon; the Live Finale run with the Host's Prize Machine (wheel-chosen attack sets, telegraphed next spin, the host's dance-off last phase); the Grand Prize Vault for ten golden tickets and the true ending; credits, Rerun unlock, saves at each episode start. Target: first clear 60-75 minutes. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3523: Episode 4 Galaxy Parade (low-gravity rooms, the turning ring, teleport doors), the Saucer Cam Mothership and the Conga Dragon, the Live Finale with the Host's Prize Machine (wheel of attack sets, dance-off), the Grand Prize Vault for ten golden tickets, both endings and credits, the Rerun loop, and saves at each episode start with a continue card. Commercials! is a placeholder prize room until t-033.
<!-- note:end t-032 -->

## t-033 — Prize Show Panic depth slice 6: commercial-break mini-games, four contestants and co-op for up to four

<!-- note:begin t-033 -->
ASSESSMENT.md section 2, commercial breaks and contestants. Spin the Wheel, Catch the Prizes, Pie Dodge and Higher or Lower between episodes; Sparkle, Zippy, Boomer and Glimmer with their own sprites and feel; up to four contestants through the cabinet players frames. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth-pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3525: four contestants (Sparkle, Zippy, Boomer, Glimmer) with a pick card; co-op for up to four seats (maxPlayers 4; twin-stick stays solo, co-op seats aim where they move or B-lock); four commercial-break mini-games between episodes and mid-finale; team scaling with a 250M clamp; the season ends after its third rerun.
<!-- note:end t-033 -->

## t-034 — Prize Show Panic depth slice 7: Rerun and Marathon modes, episode select and medals

<!-- note:begin t-034 -->
ASSESSMENT.md section 2, modes. Rerun NG+ with remixed scripts and modifiers; Marathon endless rooms as the leaderboard main event; episode select after a clear; Flawless / Full Haul / Prime Time room medals with a medal board. Then update games.yaml and the registry howTo for the finished season. Silas, 2026-10-11: "We don't need to be 1:1 copies of these games, but we should be equally complex or more so", then on the plan: "expand both pitches to add even more to each, so we really are homages with even more inspired levels and gameplay depth." Spec: projects/kr-arcade/depth- pass/ASSESSMENT.md (read the game's section first). Riff on mechanics only; original layouts, names and lines; cartoon bonk/cheer only; no real money, no runtime LLM. Gameplay changes ARE in scope here (unlike t-021). Keep the 60 Hz seeded simulation, the score API and the attract pilot working (update the pilot for new mechanics). Content is data (district/episode/room definitions), not branches in the update loop. Verify: test:arcade-engine plus a deterministic campaign test, eslint/prettier, vue-tsc, Pixel and HD screenshots on the PR, and a pilot probe that shows runs still end.
Merged as kind_robots#3526: the mode card (Season, Rerun, Marathon, Episode select, Medal board); Rerun NG+ with deterministic per-room remixes; Marathon endless legs as the leaderboard main event; episode select after a clear; Flawless / Full Haul / Prime Time medals in every room (201) with a medal board; save v2 (v1 still reads); registry blurb and howTo for the finished season. Completes the Prize Show Panic depth pass.
<!-- note:end t-034 -->

## t-035 — Rescue Rally depth slice 1: Twin-stick and teeth

<!-- note:begin t-035 -->
CABINETS.md section 1, Rescue Rally (Robotron riff), slice 1 of 4: Twin-stick and teeth. The upgrade is "Citywide Reboot". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rescue-rally). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3540: twin-stick aim (registry twinStick), stompers, hypnos with glitched friends, sparkers, pylon shapes, escort-to-beacon rescues for a double bonus, 16 data-defined wave scripts and bigger actors; real-life pilot runs end in 7-10 min.
<!-- note:end t-035 -->

## t-036 — Rescue Rally depth slice 2: Neon Plaza, Toy Factory and the Shelter

<!-- note:begin t-036 -->
CABINETS.md section 1, Rescue Rally (Robotron riff), slice 2 of 4: Neon Plaza, Toy Factory and the Shelter. The upgrade is "Citywide Reboot". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rescue-rally). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3552: districts as data with Neon Plaza and the Toy Factory (conveyors, breakable crates), bosses The Big Wind-Up and The Jack-in-the-Box, the Reboot Squad chain, eight power-ups, the Shelter with thank-you hearts, save/resume per district, original music loops; maxPlausibleScore 5M to 20M from 60-minute probes.
<!-- note:end t-036 -->

## t-037 — Rescue Rally depth slice 3: Districts 3–5, the Glitch Core and the endings

<!-- note:begin t-037 -->
CABINETS.md section 1, Rescue Rally (Robotron riff), slice 3 of 4: Districts 3–5, the Glitch Core and the endings. The upgrade is "Citywide Reboot". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rescue-rally). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reconciled merged kind_robots#3569 at 4641ea14c26bef88b3b2841e5410a389d68e0025. Authoritative merge and all 29 completed original-head checks verified at 3e3efa4a6b0605b9367f349c6c69fbadad81b42d. Current code includes the three later districts, Glitch Core, golden chips, Reunion and endings. The dependent t-038 PR #3581 is receiving a separate complete-diff, save-path and rendered-controls review. This closes stale bookkeeping without claiming or duplicating implementation.
<!-- note:end t-037 -->

## t-038 — Rescue Rally depth slice 4: Co-op and the long rally

<!-- note:begin t-038 -->
CABINETS.md section 1, Rescue Rally (Robotron riff), slice 4 of 4: Co-op and the long rally. The upgrade is "Citywide Reboot". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rescue-rally). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reviewer reserved kind_robots#3581 with marker conductor-cycle-20261012T065000Z-rally-r9k2. Current head ea7fba57b6ea2ec5de895077271a45e272debe3a has all 28 checks completed green. Complete eight-file PR diff inspected, independently passed 20 cabinet suites including all five Rescue Rally suites, and actual menu/medal-board/co-op/revive renders fit 390/768/1440 widths. Parent t-037 was verified done through the task-event processor; no duplicate implementation. Await final fresh reviews/comments/head and merge using expected head SHA.

Merged kind_robots#3581 at a093d9a69ab7a58b426cb00ef7e23cfd75c22df2 using expected head ea7fba57b6ea2ec5de895077271a45e272debe3a after all 28 head checks completed green, required ruleset checks passed, and no blocking review remained. Full eight-file diff inspected; independent 20-cabinet suite and save round trips passed. Actual menu, full medal board, co-op and revive renders fit 390/768/1440 widths. Merge preserves Joust's separately merged registry. Catalog/TALKBACK and one bounded consumer-control kaizen follow. Fixture state is staged; full-site, deployment and human campaign duration are not claimed.
<!-- note:end t-038 -->

## t-039 — Battery Maze depth slice 1: The rules engine and the Friend Train

<!-- note:begin t-039 -->
CABINETS.md section 2, Battery Maze (Pac-Man riff), slice 1 of 4: The rules engine and the Friend Train. The upgrade is "The Charging Network". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug battery-maze). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3543: mazes as data (3 layouts) with per-maze heat tables, four original hunter rules replacing the classic's, overclock, shield cells, cornering and the eating slowdown, 10 roaming prize kinds, the Friend Train and Rewire switches.
<!-- note:end t-039 -->

## t-040 — Battery Maze depth slice 2: Power Phase 1 and the Charging Bay

<!-- note:begin t-040 -->
CABINETS.md section 2, Battery Maze (Pac-Man riff), slice 2 of 4: Power Phase 1 and the Charging Bay. The upgrade is "The Charging Network". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug battery-maze). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3554: Power Phase 1 as a board campaign (Cozy Charger, Toaster Works with conveyors and pop-up toast), DASH and MUNCH gremlins, the Gremlin Mama trap- bay boss, story comics as data, golden bolts, four power-ups, bolts and the Charging Bay shop, save/continue at each board card, original music loops.
<!-- note:end t-040 -->

## t-041 — Battery Maze depth slice 3: Power Phases 2 and 3, the Overload and the endings

<!-- note:begin t-041 -->
CABINETS.md section 2, Battery Maze (Pac-Man riff), slice 3 of 4: Power Phases 2 and 3, the Overload and the endings. The upgrade is "The Charging Network". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug battery-maze). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reconciled already-merged kind_robots#3560 at c7cc4c1a26478ea2788c649b58ddce9d7cfdbb87. Verified authoritative merge and all 29 completed original-head checks at bc254854c78eb3fbd4861268e8e2d5bc33c80549. Code includes all six boards, three bosses, golden bolts, Battery Garden, both endings and Overclocked. This closes stale bookkeeping and unblocks t-042, whose open #3579 receives a separate full diff/save/input review. Unlimited-life pilot estimates are not evidence of human first-clear duration.
<!-- note:end t-041 -->

## t-042 — Battery Maze depth slice 4: Together and versus

<!-- note:begin t-042 -->
CABINETS.md section 2, Battery Maze (Pac-Man riff), slice 4 of 4: Together and versus. The upgrade is "The Charging Network". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug battery-maze). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reviewer marker conductor-cycle-20261012T083000Z-battery-b7m4 reserves kind_robots#3579. Complete original eight-file diff and current head fd843d471fccdb4ce236d43548bcb2a8bd4da874 repair diff inspected. Independent full arcade suite passed 20 cabinets. Public-input save-consumer round trips verify 3/4-seat Tag gating for a toaster checkpoint and a step-0 later-lap save, including correct gremlin seats and preserved campaign checkpoint. Actual menu, full medals, co-op and saved-entry Tag render at 390/768/1440 without overflow. Old-head reproduction was superseded by the worker's concurrent repair, so passes stays 0. Await fresh current-head checks and blocking-review inspection before expected-head merge.

Merged kind_robots#3579 at 44b81865619eddd5400f98033c9e105b67408c1a using expected repaired head fd843d471fccdb4ce236d43548bcb2a8bd4da874 after all 28 checks completed successfully, required ruleset checks passed and no blocking review remained. Independent 20-cabinet suite passed; public-input save-consumer round trips verify toaster and step-0 later-lap checkpoints with both 3/4 seats, proper Tag actor assignment and preserved campaign checkpoint. Actual menu/full medal-board/co-op/saved Tag renderer fixtures fit 390/768/1440 widths. The older-head finding was superseded by a concurrent worker repair before final decision, so passes stays 0. Catalog and critique follow in a focused Conductor PR. No full-site, deployment or human campaign pacing claim.
<!-- note:end t-042 -->

## t-043 — Sink Suds depth slice 1: The basin engine and size-as-ammunition

<!-- note:begin t-043 -->
CABINETS.md section 3, Sink Suds (Bubbles riff), slice 1 of 4: The basin engine and size-as-ammunition. The upgrade is "The Big House Wash". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug sink-suds). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3536: six data-defined basins with their own water physics, the grime layer and CLEAN %, soap shots that trap pests on chains, beatable brushes, the Sponge, the Drain Gremlin and a size-faced bubble.
<!-- note:end t-043 -->

## t-044 — Sink Suds depth slice 2: Wash Cycle 1 and the Soap Shop

<!-- note:begin t-044 -->
CABINETS.md section 3, Sink Suds (Bubbles riff), slice 2 of 4: Wash Cycle 1 and the Soap Shop. The upgrade is "The Big House Wash". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug sink-suds). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3548: the room engine with save and continue, Kitchen Sink and Bath Time with their special basins (Dish Stack, Duck Round-up), the scum slug and loofah, six power-ups, soap bars, the Soap Shop, golden soaps and the Bristleton boss.
<!-- note:end t-044 -->

## t-045 — Sink Suds depth slice 3: Wash Cycles 2 and 3, the Grime King and the endings

<!-- note:begin t-045 -->
CABINETS.md section 3, Sink Suds (Bubbles riff), slice 3 of 4: Wash Cycles 2 and 3, the Grime King and the endings. The upgrade is "The Big House Wash". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug sink-suds). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3555: Laundry Drum, Fish Tank, Birdbath and Car Wash rooms with their pests and special basins, the Mossback and Grime King bosses, the endings and credits, the golden-soap palace true ending and Deep Clean; maxPlausibleScore 3M to 10M (probes topped at 2.2M after 80 min).
<!-- note:end t-045 -->

## t-046 — Sink Suds depth slice 4: Bubble Buddies and Suds Sumo

<!-- note:begin t-046 -->
CABINETS.md section 3, Sink Suds (Bubbles riff), slice 4 of 4: Bubble Buddies and Suds Sumo. The upgrade is "The Big House Wash". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug sink-suds). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-10-11 PT review: kind_robots#3558 remains unmerged. All 28 head checks passed/allowed skips and npm run test:arcade-engine passed (14 cabinet suites), but a direct behavior probe reproduced lost best-time persistence after New Wash from a valid saved room checkpoint. See PR comment https://github.com/silasfelinus/kind_robots/pull/3558#issuecomment-6115161917. Quality rejection, pass 1; reuse the existing implementation branch, repair persistence and verify reload. No human action required.

Kind Robots Sink Suds PR #3558 merged as 0d0f24020ec4f385431b8babd44d912e267308de after all 27 final-head workflow checks passed. The previously documented New Wash to Squeaky Clean persistence defect was fixed and a reload regression case added. This concludes depth slice 4 on main; a self-hosted deployment is not established by the merge.

Reviewer verified the repaired merged Sink Suds result at 0d0f24020ec4f385431b8babd44d912e267308de, original final head 44d84f3191733fafde053ed5b9543a10eba8d879, all 29 completed head check runs without failure. The independent original saved-checkpoint New Wash -> Squeaky Clean -> finish -> withSave/JSON/sanitizeSaves -> reload probe now preserves the new best, old time, medals, reached rooms, golden soap, skin and clear, and resets only the campaign checkpoint. Repair diff against the reviewed old head inspected. Keep passes 1 as historical quality rejection; remove obsolete retry_context through the focused reviewed closeout PR. This adds missing completion learning without duplicating implementation or a claim. No deployed runtime or 40-50 minute human campaign target is inferred.
<!-- note:end t-046 -->

## t-047 — Butterfly Joust depth slice 1: Party and pond

<!-- note:begin t-047 -->
CABINETS.md section 4, Butterfly Joust (Joust riff), slice 1 of 4: Party and pond. The upgrade is "The Four Gardens Tourney". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-joust). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3539: the Jousting Party for 2-4 riders (Co-op with team bonus and knock-and-rescue, 3-minute Last Butterfly Flapping), announced Survival / Gladiator / Cocoon / Storm / Team waves, the Pond Frog, Carriers, Air Combo and Charge Joust (B), and the Thundercap's open-eye check; registry maxPlayers 4.
<!-- note:end t-047 -->

## t-048 — Butterfly Joust depth slice 2: Arena engine, Sunset Pond and Spring Meadow

<!-- note:begin t-048 -->
CABINETS.md section 4, Butterfly Joust (Joust riff), slice 2 of 4: Arena engine, Sunset Pond and Spring Meadow. The upgrade is "The Four Gardens Tourney". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-joust). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3551: the arena engine as data (crumbling, folding and drifting ledges, puffs, thermals, wind), Sunset Pond retuned and Spring Meadow, the glider, twin riders and pollen bomber, champions Sir Bumbleton and the Dandelion Duchess, the Wing Garden pollen shop, save/resume at each arena and a Tourney / Classic Pond / Versus mode card.
<!-- note:end t-048 -->

## t-049 — Butterfly Joust depth slice 3: Heights, Orchard, Snowfield and the Moon Garden

<!-- note:begin t-049 -->
CABINETS.md section 4, Butterfly Joust (Joust riff), slice 3 of 4: Heights, Orchard, Snowfield and the Moon Garden. The upgrade is "The Four Gardens Tourney". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-joust). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reconciled already-merged kind_robots#3559 at 80db6b0f69c3c96b7f1c76fcc943a15c930ae129. Authoritative merge and all relevant original-head checks at de8d7a945aa6d63f8ad0f18d9021d8ec09fb756f verified. Current main includes Heights, Orchard, Snowfield, Moon Garden, champions, petals/endings and Circuit. This closes stale bookkeeping, not new work or a deployment. Unblock t-050, whose implementation is also already merged and is receiving a separate complete-diff/current-main audit.
<!-- note:end t-049 -->

## t-050 — Butterfly Joust depth slice 4: Medals and the endless pond

<!-- note:begin t-050 -->
CABINETS.md section 4, Butterfly Joust (Joust riff), slice 4 of 4: Medals and the endless pond. The upgrade is "The Four Gardens Tourney". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-joust). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reviewer audited already-merged kind_robots#3575 at 38dc1a0b028a888cf62b0c88c5881c93249428da after reconciling dependency t-049. Complete eight-file diff inspected; all 28 original PR-head checks completed successfully at 2639814ee0a7acf75716b55707d4ab2431078cd5. Independently passed all 19 cabinet suites on current main, including medal/save/endless and both ending paths. Actual canvas menu, empty/populated medal boards and Endless Pond rendered at 390/768/1440 widths without horizontal overflow. Isolated renderer fixtures are not full-site or deployed-runtime verification. Catalog and TALKBACK closeout follows in a focused Conductor PR. No deployment performed; full-campaign pacing remains separately measurable.
<!-- note:end t-050 -->

## t-051 — Kindness Gauntlet depth slice 1: A menagerie

<!-- note:begin t-051 -->
CABINETS.md section 5, Kindness Gauntlet (Gauntlet II riff), slice 1 of 4: A menagerie. The upgrade is "The Deep Archive". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug kindness-gauntlet). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3537: eight new glitch kinds with three-tier generators, the Mainframe's voice panel, sparkable snacks, spark-to-share, the Hug Token and seat scores; real-life pilot runs end on floors 6-17.
<!-- note:end t-051 -->

## t-052 — Kindness Gauntlet depth slice 2: The first two wings

<!-- note:begin t-052 -->
CABINETS.md section 5, Kindness Gauntlet (Gauntlet II riff), slice 2 of 4: The first two wings. The upgrade is "The Deep Archive". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug kindness-gauntlet). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3550: the first two wings (12 floors plus 2 Lost & Found floors), Vault and Library tricks, the Worm, the Big Bluescreen, the Card Sorter and Twin Reels, charms and chips, floor secrets and per-wing save with a continue offer.
<!-- note:end t-052 -->

## t-053 — Kindness Gauntlet depth slice 3: The middle wings

<!-- note:begin t-053 -->
CABINETS.md section 5, Kindness Gauntlet (Gauntlet II riff), slice 3 of 4: The middle wings. The upgrade is "The Deep Archive". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug kindness-gauntlet). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3556: the Arcade Basement and Cloud Atrium wings (16 floors, all six tricks), the Blinker and Pop-up wizard, helper drones, the Attract Mode and Cloud Bank bosses with phase tests, and Memory Cards in the save.
<!-- note:end t-053 -->

## t-054 — Kindness Gauntlet depth slice 4: The Core and the modes

<!-- note:begin t-054 -->
CABINETS.md section 5, Kindness Gauntlet (Gauntlet II riff), slice 4 of 4: The Core and the modes. The upgrade is "The Deep Archive". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug kindness-gauntlet). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3561: the Core (floors 33-40), the Old Mainframe finale in three phases, the plain and true endings, Descent, Reboot (New Game+), the Endless Archive, Lost & Found, Score Duel and the medal board. A save review before merge found that quitting during the credits lost the clear and the Reboot unlock; the fix records the clear as the ending starts and keeps the Endless best depth per floor, with round-trip tests. Kindness Gauntlet's m8 depth pass is complete.
<!-- note:end t-054 -->

## t-055 — Butterfly Blaster depth slice 1: Flight and the living swarm

<!-- note:begin t-055 -->
CABINETS.md section 6, Butterfly Blaster (Asteroids riff), slice 1 of 4: Flight and the living swarm. The upgrade is "The Rainy Season". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-blaster). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3576: swarms flock to lit huts and regroup when split, huts take bites with a dawn tally, the Rainbow Lasso, chains, anti-lurk, the flutter-dash and long hop with Brave Hop, the heartbeat score with the last-mosquito sprint, and the wriggler, skimmer and needle with breeding pools.
<!-- note:end t-055 -->

## t-056 — Butterfly Blaster depth slice 2: Moon 1, the river map and the Clinic

<!-- note:begin t-056 -->
CABINETS.md section 6, Butterfly Blaster (Asteroids riff), slice 2 of 4: Moon 1, the river map and the Clinic. The upgrade is "The Rainy Season". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-blaster). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3587: the season engine and river map, Riverbend (Lantern Walk) and Rice Terraces (wind, Tip the Pots), AMI's six-item kit, the Clinic with thank-you beads and the Hum in three phases; saves at every night, boss, Clinic and purchase with round-trip tests.
<!-- note:end t-056 -->

## t-057 — Butterfly Blaster depth slice 3: Moons 2 and 3, the bosses and the endings

<!-- note:begin t-057 -->
CABINETS.md section 6, Butterfly Blaster (Asteroids riff), slice 3 of 4: Moons 2 and 3, the bosses and the endings. The upgrade is "The Rainy Season". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-blaster). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reviewer quality pass 1 on October 12, 2026 at 3:46 AM PT. Conductor#6040 records the independently reproduced earned cleared/zero flag loss on B New Season, exact retry_context and TALKBACK. Return the task to ready and release ownership; retain kind_robots#3596 for the original worker's focused repair. Existing full arcade command passed 30 cabinet suites and 28 head checks were green, but the public New Season save-consumer transition loses earned ending history. No duplicate implementation, new human gate or deployment. Read retry_context and PR feedback before re-claiming, preserve completion flags and test both endings.

Recovery of quality pass1 from already-merged kind_robots#3596: preserve earned cleared/zero/threads before the first checkpoint, including B New Season and step-zero reload. Focused runtime and actual input/save-consumer regressions prepared on worker/kr-arcade-t057-profile-recovery-c9f2. Original-code red reproduced; Finale, full arcade engine (33 cabinet suites), targeted ESLint/Prettier, and six native Chromium actual keyboard/touch/localStorage/reload/play renders at390/768/1440 passed. Browser uses staged earned ending profiles, not a claimed full human campaign playthrough. Existing Moons/bosses/endings retained; CI/merge still pending. Daily five ledger unchanged.

Merged silasfelinus/kind_robots#3646 at a4196c625b03be48bcc468b4de0848ef8bb236f5 using expected head f3d4acf4fbdbfc5eaa86a5358a8f1709d29f38a6 after all28 actual head checks completed success, including required TypeScript/Contract verifiers/verify. Complete final diff and reviews checked; no blocking review or approval requirement, no bypass. Main runtime matches repaired blob12b55a257 and obsolete branch verified404. New Season and step-zero reload retain earned dawn/Zero Night history; Continue retains current-run resources. Original runtime red and B-only mutation fails intended reload assertion. Focused strict tsc/Finale/ESLint/Prettier/full33cabinet engine and six actual Chromium keyboard/touch/storage/reload/play cases passed. Existing audited later regions/bosses/endings retained; slice3 complete, co-op/modes remain t058. Staged fixtures are not human45-60minute pacing or deployment evidence. Historical quality pass1 retained; retry_context resolved, implementation link3646, one targeted retirement kaizen t152 awaits dependency release. Daily five ledger untouched.
<!-- note:end t-057 -->

## t-058 — Butterfly Blaster depth slice 4: Together and forever

<!-- note:begin t-058 -->
CABINETS.md section 6, Butterfly Blaster (Asteroids riff), slice 4 of 4: Together and forever. The upgrade is "The Rainy Season". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug butterfly-blaster). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Co-op Flight (2-4 seats, team lasso) shipped via kind_robots#3702 (CI 17/17 green, merge 3204971); modes/medals via #3699.
<!-- note:end t-058 -->

## t-059 — Bumper Bubbles depth slice 1: Bubble physics and the first two wings

<!-- note:begin t-059 -->
CABINETS.md section 7, Bumper Bubbles (Bubble Bobble riff), slice 1 of 5: Bubble physics and the first two wings. The upgrade is "The Hundred Floors of Fizzwick Tower". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug bumper-bubbles). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3580: Fizzwick Tower's floor engine with wings 1-2 (floors 1-20) as ASCII data with air currents and screen wrap, bubble riding, cluster pops on the 1k-to-64k treat ladder, Old Flat Fizz, FRIEND letter bubbles, six grumps, gumdrop springs, the Gum tap and a save at every wing start.
<!-- note:end t-059 -->

## t-060 — Bumper Bubbles depth slice 2: Special bubbles, flavours, items and Wings 3–4

<!-- note:begin t-060 -->
CABINETS.md section 7, Bumper Bubbles (Bubble Bobble riff), slice 2 of 5: Special bubbles, flavours, items and Wings 3–4. The upgrade is "The Hundred Floors of Fizzwick Tower". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug bumper-bubbles). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3591: Splash, Zap and Toasty special bubbles, the Float, Fizz and Frost taps, ten hidden-condition items, Wings 3-4 with water channels, low gravity and four new grumps, THE BIG CORK on floor 25, and the floor-20 and floor-40 pantries with recipe cards saved when found.
<!-- note:end t-060 -->

## t-061 — Bumper Bubbles depth slice 3: Wings 5–7

<!-- note:begin t-061 -->
CABINETS.md section 7, Bumper Bubbles (Bubble Bobble riff), slice 3 of 5: Wings 5–7. The upgrade is "The Hundred Floors of Fizzwick Tower". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug bumper-bubbles). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Reviewed kind_robots#3594 at 0743bd95a0053eba80182276751e883e53a67f9f on October 12 PT: complete 14-file diff, all 30 independent cabinet suites, native renderer and third-pantry save consumer at 390/768/1440 widths. All 28 current-head checks completed successfully, required checks satisfied, no blocking review. Awaiting expected-head merge and verified closeout; no deployment.

October 12 PT: kind_robots#3594 merged at 88be96280033234491863ef8227f90ce3d70b391 with expected head 0743bd95a0053eba80182276751e883e53a67f9f. All 28 current-head checks completed successfully, required checks satisfied, no blocking review. Independent 30 cabinet suites and native renderer/third-pantry save Continue at 390/768/1440 passed. The earlier done event was consumed as STALE because the review event accidentally carried a future literal timestamp; this clock-observed event follows that timestamp and must be verified applied. Slice 3 only, no deployment or human pacing claim.
<!-- note:end t-061 -->

## t-062 — Bumper Bubbles depth slice 4: Wings 8–10 and the endings

<!-- note:begin t-062 -->
CABINETS.md section 7, Bumper Bubbles (Bubble Bobble riff), slice 4 of 5: Wings 8–10 and the endings. The upgrade is "The Hundred Floors of Fizzwick Tower". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug bumper-bubbles). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged kind_robots#3649 at 41a1a40680a2c6da1532a0406fb5061d181c1d9a: Wings 8-10, the Jelly Mould (75), the Grumble Fizz King (100), pantries 80/90 and the solo/co-op/true endings. All 28 PR checks green on head 9cb4831. Local suites for slices 1-4 pass; no Chromium screenshots or human pacing claim. Co-op endings need slice 5 (registry maxPlayers). Registry maxPlausibleScore raised to 20M.
<!-- note:end t-062 -->

## t-063 — Bumper Bubbles depth slice 5: Co-op and the extra modes

<!-- note:begin t-063 -->
CABINETS.md section 7, Bumper Bubbles (Bubble Bobble riff), slice 5 of 5: Co-op and the extra modes. The upgrade is "The Hundred Floors of Fizzwick Tower". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug bumper-bubbles). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Shipped silasfelinus/kind_robots#3703 (squash fee28b2, 17/17 checks green): mode menu (Floor Select, Pop Party, Endless Fizz, Time Trial, Star Board), stars/wing medals/best times in the save, maxPlayers 4. Slice 5 of 5; registry blurb/howTo updated.
<!-- note:end t-063 -->

## t-064 — Cable Crawler depth slice 1: Maze engine, surge and the Power Strip

<!-- note:begin t-064 -->
CABINETS.md section 8, Cable Crawler (Nibbler riff), slice 1 of 5: Maze engine, surge and the Power Strip. The upgrade is "The Mainframe Odyssey". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cable-crawler). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3585: authored mazes, the Plug-In Surge, three glitches, golden bytes, the Starfield Screensaver and the Surge Protector boss; maxPlausibleScore 2M to 25M from a 2-hour probe that peaked at 9.3M.
<!-- note:end t-064 -->

## t-065 — Cable Crawler depth slice 2: RAM Rows and the Cooling Fan

<!-- note:begin t-065 -->
CABINETS.md section 8, Cable Crawler (Nibbler riff), slice 2 of 5: RAM Rows and the Cooling Fan. The upgrade is "The Mainframe Odyssey". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cable-crawler). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

October 12 PT: Conductor#6046 merged retry metadata at a09034fea3e02848026036d6fbf010896813a898 after 25 completed current-head checks passed. Quality pass 1: legitimate earned spare count exceeds its own save reader domain, dropping Continue at 100 lives below the 60M score ceiling; exact reproduction and repair requirements in retry_context and kind_robots#3593 comment 6126370861. Release ownership, retain the original implementation PR for its worker's scoped repair; no duplicate implementation or human gate. Independent full arcade run passed 30 cabinet suites, but this boundary remains unresolved. No deployment or publication.

Focused recovery of recorded quality pass1: original kind_robots#3593 is already merged, but live source still awards unbounded spare cables and its strict save reader rejects above99/clamps accepted earned counts to the Workbench purchase cap9. No open Cable PR or overlapping task claim. Preserve existing RAM/Fan mechanics, strict validation and purchase ceiling; reproduce legitimate score-award/save/Continue boundary before repair. Daily five forOctober13PT already evidenced separately. Local role selector used stale checkout/no GitHub token, so live connected PRs/claims and current source supersede its outdated audit signal.

Quality-pass1 recovery for already-merged kind_robots#3593 prepared on worker/kr-arcade-t065-save-recovery-d7p2. Score-awarded spares use the existing strict99 save domain; Workbench purchases remain capped9, earned10..99 survive reload without clamping. Actual score-path tests reproduce old10-to9 loss and100-cable overflow separately; repaired boundary matrix8/9/10/98/99, publicA/Start Continue, bytes/kit, post-cap actual battery loss and re-earn, and unchanged invalid-count rejection pass. Full35cabinet arcade command, strict scoped tsc, ESLint/Prettier and nine native Chromium actual touch/keyboard/storage/repeatedContinue/render cases390/768/1440 pass. Staged score-award/byte fixtures do not prove human50-60minute pacing or deployment. Existing RAM/Fan implementation retained; PR/CI/merge pending. Daily five ledger unchanged.

Verified merged kind_robots#3654 at 0c8684c31b732f22a8205df2c6c82a6b073b73cd; all28 actual final-head checks passed at1bec4f0a4dc6733f1c8663bde023c17045be5e77, including Contract verifiers38491262753 and full-project TypeScript38491262692. Main matches all three repaired source/test blobs and implementation branch is deleted. Scoped earned-spare recovery preserves10..99 on Continue and prevents invalid100 checkpoints without weakening save validation or changing Workbench purchase9. Full35-cabinet engine and nine native browser cases passed in implementation cycle. Conductor#6150 merged at8047a56e98a7ee828cd854abc08972d17732f79e after24 success plus one intentional skip; metadata, append-only audit and single t-153 follow-up verified. Retain historical quality pass1, release ownership and dependent work; daily five remain separately complete. No publication, deployment or human pacing claim.
<!-- note:end t-065 -->

## t-066 — Cable Crawler depth slice 3: The Sound Card and the Graphics Card

<!-- note:begin t-066 -->
CABINETS.md section 8, Cable Crawler (Nibbler riff), slice 3 of 5: The Sound Card and the Graphics Card. The upgrade is "The Mainframe Odyssey". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cable-crawler). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome." PART 1 2026-10-14: the Sound Card (beat gates, speaker cones, echo, noise gnats, Equaliser, the Subwoofer, five mazes, music, art) in silasfelinus/kind_robots#3690. REMAINING for this task: the Graphics Card (picture-reveal boards, scanlines, glitch sprite, z-fighter wall, Paint Screensaver, The Glitch rival-cable boss). Keep ready until that part ships.
PART 2 2026-10-15: the Graphics Card (picture boards, scanline, glitch sprites, z-fighter walls, Paint, The Glitch rival-cable boss) shipped in silasfelinus/kind_robots#3695 after all 17 CI checks passed (squash 0b132a5). Pilot- validated mazes; new verifyCabinetCableCrawlerGraphicsCard test. Slice 3 complete (Sound Card #3690 + Graphics Card).
<!-- note:end t-066 -->

## t-067 — Cable Crawler depth slice 4: The CPU Core, the BIOS and the endings

<!-- note:begin t-067 -->
CABINETS.md section 8, Cable Crawler (Nibbler riff), slice 4 of 5: The CPU Core, the BIOS and the endings. The upgrade is "The Mainframe Odyssey". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cable-crawler). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
PART 1 SHIPPED (kind_robots#3712, merged 7788778): CPU Core component (5 mazes, clock cycles, interrupts, rival cables, Sleepy Kernel, boot ending, no Screensaver). REMAINING for t-067: the secret BIOS component (3 green-screen mazes, text-mode self-rewriting walls, Boot Loader true boss, unlocked by all golden bytes), the true ending, and medals/medal boards (No Bites, Big Surge, Battery Saver).
PART 2 SHIPPED 2026-10-17 (kind_robots#3792, squash 63f53db, CI green): secret BIOS component (3 green-screen mazes, Boot Loader boss with 3 checksum sockets and line-by- line wall rewrites, opened by all 30 golden bytes), true ending, and No Bites / Big Surge / Battery Saver maze medals saved with the run. Test: utils/scripts/verifyCabinetCableCrawlerBios.test.ts.
<!-- note:end t-067 -->

## t-068 — Cable Crawler depth slice 5: Multiplayer and the extra modes

<!-- note:begin t-068 -->
CABINETS.md section 8, Cable Crawler (Nibbler riff), slice 5 of 5: Multiplayer and the extra modes. The upgrade is "The Mainframe Odyssey". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cable-crawler). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

PART 1 SHIPPED 2026-10-18 (kind_robots#3844, squash 2701210, 18/18 checks green): mode select (selectScreen), Marathon (33-maze cycle, speed ramp, shrinking clock, nine-digit counter, Odyssey save untouched) and Maze Trials (time attack on cleared mazes, best times in the save). Test: utils/scripts/verifyCabinetCableCrawlerModes.test.ts. REMAINING for t-068: Tangle (2-4 cables, Team and Race through players frames, registry maxPlayers), then the registry blurb, howTo and games.yaml entry.

2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI
checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport
and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human
pacing claimed.
<!-- note:end t-068 -->

## t-069 — Seed Lander depth slice 1: Flight core

<!-- note:begin t-069 -->
CABINETS.md section 9, Seed Lander (Lunar Lander riff), slice 1 of 5: Flight core. The upgrade is "The Great Replanting". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-lander). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3589: wide scrolling islands with a zoom-to-land camera, Feather/Soft/Bumpy/Bonk landing ranks with a streak, x1-x5 beds, Hop, the tether winch, sun per mission with sunflowers and a steerable parachute, Breezy/Standard/Gale tiers, the MissionSpec data format and a rebuilt Free Flight with hazard unlocks.
<!-- note:end t-069 -->

## t-070 — Seed Lander depth slice 2: Meadow Isle and Windmill Downs

<!-- note:begin t-070 -->
CABINETS.md section 9, Seed Lander (Lunar Lander riff), slice 2 of 5: Meadow Isle and Windmill Downs. The upgrade is "The Great Replanting". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-lander). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

October 12 PT: Conductor#6049 merged first-mission repair metadata at 0a1877b5a2215dbf56040697936eb9bc691b7421 after 25 final-head checks completed successfully, expected-head merge and no blocking review. Quality pass 1: actual meadow-1 acorn collection saves nectar=5 at island=0/mission=0, but reload has no Continue and public A overwrites it with a new campaign's zero nectar while keeping the acorn collected. Exact reproduction and repair requirements are in retry_context and kind_robots#3595 comment 6127390759. Release ownership, retain the original implementation PR for its worker's scoped repair. Independent 30 cabinet suites and 28 implementation checks passed but miss this initial boundary. No duplicate implementation, human gate, deployment or publication.

Recover recorded quality pass1 first-mission checkpoint. Original kind_robots#3595 merged, no open Seed repair PR or overlapping task claim; live constructor still omits island0/mission0 Continue. Preserve profile-only Free Flight and explicit New Replanting semantics. Daily five separately complete; no deployment/publication.

Focused first-mission recovery implemented on worker/kr-arcade-t070-initial-save-h6p4. Actual authored acorn red reproduced nectar5-to0; validated campaign checkpoint marker preserves first-mission Continue, legacy campaign-resource inference and profile-only Free Flight distinction. Actual partial-planting, A/Start repeated Continue, Free Flight detour, explicit New Replanting and malformed-marker tests pass. Full35-cabinet arcade command, strict scoped TypeScript, ESLint/Prettier and six native actual input/localStorage/render cases390/768/1440 pass; durable screenshots committed. No deployment or human campaign pacing claim; PR/head CI pending, daily five separate.

Reconciled 2026-10-14: PR kind_robots#3595 merged 2026-10-12T21:48:23Z.
<!-- note:end t-070 -->

## t-071 — Seed Lander depth slice 3: Waterfall Gorge and Firefly Caverns

<!-- note:begin t-071 -->
CABINETS.md section 9, Seed Lander (Lunar Lander riff), slice 3 of 5: Waterfall Gorge and Firefly Caverns. The upgrade is "The Great Replanting". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-lander). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome." PART 1 SHIPPED 2026-10-15 (kind_robots #3705, squash 698b6af): Waterfall Gorge island (waterfalls, drip stalactites, pebble rollers, Water mission, Geyser Tortoise). REMAINING: Firefly Caverns (island 4: dark caves with puff-glow light radius, relightable lanterns, crystal bumpers, spore puffballs, bumble buoys, Rescue + Lantern Run missions, Glowworm Queen boss), Free Flight use of the new hazards (BUILT_HAZARDS), and Pixel/HD screenshots. Attract pilot does not finish the tortoise boss.
PART 2 SHIPPED 2026-10-15 (kind_robots #3707, squash 5311ea4): Firefly Caverns (dark caves, crystal bumpers, spore puffballs, Lantern Run, Rescue, Glowworm Queen) and Free Flight now fields waterfalls/drips/pebbles/spores. Not done: bumble buoys, Pixel/HD screenshots.
<!-- note:end t-071 -->

## t-072 — Seed Lander depth slice 4: Storm Shelf, Moon Garden and the Seed Vault

<!-- note:begin t-072 -->
CABINETS.md section 9, Seed Lander (Lunar Lander riff), slice 4 of 5: Storm Shelf, Moon Garden and the Seed Vault. The upgrade is "The Great Replanting". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-lander). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
PART 1 SHIPPED 2026-10-16 (kind_robots #3732, squash b5b2c45): Storm Shelf island (5 missions, storm sky, gravity 1.0-1.12) and the Thunderhead boss (drifting tops, telegraphed lightning, hail bounce) with pilot probe test. REMAINING: Moon Garden (low- gravity, dust devils, meteor drizzle, Old Lander towing finale), the Seed Vault secret island, credits/endings, Gale Season New Game+, free-standing lightning cloud and hail hazards, true wet-pod weight.
CLOSED 2026-10-20: Moon Garden, Old Lander, Seed Vault, Gale Season already on kind_robots main (verified by tests); Storm Shelf lightning clouds + wet-pod rain weight shipped in kind_robots#3923 (squash dac2a72).
<!-- note:end t-072 -->

## t-073 — Seed Lander depth slice 5: Two pods and the modes

<!-- note:begin t-073 -->
CABINETS.md section 9, Seed Lander (Lunar Lander riff), slice 5 of 5: Two pods and the modes. The upgrade is "The Great Replanting". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-lander). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome." PART 1 SHIPPED (kind_robots#3924, merged 24076bf): Daily Hill, per-mission Time Trial, mastery ranks (seedLander/modes.ts). REMAINING: maxPlayers 2 Tandem co-op (shared cargo, double-plant bonus), Relay, medal boards.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-073 -->

## t-074 — Ribbon Riders depth slice 1: The riding feel and the wrap-up

<!-- note:begin t-074 -->
CABINETS.md section 10, Ribbon Riders (Tron light cycles riff), slice 1 of 4: The riding feel and the wrap-up. The upgrade is "The Lantern Festival Circuit". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug ribbon-riders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Merged as kind_robots#3592: a 48x48 grid with bigger animated bikes, brake and turbo, slipstream chains and whiskers, the wrap-up rule, six pickups, six rival personalities, the arena data format with six Midway arenas, and the music loop.

Independent reviewer audit on October 12, 2026 at 2:53 AM PT confirmed kind_robots#3592 merged at 76061205dbe9e441b91d0eb44f7ac6745238368e, current head 8b84c29e6ab32e4a78ef43f7d53d0c858aee96df with all 29 checks completed green. Read the complete ten-file diff and first-slice specification. All 29 cabinet suites passed independently; actual native renderer at 390/768/1440 widths showed public-steering wrap capturing a rival and awarding area score, plus timed-gate and Pier arenas without overflow. Fixtures use staged arena state, not live deployment or human campaign pacing evidence. First slice accepted; later fairgrounds/bosses/co-op remain separate tasks. Clear residual owner on already-done t-074 and add the missing idempotent completion learning.
<!-- note:end t-074 -->

## t-075 — Ribbon Riders depth slice 2: The first two fairgrounds

<!-- note:begin t-075 -->
CABINETS.md section 10, Ribbon Riders (Tron light cycles riff), slice 2 of 4: The first two fairgrounds. The upgrade is "The Lantern Festival Circuit". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug ribbon-riders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-01 PT claim-staleness assessment (Silas: stale claims are more likely finished- but-unrecorded than abandoned): no slice-2 (first two fairgrounds / Lantern Festival Circuit) PR found; only slice 1 (#3592) and extra arenas (#3852, #3857). Released for pickup.
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-075 -->

## t-078 — Brick Bloom depth slice 1: The bloom core

<!-- note:begin t-078 -->
CABINETS.md section 11, Brick Bloom (Breakout / Arkanoid riff), slice 1 of 5: The bloom core. The upgrade is "The Glasshouse Grand Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug brick-bloom). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-10-13: Slice 1 shipped in kind_robots#3643 (squash 9dcf56f, Contract Tests green on attempt 2 after a 15-min job timeout on attempt 1). Authored walls (12), Bloom Bed, Pollen Chain, Last-Crate Rush with Bumble, Leaf Curl, ball heat, roof chime, sprout/hinge/puffball crates, R/T/Q seeds. Pilot probe seeds 5/9/13: last three crates 3.7-10.5 s (target <30 s). verifyCabinetBrickBloom.test.ts added; test:arcade-engine 34 suites, vue-tsc, eslint, prettier clean. No saves/co-op yet (later slices).
Reconciled 2026-10-14: slice 1 PR kind_robots#3643 merged 2026-10-13T21:48:27Z; later slices tracked as t-079+.
<!-- note:end t-078 -->

## t-079 — Brick Bloom depth slice 2: Seedling House and Vine Hall

<!-- note:begin t-079 -->
CABINETS.md section 11, Brick Bloom (Breakout / Arkanoid riff), slice 2 of 5: Seedling House and Vine Hall. The upgrade is "The Glasshouse Grand Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug brick-bloom). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
PART 2 SHIPPED (kind_robots#3725, merged): Grand Tour wires Seedling House + Vine Hall into the cabinet by vent (last-crate side picks the vent), root (2 hits), vine (pulls neighbours down), trellis (breaks from below only) crates and sprites, with tests. PART 3 SHIPPED (kind_robots#3948, merged): pollen mite was already in; snail bot now patrols Vine Hall (2 hits, 150 x stage). REMAINING: ladybot ring, Mister Mulch, The Tangle Rose, Potting Bench, golden seeds 1-2, house map screen, save/resume via saves.ts.
2026-11-15 PT: shipped in silasfelinus/kind_robots#5202 (squash 53db9ed); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-079 -->

## t-080 — Brick Bloom depth slice 3: Cactus Dome and Lily Pond House

<!-- note:begin t-080 -->
CABINETS.md section 11, Brick Bloom (Breakout / Arkanoid riff), slice 3 of 5: Cactus Dome and Lily Pond House. The upgrade is "The Glasshouse Grand Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug brick-bloom). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Recovery review checkpoint for PR silasfelinus/kind_robots#5211, merged at 947a9770897c41403a6be99b5fee1ef9fd8c6ac7 after the browser check passed on its latest rerun. All nine PR checks completed successfully.

Completed by merged Kind Robots PR #5211 (squash SHA 947a9770897c41403a6be99b5fee1ef9fd8c6ac7); current check attempts were green, including the rerun of the intermittently failing Rescue Rally suite. One separate regression-test timing hardening PR #5217 is in progress.
<!-- note:end t-080 -->

## t-083 — Pixel Hop depth slice 1: The board and rule engine

<!-- note:begin t-083 -->
CABINETS.md section 12, Pixel Hop (Q*bert riff), slice 1 of 5: The board and rule engine. The upgrade is "The Painted Planets". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug pixel-hop). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-01 PT claim-staleness assessment (Silas: stale claims are more likely finished- but-unrecorded than abandoned): slice 1 (board and rule engine) merged in kind_robots#3644, with follow-on rule work in #3788/#3817/#3829/#3837. Claim never closed.
<!-- note:end t-083 -->

## t-084 — Pixel Hop depth slice 2: Candy Comet and Rondo Ring

<!-- note:begin t-084 -->
CABINETS.md section 12, Pixel Hop (Q*bert riff), slice 2 of 5: Candy Comet and Rondo Ring. The upgrade is "The Painted Planets". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug pixel-hop). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-01 PT: dependency t-083 closed done in the stale-claim reconciliation; promoted to ready.
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-084 -->

## t-088 — Glitch Garden depth slice 1: Prism core and the classic's missing rules

<!-- note:begin t-088 -->
CABINETS.md section 13, Glitch Garden (Centipede riff), slice 1 of 5: Prism core and the classic's missing rules. The upgrade is "The Four Seasons of the Glitch". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug glitch-garden). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Part 1 (kind_robots#3731): slime snail, glitched lamps, plunge, side-crawlers, lamp creep, wave palettes, beetle speed cap, dead lamps curve retired. Remaining for slice 1: prism flower powers (pink/gold/cyan/violet, up to two per beam), sprinkler cans with chaining, patch multiplier, data-driven garden format, double-density sprites, pilot probe waves 1-10 and Pixel/HD screenshots.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5199 (squash 7dd5098), all CI checks green (TypeScript, contract shards 1-4, cabinet viewport, Rescue Rally cabinet contract). Lane evidence in the PR body; staged fixtures only, no human pacing claimed.
<!-- note:end t-088 -->

## t-089 — Glitch Garden depth slice 2: Spring and Summer

<!-- note:begin t-089 -->
CABINETS.md section 13, Glitch Garden (Centipede riff), slice 2 of 5: Spring and Summer. The upgrade is "The Four Seasons of the Glitch". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug glitch-garden). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-089 -->

## t-093 — Lantern Swarm depth slice 1: Formation engine and the Rooftop Festival

<!-- note:begin t-093 -->
CABINETS.md section 14, Lantern Swarm (Galaga riff), slice 1 of 5: Formation engine and the Rooftop Festival. The upgrade is "The Long Night Festival". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug lantern-swarm). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-14 PT: shipped in silasfelinus/kind_robots#5199 (squash 7dd5098), all CI checks green (TypeScript, contract shards 1-4, cabinet viewport, Rescue Rally cabinet contract). Lane evidence in the PR body; staged fixtures only, no human pacing claimed.
<!-- note:end t-093 -->

## t-094 — Lantern Swarm depth slice 2: Welcome Glow, the Flock and the Evening fork

<!-- note:begin t-094 -->
CABINETS.md section 14, Lantern Swarm (Galaga riff), slice 2 of 5: Welcome Glow, the Flock and the Evening fork. The upgrade is "The Long Night Festival". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug lantern-swarm). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-094 -->

## t-098 — Rover Ramble depth slice 1: Course engine and Moon 1

<!-- note:begin t-098 -->
CABINETS.md section 15, Rover Ramble (Moon Patrol riff), slice 1 of 4: Course engine and Moon 1. The upgrade is "The Five Moons Rally". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rover-ramble). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Slice 1 shipped (kind_robots#3854, squash 460ecc2): authored A-Z course (roverRamble/course.ts) replacing ROVER_CURVES, outpost reports with stamps, course end at Z, rear-view HUD and pursuers, landmines, tanks, bomber and zig saucers, moon creepers, dust devils, ramps with big-air, boulder stomp. Moons 2-5 reuse the threats on harder scripts until slices 2-4. CI green (57 cabinet suites).
<!-- note:end t-098 -->

## t-102 — Hedgehog Crossing depth slice 1: Lanes as data and the Family Parade

<!-- note:begin t-102 -->
CABINETS.md section 16, Hedgehog Crossing (Frogger riff), slice 1 of 4: Lanes as data and the Family Parade. The upgrade is "The Long Way Home". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug hedgehog-crossing). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Part 1 shipped in silasfelinus/kind_robots#3925 (merge 593fc5a): escalation table with no plateau (rules.ts), grass snake with tongue-flick tell, lost hoglet + Family Parade (follow-the-leader, bump-back, Parade Bonus), Bristle Dash, cabinet suite verifyCabinetHedgehogCrossing. Verified: test:arcade-engine, eslint/prettier, vue-tsc, pilot probe seeds 1-6, Chromium render, 18 CI checks green. REMAINING for t-102: snapping log (eyes open before it yawns; ride tail half), heron (shadow sweeps a creek column), delivery bot (blinker before lane change), lanes-as-data refactor of LANES.
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-102 -->

## t-106 — Burrow Buddy depth slice 1: Soil that moves

<!-- note:begin t-106 -->
CABINETS.md section 17, Burrow Buddy (Dig Dug riff), slice 1 of 4: Soil that moves. The upgrade is "The Year Under the Garden". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug burrow-buddy). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Recovery review checkpoint for PR silasfelinus/kind_robots#5211, merged at 947a9770897c41403a6be99b5fee1ef9fd8c6ac7 after the browser check passed on its latest rerun. All nine PR checks completed successfully.

Completed by merged Kind Robots PR #5211 (squash SHA 947a9770897c41403a6be99b5fee1ef9fd8c6ac7); current check attempts were green, including the rerun of the intermittently failing Rescue Rally suite. One separate regression-test timing hardening PR #5217 is in progress.
<!-- note:end t-106 -->

## t-122 — Cocoa Counter depth slice 1: Orders and the Cozy core

<!-- note:begin t-122 -->
CABINETS.md section 21, Cocoa Counter (Tapper riff), slice 1 of 5: Orders and the Cozy core. The upgrade is "The Cozy Cafe Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cocoa-counter). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-122 -->

## t-123 — Cocoa Counter depth slice 2: Snowdrop Cafe and the Seaside Smoothie Shack

<!-- note:begin t-123 -->
CABINETS.md section 21, Cocoa Counter (Tapper riff), slice 2 of 5: Snowdrop Cafe and the Seaside Smoothie Shack. The upgrade is "The Cozy Cafe Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cocoa-counter). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-123 -->

## t-127 — Quilt Quest depth slice 1: Pressure and pictures

<!-- note:begin t-127 -->
CABINETS.md section 22, Quilt Quest (Qix riff), slice 1 of 5: Pressure and pictures. The upgrade is "The Heirloom Quilt". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug quilt-quest). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-15 PT: shipped in silasfelinus/kind_robots#5202 (squash 53db9ed); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-127 -->

## t-132 — Gloom Invaders depth slice 1: Weather and the garden

<!-- note:begin t-132 -->
CABINETS.md section 23, Gloom Invaders (Space Invaders riff), slice 1 of 4: Weather and the garden. The upgrade is "A Year of Weather". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug gloom-invaders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Recovery review checkpoint for PR silasfelinus/kind_robots#5211, merged at 947a9770897c41403a6be99b5fee1ef9fd8c6ac7 after the browser check passed on its latest rerun. All nine PR checks completed successfully.

Completed by merged Kind Robots PR #5211 (squash SHA 947a9770897c41403a6be99b5fee1ef9fd8c6ac7); current check attempts were green, including the rerun of the intermittently failing Rescue Rally suite. One separate regression-test timing hardening PR #5217 is in progress.
<!-- note:end t-132 -->

## t-136 — Seed Burst depth slice 1: Seed Pouch, Garden Gate and the first grumps

<!-- note:begin t-136 -->
CABINETS.md section 24, Seed Burst (Bomberman riff), slice 1 of 5: Seed Pouch, Garden Gate and the first grumps. The upgrade is "The Four Seasons Allotment". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-burst). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-14 PT: shipped in silasfelinus/kind_robots#5199 (squash 7dd5098), all CI checks green (TypeScript, contract shards 1-4, cabinet viewport, Rescue Rally cabinet contract). Lane evidence in the PR body; staged fixtures only, no human pacing claimed.
<!-- note:end t-136 -->

## t-137 — Seed Burst depth slice 2: Spring and Summer

<!-- note:begin t-137 -->
CABINETS.md section 24, Seed Burst (Bomberman riff), slice 2 of 5: Spring and Summer. The upgrade is "The Four Seasons Allotment". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-burst). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-15 PT: shipped in silasfelinus/kind_robots#5208 (squash 5f36178); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Pilot probes/staged fixtures only; no human pacing claimed.
<!-- note:end t-137 -->

## t-141 — Station Sweep depth slice 1: Critters that grow up, and tools to match

<!-- note:begin t-141 -->
CABINETS.md section 25, Station Sweep (Xenophobe riff), slice 1 of 5: Critters that grow up, and tools to match. The upgrade is "The Orbit Line". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug station-sweep). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-141 -->

## t-142 — Station Sweep depth slice 2: Rooms and the first two stations

<!-- note:begin t-142 -->
CABINETS.md section 25, Station Sweep (Xenophobe riff), slice 2 of 5: Rooms and the first two stations. The upgrade is "The Orbit Line". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug station-sweep). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Recovery review checkpoint for PR silasfelinus/kind_robots#5211, merged at 947a9770897c41403a6be99b5fee1ef9fd8c6ac7 after the browser check passed on its latest rerun. All nine PR checks completed successfully.

Completed by merged Kind Robots PR #5211 (squash SHA 947a9770897c41403a6be99b5fee1ef9fd8c6ac7); current check attempts were green, including the rerun of the intermittently failing Rescue Rally suite. One separate regression-test timing hardening PR #5217 is in progress.
<!-- note:end t-142 -->

## t-146 — Measure Butterfly Joust limited-life survival and first-clear pacing against the authored campaign target.

<!-- note:begin t-146 -->
Reviewer kaizen from the merged t-049/t-050 audit (kind_robots#3559 and #3575). Read CABINETS.md section 4 and current Kind Robots instructions. The authored first-clear target is 45-60 minutes; the existing unlimited-life pilot and staged ending checks do not establish human pacing. Add or reuse a bounded deterministic limited-life playtest harness, run multiple seeds, record early-death/survival and clear-time distributions and separate bot estimates from human evidence. Preserve the original difficulty and campaign rules while measuring; do not inflate elapsed time, weaken assertions or label the target met without evidence. Make a focused balance fix only if the measurements reproduce a scoped problem, with before/after evidence. Attach actual renderer evidence for any visible change and document remaining human-play limits.
2026-11-15 PT: shipped in silasfelinus/kind_robots#5202 (squash 53db9ed); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-146 -->

## t-147 — Verify Rescue Rally co-op and solo aim through the actual shared-cabinet input consumer.

<!-- note:begin t-147 -->
Reviewer kaizen after kind_robots#3581: existing deterministic game tests inject frames directly. Exercise the real ArcadeCabinet input routing for 2-4 seats, keyboard/gamepad/touch as supported, and the solo twin-stick versus multi-seat aim contract. Verify menu selection, distinct seat motion and partner revival with consumer-generated frames, including disconnect/reconnect or absent secondary input. Use a bounded browser fixture with actual consumers and game renderer at phone/tablet/desktop widths. Keep staged scenarios explicit and avoid claiming live deployment or human pacing from fixtures. Fix only a reproduced scoped consumer problem; preserve tests, auth and score ceilings.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5199 (squash 7dd5098), all CI checks green (TypeScript, contract shards 1-4, cabinet viewport, Rescue Rally cabinet contract). Lane evidence in the PR body; staged fixtures only, no human pacing claimed.
<!-- note:end t-147 -->

## t-148 — Verify Battery Maze saved-entry mode eligibility through the shared cabinet and save-store consumer.

<!-- note:begin t-148 -->
Reviewer kaizen after kind_robots#3579: current game-level tests cover saved mode/player-count combinations, but the real ArcadeCabinet/store path still needs bounded integration evidence. Load a valid campaign and step-0 Overclocked checkpoint through the actual save store, configure 1-4 seats through the cabinet, then select Continue or an eligible mode with real consumer controls. Verify solo and two-robot continuation, 3/4-seat Tag roles, and preserved campaign checkpoints, golden bolts and medals after leaving Tag. Include one co-op-to-solo life-pool case. Reuse the existing shared cabinet/input components instead of a second implementation. Use scoped browser fixtures with explicit staged data; fix only a reproduced integration gap and keep auth, validators, required checks and score ceilings intact. Do not claim deployment or human pacing.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-148 -->

## t-149 — Verify Sink Suds earned records through the shared cabinet keepSave and retirement lifecycle.

<!-- note:begin t-149 -->
Reviewer kaizen after repaired kind_robots#3558: the game and withSave/JSON/sanitizeSaves helpers now preserve New Wash -> Squeaky Clean progress. Exercise the actual ArcadeCabinet and arcade store consumer: load a valid later-room checkpoint with prior medals/times, choose New Wash, finish a staged Squeaky Clean basin, then leave/retire and reopen the cabinet through the real keepSave path. Verify new and old best times, medals, reached rooms, skin, golden soap and clear persist while the campaign checkpoint resets. Cover immediate exit after New Wash as a separate transition. Reuse the existing consumers, scoped browser fixtures and storage boundary; fix only a reproduced integration gap. Preserve auth, alerts, validators, required checks and score ceilings. Keep staged fixture evidence distinct from deployment or human campaign timing.
RAN 2026-10-20: added utils/scripts/verifyCabinetSinkSudsSaves.test.ts (kind_robots#3892): New Wash -> Squeaky Clean -> leave/return through withSave/JSON/sanitizeSaves keeps new+old times, medals, reached, skin, golden, clear; checkpoint resets; slower run keeps best; immediate exit after New Wash covered. No integration gap found; test-only.
<!-- note:end t-149 -->

## t-150 — Verify Ribbon Riders wrap topology at arena seams and the capture-size boundary.

<!-- note:begin t-150 -->
Reviewer kaizen after merged kind_robots#3592: existing first-slice coverage checks one ring and a simple open seam. Add a bounded deterministic matrix of independently specified shapes for horizontal/vertical toroidal seams, wall/pillar sides, the road-ahead and teammate exclusions, and exact 160-cell versus Bow-doubled limits. Expected captured cells must be constructed from the authored shape, not copied from the implementation flood fill. Include public-steering captures for representative shapes and native renderer evidence for one seam case. Preserve the first-slice wrap rule and later campaign scope; fix only a reproduced scoped topology defect. Keep staged fixtures distinct from live deployment and human pacing evidence.
2026-10-15 PT partial: kind_robots#3701 merged (35b9146) adding verifyCabinetRibbonRidersWrapTopology.test.ts: seam/wall/pillar/road-ahead/teammate matrix and exact 160/320 boundary, expected cells from authored rectangles, all 17 CI checks green. STILL OPEN: public-steering captures for representative shapes and native renderer evidence for one seam case.
2026-11-15 PT: shipped in silasfelinus/kind_robots#5202 (squash 53db9ed); all 15 CI checks green incl. TypeScript, contract shards 1-4, cabinet viewport and arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-150 -->

## t-151 — Verify Bumper Bubbles pantry saves through the shared cabinet retirement and Continue lifecycle.

<!-- note:begin t-151 -->
Reviewer kaizen after kind_robots#3594: game/helper round trips preserve the third pantry card, but the actual ArcadeCabinet and arcade store keepSave/retirement consumer needs integration coverage. Load a valid wing 5/6/7 checkpoint with earlier recipe cards, acquire the third card in a staged pantry, exit immediately through the real cabinet retirement path, and reopen with public Continue input. Assert cards, letters and the intended wing checkpoint persist, including exit before the next periodic save. Reuse the existing shared consumers and bounded browser fixtures; fix only reproduced integration defects. Preserve auth, storage validators, required checks and score caps. Keep staged fixture evidence distinct from deployment and human campaign duration.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-151 -->

## t-152 — Verify Butterfly Blaster earned history through cabinet retirement and first-checkpoint reload.

<!-- note:begin t-152 -->
Reviewer kaizen after kind_robots#3646, targeting the repeated earned-profile persistence quality pattern in LEARNING-REPORT. The game and save-helper regressions now preserve dawn/Zero Night history through B New Season and step-zero reload. Exercise the actual ArcadeCabinet/store keepSave and retirement lifecycle: load each earned ending profile, choose New Season, leave immediately before the first periodic save, reopen, then start and retire again. Verify cleared, zero and all threads persist while score, lives, campaign checkpoint and Dry Season lap reset only when requested; A/Start Continue must retain current-run resources. Reuse real consumers and bounded browser fixtures, not a copied save handler. Fix only reproduced scoped integration defects. Preserve validators, auth, score ceilings and required checks; distinguish staged profiles from full human campaign timing and deployment evidence. The task-event dependency resolver releases this follow-up after verified t-057 closeout.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-152 -->

## t-153 — Verify Cable Crawler earned spares through cabinet retirement and Workbench continuation.

<!-- note:begin t-153 -->
Reviewer kaizen after kind_robots#3654, targeting the repeated writer-reader/profile persistence quality pattern. Game/helper tests now preserve score-earned cables through99 while Workbench purchases stop9. Exercise the actual ArcadeCabinet/store keepSave and retirement path with legitimate score awards around9/10/98/99, a later component checkpoint and golden bytes/kit. Reopen through A/Start Continue; at the real Workbench reject a cable purchase above its nine-cable ceiling without spending copper or reducing earned lives, then buy another eligible item, exit immediately and reload. Include an actual loss followed by re-earning at the saved-life ceiling. Reuse real consumers and bounded staged fixtures, not copied save or input handlers; fix only a reproduced integration gap. Preserve strict validators, auth, score ceilings and required checks. Separate staged evidence from human50-60minute pacing and deployed-device acceptance. Dependency resolution releases this follow-up after verified t-065 closeout.
2026-11-14 PT: shipped in silasfelinus/kind_robots#5200 (squash 40ddbb4); all 15 CI checks green on the merged head incl. TypeScript, contract shards 1-4, cabinet viewport and the arcade cabinet browser contracts. Staged fixtures/pilot probes only; no human pacing claimed.
<!-- note:end t-153 -->

## t-156 — Achievements: three per game with badge art, an achievements section, and a refreshed jellybean catalog

<!-- note:begin t-156 -->
Silas, 2026-10-15: "our arcade needs support for achievements ... 3 achievements for each game, with art, and an achievements section. This should extend to any of our other games: Zuzu experiences, shifting desks, etc. I fully authorize making new art for anything." Shipped in silasfelinus/kind_robots#3700 (merge ca4997a): 117 game achievements across 39 games (32 cabinets judged from score/level/mastery at run end; Zuzu Showdown, Gamebook, Shifting Lands, Shifting Desks, Zuzu's Lair and Emperor of Dust fired at the deed; Zuzu Pinball through a new table feats channel), the cabinet pane and game sidebars list each game's three, /achievements gains section chips, and 14 outdated site jellybeans were re-pointed or replaced (retired rows deactivated, earned records kept). achievement-catalog-maintenance.yml seeds the rows and queues entity-backed Krea 2 badge art on merge. Rendered-art and live-earn verification is t-157.
<!-- note:end t-156 -->

## t-158 — Ghost Trail Gen-2 design: Bell Road overworld graph, secret exits, haunted houses

<!-- note:begin t-158 -->
Silas, 2026-10-22 PT: Ghost Trail too needs the concept evolution to Super Mario Bros 3 / Super Mario World depth ("not high priority"). Write projects/kr-arcade/ghost-trail/GEN2-BELL-ROAD.md: turn the six Gen-1 stages into an overworld of 20-28 nodes over six regions (stage acts become separate levels), with fortresses, a haunted boarding house per region whose exit is the puzzle, at least one secret exit per region, the hidden Canyon Shrine zone, and which relics and subweapons are found where. Machine-readable enough for a catalog module, following TEN-HOUR-ROADMAP.md's "data manifests, not a bigger switch" rule.
DONE 2026-10-22: ghost-trail/GEN2-BELL-ROAD.md and bellRoad.json (validate_bell_road.py PASS: 28 nodes over six regions, every Gen-1 act kept as its own level so saves and relics carry over, six haunted houses, two new fortresses, the Canyon Shrine hub, 10 secret exits, a ghost-bell wonder moment per level, worst-case three-slot save 4.6 KB).
<!-- note:end t-158 -->

## t-159 — Ghost Trail Gen-2 art round 1: Bell Road map, regional maps, haunted house, shrine

<!-- note:begin t-159 -->
art/GHOST-TRAIL-GEN2-ROUND-1.yaml (8 subjects x Arthemy/Z-Image = 16 cells) submitted 2026-10-22 via scripts/sweep_art_ledgers.py. Review each render in the ledger (keep/reroll), then hand keepers to t-160.
2026-10-22: all 16 DONE and reviewed in the ledger. Z-Image is the overworld-map lane (real top-down maps); Arthemy turned 'map' into character vignettes and is kept only as concept art. Next: hand the Z-Image maps to t-160.
<!-- note:end t-159 -->

## t-165 — Root-cause the intermittent verifyRescueRallyCabinet 'and not seat 1' failure in the cabinet browser contracts

<!-- note:begin t-165 -->
Reviewer kaizen from kind_robots#5211 (2026-11-15 PT). Job 132764631321 ("Seats, menus, aim and saves through the actual cabinet in Chromium") failed at utils/scripts/verifyRescueRallyCabinet.browser.test.mjs:344 ("and not seat 1"). The PR did not touch Rescue Rally, and the same job passed on the PR's previous head and on its single re-run. Make the test wait on the real seat-assignment state rather than on timing; never skip or quarantine it. A timing-hardening PR, kind_robots#5217, was opened by the recovery reviewer. If it lands with a root-cause explanation, record it here and close this task.

Verified kind_robots PR #5217 merged on 2026-11-15. Root cause was a Rescue Rally keyboard-seat test baseline sampled before KeyD release; the fix samples the released-key state before asserting ArrowUp moves only seat 2. The timing-hardening PR is merged; close this resolved task.
<!-- note:end t-165 -->

## t-166 — Per-cabinet link previews: a shared ?game= link unfurls as that cabinet, not the generic hall card

<!-- note:begin t-166 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

Implemented in kind_robots#5218 (claude/arcade-cabinet-link-previews): per-cabinet og:/twitter: title, blurb and titleArt; shortArcadeBlurb moved to utils/arcade/blurb.ts. That PR body cites "kr-arcade/t-165", but t-165 is the Rescue Rally flake kaizen (fix in kind_robots#5217); this task is the canonical record for the link-preview work. Close to done when #5218 merges green. Merged is not deployed; the live crawler check is t-171.

Live check run silasfelinus/kind_robots/actions/runs/43724797909 (2026-11-15 PT, main d6c2187+): 33 of 34 cabinet links still unfurl with og:title "The Arcade" for facebookexternalhit, Discordbot and Twitterbot (only Zuzu Showdown, which has its own page, unfurls as itself). That is exactly what #5218 fixes; it was green and clean at 14:40Z.

2026-11-15 PT reviewer: updated kind_robots#5218 onto current main (main had changed
pages/play/arcade/index.vue via #5222/#5225), re-ran CI, and all 15 checks passed on
head 1ef0937. Squash-merged as ccafc5b. Merged is not deployed: the live crawler
confirmation is t-171 (dispatch arcade-share-live-check with strict_unfurl=true after
deploy).
<!-- note:end t-166 -->

## t-167 — Every listed cabinet's title art is rendered and served on production, with a registry contract that keeps it that way

<!-- note:begin t-167 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

All 36 registry entries in kind_robots utils/arcade/games.ts declare titleArt (/images/arcade/games/*-title.webp), but those files are delivered by the art pipeline, not git, so a missing render means a shared link unfurls with no picture and the hall shows an empty slot. Check each URL on kindrobots.org; for any miss, enqueue through POST /api/art/enqueue (reuse a failed ArtJob id rather than duplicating) and verify the final URL. Add a contract test that every listed cabinet has a titleArt path and an image-shaped fallback. Queued is not rendered is not delivered is not verified.

2026-11-15 PT: shipped in kind_robots#5223 (squash d6c2187): verifyArcadeShareCheck contract (every hall cabinet has its own root-relative raster titleArt; the hall keeps its fallback) plus the daily/dispatchable Arcade share live check workflow. Live check run silasfelinus/kind_robots/actions/runs/43724797909 (2026-11-15 PT, main d6c2187+): all 34 hall cabinets' title art is served as an image on kindrobots.org, 0 missing. The workflow fails on any future miss.
<!-- note:end t-167 -->

## t-168 — Showcase shelf: the hall leads with the eleven full-depth cabinets; cabinets still growing carry a small stamp instead of being hidden

<!-- note:begin t-168 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

As of 2026-11-15 these cabinets have every depth slice done: Pipe Pals, Prize Show Panic, Rescue Rally, Battery Maze, Sink Suds, Butterfly Joust, Kindness Gauntlet, Butterfly Blaster, Bumper Bubbles, Cable Crawler, Seed Lander. Sixteen more are mid-depth (Brick Bloom 3/5 down to Petal Post, Rain Catcher and Repair Rampage at 0/4). Drive the shelf from a registry field (for example `showcase: true`), not a list in the component, so a cabinet joins the shelf when its last depth slice merges. Independent of t-167: cards keep their image-shaped fallback until art lands. Mid-depth cabinets stay playable with a "Growing" stamp on their card. Add a hall-level Share button (the cabinet header already has one) and keep the existing Against Malaria link visible to a first-time visitor. Art-first per docs/ui-surface-standards.md; no new persistent header.

2026-11-15 PT: shipped in kind_robots#5222 (squash 9dfb49a), all checks green. Registry field `shelf` ('showcase' | 'growing'); 11 showcase, 17 growing (16 mid-depth + Zuzu Ghost Trail). arrangeArcadeHall orders showcase, standard, growing with ratings inside each shelf; Growing stamp; hall Share button; both share buttons go through arcadeStore.shareLink. Depth lanes: when a cabinet's last depth slice merges, flip its `shelf` to 'showcase' in the same PR. Merged is not deployed.
<!-- note:end t-168 -->

## t-169 — Cold open from a shared link on a phone: showcase cabinets load, start and play with no account at 390px and 768px

<!-- note:begin t-169 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

A browser contract over the showcase set: direct-load /play/arcade?game=<slug> with a fresh context (no session, no localStorage) at 390x844 and 768x1024. Assert the cabinet is reachable in one tap, touch controls are visible, sound starts only after the first tap, there is no auth wall or console error, and the Arcade hall back link works. Scoped slice of t-164's device audit; do not duplicate t-164's viewport matrix, extend it.

2026-11-15 PT: ready now that t-168 is done. Use the 11 cabinets with `shelf: 'showcase'` as the set.

2026-11-16 PT daily-delivery:2026-11-16/showcase-cold-open-probe | PR:
silasfelinus/kind_robots#5248 | Added utils/scripts/checkArcadeColdOpenLive.mjs: fresh-context
?game= cold opens for the 11 showcase cabinets at 390x844 and 768x1024 (canvas, START, no
redirect/auth wall, no console/page errors, no horizontal scroll). Production 2026-11-16: 22/22
clean. Remaining: tap-to-start sound assertion, touch-control visibility and hall back-link
check in a fixture-backed CI contract.

2026-11-17 PT daily-delivery:2026-11-17/play-hub-redirect | PR: silasfelinus/kind_robots#5279
| kindrobots.org/play and /games (the URLs a visitor types for the games hub) answered HTTP
200 with 'No Nuxt Content page was found for /play'; both now 302 to /play/arcade via
FRONT_DOOR_ALIASES, pinned by verifyFrontDoorRoutes.test.ts. Remaining t-169 work unchanged
(tap-to-start sound, touch controls, hall back-link contract).

2026-11-18 PT daily-delivery:2026-11-18/daily-cold-open-probe | PR:
silasfelinus/kind_robots#5309 | Live checkArcadeColdOpenLive.mjs from this session:
22/22 showcase cold opens clean on kindrobots.org (11 cabinets x 390x844 and 768x1024,
fresh context). arcade-share-live-check.yml gains a cold-open job running it daily, so a
login wall, page error, missing canvas or lost hall link on a shared cabinet link turns
the scheduled run red. Remaining t-169 work unchanged (tap-to-start sound, touch-control
and hall back-link fixture contract).

Built a 22-case guest cabinet cold-open browser suite with pre-gesture audio instrumentation, START, mobile controls and exit checks; expanded the daily production probe to verify those flows and Arcade hall return; wired PR screenshots into the viewport workflow. CI and live deployment still to verify.

Merged kind_robots#5546 at d4154bde9b7046ab34aa448db59ceaab1f184e3d after all 15 head checks passed, including Chromium cabinet flows, TypeScript, layout, viewport and contract shards.
<!-- note:end t-169 -->

## t-170 — Share my score: the game-over screen offers a one-tap share with the score and the cabinet link

<!-- note:begin t-170 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

Reuse pages/play/arcade/index.vue shareGame (navigator.share with clipboard fallback). Text shape: "I scored N in <Game> at the Kind Robots Arcade" plus the cabinet URL. The button can ship before t-166 merges, and the per-cabinet unfurl improves the shared card once it does. No initials or account data in the text. Logic in the arcade store, not the component.

2026-11-15 PT: shipped in kind_robots#5225 (squash 81955f8), all checks green. After a run the cabinet header Share button reads "Share my N" and shares "I scored N in <Game> at the Kind Robots Arcade. Can you beat it?" with the ?game= link. Follow-up idea, not required: a game-over overlay button inside arcade-cabinet.vue for pinned fullscreen play.
<!-- note:end t-170 -->

## t-171 — After deploy, verify cabinet unfurls live with crawler user agents and fold the check into the daily Kind Robots UI check

<!-- note:begin t-171 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

Merged is not deployed: wait for the image to publish and the Unraid deploy to run. Then fetch each showcase cabinet URL as facebookexternalhit, Discordbot and Twitterbot, assert og:title, og:description, an absolute raster og:image that returns 200, and twitter:card. Record results in the task note. The agent sandbox cannot reach kindrobots.org, so this runs from CI or the existing daily UI-check scheduled task.

2026-11-15 PT: the check exists (kind_robots#5223, .github/workflows/arcade-share-live-check.yml, daily 15:17 UTC). After #5218 merges and deploys, dispatch it with strict_unfurl=true; done when every showcase cabinet unfurls as itself with a 200 og:image, then consider making strict the scheduled default.

2026-11-18 PT daily-delivery:2026-11-18/strict-unfurl-schedule | PR:
silasfelinus/kind_robots#5309 (merged 6407369) | Live checkArcadeShareLive.ts --unfurl
--strict-unfurl from this session: 34 cabinets, 0 missing title art, 0 unfurl problems
for facebookexternalhit, Discordbot and Twitterbot. Done criterion met, so strict is now
the scheduled default (dispatch input defaults to true too). Done.
<!-- note:end t-171 -->

## t-173 — Gloom Invaders verifier imports the game's exported types instead of a hand-copied Game shape

<!-- note:begin t-173 -->
Reviewer kaizen from kind_robots #5531 (kr-arcade/t-133), 2026-11-21 PT: the PR added GloomMode 'calendar' in utils/arcade/games/gloomInvaders.ts, but utils/scripts/verifyCabinetGloomInvadersWeather.test.ts keeps its own hand-written `type Game` with literal mode unions, so vue-tsc went red (TS2345) and the PR sat 3.5h. Export the game class/instance type (or a narrow test-facing interface) from gloomInvaders.ts and derive the verifier's Game type from it, so future mode/field additions cannot drift. Acceptance: no literal mode union remains in the verifier; npm run test (vue-tsc) and the verifier pass.

Derived the Gloom Invaders verifier's Game and Cloud state from the real implementation in kind_robots, leaving only test-only private control declarations. Implementation branch worker/kr-arcade-t-173-20261122T055400Z-c7e9; CI verification pending.

Verified all nine completed final-head GitHub Actions workflows successful for Gloom Invaders verifier type fix; PR silasfelinus/kind_robots#5556 merged as f5f4d4c0eb2856cddbc9baf451b65ffcab4c8b44. The test now derives Game and Cloud state from the game implementation instead of duplicating fields and mode unions.
<!-- note:end t-173 -->

## t-174 — Audit remaining Playwright CI workflows for Ubuntu runner compatibility and pin unsupported browser-install jobs

<!-- note:begin t-174 -->
Reviewer follow-up after the merged Gloom Invaders type repair (#5556) and the Paper Plane CI incident (#5558). Ubuntu 26.04 removed font packages required by Playwright's --with-deps Chromium installer, causing false-red arcade cabinet browser contracts. The single arcade-cabinet-contracts.yml workflow is already repaired in #5558; audit OTHER .github/workflows browser-install jobs (not that same file) for ubuntu-latest and incompatible dependencies, pin to a supported runner or otherwise fix the actual installation, then exercise the real browser checks. Do not skip tests or change unrelated app behavior.

Audited seven remaining Playwright --with-deps workflows. Patched Arcade viewport, Rainbow shared-cabinet and Arcade share live cold-open jobs to use Ubuntu 24.04; unrelated gallery, navigation, Memory Dungeon and sitewide audits were inspected but deliberately left unchanged under Kind Arcade-only scope. Branch worker/kr-arcade-t-174-playwright-20261122T085140Z-d2e4. PR checks must confirm real Chromium installation; no tests were disabled. Remaining out-of-scope workflows should be handled by their owning projects rather than this Arcade task.

2026-11-22 PT: Kind Robots PR #5569 merged after all latest-head substantive checks completed green. Arcade Playwright runner compatibility audit completed; actual Chromium checks passed.
<!-- note:end t-174 -->

## t-175 — Add a Glitch Garden layout-contract test that every seasonal garden has 36 rows of 30 columns, legal glyphs and at least one wave

<!-- note:begin t-175 -->
Reviewer kaizen from the 2026-11-22 PT merge of kind_robots#5572 (t-090 winter slice). That merge added 236 lines of hand-drawn ASCII layouts with no structural test. Iterate over every exported Garden and assert its layout dimensions, its allowed glyph set (., o, C and any others in use), a non-empty intro, and that its wave speeds stay inside the established bounds. This catches a mistyped row before playtest.

Added an all-season layout and wave-bounds regression suite in kind_robots branch worker/kr-arcade-t175-garden-layout-20261122-k7p4. Awaiting PR CI; suite auto-discovers through runArcadeCabinetSuites.ts.

Merged kind_robots#5579 as bc04d36; six latest-head GitHub Actions workflows completed successfully. Seasonal layout and wave regression contract landed.
<!-- note:end t-175 -->

## t-176 — Superkate Spectrum: ship playable hex-grid color shooter, cascade, pressure, score, saves and accessibility glyphs

<!-- note:begin t-176 -->
Silas requested the game 2026-11-22 PT with Superkate as the protagonist. Implementation PR is open; this first playable slice is not the completed campaign.

2026-11-22 PT: extended open Kind Robots PR #5624 with versioned permanent career saves (XP, Color Rank, stage unlocks, best stars, lifetime pops), replayable Story, endless Classic mode, four earned bubble looks, Prism/Burst/Ribbon mechanics, sparkle animations and new regression checks. Local device save survives game-over; user requested cross-device memory too. Companion Conductor PR adds t-185 cloud sync and t-186 star-map polish; neither is implemented yet. PR remains gated for Kate's consent to public portrait likeness and must pass all final-head CI before merging.

Verified kind_robots#5624 merged at 00e264dc667b9c212253c867247a0d6f42d3e7bc with completed successful latest-head CI. Current main contains the playable hex-grid shooter, match/cascade/pressure logic, score, career saves, accessibility glyphs and registered regression suite. Close only this engine foundation; art, authored campaign boards, live cross-device QA and publication permission remain separate.
<!-- note:end t-176 -->

## t-177 — Superkate Spectrum: deliver high-priority hero, title, icon, character portraits, six backdrops and six boss illustrations

<!-- note:begin t-177 -->
Three initial high-priority Krea 2 queue requests are in projects/art-prompts.yaml. Require recorded ArtJob IDs and delivered files, not queue-only claims. Stylized character based on user-provided photos; public portrait likeness needs Kate's consent.

2026-11-22 PT: six high-priority Krea 2 adversary portrait requests committed in companion Conductor PR #7889: Greyscale Dryer, Pruner, Neon Inspector, Archivist, Sorting Machine, and Palette Keeper. Nine previous title, hero, icon and chapter scrapbook queue requests remain in the same PR. All requests are pending; no ArtJob IDs, rendered assets or delivered art were verified. User-facing Kate likeness still requires Kate's consent. Return to ready after this queue slice merges so the remaining actual artwork delivery can continue. Do not mark t-177 done.

Reviewer (scheduled agent, 2026-11-22 PT): the six Superkate boss requests and nine
title/hero/icon/scrapbook requests landed on main via conductor#7895 (rescue of #7889),
with prompts rephrased to the affirmative no-text form. All pending, none rendered. Back
to ready for actual art delivery, as the worker's review note asked.

2026-11-24 PT art-medic: all 15 queued Superkate renders exist (ArtJobs 76732-76734, 76805-76816; ids and paths in projects/kr-arcade/art/RECOVERED-2026-11-24.yaml). Title is live in games.ts; hero, icon, bosses and scrapbook still need wiring, plus portraits and Kate's likeness consent. Do not re-submit.

2026-11-24 PT: Silas explicitly directed clearing this artwork task and moving on; he expects delivery on the site rather than in GitHub. Accept the 15 recorded renders (ArtJobs 76732-76734 and 76805-76816, recovered ledger) at owner direction, with independent live delivery verification waived, not asserted. Remaining in-game integration and visual QA belong to existing t-179, t-186, t-187, t-188 and t-184. No duplicate rendering, deployment, publication or real-person likeness consent inferred.
<!-- note:end t-177 -->

## t-178 — Superkate Spectrum: author 30 curated boards with three special bubble types and six distinct chapter mechanics

<!-- note:begin t-178 -->
Added 25 fixed Story layouts (30 total), six chapter-specific pressure/reward rules, workshop special rotation, pressure HUD and stale-ammunition repair; Classic retains procedural boards. Connector-side topology and discrete-shot probe confirmed all 25 new layouts are anchored and have matching openings. Regression suite extended; actual CI and full-board solvability/playthrough remain to verify. Branch worker/kr-arcade-t-178-campaign-cd83a7.

2026-11-23 PT: Kind Robots #5706 merged f1187eba038f0d0f14f73752632fdb52f5adb396 after nine completed successful workflows on head de3dcfafdb8df714951a0d68bd69453c9d50b1ce. All 30 authored boards, six chapter rules, special rotation and pressure HUD are implemented and regression-tested. Full campaign solvability/device QA remains t-184; interactive bosses remain t-179. No deployment or publication triggered.
<!-- note:end t-178 -->

## t-179 — Superkate Spectrum: six interactive bosses with telegraphed patterns and tested fair collision

<!-- note:begin t-179 -->
2026-11-24 PT: implemented six post-puzzle boss core encounters on worker/kr-arcade-t-179-spectrum-boss-f37e92, with distinct target sequences, bank-only inspector, visible miss budgets, chapter rewards gated on victory and actual projectile regression tests. Pending CI, art and encounter polish; do not mark complete yet.

2026-11-24 PT: verified Kind Robots #5724 merged 306e097a33b1d5685963ff6981cb08ee7476faf9. Six core sequences and victory-gated progression landed. Requeue for further distinctive boss attacks, illustrated presentation and device QA, not done.

2026-11-24 PT: committed five distinct visible shield patterns, retaining Neon Inspector bank-only cores, in Kind Robots head 285fa9e13e1bc63647efdfbb483f74be03eef5f0. Shared contact checks cover both aim preview and actual projectile collision. Standalone deterministic trajectory sweep found 21-99 legal sampled angles per core; expanded existing actual-game boss regressions to verify blocked shots consume one miss and never award stars. Await exact-head CI, illustration wiring and device QA; partial scope only.

2026-11-24 PT: Kind Robots #5777 merged 957066de818ca26973ecd3466dd83b16080f2988 after exact head 285fa9e13e1bc63647efdfbb483f74be03eef5f0 passed all substantive checks. Six boss mechanics and all 25 core trajectories verified; illustration wiring and device QA remain. Requeue partial task, no deploy initiated.

2026-11-24 PT: integrated six recovered boss illustrations (ArtJobs 76805-76810) as static cropped backdrops beneath readable targeting overlays, with stronger high-contrast veil and existing headless/missing-image fallback. Head 1be22b06e1abc630d4deaf9d908d00a1211e9716 includes path regression assertions. Live URL probes failed DNS resolution in this sandbox; device QA and CI pending. Partial scope, no deployment.

2026-11-24 PT: verified kind_robots #5795 merged 23ae128bbd27330f810d9c791ebb5251972c75d0 after nine successful workflows on exact latest head. All six boss illustration paths and rendering integration confirmed in main. Remaining rendered device QA; recovered ArtJobs 76805-76810, no new generation or deploy.

2026-11-25 PT: rendered all six boss encounters at 390px through the real cabinet
(targets, shields, miss budget readable; kind_robots#5816) and
verifySpectrumCampaign.test.ts defeats every boss by real shots on three routes (30 boss
shots per route, 0 lives lost). Device feel goes to the human playtest checklist.

2026-11-25 PT: verified kind_robots#5816 merged 160baa8482ff7b091756af0a266ed50ecbe46490
after all 18 checks passed on exact head 59ebb60d (incl. TypeScript and the Spectrum
cabinet job). No deploy initiated.
<!-- note:end t-179 -->

## t-180 — Superkate Spectrum: story scenes, character dialogue, three meaningful choices and three endings

<!-- note:begin t-180 -->
2026-11-22 PT: added playable three-decision branching scenes, six neighborhood dialogue voices, three outcome-specific endings, chapter rewards, local/cloud-persisted decisions and ending memories on open Kind Robots PR #5624 (head 58ec2fb). Regression coverage checks pause-and-choose input, special/heart rewards, replay avoidance, cloud merges and forged-save rejection. CI is pending; Kate likeness publication consent and main-branch merge remain gated.

Verified kind_robots#5624 merged at 00e264dc667b9c212253c867247a0d6f42d3e7bc with successful final-head Contract Tests. Current main includes six chapter voices, three interactive decisions with consequences and three saved endings in story.ts and superkateSpectrum.ts; regression assertions cover choices and ending persistence. Close authored story/choice slice only; full campaign QA and public likeness consent remain separate.
<!-- note:end t-180 -->

## t-181 — Superkate Spectrum: touch aim, aim assist, colorblind/high-contrast modes, calm motion and full controller support

<!-- note:begin t-181 -->
2026-11-24 PT: implemented opt-in cabinet stage pointer capture, Spectrum drag-to-aim/release-to-fire, cancellation and out-of-field guards, tap-to-play unlocked stage nodes, cosmetic selection, next-bubble swap and story choices. The aim preview uses actual projectile movement and collision. Added engine regressions for all 30 nodes, locked cosmetics/stages, gesture cancellation and shot exclusion. Pending CI and rendered device/controller QA; partial scope only.

2026-11-24 PT: Kind Robots #5757 merged 29db193c80241a779a50e49da07328f0a4a2c8f8; exact head 96b90db62f1b62436395bfbc8cdf71cc4d8d99bf passed all substantive checks including Chromium, TypeScript and viewport contracts. Direct touch aim and stage selection landed. Requeue remaining controller/device QA and settings touch navigation.

2026-11-24 PT: head 834b5b7082b1d2250ffe091d09479d0562759020 adds touch navigation for all four menu tabs, chapter browsing, all seven setting rows, mixer volume and Story/Classic mode switching. Shared setting actions preserve keyboard/controller behavior. Regression assertions added for touch navigation, persistence, mixer and canceled drag; CI and actual device QA pending. Partial scope.

2026-11-24 PT: verified Kind Robots #5783 merged 60f76be3a0d4f5b8ae9061fb70551ed38f717445 after exact head 834b5b7082b1d2250ffe091d09479d0562759020 passed all substantive CI checks; post-merge prune in progress. All cabinet tabs, settings and mode switches now touch-accessible. Remaining Spectrum-specific rendered controller/device QA; requeue, not done.

2026-11-25 PT: rendered QA through the real cabinet + real arcade store in Chromium at
390x844/768x1024 (touch) and 1440x900 (keyboard + standard gamepad), kind_robots#5816.
Found and fixed: phone leave/fullscreen chips on the top bubble row (Spectrum now uses
the clear-stage touch plan; planner learns labelled four-button size); upright tablet
controls over HUD/NEXT/launcher (opt-in touchClearMinShare 0.5 → 490px board, controls
in a band); NEXT/HEARTS, hub-hint/HUD, map LOCK/district-name text overlaps. New
verifySuperkateSpectrumCabinet.browser.test.mjs runs on every cabinet PR. Real-hardware
feel is in projects/kr-arcade/superkate-spectrum/PLAYTEST-CHECKLIST.md, not an agent
gate.

2026-11-25 PT: verified kind_robots#5816 merged 160baa8482ff7b091756af0a266ed50ecbe46490
after all 18 checks passed on exact head 59ebb60d (incl. TypeScript and the Spectrum
cabinet job). No deploy initiated.
<!-- note:end t-181 -->

## t-182 — Superkate Spectrum: original salon and six-region music themes, matching sound effects and accessible audio settings

<!-- note:begin t-182 -->
2026-11-22 PT: audio-slice submitted on Kind Robots PR #5624: six region music loops, six finale arrangements, Classic and menu, source-free synthesized chiptunes, shared Arcade mixer mute/volume, independently saved music and effect toggles, and tests. Missing recorded mastered audio, completed final-head CI and real playback acceptance. Leave as review, not done.

2026-11-22 PT: substantial implemented audio slice in Kind Robots PR #5624: a shared Arcade audio bridge for in-game master mute and volume, separately saved original music and effects toggles, six neighborhood chiptunes plus six chapter-finale variations, Classic and menu music, responsive preset SFX, and regression tests for music, options and Classic stage 35. The current PR is unmerged; final-head CI and actual playback verification remain pending. Recorded mastered soundtrack, mobile balance and audio QA are unfinished, so keep this task in review rather than marking full t-182 complete.

2026-11-23 PT: reconciled previously merged Kind Robots #5624 (00e264dc667b9c212253c867247a0d6f42d3e7bc); final-head CI completed successfully. Existing synthesized music and SFX are implemented. Recorded/mastered tracks, playback and mobile audio QA remain; requeue, not done.

2026-11-24 PT: expanded six regional scores to two contrasting phrases and added harmonies, extended finale percussion, rendered 14 original mastered WAV loops (six regions, six boss arrangements, Classic, menu) with deterministic offline synthesis. Committed all binary masters, runtime recorded paths with existing oscillator fallback, reproducible renderer and audio header/duration/peak/RMS regression tests. Generated audio measured peak at most 0.54 and RMS 0.109–0.145; CI and real playback, individual effects balance and mobile acceptance remain. Partial scope; no deployment.

2026-11-24 PT: Kind Robots #5758 merged bc26f621438992f5df1208e9052e310e00ba2310 after all 15 substantive check runs completed successfully on exact head 86b8df5a2f2f47f0a7369504a26ed973a0f5b45c; optional autofix skipped. Fourteen mastered original WAV loops and renderer regression checks landed. Requeue remaining mobile playback and SFX balance QA; no deployment initiated.

2026-11-25 PT: agent-side audio scope is complete (14 recorded masters + suite now on
every cabinet PR via kind_robots#5816; mixer/toggles covered). What remains is listening
on real phone speakers/headphones for music vs SFX balance and mute transitions, which
this sandbox cannot do. Soft gate: item 6 of projects/kr-arcade/superkate-
spectrum/PLAYTEST-CHECKLIST.md. Close done when a human playtest reports balance
acceptable, or file playtest_iteration tasks.

2026-11-25 PT: closed at Silas's direction that agents finish this. Separate MUSIC LEVEL
and EFFECTS LEVEL settings (saved, validated) drive the shared mixer via setMix,
verified in the real cabinet; verifySpectrumRecordedMusic now enforces the music/effects
balance (music RMS 0.060-0.080 after theme, every effect 0.5-4x of it). Listening on
real phone speakers is item 6 of PLAYTEST-CHECKLIST.md, a handoff, not a build gate.
verified kind_robots#5823 merged dbe07455fa7a063ec00e6963c4cf90818b685b06 after all 17
checks passed on exact head 1642fd95 (incl. TypeScript and the Spectrum cabinet job). No
deploy.
<!-- note:end t-182 -->

## t-183 — Superkate Spectrum: endless, puzzle atelier, cooperative relay, achievements and ranked leaderboard fairness

<!-- note:begin t-183 -->
Silas, 2026-11-22 PT: Classic mode is now included in the first playable prototype; ranked Story and Classic scoreboards must be separately keyed before public competition, without erasing device-local best Classic score or Story stars.

2026-11-24 PT: head 61fbc5b38577afe6be5b6b422ce2e7b01f1d5963 separates Story and Classic board keys using existing score storage and registry. Story late-stage replay is unranked, Classic remains ranked; cabinet selects and labels board, hall uses new Story bracket, legacy rows and career saves untouched. Pure helper verified for all 30 stages in both modes; engine and registry regression assertions added, CI pending. Remaining Atelier, cooperative relay and competition QA are not done.

2026-11-24 PT: verified Kind Robots #5791 merged 756371908893a1eceb54aa6c6c346ae99b2c0ff1. Story and Classic rank separation landed; Atelier, relay and competition QA remain. No deploy initiated.

2026-11-24 PT: first playable Atelier mode adds six authored fixed-ammunition challenges with tap/controller selection, retry, back, isolated career and no ranked score or generic run completion. Standalone trajectory simulation cleared all six in 18 shots; actual engine regression coverage added for all six, exhaustion, retry and unchanged save. Head e6e54e98364da09a0e6e4e6f14eafc5573eb7969, CI pending. Remaining cooperative relay, deeper Atelier designs and competition QA; partial scope only.

2026-11-24 PT: verified kind_robots #5796 merged b36773cbbd921bc36cff4d802b3d7a5112697b3f after nine successful workflows on exact latest head. Six introductory Atelier puzzles and actual trajectory regression tests confirmed in main. Remaining cooperative relay, advanced Atelier and competition QA.

2026-11-24 PT: implemented local pass-and-play relay over six existing Atelier boards, alternating players after shot settlement, shared combo score, round progression and retry checkpoints, without ranked or career mutations. Actual projectile regression cases cover full relay, turn alternation, score, retry and save isolation. Head 1b0020d46a155248b63220f98f6d6e692345cd04; CI pending. Distinct relay boards, independent ammunition, gifted specials, finale boss, persistent records and device QA remain. Partial scope; no deploy.

2026-11-24 PT: verified #5805 merged b7c6ff6d28779e91c06f3966c909787e4750f160. Local relay landed; dedicated cooperative puzzles, records and finale remain. Partial, no deploy.

2026-11-25 PT: kind_robots#5816 ships the finished Co-op Relay: six authored two-player
boards, each player's own orbs, turn after every shot, three-match gifted Prism, Palette
Keeper duet boss after round 6, best score + furthest round persisted (validated,
bounded, max-merged; legacy saves valid), unranked. Atelier gains six advanced row-drawn
puzzles (12 total). verifySpectrumCampaign plays the relay (6 rounds + boss, 42 shots)
and all 12 puzzles through the real update loop. Ranked Story/Classic separation landed
earlier (#5791).

2026-11-25 PT: verified kind_robots#5816 merged 160baa8482ff7b091756af0a266ed50ecbe46490
after all 18 checks passed on exact head 59ebb60d (incl. TypeScript and the Spectrum
cabinet job). No deploy initiated.
<!-- note:end t-183 -->

## t-185 — Superkate Spectrum: durable cross-device account saves with safe guest migration and conflict-aware career merge

<!-- note:begin t-185 -->
Silas, 2026-11-22 PT: wants Candy Crush-style permanent memory, where progress continues across many play sessions. Initial implementation is a versioned, device-local Arcade save with 30 star ratings, Color Rank, XP, highest unlocked stage and Classic records. This task adds authenticated cloud sync, guest-to-account adoption, race-safe merges using max stage/best stars/highest ranked records, and a clear account/device state indicator. No purchase or energy gates.

Fixed cloud conflict retries to merge latest local career rather than stale request snapshots, isolated concurrent uploads by sync generation, made saving status truthful, and retired active cabinet instances on account change. Added VM regression exercising actual store functions with deferred PUTs, 409, and account switch. Branch worker/kr-arcade-t185-save-race-8fa19c. CI and real two-device QA pending.

2026-11-23 PT: Kind Robots #5707 merged b5b6df1a3dd4777e5ac4570020f95ea57a6f884b after ten completed successful workflows on head 2e694b27b14752766067b89c64c010e1b7572f4b. Save conflict/account-generation races regression-tested. Requeue remaining actual guest/offline/two-device QA; no production account writes or deployment.

2026-11-25 PT: guest adoption, conflict-aware max merge, account-switch retirement and
sync races are implemented and regression-tested (verifyCabinetSpectrumSaveRace now runs
on every cabinet PR via kind_robots#5816; relay records merge by max). Remaining is a
live two-device signed-in check on production, which needs real accounts and a deployed
build. Soft gate: item 7 of projects/kr-arcade/superkate-spectrum/PLAYTEST-CHECKLIST.md.

2026-11-25 PT: closed at Silas's direction. verifySuperkateSpectrumAccounts runs two
browser contexts (two devices) on the real cabinet and store sync against a mock API
following the server's revision rules: guest adoption on sign-in, second device pulls
the career, stale device 409 -> refetch -> merge losing nothing, account switch inherits
nothing, outage keeps play local and syncs after. Live accounts on the deployed site are
item 7 of PLAYTEST-CHECKLIST.md. verified kind_robots#5823 merged
dbe07455fa7a063ec00e6963c4cf90818b685b06 after all 17 checks passed on exact head
1642fd95 (incl. TypeScript and the Spectrum cabinet job). No deploy.
<!-- note:end t-185 -->

## t-186 — Superkate Spectrum: navigable 30-level star map, cosmetic bubble collection and earned animated effects

<!-- note:begin t-186 -->
Silas, 2026-11-22 PT: visual Candy Crush-style long-term progression without monetization. Existing menu has a numeric stage picker, earned styles (glass, candy, starlight, prismatic), XP meter and three special powers (Prism, Burst, Ribbon). Build a polished illustrated stage map, level-specific medal/replay interactions, clear unlock celebrations, power tutorials and mobile-friendly navigation; verify 390/768/1440.

2026-11-24 PT: implemented a six-district serpentine 30-stage map with individual stars, locked nodes, selected replay, total medals and four cosmetic previews with rank locks on worker/kr-arcade-t-186-spectrum-map-6cb4e8. Added traversal and replay regression tests. CI, delivered illustrated art, touch input and unlock celebrations remain pending; partial slice.

2026-11-24 PT: Kind Robots #5734 merged b6c5e82b463b010fd76b77a39245ba32124ab36f after nine completed successful workflows on exact head 8a784cf7e0182a339fcd6c1d0f994fea255047bd. Requeue illustrated art, direct touch selection, unlock celebrations and device QA. No deploy initiated.

2026-11-24 PT: illustrated all six district rows using recovered robot-only boss art (ArtJobs 76805-76810), aspect-preserving crop, contrast veil and missing-image fallback. Added earned cosmetic threshold notifications with animated bubble preview, calm-motion support, sound, unchanged selected style and save compatibility. Regression tests cover all thresholds and actual Story/Classic projectile unlocks, expiry and reload. Head 41eaab763424e7f4dcbcf16767213bed7e0fc4d3; CI pending. Power tutorials and rendered device/art verification remain. No new art generation or deployment.

2026-11-25 PT: verified #5808 merged 22dbfefa25d5e750fb3f8f7cc86eecb139d43443 after nine successful exact-head workflows. Illustrated districts and earned skin celebrations landed. Power tutorials and rendered device QA remain; partial scope, no deployment.

2026-11-25 PT: power tutorials shipped in kind_robots#5816: first Prism/Burst/Ribbon per
visit shows an explaining card (fire or timeout dismisses; repeats and demo none),
loaded-power label moved off the DROP counter, star-map medals now pips inside nodes.
Rendered at 390/768/1440 in the cabinet contract. Remaining scope: none agent-side.

2026-11-25 PT: verified kind_robots#5816 merged 160baa8482ff7b091756af0a266ed50ecbe46490
after all 18 checks passed on exact head 59ebb60d (incl. TypeScript and the Spectrum
cabinet job). No deploy initiated.
<!-- note:end t-186 -->

## t-187 — Superkate Spectrum: integrate retro-modern Arcade hub with Play, Classic, Scrapbook, Achievements and Settings

<!-- note:begin t-187 -->
Silas, 2026-11-22 PT: preserve old-school game character but wrap it in premium modern presentation. No second disconnected route: provide a cohesive console-first cabinet home with illustrated stage-map cards, classic/story mode selection, collected bubble cosmetics, chapter and character scrapbook, earned trophies, music/effects/volume and accessibility settings, and a visible account/device cloud-save state. Foundation is in app PR #5624: in-canvas four-tab menu with story stars, local scrapbook, achievement list and aim/animation/high-contrast toggles. Remaining: delivered art, accessible touch interaction, responsive polish, readable one-screen layout at 390/768/1440, input QA and full UI playback validation.

2026-11-25 PT: added six boss-memory collectible album panels, earned from actual persisted boss-stage medals, and all nine trophy displays with touch and keyboard/controller pagination. Uses existing robot-only art (ArtJobs 76805-76810), no unapproved likeness art. Regression tests verify no premature unlocks, migrated saves, full navigation and no mutation. Head 202145550fc2ddf36e4c37bda8022c6053ebda57; CI pending. Partial t-187; rendered device and integration QA remain. No deploy.

2026-11-25 PT: taken over at Silas's direction (prior claim expired; #5813 had merged
without rendered checks). verifySuperkateSpectrumHub renders and drives the hub through
the real cabinet + store at 390/768 touch and 1440 keyboard with real art checked
locally: six Scrapbook districts (earned memories vs locked), three trophy pages, every
setting, reopen persistence; the hub now shows the account save state
(synced/syncing/offline/device) pushed from the cabinet. verified kind_robots#5823
merged dbe07455fa7a063ec00e6963c4cf90818b685b06 after all 17 checks passed on exact head
1642fd95 (incl. TypeScript and the Spectrum cabinet job). No deploy.
<!-- note:end t-187 -->

## t-188 — Superkate Spectrum: finish audio production and collectible scrapbook portraits with account-safe achievements

<!-- note:begin t-188 -->
Implement six published region themes, Classic loop and music transitions, finale stingers and bubble SFX with independent music/effects volumes. The existing WebAudio prototype supplies playable oscillator loops but no verified recorded assets. Ship album memories, character portraits, best stars, cosmetic displays and earned globally seeded achievements. Validate replay, sign-in, account switch, offline save and old-save migration, retaining progress across every device.
2026-11-25 PT: of this scope, region themes/Classic loop are delivered (t-182 masters), album memories and 9-trophy gallery are in kind_robots#5813 (t-187), relay records + migration validated in #5816. Character portraits of Superkate need Kate's likeness consent (creative/legal decision for Silas) before any agent produces them.
2026-11-25 PT: agent scope finished in kind_robots#5816/#5813/#5823: region themes, Classic loop, boss variants and 14 recorded masters; separate music/effects levels on the shared mixer; album memories, best stars, cosmetics and nine trophies rendered and verified; site achievements verified to award once through the real cabinet; replay, sign-in, account switch, offline and old-save migration covered by verifySuperkateSpectrumAccounts and the engine suite. The only remainder, art showing the Superkate character (the six delivered scrapbook district illustrations, ArtJobs 76811-76816, and any portrait), needs Kate's consent and moves to t-189.
<!-- note:end t-188 -->

## t-189 — Superkate Spectrum: Kate's consent for art showing the Superkate character (six scrapbook districts, portraits)

<!-- note:begin t-189 -->
2026-11-25 PT: six delivered scrapbook district illustrations (ArtJobs 76811-76816, live at /images/arcade/superkate-spectrum/scrapbook-*.webp, prompts in projects/kr-arcade/art/RECOVERED-2026-11-24.yaml) each show the stylized rainbow-haired stylist with cat-eye glasses. They are rendered but not wired: the Scrapbook uses robot-only boss art instead. Wiring them, or making any Superkate portrait, publicly displays a character based on Kate, which the design brief reserves for her consent; Silas's 2026-11-24 art acceptance explicitly did not infer it.
FOR SILAS: yes (with Kate's consent) and an agent wires the six illustrations as district memories in the Scrapbook, keeping the boss art for the trophy panels; no and they stay unused. Either way nothing else in Spectrum waits on this.

2026-11-25 PT: Silas, in session: "Put the superk8 pics in." The six illustrations are
now the Scrapbook district memories on 2:3 memory cards (restored: full art; reached but
unbeaten: dimmed glimpse; unvisited: hidden), rendered and checked at 390/768/1440 with
the live art. kind_robots#5836 merged after all 15 checks passed on exact head 744ae281.
No deploy.
<!-- note:end t-189 -->

## t-190 — Superkate Spectrum: painted orbs and color cannon replace the code-drawn bubbles (24 orbs, 1 cannon)

<!-- note:begin t-190 -->
Silas, 2026-11-25 PT: "We should never be satisfied with [SVG] over painted. If we have [SVG], we need painted to replace. High priority with art." Spectrum's bubbles were canvas-drawn gradients. Queued 25 renders (superkate-spectrum-orb-<style>-<hue> for glass/candy/starlight/prismatic x six hues, plus superkate-spectrum-orb-launcher; priority 1000) to /images/arcade/superkate-spectrum/orbs/. The game draws each painted orb clipped to its circle with the colorblind emblem on a light halo above it, and falls back to the drawn gradient until delivered; high contrast keeps flat drawn orbs by design. Next: verify each delivered orb at 390/768/1440 and replace any that read poorly at 26px.

2026-11-26 PT: all 24 painted orbs and the launcher delivered and checked at 120px and
in the game's own crop (2.3x radius, clipped circle, ~30px). Prismatic gold read rainbow
and prismatic lime sat small in frame; both re-rendered (-v2, ArtJobs 77429/77430,
force: true via conductor#8054) and now fill their circles in their own hue. Visual
acceptance in play stays with Silas under t-184.
<!-- note:end t-190 -->

## t-191 — Add a per-cabinet audit listing every rendered art slot that is still code-drawn, so painted replacements are queued systematically.

<!-- note:begin t-191 -->
Reviewer kaizen from conductor#8039 (and #8037): Silas, 2026-11-25 PT, wants painted art to replace every SVG/canvas-drawn slot. Build a small script or test that lists, per arcade cabinet, the visual slots still drawn in code with no painted request in projects/art-prompts.yaml, so the remaining replacements are found by a tool and not by hand.

2026-11-27 PT: art audit implemented on worker/kr-arcade-t191-art-audit-20261127. Targeted audit tests and ESLint pass; full vue-tsc passed before latest-main integration and is rechecking. Full Arcade engine suite exposes the unmodified Rain Catcher sleet failure at verifyRainCatcher.test.ts:130. Source audit lists code-drawn render sites and matching durable requests, never asserts art delivery. Earlier review event expired during tool approval; this atomic claim/review pair restores a verified handoff without overriding another owner. No deployment or human acceptance claimed.

2026-11-27 PT: completed in Kind Robots PR #5981, merged e099cb3444e0ac94e93d7fcec944777d63d31de3. The read-only AST audit reports per-cabinet code-drawn sites and exact ledger request/job matches; source locations, unresolved sites, functional-UI candidates and mixed renderers remain inspectable. Fixture tests, ESLint, formatting and full final-branch vue-tsc passed; latest-head CI completed green. Original Arcade baseline Rain Catcher defects are tracked under t-114, not hidden or weakened. No artwork delivery or deployment claimed.
<!-- note:end t-191 -->

## t-172 — Silas: a 60-second phone check of three shared cabinet links before broadcasting

<!-- note:begin t-172 -->
Silas, 2026-11-15 PT: full parity with the whole roadmap may not be reasonable; finish the latest tasks and triage next steps that make publicly shared arcade links presentable. This milestone is that triage. The m8 depth pass (50 open slices) continues in the background and is not a gate for sharing.

The only human gate in m11. Paste three showcase links into Messages or Discord, confirm the cards look right, tap one, play thirty seconds. Then the arcade is ready to share publicly. Agents do not post or announce anywhere.

Silas explicitly cleared this roadmap gate on 2026-11-27. Phone preview of three shared cabinet links moves to post-roadmap playtesting. Public sharing remains a separate decision.
<!-- note:end t-172 -->

## t-184 — Superkate Spectrum: adversarial full campaign playthrough, mobile QA, save/retry/ending tests and visual acceptance

<!-- note:begin t-184 -->
Keep the game on the growing shelf until the entire finite scope is complete. Public use of a recognisable real-person likeness requires Kate's explicit consent.
2026-11-25 PT: automated part delivered in kind_robots#5816: verifySpectrumCampaign plays all 30 boards + 6 bosses to all three endings by real shots, a careless-play soak (~1800 shots), relay + 12 Atelier puzzles; the real-cabinet browser contract covers 390/768/1440 touch/keyboard/gamepad, save/reopen/game over. Remaining is human: playtest per PLAYTEST-CHECKLIST.md, visual acceptance and Kate's likeness consent. Waits on t-182/t-185/t-187/t-188.
2026-11-25 PT: every dependency is done and the agent-side acceptance work is in CI on every cabinet PR. verifySpectrumCampaign beats all 30 boards and 6 bosses by real shots on three routes to all three endings, plus a careless-play soak, the relay with its duet boss and 12 Atelier puzzles. The cabinet, hub and two-device account browser contracts run at 390/768/1440 (kind_robots#5816, #5823). FOR SILAS: play per projects/kr- arcade/superkate-spectrum/PLAYTEST-CHECKLIST.md and accept or waive the visual state (and decide the showcase shelf); file any findings as playtest_iteration tasks. Kate's art consent is separate (t-189).

Silas explicitly cleared this roadmap gate on 2026-11-27. The remaining subjective visual and play checks move to post-roadmap playtesting using superkate-spectrum/PLAYTEST-CHECKLIST.md. Automated scope already verified in #5816 and #5823.
<!-- note:end t-184 -->

## t-114 — Rain Catcher depth slice 1: Reading the sky

<!-- note:begin t-114 -->
CABINETS.md section 19, Rain Catcher (Missile Command riff), slice 1 of 4: Reading the sky. The upgrade is "Gardens of the World". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rain-catcher). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial Rain Catcher depth slice 1: six-garden authored forecasts, friendly rain growing five-stage beds, hail damage, two refill barrels, petal-chain cascades, sleet sliders, eight-stone moth clusters, two-hit snowballs, moving gusts, wave-pair sky palettes, larger weather art and original music. Game-engine tests added. PR to follow; CI and gameplay verification pending.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5598 merged as partial scope.
Adversarial gameplay, balance and rendered slice-one verification remain. Returned to
ready; no human approval or deployment inferred.

Fixed a sleet slider regression reproduced on main and verified three seeded five-wave clears. Rendering verification remains open.

kind_robots#6004 merged at 82e747c after 15 successful checks. Rain Catcher engine and forecast suites pass, with five Orchard Hills waves cleared on seeds 5, 15 and 42. Qt WebEngine rendered waves one and three to a real 320x240 canvas; inspected the wave-three HUD, sky, beds, barrels and launchers. Slice one complete.
<!-- note:end t-114 -->

## t-157 — Verify game achievement art rendered and one achievement earns live after deploy

<!-- note:begin t-157 -->
Follow-up to kind_robots#3700. Queued is not rendered: confirm the Achievement Catalog Maintenance run seeded 142 rows (117 game + 25 site) and queued ArtJobs, then that each new Achievement has a non-empty imagePath whose URL fetches from production (repair failed jobs by reusing their ArtJob ids). After Alexandria deploys the merge, earn one arcade achievement (e.g. Gloom Invaders sunny-skies) and one event achievement while signed in, and confirm the popup, the cabinet pane's earned state and the /achievements?section=arcade chip counts at 390/768/1440.
2026-11-14 PT progress: production check -- all 128 active arcade Achievement rows have imagePath art that fetches 200 image/webp from kindrobots.org (redirects followed). With Silas's in-session permission a live record was created for him: AchievementRecord #913, arcade-gloom-invaders-sunny-skies (id 1201), userId 1, isConfirmed false, so the earn popup fires on his next signed-in page load. REMAINING: signed-in browser check of popup, cabinet pane earned state and /achievements?section=arcade chip counts at 390/768/1440 -- a signed-in agent browser is blocked in the sandbox; folded into the final playtest acceptance checklist.

Accepted under 2026-11-27 main-game-standard owner direction. Kind Robots #3700 merged; Actions 38676891948 contract shard 2 completed successfully, including achievement catalog/trigger/popup/artwork and hydration checks. Current main source still wires score/mastery and event awards, deduplication, pending award retries, earned strip artwork and gallery sections. Prior recorded production evidence: 128 active arcade badges fetched successfully and AchievementRecord #913 created. Signed-in popup, event-award walkthrough and 390/768/1440 visual observations remain nonblocking human playtest follow-up; no new live account mutation or manual verification claimed.
<!-- note:end t-157 -->

## t-090 — Glitch Garden depth slice 3: Autumn and Winter

<!-- note:begin t-090 -->
CABINETS.md section 13, Glitch Garden (Centipede riff), slice 3 of 5: Autumn and Winter. The upgrade is "The Four Seasons of the Glitch". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug glitch-garden). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial Autumn/Winter depth slice: authored Leaf Pile Lane with five increasingly difficult fronts, moving wind-blown leaf shields that soak shots, the Rake Up special objective with golden trowel, a distinctive autumn palette, refreshed progression/save tests, and seeded deterministic leaf-capture/regression tests. Implementation on worker/kr-arcade-t-090-20261122T061917Z-ae72. Remaining t-090: Pumpkin Patch, new Autumn/Winter foes and bosses, both winter gardens, full eight-garden pacing, visual QA. After this partial PR merges, return t-090 to ready rather than done.

Leaf Pile Lane merged as a partial Autumn increment; remaining Pumpkin Patch, new foes and bosses, Winter gardens, campaign QA.

Added the sixth authored Glitch Garden, Pumpkin Patch, with five waves, 2x2 breakable seed-sprouting gourds, collision-danger rollers, five-second slow-down inchworms, Great Pumpkin objective, autumn art palette and three-phase Gourd Hydra season boss. Expanded deterministic cabinet tests, campaign and pilot regressions. Branch worker/kr-arcade-t-090-pumpkin-20261122T084350Z-8ac2. Partial scope: Winter gardens 7-8, frost/snow foes, Frost Millipede and full eight-garden pacing/QA still remain. After merge return t-090 to ready, not done.

2026-11-22 PT: Kind Robots PR #5568 merged after all latest-head substantive checks completed green. Partial campaign slice delivered; remaining documented scope stays ready.

Partial winter slice: authored Frost Frame Greenhouse and Snowball Hill layouts and ten escalating waves; winter-specific mechanics and bosses remain.

PR silasfelinus/kind_robots#5572 merged at 2026-11-22T11:47:47Z (d75deb7), adding two winter garden layouts and ten authored waves. Partial t-090 only: frost and heater interactions, icy movement, winter-specific enemies, Frost Millipede boss, deterministic regression tests and full campaign QA remain. Return to ready for implementation.

Winter follow-up implemented spreading frost, four spray-lit greenhouse heaters, Warm Up objective, Snowball Hill icy inertia and shootable rolling snowballs with Snow Day special wave. Added deterministic cabinet regression tests and updated eight-garden campaign contracts. Await latest-head CI; Frost Millipede and full eight-garden QA remain before t-090 is done.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5575 merged as partial scope. Frost
sprite, Frost Millipede and eight-garden QA remain. Returned to ready; no human approval
or deployment inferred.

Implemented a seeded moving Frost Sprite that freezes exposed lamps, respects lit heaters, can be sprayed for points, and resets across waves and deaths. Added targeted winter regression coverage. Partial scope; Frost Millipede and full campaign QA remain.

kind_robots#6014 merged after all substantive latest-head checks passed. Frost Sprite shipped; Frost Millipede and full eight-garden QA remain.

Implemented the fourth seasonal boss at wave 44: three frost-armored phases, reflected heater attacks, collision in the final coil, and campaign progression. Updated four test suites. Remaining full campaign and rendered QA; no task completion claimed.

Kind Robots #6016 merged; all ten returned latest-head Actions workflows completed successfully. Frost Millipede shipped. Remaining original crow-bot scope audit and eight-garden agent-owned campaign/render QA; return to ready, not done. Human playtest verdict is outside roadmap.

Fixed winter fixture destruction by sprinkler blasts, beetles and mower clears; restore missing authored heaters on wave entry. Added winter fixture survival, boss-entry recovery, heater reflection and full 44-wave seeded campaign pilot assertions. Existing Autumn tests already verify crow swoop and prism protection. Branch worker/kr-arcade-t090-heater-73d5b9, head 1ca1fec6; runtime CI not yet verified. Close only if full scope and applicable checks pass.

Kind Robots #6035 merged cf8c2730; latest head 4cff1d83 has fifteen successful checks and one skipped autofix. Crow-bot already implemented and covered by Autumn tests. Audit of Actions steps found the full-year Glitch Garden test is registered under test:arcade-engine but not executed by the PR cabinet workflow. Remaining engineering acceptance: wire the focused Glitch Garden suite into PR CI and confirm the full-year run. No human confirmation gate.

Added independent path-filtered Glitch Garden campaign workflow invoking all eight existing cabinet engine suites and future Glitch Garden suites. This executes the merged #6035 full-year pilot and heater regression in PR CI; branch worker/kr-arcade-t090-engine-ci-4fa831, head 0d1451bc. No manual validation gate. Close only after the focused engine contracts actually pass.

PRs #6035 and #6043 merged (189f6d2e). All substantive checks green; actual focused engine run 140902705822 passed all eight suites, including seeded 44 encounters in 64517 ticks, 331937 points, winter heater survival, crow and frost bosses. Human playtest outside roadmap.
<!-- note:end t-090 -->

## t-091 — Glitch Garden depth slice 4: The Midnight Garden and the endings

<!-- note:begin t-091 -->
CABINETS.md section 13, Glitch Garden (Centipede riff), slice 4 of 5: The Midnight Garden and the endings. The upgrade is "The Four Seasons of the Glitch". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug glitch-garden). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Owner explicitly directed starting t-091 before t-090's independent CI-only PR merges. Retain the dependency for final acceptance; winter implementation is already on main.

Owner-directed parallel implementation: authored five dark remix waves and separate eight-trowel secret route, three Root Kernel field rewrites with four-colour beam gate and season foes, normal and true-ending credits, lifetime champion save flags and Overgrown selection. Added focused save/unlock/core/ending contracts. Branch worker/kr-arcade-t091-midnight-a4c619 head 36225639. Runtime CI and final full-scope acceptance pending; retain dependency on t-090. No human gate.

PR #6045 merged b914a81b; all substantive checks passed, dedicated job 140902715518 confirms secret save unlock, real four-colour beam trajectories across all three core phases, true and normal endings, Overgrown. Remaining broader live-input playtest belongs to post-roadmap handoff; no missing slice-4 features identified.
<!-- note:end t-091 -->

## t-092 — Glitch Garden depth slice 5: Two sprayers and the modes

<!-- note:begin t-092 -->
CABINETS.md section 13, Glitch Garden (Centipede riff), slice 5 of 5: Two sprayers and the modes. The upgrade is "The Four Seasons of the Glitch". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug glitch-garden). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Implemented first t-092 tranche: Endless Lawn seasonal five-wave rollover with main ranked board; UTC-seeded Daily Garden with deterministic layout and personal daily best; campaign save isolation; permanent per-wave medal masks and medal board; eight mastery goals and focused contracts. Branch worker/kr-arcade-t092-modes-8d926a head d307e7d0. Runtime CI pending. Remaining t-092: independently controlled two sprayers, Crossfire, split-bed Garden Rivals, integration and campaign regression QA. No human gate.

#6059 merged 3ddf63a4; all substantive checks passed, including actual full campaign workflow 140929864195. Endless Lawn, seeded Daily Garden, save isolation, medals and mastery complete. Remaining two-player co-op, Crossfire, Garden Rivals and multiplayer contracts.

Two seated players now move and fire independently on the shared garden, share prisms and lives, and earn Crossfire when different players fix segments of the same worm lineage within 30 ticks. Garden Rivals is a local 90-second or wave-clear match with mirrored lamp layout, split bed, independent segment totals and respawn shields, isolated from campaign and ranked scores. Added multiplayer contracts and two-seat registry wiring. Branch worker/kr-arcade-t092-coop-6cfb28 head 905c086b. Runtime CI pending; verify full Glitch Garden workflow and multiplayer integration before final closure.

#6064 merged 78575a01; all substantive checks green, including the complete campaign engine suite (140940270359) and cabinet Chromium checks (140941002518). Two sprayers, shared lives/prisms, Crossfire, split-bed Rivals and standalone modes implemented with persistence and engine regressions. Device/controller-specific subjective playtesting transfers to post-roadmap handoff.
<!-- note:end t-092 -->

## t-076 — Ribbon Riders depth slice 3: The last two fairgrounds and the endings

<!-- note:begin t-076 -->
Ribbon Riders, Lantern Festival Circuit: depth-pass/CABINETS.md section 10, slice 3, plus shared Rules for every slice. #5566 delivered ten late arenas and rival steering; #5694 merged fe340664 (8 green workflows) adds six-second comet trail expiry and champion-unlocked mirrored Encore with compatible saves. Finish bespoke marshals, remaining hazards (including Rainbow Spool), endings and campaign QA; audit actual shipped scope first. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-076.

Implemented persistent one-per-fairground Golden Bows from under-par kind special clears, perfect moon escort, backward compatible save migration, locked secret entry, a playable mirrored four-Marshal gauntlet and final four-rival Rainbow Spool duel, distinct true-ending credits and trophy. Added scripted reward, save, unlock and secret route contracts and wired focused Ribbon Riders suites into cabinet CI. Branch worker/kr-arcade-t076-rainbow-spool-99f641, head 37955f76. Partial t-076; remaining bespoke conveyor/bell pads/portals/spiral hazard work and complete campaign playthrough QA. Runtime CI pending.

PR #6042 merged e693e467; all substantive checks green. Four golden bows and Rainbow Spool gauntlet implemented. Remaining conveyor lanes, bell pads, portals, spiral walls, fuller remix and campaign QA.

Added conveyor lane eight-cell shifts, beat reversal on Conductor arena, two-second global bell flare (new trail cells are physically wider; existing trails glow), paired portal routing with entry/exit reservations, inward spiral walls with warning and collision, late fairground and Rainbow Spool layouts, Encore transforms, focused engine contracts in cabinet CI. Branch worker/kr-arcade-t076-hazards-7c4d91 head bcb33e0c. Remaining acceptance: CI, bespoke coach uncoupling and Loom thread capture audit, and full campaign QA. No manual gate.

#6068 merged 214fc0d3 with all substantive checks passed including real cabinet job 140948831294. Late hazards, full temporary bell width, timed coach uncoupling, Loom thread capture, mirrored secret remixes implemented. Remaining full first-clear campaign/route QA and audit against slice 3; no human gate.

Branch worker/kr-arcade-t076-campaign-qa-61da9f, head a747e482. Scripted campaign through real menu, objective capture and checkpoint paths: 16 standard, 5 secret, 16 Encore events; all 12 Marshal fights, bows, both endings and persistence. Bounded saturated glowbug respawn, mirrored spiral wall rank and phase-2-only conveyor reversals. CI pending. Script stages actors and invokes engine capture handlers; geometry and live movement remain separately tested by existing contracts.

#6084 merged eb644ca4, final head 05369910 with TypeScript, all four contract shards, actual Chromium cabinet checks and branch prune green. Scripted campaign covers 37 events, 12 Marshal encounters, all four bows, both endings, Encore, checkpoint persistence; existing geometry and hazard suites pass. Scripted actor staging is intentional, not an unassisted pilot. Saturated glowbug respawn, mirrored spiral and phase-specific conveyor fixes shipped. Slice 4 social modes remain t-077; no human gate.
<!-- note:end t-076 -->

## t-081 — Brick Bloom depth slice 4: Night Bloom House, the Conservatory and the endings

<!-- note:begin t-081 -->
CABINETS.md section 11, Brick Bloom (Breakout / Arkanoid riff), slice 4 of 5: Night Bloom House, the Conservatory and the endings. The upgrade is "The Glasshouse Grand Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug brick-bloom). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Added nine authored Night Bloom walls with branching vents, fifth golden seed vault, lantern and glow lighting, three-phase Gloom Bloom with four guards, timed shutters and bed-smothering cloud attacks, updated existing route tests and new regression suite. Branch worker/kr-arcade-t081-night-7e4b19. Switch crates, moth, secret Conservatory/Thorn, endings and Second Bloom remain; requeue after CI and merge.

PR kind_robots#5698 merged at 5a43a5faa6d5f658b830120555b8053177303afd; nine final-head workflows passed. Night Bloom House and Gloom Bloom shipped. Switch crates, moth, secret Conservatory/Thorn, endings and Second Bloom remain.

#6072: nine branching Moonflower Conservatory walls, five-seed unlock, Thorn opponent paddle and root guard, normal and true credits/trophies, Second Bloom mirrors and faster ball, validated legacy and secret saves. Focused contracts added. CI pending. Remaining switch crates, moth, further mechanic remix and actual ball play QA; no human gate.

#6072 merged 8c4e2143 on green checks, including Brick Bloom campaign job 140958634222. Secret route, Thorn, credits and Second Bloom verified. Remaining switch crates, moth and campaign QA.

Branch worker/kr-arcade-t081-night-switch-moth-22b7e1, head 4cde5b2a. Authored red/blue switch crates with colour-specific pass-through bolts, moth hover/lock/dive attraction and capture, returning pests across Night Bloom and Conservatory walls, mirrored ring placement, richer secret-house seed drops, focused engine contracts. CI pending; check actual campaign QA before closing.

Full slice delivered in kind_robots#5698, #6072, #6089 and #6095. The final repair #6095 merged at 8d5fa3ca; all substantive checks green, including dedicated Brick Bloom campaign job 140991036311. Night Bloom switches/moth, Gloom Bloom, Conservatory/Thorn, both endings and Second Bloom covered. Human playtesting follows the roadmap.
<!-- note:end t-081 -->

## t-077 — Ribbon Riders depth slice 4: The people slice

<!-- note:begin t-077 -->
CABINETS.md section 10, Ribbon Riders (Tron light cycles riff), slice 4 of 4: The people slice. The upgrade is "The Lantern Festival Circuit". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug ribbon-riders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial scope: four independent local rider seats, allied trail crossing and wrap sides, shared lives and cooperative objective scoring, registry and engine contracts on worker/kr-arcade-t077-coop-7d49c3. Versus, Midnight Marathon, Time Trial and medal board remain; requeue after merge. CI not yet verified.

kind_robots#6096 squash-merged b42ab019 after updating branch from main (base-only Brick Bloom failure fixed by #6095). All latest-head checks green including Chromium cabinet suites. Partial: four seats and co-op Festival play; Versus, rule toggles, Midnight Marathon, Time Trial ghost and medals remain.

Partial slice: versus best of five, unlocked arena selector, bot fill, four rule toggles, unranked match results and regression contracts on worker/kr-arcade-t077-versus-b6e9f4. Midnight Marathon, Time Trial ghost and medals remain; requeue after verified merge.

kind_robots#6106 merged at a5bfa1e8; final head checks green including Chromium job 141129890713. Versus delivered; Midnight Marathon, Time Trial ghost and medals remain.

Partial slice: ranked Midnight Marathon with deterministic shuffled eight-arena bags, growing crews, stable arena retries, independent Festival saves and leaderboard eligibility respecting null. Branch worker/kr-arcade-t077-marathon-8e5d6a. Time Trial ghost and medal board remain; requeue after green merge.

kind_robots#6118 merged at 765ec8ce; all final-head checks passed including Chromium 141148771495 and aggregate contracts 141154797094. Midnight Marathon delivered. Time Trial ghost and per-arena medal board remain.

Partial slice: solo Tag Lap time trials on authored arenas, persisted faster-only personal best ghosts, validated bounded save data, no campaign score or rival interference, retry and arena menus. Branch worker/kr-arcade-t077-taglap-72fb6a. Medal board and final mastery/registry QA remain; requeue after verified merge.

kind_robots#6131 merged at 303a1c29; all final-head checks green including Chromium 141181694484 and contracts 141184343804. Tag Lap Time Trial delivered; medal board and final mastery/registry QA remain.

Per-arena Gift Wrapper, Close Shave and No Brakes medals; cumulative validated saves, medal board across fairgrounds, compact title menu and registry help. Branch worker/kr-arcade-t077-medals-36bc91. Final campaign QA and Conductor catalog refresh before done.

Final slice verified: kind_robots#6139 (per-arena medals) merged 2026-11-29 with latest-head green including Ribbon Riders authored campaign test and Chromium job 141208531622; Conductor catalog refresh #8213 squash-merged at 0b9bd06 after all 24 checks passed. Co-op, Versus, Midnight Marathon, Tag Lap ghost and medals all delivered; slice 4 complete.
<!-- note:end t-077 -->

## t-085 — Pixel Hop depth slice 3: Glacier Moon and Clockwork Planet

<!-- note:begin t-085 -->
CABINETS.md section 12, Pixel Hop (Q*bert riff), slice 3 of 5: Glacier Moon and Clockwork Planet. The upgrade is "The Painted Planets". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug pixel-hop). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial slice 3: Glacier Moon authored with six stages, ice-slide mechanics, twin-peak topology, snowy foes, snowflake picture, 4-crack Snow Globe boss, new score and HUD cues, and regression probes. Clockwork Planet remains. Code branch worker/kr-arcade-t-085-glacier-clockwork-n6q4, PR to follow. Keep this finite task ready after partial merge.

Reviewer (scheduled, 2026-11-23 PT): kind_robots#5659 (Glacier Moon, six stages, Snow
Globe boss) merged on all-green CI (8582ac25). Clockwork Planet remains, so t-085 goes
back to ready.

Partial Clockwork Planet implementation on worker branch: six conveyor and gear stages, two colour schemes, planet map entry. Boss and picture finale remain to be authored; keep task ready after merge.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5674 merged as partial scope. Clockwork
enemies, picture board, Grandfather Cog and complete planets 3-4 QA remain. Returned to
ready; no human approval or deployment inferred.

Partial slice: Brass Clock Face picture board, Grandfather Cog ordered twelve-hour boss with telegraphed row sweeps, gear rotation after four-hour phases, pilot target and four-planet progression regression contracts. Branch worker/kr-arcade-t085-clockwork-f197c3. Clockwork-specific enemies and full QA remain; requeue after green merge.

kind_robots#6122 merged at 205a1dc6, latest-head all substantive checks green including aggregate contracts 141165541480 and Chromium 141161554819. Brass Clock Face and Grandfather Cog delivered; Clockwork-specific enemies and full QA remain.

Clockwork Tick-Tock beat movement, paint scuffing and off-beat rear catch; Boing and Doing pincer and single-disc lure; accessible rainbow discs and row painting from Glacier. Branch worker/kr-arcade-t085-clockfoes-f6bca4. Final campaign QA required before done.

Glacier and Clockwork slice complete. kind_robots#5659, #5674, #6122, #6133 implemented both planets, picture and bosses, beat foes, twins, rainbow discs. #6154 merged ccbebd73; final-head job 141332785056 explicitly ran the four-planet campaign suite and passed, including Clockwork mechanics; all substantive checks green. Human playtest is downstream.
<!-- note:end t-085 -->

## t-082 — Brick Bloom depth slice 5: Two paddles and the modes

<!-- note:begin t-082 -->
CABINETS.md section 11, Brick Bloom (Breakout / Arkanoid riff), slice 5 of 5: Two paddles and the modes. The upgrade is "The Glasshouse Grand Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug brick-bloom). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial slice: shared-lane two-seat co-op, independent controls and sticky ownership, alternating pollen-chain passes, shared seed and boss interactions, distinct paddle render and contracts on worker/kr-arcade-t082-coop-73af9c. Pollen Duel, Endless Greenhouse, Daily Wall, Time Attack and medals remain; requeue after verified merge.

kind_robots#6110 merged at 43160a2a; final head checks green including Chromium job 141130920611. Co-op delivered; Pollen Duel, Endless Greenhouse, Daily Wall, Time Attack and medals remain.

Partial slice: Pollen Duel uses a mirrored Thorn wall, two opposing human paddles, color-owned crates, ball ownership on returns, a timed match with draw handling, unranked and save-isolated entry and result screens, and deterministic contracts. Branch worker/kr-arcade-t082-duel-1fa93d. Endless Greenhouse, Daily Wall, Time Attack, medals and mastery help remain; requeue after verified merge.

kind_robots#6115 merged at 9e219e89, final head all substantive checks passed including campaign 141144390127 and Chromium 141144509299. Pollen Duel delivered; Endless Greenhouse, Daily Wall, Time Attack and medals remain.

Partial slice: seeded endless stitched three-row authored chunks, structural wall validation and repair, solo ranked mode with separate tour saves and unranked co-op, progression contracts. Branch worker/kr-arcade-t082-greenhouse-29e6c1. Daily Wall, Time Attack and medals remain; requeue after verified green merge.

kind_robots#6127 merged at f0aa2069; all final-head checks green including campaign 141181370090, viewport 141181370211 and contracts 141184889504. Endless Greenhouse delivered; Daily Wall, Time Attack and medals remain.

Daily Wall seeded by UTC date; one consumed attempt persisted in the cabinet save; separate date-keyed leaderboard and offline upload identity; deterministic wall and save contracts. Branch worker/kr-arcade-t082-daily-63bc2f. Per-house Time Attack, medals and mastery remain; requeue after verified green merge.

Daily Wall implemented and merged kind_robots#6152 at 79e0c109; latest-head TypeScript, contract suite 141333415543 and campaign 141329565020, Chromium 141330391352 all passed. Remaining per-house Time Attack, medals and mastery.

Time Attack unlocked per cleared house, fixed route and boss, independent best times and checkpoint; per-wall Clean, Quick and Full Chain medals and house board; six mastery goals and registry polish. Branch worker/kr-arcade-t082-timeattack-c3bd71. Final CI and catalog refresh before done.

Final Brick Bloom modes and mastery landed in kind_robots#6110, kind_robots#6115, kind_robots#6127, kind_robots#6152 and kind_robots#6182. Final head 9c2d9e8 passed all substantive checks including campaign job 141524790343, cabinet Chromium 141525751207 and contracts 141529890650. Catalog synchronized through green merged conductor#8235 (7146b6b0). The five depth slices are implemented; human playtesting remains a separate stage. No production deployment or subjective human signoff claimed.
<!-- note:end t-082 -->

## t-086 — Pixel Hop depth slice 4: Bubble Nebula, Rainbow Core and the Blank Canvas

<!-- note:begin t-086 -->
CABINETS.md section 12, Pixel Hop (Q*bert riff), slice 4 of 5: Bubble Nebula, Rainbow Core and the Blank Canvas. The upgrade is "The Painted Planets". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug pixel-hop). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Pixel Hop late planets and finale staged on worker/kr-arcade-t086-finale-4e52bd at 37cb553ec1ca4a5d02a2ed17f6ccd52185d61594. Twelve new campaign rounds, reusable island ferries, paint buckets, star tiles, late foes, Queen and Coil bosses, five secret Canvas layers, normal and true endings, and Repaint save/menu. Added deterministic regression contracts. Review required: check actual TypeScript, campaign, pilot, viewport and Chromium results; verify all scope and reconcile after merge, do not infer visual acceptance or human approval.

2026-11-29 PT: kind_robots#6199 merged at dde0612b after all 16 applicable exact-head checks on bdf1adb6 completed successfully (Prettier autofix skipped), including TypeScript, browser and viewport contracts. Slice 4 delivered: twelve late rounds, ferries, paint buckets, star tiles, Queen and Coil bosses, five Canvas layers, normal/true endings and Repaint save/menu. Done for slice scope; slice 5 (t-087) unblocked.
<!-- note:end t-086 -->

## t-087 — Pixel Hop depth slice 5: Two hoppers and the modes

<!-- note:begin t-087 -->
CABINETS.md section 12, Pixel Hop (Q*bert riff), slice 5 of 5: Two hoppers and the modes. The upgrade is "The Painted Planets". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug pixel-hop). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Pixel Hop final modes staged on worker/kr-arcade-t087-modes-8d1a73 at e4a90a2d6eb89e7db05165ab7d5e9b4712808705. Shared two-hopper co-op with High Five, four-seat timed Paint War on ring and ferry islands, 30 foe-free authored puzzle pictures with saved fewest-hop records and campaign unlocks, medal boards and mastery. Tests added to the auto-discovered cabinet suite. Confirm final-head checks and scope; no local runtime or device-rendered verification claimed. Human playtest follows roadmap completion.

Final modes merged at b000d3b049b697cf90bf5649f2243ab369a91bc4, final head a2375d216fcc93f7ec3cd3c5d24fbdedc7f9c7f1. Verified successful TypeScript 141638151299, all four contract shards, browser 141639065469, viewport 141638081984, aggregate contracts 141643771194, Prettier and security. Catalog conductor#8250 merged at a0d79c6805078cfd7dc0c2fb65e11965cdd0a88e with 22 successful checks. All five Pixel Hop depth slices delivered. Human first-clear time and device playtest remain post-roadmap evidence, not gates.
<!-- note:end t-087 -->

## t-095 — Lantern Swarm depth slice 3: The Midnight and Small Hours forks

<!-- note:begin t-095 -->
CABINETS.md section 14, Lantern Swarm (Galaga riff), slice 3 of 5: The Midnight and Small Hours forks. The upgrade is "The Long Night Festival". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug lantern-swarm). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Lantern Swarm late-watch implementation staged at aa65716f649a62c164c40d0e6cd81524be16d9a4. Twenty-four stages across Thunderhead, Aurora Sea, Old Clocktower and Moon Garden, four distinct Glow choreographies, eight enemy types and four phased Guardians; zone mechanics and tests. Verify latest head CI and gameplay scope against CABINETS.md. No rendered-device or full route playthrough claimed. Requeue concrete gaps if found. Human playtesting follows roadmap completion.

Merged f4fc68390e11af3b8984d83fb3519f1195195a3f, final head 2ae0f19ea0a3966090341c7693ec7f95f53f53f1. Verified 18 successful checks including TypeScript 141779944470, aggregate contracts 141790017127, four shards, Chromium 141780002127, viewport 141779939409, formatting and security. Four late-watch zones, 24 stages, 8 moths, four Glow routes and Guardians implemented. Human campaign timing and subjective playtest are post-roadmap evidence.
<!-- note:end t-095 -->

## t-096 — Lantern Swarm depth slice 4: Dawn and the endings

<!-- note:begin t-096 -->
CABINETS.md section 14, Lantern Swarm (Galaga riff), slice 4 of 5: Dawn and the endings. The upgrade is "The Long Night Festival". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug lantern-swarm). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Dawn Bonfire, Sunrise Glow and Glare finale staged on worker/kr-arcade-t096-dawn-55b1e2 at 27472a8c187869782f09eb88341ff635134073b3. Three-phase capture/rescue/Welcome Glow ending, standard and true dawn credits, Workshop with five token purchases, stage medals and validated Watch checkpoints. Added deterministic contracts and revised prior lap assumptions. Verify CI and actual acceptance; requeue specific implementation gaps if needed, not human playtest.

Merged cc2e380b72615c337a824bdf0a51708cee9d86c8, final head 7816a574e975f1ebddb519ca1aadf5ac4a14be6a. Verified all sixteen substantive checks, including TypeScript 141819857707, aggregate contracts 141829728481, four shards, Chromium 141819858378, viewport 141819857322 and formatting. Dawn Bonfire, Glare, both endings, Workshop, medals and Watch checkpoints delivered. Human duration and physical-device playtesting follow roadmap completion.
<!-- note:end t-096 -->

## t-110 — Repair Rampage depth slice 1: A city with something in it

<!-- note:begin t-110 -->
CABINETS.md section 18, Repair Rampage (Rampage riff), slice 1 of 4: A city with something in it. The upgrade is "The Big Fix Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 1 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug repair-rampage). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial slice 1 implementation: 25 authored towns in five regions and skyline parameters wired to game; remaining window, threat, chain and power-up systems still required.

PR silasfelinus/kind_robots#5582 merged as e6e9b366da1fc3cca75fe2b491c9414a1c996afc; 25 authored towns, regions, weather, skyline parameters and validation landed. All 14 applicable latest-head checks succeeded (Prettier autofix skipped). Partial scope only: window interactions, fix chains, rooftops, power-ups, threats, reserve robots, music and gameplay verification remain. Return to ready for the next implementation slice.

Added chain multipliers, floor completion bonuses and tower restoration rewards to Repair Rampage; partial slice, pending CI and further mechanics.

Partial Repair Rampage depth pass: fix-chain multipliers, floor and tower completion rewards merged in kind_robots PR #5583 (173d818). Remaining campaign mechanics are still unimplemented; keep task ready.

Partial window surprise slice: deterministic snack, toolbox and birthday cake pickups wired into broken windows with visible markers, charge and score rewards, and a 25-town contract test. Implementation PR pending CI; remaining t-110 mechanics still open.

2026-11-22 PT: Repair Rampage deterministic window pickups merged in kind_robots#5586 (b050ac1); 14 checks passed and optional autofix skipped. Continue t-110 with rooftop systems, threats, reserves and music.

Partial slice 1: activated five rooftop systems and four telegraphed environmental threats for Repair Rampage, with deterministic town checks. Code commit 0d0610ccadfcdd5dd821886aa366be050e9dd950; verify CI before merge.

Merged powered rooftops, four telegraphed hazards and seeded attract pilot in kind_robots#5591 (33fd1ab0a9ad75335a2d495cdc9a2c8a9476ab6f); all nine latest-head GitHub Actions checks passed. Partial slice 1; toolbox abilities, reserves, missing window surprises and music remain.

Partial Repair Rampage slice 1: six usable toolbox powers, three backup robots with oil-break recovery, electricity windows, elevator column bonus, original chiptune loop and deterministic gameplay tests. Implementation PR opening; CI and browser verification required before merge. Remaining window scenarios and full campaign work remain open.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5594 merged as partial scope. Complete
slice-one window interactions and verify tools, threats and recovery before advancing.
Returned to ready; no human approval or deployment inferred.

Repair Rampage remaining slice-one window surprises and rascal threat staged at d49e1e85cb6b8eb398057c7ed7e6feaf6d0c4212. Grandpa toolbox revisit, pipe push, bees and honey, balloon roof catch, radio drone repulsion, rascal toolkit, floor feedback and pigeon wiggle counterplay. Eleven encounters including existing timed kitten rescue; grumpy neighbour deferred to slice 2 as specified. Added deterministic tests. Verify CI and exact slice scope, including prior toolbox, rooftop, reserve and music implementations; no human playtest gate.

Merged 8861c756fb26b0247db44d0b5b60b3bb1e841d89, final head 3ad2947f25f31edbf82eb919512a67e4847b2eac. All substantive checks successful, including TypeScript 141849281870, contracts 141860404783, Chromium 141851235422 and viewport 141849422541; branch prune 141864307691 successful. Eleven first-slice encounters, five threats, authored towns, existing chains, rooftops, tools, reserves and music. Grumpy neighbour and later region mechanics belong to slice 2.
<!-- note:end t-110 -->

## t-097 — Lantern Swarm depth slice 5: Lantern Duet and the extra modes

<!-- note:begin t-097 -->
CABINETS.md section 14, Lantern Swarm (Galaga riff), slice 5 of 5: Lantern Duet and the extra modes. The upgrade is "The Long Night Festival". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug lantern-swarm). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Final modes staged at 3295ef9817d30e77bbc0c522cb2bbe1ba1461c81. Two independent seated lanterns, combined link beam, link break on hit, two-way capture and rescue, all-eight-zone Endless Night rotation with solo-only leaderboard, and cleared/seen Glow Gallery practice with saved best hits. Solo Watch checkpoint is not replaced by replay modes. Deterministic mode and save contracts authored. Verify final-head checks, actual cabinet controls and remaining scope; requeue concrete gaps, not human approval.

Merged a77b4f71c58638705d5e10b5aaed0c8d47a0d20e, final head c561eab54e7232c19e1d977e0dbf95ba2d157465. All 17 substantive checks passed including TypeScript 142162313818, contracts 142170729010, Chromium 142162403980, viewport 142162561032 and prune 142176101856. All five slices delivered. Catalog refresh PR conductor#8267 opened separately. Physical-device and full human campaign playtest follow finite roadmap completion.

AUTO-PARKED by process_task_events.py (conductor/t-112): this event's operation was 'done' and named silasfelinus/conductor#8267 as merged, but the GitHub API reports it is not merged yet. Re-queue a fresh 'done' event once the PR actually merges.

Both implementation silasfelinus/kind_robots#6246 and catalog silasfelinus/conductor#8267 are now verified merged. Final implementation a77b4f71c58638705d5e10b5aaed0c8d47a0d20e, 17 substantive green checks. Catalog c8c24b343d29a68900977e06e078f57183c0c19c, 22 successful checks and two skips. Previous auto-park was solely the unmerged catalog reference, now resolved. All five Lantern Swarm development slices delivered; human playtesting follows roadmap closure.
<!-- note:end t-097 -->

## t-154 — Arcade audio approval-queue admin page, and cabinets that switch music scenes

<!-- note:begin t-154 -->
Follow-up to silasfelinus/kind_robots#3606 (closed by kind_robots#3681, which shipped the soundtrack manifest, the gesture-safe mixer and admin-only GET/POST /api/arcade/audio-jobs). (1) Add an admin page plus a content/channels/admin/*.md tab (requiredRole ADMIN) over those endpoints: list briefs per cabinet/cue, relay readiness, existing jobs, and an Approve button that POSTs {game, cue, approve: true}. (2) Have Gloom Invaders, Ghost Trail and Prize Show Panic set musicScene ('boss' / 'level-2') so the cabinet crossfades between tracks, and call playCue for the shared cues where it fits. (3) Check in a real browser at 390/768/1440 and with a gamepad: no sound before the first gesture, mute and the Vol slider work, and music stops on cabinet exit and route change. Does not enable generation; that is t-155.

2026-11-23 PT: implemented an admin-only Arcade Soundtrack Studio page with channel registration, per-cue brief list, relay readiness and existing ArtJob status, explicit approve/retry actions using the existing secured API, and client-side gating that cannot bypass server authorization. Added unit and source contract coverage to verifyArcadeSoundtrackBriefs. Kind Robots worker PR awaits final-head CI. Remaining t-154 scope includes Gloom Invaders, Ghost Trail, and Prize Show Panic soundtrack scene-switching and post-deploy browser/audio-device verification; do not mark full task done on this UI slice alone.

Follow-up on open Kind Robots PR #5652 (commit 7ebdf2e): added musicScene getters to Gloom Invaders, Prize Show Panic and Zuzu Ghost Trail for pressure-based level-2 transitions, later-episode themes and live boss cues; source contracts now assert those hooks. Still pending CI, verified rendered/ingested recordings, shared playCue integration and real browser/gamepad/audio QA. No generation enabled, no publication or deployment.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5652 merged as partial scope. Shared
recorded cues and automated browser/controller playback tests remain. Audible and physical-device observations are post-roadmap playtest notes, not acceptance gates.
Returned to ready; no human approval or deployment inferred.

Remaining shared pickup/danger/impact/victory cue routing for Gloom Invaders, Prize Show Panic, Ghost Trail staged at e5c0e08dc34b09bc0912ffe6851e1b335eb18f36. Mixer active recorded cue bus honors live volume, effects mix, mute and retirement/route teardown. Unit and actual Chromium cabinet contracts at 390/768/1440 exercise gesture, scene changes, synthetic gamepad, volume, mute and unmount; included in cabinet CI. Verify final-head checks. No new recordings, production writes or generation enabled; real audio-device listening belongs to post-roadmap playtest, and actual track ingestion to t-155.

Admin and scene switching shipped in #5652; remaining shared event cues and playback controls merged in kind_robots#6276. All substantive latest-head checks passed (8502ad4d). Job 142388378934 log explicitly confirms mixer contracts and actual Chromium gesture, scene, volume, mute, teardown at 390, 768, 1440; synthetic gamepad exercised at 768. Real track ingestion belongs to t-155, physical audio listening to post-roadmap playtest. No deployment claimed.
<!-- note:end t-154 -->

## t-107 — Burrow Buddy depth slice 2: Spring and Summer

<!-- note:begin t-107 -->
CABINETS.md section 17, Burrow Buddy (Dig Dug riff), slice 2 of 4: Spring and Summer. The upgrade is "The Year Under the Garden". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug burrow-buddy). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial t-107: twelve authored Spring/Summer layouts, clay digging and stable tunnels, dark pockets and puff-lit lanterns, Plant the Seeds and Keepsakes objectives with clear gating and tests staged at 2659b643149460c4b637082e023316d67d54f85e on worker/kr-arcade-t107-seasons-7d6c91. Remaining Worm Escort, snail/firefly, two three-phase bosses, surface garden, Potting Shed, saves, full Spring clear/screenshots. Requeue after verified green merge; no human gate.

Kind Robots #6297 merged as d2194905437c2e99b8ea6bd6f380917fa1c56c33 after all eleven latest-head workflows passed. Twelve gardens and seasonal foundations landed. Remaining Worm Escort, snail/firefly, two three-phase bosses, surface garden, Potting Shed, saves and full Spring clear/screenshots; return to ready, not done.

kind_robots#6297 merged d2194905437c2e99b8ea6bd6f380917fa1c56c33; final head 9815a392 all substantive checks passed, including contract shards, TypeScript, formatting and browser matrix. Partial slice: next implement escort, snail and firefly, bosses and season progression. No deployment or full cabinet QA asserted.

Partial t-107: Worm Escort, snail shell/slow trail and harmless fireflies that light nearby Buddy and convert to lanterns, authored Summer placements, goal-aware pursuit and regression tests at 1318eaf4d69d9681dc976618ccc43ea0a0201956 on worker/kr-arcade-t107-escort-c8e42a. Remaining two three-phase bosses, surface garden, Potting Shed, season checkpoint saves and full Spring playthrough/screenshots. No human gate; requeue after green merge.

Kind Robots #6298 merged 34687a75d06069b9680183877d0384a252ab15a3; final head f902e871 all substantive checks passed, prune passed. Escort, snail and firefly tests landed. Remaining bosses, surface garden, Potting Shed, save/resume and visual/full-campaign QA. No human gate.

Partial t-107: Queen Thimble and Old Kettle gated encounters, two authored arenas, three phases each with puff windows, grublet guard, physical slump and turnip collisions, row steam and underside charge vulnerability, boss HUD and regression tests staged at 1958746ae12c78f09d6da9ea988179b5eb971ffa. Remaining surface garden, Potting Shed, season saves, Spring clear and screenshot evidence. Requeue after verified green merge; no human gate.

Kind Robots #6300 merged a73805f785b2e77227e7aaa611ab733d1b431d67, final head ed321a48e98a16d84c0db2487336662e53a5ad6a; all substantive checks and prune passed. Both Season Grumps landed. Partial task: Potting Shed, surface garden, seasonal saves, full Spring clear and screenshots remain. No human gate or live deployment verified.

t-107 remaining feature implementation staged at 29977534ce7f935409441750ae768692785fee03 on worker/kr-arcade-t107-progression-f8c93b: surface garden patches bloom, earn seeds on clear, Potting Shed five items with escalating costs, season checkpoint/resume, two Keepsakes truly buried in slumps, engine regression tests and Chromium artifact capture for all twelve gardens at 390/768/1440. CI and visual inspection pending; unstaged Spring clear not yet evidenced (pilot progress logging added). Requeue if QA remains incomplete; no human gate.

#6312 merged 5ae25999257cfca6eca87024290c34fd24cf6a2f, all final-head c60a5e90 substantive checks and prune passed. Chromium run 46624161877 artifact 15475635026 contains 39 captures, all 12 gardens and shed at 390/768/1440; inspected contact sheets, no canvas clipping or shop overflow. Continuous Spring clear remains unverified; requeue for a genuine input-only scripted clear, not another staged smoke test.

#6312 merged green; 39 Chromium screenshots inspected (artifact 15475635026). Follow-up 4a2002250984784bb7b292978413aaffa6ce86af explicitly runs soil/boss/save suite in CI, fixes final-life race and obstacles in pilot steering, and requires genuine six-garden Spring input replay on fresh engine, including all Thimble phases. Replay and candidate progress uploaded as evidence. Do not close until this actual run passes; no human gate.

2026-12-01 PT: kind_robots#6317 merged as e6938fa27b0c5fff53beff607793d9e1beb039c4 after every latest-head check passed on 3bb31880 (contract shards 1-4, contract verifiers, the cabinet Chromium job running the soil/boss/save suite and the Spring replay, TypeScript, Prettier, layout and viewport). The attract pilot alone died in gardens 3-4 on every seed, so the test now runs a deterministic backtracking search over ordinary controller states (rewind before a death, try a short held detour, keep it only when Buddy survives well past it). Seed 1 clears Spring with legitimate rising-edge input only: all six gardens restored, Queen Thimble phases 1-3, Summer reached with a life left, and the 8137-frame stream replays exactly on a fresh engine. Assertions were not weakened. With the gardens, objectives, snail/firefly, both grumps, Potting Shed, surface garden, saves and the 39 inspected screenshots already merged, slice 2 is complete. Production deployment unverified.
<!-- note:end t-107 -->

## t-099 — Rover Ramble depth slice 2: The Tow Train, outposts, Rime and Cinder

<!-- note:begin t-099 -->
CABINETS.md section 15, Rover Ramble (Moon Patrol riff), slice 2 of 4: The Tow Train, outposts, Rime and Cinder. The upgrade is "The Five Moons Rally". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rover-ramble). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Unblocked: t-098 (slice 1) shipped in kind_robots#3854.

Tow train delayed trajectory, cargo and goodwill, three functional pods, outpost garage, validated moon-start checkpoint saves and regression tests staged at ea65cc486321129c1e3af707a2eb35e027f47272 on worker/kr-arcade-t099-tow-train-c6a81d. Partial t-099: Rime and Cinder terrain, guardians, remaining garage upgrades and pod types remain. Requeue after verified green merge.

Verified kind_robots#6292 merged (cc7527451a62692d93db2f1ee36a7e60a6f7a79f); final head 058500f2b741aeb6f2b52332207be852691a2d92 passed all substantive CI including TypeScript, contract shards, cabinet Chromium and viewport. Tow Train, garage and checkpoint saves landed. Remaining Rime/Cinder terrain and Guardians, lamp/magnet pods and garage upgrades are still t-099 scope. No deployment asserted.

Rime throttle and ice terrain, Cinder vents/geysers/ash, distinct moon visuals and music, mandatory three-phase Guardians, expanded garage and pod powers with checkpoint persistence staged at f316a98835c782d42306d237e2ad12a1d33e5a50. Regression tests authored; verify final-head CI and real encounter playability. Lamp and magnet currently support ash/cargo; extend to Far Side darkness and gems in t-100. No human gate.

#6294 merged 56afced767a0a69ebc302bc24ba94fef35dbb7ac; final b3eb9ef9 checks green. Existing tests call guardian damage directly. Remaining original acceptance: controller-driven clear through Rime and Cinder, outpost verification and cabinet screenshots. No new scope or human gate.

c0efe82de173a39366a0aea205944abcdb1a1cf9 on worker/kr-arcade-t099-rally-4ac8d2 adds continuous normal-input Rime/Cinder replay from a validated Rime-start save, all six Guardian phases, outpost purchases and checkpoint verification; explicit existing terrain/train/garage regressions, 39 Chromium captures. Original acceptance only; no human gate. CI and capture review pending.

#6292 and #6294 implementation plus #6328 acceptance merged. Final head 71bab8e76016a43caab2a16864e97e8091232a2d all substantive checks completed green; merge 6b7e04556a2b9d7563fd3b571bb03a80454b59cd. Cabinet job 143050320281 verified continuous Rime/Cinder input-only replay from validated section 6 checkpoint, seed 1, 27373 ticks, all ten sections and six Guardian phases, garage purchases and checkpoint 16 with eight lives. Inspected 39 cabinet screenshots at 390/768/1440 from artifact 15549675113: distinct moons, shop, bosses and readable HUD. Boss intro labels briefly overlay sprites but do not clip controls. Original slice scope satisfied. No manual deployment asserted.
<!-- note:end t-099 -->

## t-111 — Repair Rampage depth slice 2: The first two regions

<!-- note:begin t-111 -->
CABINETS.md section 18, Repair Rampage (Rampage riff), slice 2 of 4: The first two regions. The upgrade is "The Big Fix Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug repair-rampage). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

First ten town scenes, narrow lighthouses, chimney and clock faces, crane and washing-line traversal, day clock, wave and flowerpot tells, grumpy neighbour, lamp and bell deadlines, three-phase Wanda and Sulk repair encounters, Wanda rebuild, Town Hall purchases, postcards and region checkpoint saves staged at 7f2835be638ceff82d881669346c7fd0cb86b183. Scripted Harbourside clear and phase contracts authored. Verify CI and acceptance, especially actual boss traversal and rebuild interactions; no human approval gate.

#6274 merged eadebdf1cfa02788881b226a77849cf954dd3790, final head 0bcc0491 all substantive checks passed. Remaining original acceptance: continuous Harbourside clear driven by input, ten town captures, real boss traversal. Existing test writes windows/coordinates directly, so does not establish that acceptance. Prioritize closure without adding scope.

975fb1d7d18ba0fff88916f0e07bd25853790ac6 on worker/kr-arcade-t111-harbour-a7d9c2: require input-only Harbourside clear, real repairs in all five towns, three Wanda phases and postcards, deterministic fresh replay; run all existing Repair Rampage engine regressions explicitly in CI and capture ten towns, two bosses and Town Hall in Chromium at three widths. Do not mark complete until evidence passes and screenshots inspected; no new scope or human gate.

#6274 implementation and #6325 acceptance merged. Final head a13d2cda48939d10453069919afad05f9351cfb6 passed all substantive checks and prune; merge bd402108574785827a836a837d0d188b2d0fb139. Cabinet job 143043192184 verified continuous Harbourside clear, seed 1, 4108 ticks, five towns repaired, all three Wanda phases, four surviving robots and five postcards. Existing region suite verified Sulk, rebuilding, purchases and saves. Inspected all 39 town/boss/Hall Chromium captures from prior equivalent head; final browser run passed again. Original acceptance satisfied; no manual deployment asserted.
<!-- note:end t-111 -->

## t-100 — Rover Ramble depth slice 3: Prism, the Far Side and the endings

<!-- note:begin t-100 -->
CABINETS.md section 15, Rover Ramble (Moon Patrol riff), slice 3 of 4: Prism, the Far Side and the endings. The upgrade is "The Five Moons Rally". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rover-ramble). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

b93f1fc2feb101001f9e7ced65c0a1eca40384f5 on worker/kr-arcade-t100-late-moons-e29c73: Prism lower gravity, floating rocks, crystal shot bending, prism drones and wells; Far Side headlight mask, flare and mimic crates, faster shadow pursuers; Geode Matriarch and Big Mischief three-phase encounters; fork options, 25 collectible gems and magnet reach, saved unlock and credits; extend CI normal-input replay through both moons and capture all sections/guardians/credits. CI pending; verify original acceptance and inspect screenshots before done, including route par and final phase playability. Championship mode belongs to t-101, not this PR. No human gate.

KR #6344 merged as cac8713f2d30a6bfe3bb4467cca4464f78bcaa09 after all eleven exact-head workflows passed, including continuous late-moon input and cabinet browser contracts. Prism, Far Side and Rally finale landed. Route-specific par, detailed acceptance and screenshot inspection remain; requeue partial scope, do not mark done.

#6344 merged green cac8713f2d30a6bfe3bb4467cca4464f78bcaa09; cabinet job 143123046542 passed real continuous Prism/Far Side replay seed 1, 25571 ticks, all eleven sections, six Guardian phases, eleven surviving lives. Inspected 45 late-moon/Guardian/credits/garage viewport captures from artifact 15558122255; no clipping, deliberate Far Side darkness, garage text fits. a9e79069cca3aa61393362f9fbcc8b5eca815ae3 adds consistent fork par in HUD, bonuses and reports, scout preview, route indicator and regression cases for actual garage choice, saved routes and gem collection. CI pending; close on verified green and inspect final fork capture. Championship mode remains t-101.

#6344 and #6347 merged; latter merge 2d509a139477c672bf645c68f5848a1f9a290495, final head 4aa7f1ce6ee60d6db902330c920cc980e704fb8b: all 16 substantive checks passed, formatting autofix skipped. Continuous Prism/Far Side input replay and all Guardian phases passed. Final fork acceptance (route-specific par, garage selections, gem pickup and persistence) passed in cabinet job 143157333311. Inspected all three canyon-fork captures from artifact 15560709997; scout and par labels legible without clipping. Earlier 45 late-moon/guardian/credits screenshots verified. Championship gameplay is t-101. No manual deployment asserted.
<!-- note:end t-100 -->

## t-112 — Repair Rampage depth slice 3: The rest of the tour and the storm

<!-- note:begin t-112 -->
CABINETS.md section 18, Repair Rampage (Rampage riff), slice 3 of 4: The rest of the tour and the storm. The upgrade is "The Big Fix Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug repair-rampage). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial t-112 at 9ab31154e4a532f54e0144ea4aa58e8a309d8fb7 on worker/kr-arcade-t112-late-towns-9de4af: 15 authored town scenes, staggered floors, 12-floor glass towers, cable cars/bridges/gondolas, pylon and ordered marquee objectives, street goats/cart/mud hazards, lightning/searchlight, distinct day/night music, updated regional regression and 25-town viewport captures. CI pending. Remaining Big Blimp/Ironjaw/Storm bosses, credits, true ending/Encore Tour, full campaign acceptance, detailed hazard/transport and screenshot QA. Requeue on green partial merge. No human gate.

KR #6355 merged as 25e09ccff90b66fbf661014170e30fc9a57f3a0a after ten exact-head workflows passed. Fifteen late town scenes, transports and hazards landed. Remaining three bosses, credits/Encore, full campaign replay and visual acceptance; partial, not done.

#6355 merged green, branch pruned. 6f39bae5a4e214d2b449ea38a2d6a75bdae38a57 on worker/kr-arcade-t112-finale-b7f29d adds the three remaining storm bosses with three phases each, finite tour ending, gold postcard ending, persistent Encore unlock and harder remixed Tour, plus an input-only full 25-town replay with Town Hall purchases, phase regressions and browser capture of all five bosses and credits. CI and visual review pending. Verify actual full-tour clear and boss mechanics before closing; no human gate.

Repair Rampage slice 3 landed in kind_robots#6355 and #6362. Verified #6362 merge 5ad1366e79954662f5c51f3b0771602351690802 is on main and final head 15ba24668c58c7f676e751dd081d82a1ca25a878 passed all substantive checks. Actions run 46817960150 passed region and boss regressions, the continuous full 25-town input replay through credits, and browser capture at 390, 768 and 1440 widths. Screenshot artifact 15575565384 was published by CI; download returned 403, so manual visual inspection was unavailable. Crew, co-op and additional modes remain t-113.
<!-- note:end t-112 -->

## t-113 — Repair Rampage depth slice 4: The crew

<!-- note:begin t-113 -->
CABINETS.md section 18, Repair Rampage (Rampage riff), slice 4 of 4: The crew. The upgrade is "The Big Fix Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug repair-rampage). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial scope: Repair Rampage per-town medal board and save compatibility on worker/kr-arcade-t113-medals-e67b. Medal regressions and continuous 25-town replay passed. Browser matrix running locally. Rivet, Gizmo, Team Lift, three-seat co-op and the three additional modes remain open. Return to ready after a verified partial merge.

Kind Robots #6374 merged at edc479a177c80e106310bf24904bffbb8316adf5 after all 16 substantive final-head checks passed. The per-town medal board and saves landed. The full 25-town replay and Chromium cabinet assertions at phone/tablet/desktop widths passed. Rivet, Gizmo, Team Lift, three-seat co-op, Fix-Off, Rush Hour and Postcard Run remain.

PARTIAL t-113: worker/kr-arcade-t113-replay-891a52 adds Rush Hour and Postcard Run, ranked Rush only, validated persistent time records and save isolation. After verified merge return to ready, not done. Rivet, Gizmo, Team Lift, three-seat co-op and Fix-Off remain.

Kind Robots #6392 merged at e8a07f6e7212228b35c56d29aa20235df0d91aac after all 15 substantive final-head CI jobs passed (one expected autofix skip). Rush Hour and Postcard Run landed. Rivet, Gizmo, Team Lift, three-seat co-op and Fix-Off remain. Partial scope; return to ready.

worker/kr-arcade-t113-finish-3e71ca adds selectable Bolt/Rivet/Gizmo with differentiated sprites and movement, independent three-seat movement/tools/charge, Team Lift, shared hazards and boss attacks, Fix-Off window race, and co-op-safe rankings. Prior PRs #6374 and #6392 delivered medals and solo replays. Candidate for full t-113 closure only after green tests and rendered three-seat acceptance, not a partial close or human gate.

Reviewer close-out: Kind Robots #6401 merged (squash 4ab94574) after all 16 substantive final-head checks on 884adb43 passed (one expected Prettier autofix skip). The red Chromium check was a test-locator bug: multi-seat cabinets move .cabinet-screen out of #cabinet, so the three-seat screenshot now targets '.cabinet-screen canvas'. Rendered three-seat acceptance passed in real Chromium (CI and locally; seat two and three move independently, Bolt, Rivet and Gizmo render with their own d-pads, Fix-Off starts). With #6374 medals and #6392 Rush Hour/Postcard Run, the full slice 4 scope has landed.
<!-- note:end t-113 -->

## t-101 — Rover Ramble depth slice 4: Championship, Tandem and modes

<!-- note:begin t-101 -->
CABINETS.md section 15, Rover Ramble (Moon Patrol riff), slice 4 of 4: Championship, Tandem and modes. The upgrade is "The Five Moons Rally". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rover-ramble). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

PARTIAL t-101: Kind Robots worker/kr-arcade-t-101-20261202-rover-6df19c42 implements Tandem seat controls and persistent ranked-score exclusion. Return to ready after merge, not done: Championship, Time Attack, Endless and medal board remain.

Kind Robots #6387 merged at 1a0cad1bf15cc64d39d7ae9d7d65aa12e5bb12fa; final head de2d5f9311cae0364daf5b479b66c3d583364d42, 17 substantive checks passed, autofix skipped. Tandem landed. Partial only: Championship, Time Attack, Endless and medal board remain. No deployed verification.

worker/kr-arcade-t101-modes-2a74d1 implements Championship, gold ending, moon Time Attack, ranked Endless Ramble and persistent per-letter split/stamp board. Tandem was merged in #6387. Review against full t-101 scope and close only after substantive CI and rendered acceptance pass; do not mark done on implementation alone.

Kind Robots #6397 merged 4675e4d6e6f0a88fef4b2a1966d7867642b029bd, final head 87bf59f866d02daf4b14e2c6fd78d36c1fd823e5; all substantive checks succeeded, optional autofix skipped. Gameplay modes landed. Remaining explicit CABINETS.md last-slice acceptance: registry blurb/howTo, games.yaml catalog entry, targeted Chromium screenshots of the mode menu, medal board and rendered modes; verify pilot and then close t-101, not another gameplay expansion.

worker/kr-arcade-t101-acceptance-8a2f63 fills earlier missing Big Tumble Guardian, makes full-train Time Attack stamp attainable, replenishes Endless turret, updates registry, and exercises all five Guardians and replay screens through Chromium. Catalog update companion PR required. Full t-101 closure after both PRs land green, mode screenshots and pilot pass.

Full Rover Ramble final slice verified. Tandem landed in kind_robots#6387; Championship, Time Attack, Endless and medals landed in #6397. #6411 merged at 9f4c73105a7218d738d5fb90534a01c7946fbd33 with all 16 substantive checks passing at head 841b59fb6a32453b0942913717c0ac1d863edb05. Catalog companion conductor#8362 merged 8bd967ca9f2c4dd4ca37404ba010ecaace381935 with all 22 substantive checks passing. Deterministic pilot, Rime/Cinder and Prism/Far Side continuous replays passed. Exact-head local Chromium rerun covered 26 sections, all five Guardians, menus, medals, replay modes and the golden ending at 390/768/1440; inspected representative images at each width. Production deployment and human playtesting remain separate.
<!-- note:end t-101 -->

## t-115 — Rain Catcher depth slice 2: The first two gardens

<!-- note:begin t-115 -->
CABINETS.md section 19, Rain Catcher (Missile Command riff), slice 2 of 4: The first two gardens. The upgrade is "Gardens of the World". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rain-catcher). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Implemented two playable special forecasts, three paddy barrels and monsoon bands. Partial: bosses, terraces, harvest, greenhouse and save/resume remain.

kind_robots#6010 merged after all substantive latest-head checks passed. Garden objectives and monsoon mechanics shipped; bosses, terraces, Harvest, Greenhouse and save/resume remain.

Partial garden checkpoint slice on worker/kr-arcade-t115-checkpoints-ad61. Save the next garden at the fifth-wave clear, including score, bed growth and reserve beds. Continue or start over through the real cabinet save path. Scripted Orchard clear and reload regressions, targeted TypeScript, and Chromium at 390/768/1440 passed. Terrace refinements, Harvest, Greenhouse, Nimbus and Monsoon Drummer remain. Return to ready after a verified partial merge.

Kind Robots #6377 merged as ce8bdd09143efc9ce6b85a4bb71ad9bbeb4ed5de after 16 substantive final-head checks passed. Garden checkpoints, Continue Garden and New Tour were verified by scripted Orchard clear and Chromium including touch. Terrace refinements, Harvest, Greenhouse, Nimbus and Monsoon Drummer remain.

Partial Garden slice on worker/kr-arcade-t115-harvest-a620. Greenhouse offers six working seed purchases, checkpoints retain purchases and interlude phase, and Harvest tallies growth and fruit. Scripted Orchard clear, all upgrade rules, strict TypeScript and real Chromium purchase flows at 390/768/1440 passed. Nimbus, Monsoon Drummer and final terrace QA remain. Return to ready after verified partial merge.

Kind Robots #6410 merged as 133f33e113b585c0de50ef146b209227c84e4ce3 after all 16 substantive checks passed on exact head edc5e7aebac754b7473abcb8eba0c9e77dba2be1 (Prettier autofix skipped); reviewer opened the PR from the stranded worker branch. Greenhouse upgrades and Harvest delivered. Partial scope, back to ready with the claim released. Nimbus, Monsoon Drummer and final terrace QA remain. Production deployment unverified.

worker/kr-arcade-t115-spirits-8d3e71 adds Nimbus and Monsoon Drummer at waves 5/10, each three distinct phases, gusts, watering tears, telegraphed launcher lightning, giant hail and thunder-beat chain bonus. Adds terrace music, Spirit music, phase/pilot regressions and CI Chromium screenshots of ten waves/six boss phases at 390/768/1440. Prior #6410 delivered greenhouse/harvest. Candidate for t-115 closure only after exact-head engine/pilot and rendered acceptance pass.

Kind Robots #6412 merged as 538dadcf4498963027aeafc976e12bfb27e99baa. Exact head 2362e19521be86084bac868a26b8a0fd241c6855: all 17 substantive checks completed successfully, optional autofix skipped; Arcade Cabinet Browser Contracts run 46968591306 explicitly passed Rain Catcher first two gardens and Storm Spirits. Prior #6410 covered harvest/Greenhouse; first two gardens complete. No production deployment verified.
<!-- note:end t-115 -->

## t-124 — Cocoa Counter depth slice 3: Moonbase Milk Bar and Clocktower Tea Room

<!-- note:begin t-124 -->
CABINETS.md section 21, Cocoa Counter (Tapper riff), slice 3 of 5: Moonbase Milk Bar and Clocktower Tea Room. The upgrade is "The Cozy Cafe Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cocoa-counter). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t124-venues-4c97ef implements Moonbase and Clocktower shifts, low-gravity and conveyor/turntable counters, five patron behaviours, both three-phase regulars, two bonus games, music, skins and staged engine regressions. Candidate for full t-124 close after green CI and real rendered acceptance; do not mark done on implementation alone.

Kind Robots #6399 merged a0828ae6f6ed07f9618e4cb7f10b24e207f46634 after all substantive final-head checks passed. Venues three and four landed. Targeted Chromium coverage and continuous playable tour/pilot proof not yet verified; finish acceptance before closing t-124. No human gate.

After the venue implementation in Kind Robots #6399, staged actual-cabinet Chromium captures at 390/768/1440 and an uninterrupted input-only tour cover both new venues, the six boss phases, both bonuses, and four golden mugs. The acceptance branch also corrects the Endless order test for the new rotation. Open the Kind Robots acceptance PR and verify latest-head CI and merge before closure.

Kind Robots #6419 merged 6f38060475a2949588eb0ae36b6038d7e9f8193d. Exact head efeecd340133f4cc0bc5cf865185423affd70b19: all 17 substantive checks successful, optional autofix skipped; run 46980700091 explicitly passed continuous four-venue tour and actual cabinet Moonbase/Clocktower browser acceptance. Prior #6399 landed the venues. Complete t-124; no deployment verified.
<!-- note:end t-124 -->

## t-118 — Petal Post depth slice 1: Street engine and Primrose Lane

<!-- note:begin t-118 -->
Petal Post, A Season in Blossom Valley: depth-pass/CABINETS.md section 20, slice 1 (Street engine and Primrose Lane), plus shared Rules for every slice. #5676 (28514e53) delivered bloom persistence/wilting/subscriptions; #5690 (e62e1e46, 8 green workflows) delivered Park Loop, ramp throws, seven landmarks and shop refills. Finish authored Primrose Lane segments/two-sided street and slope audit, deterministic day/week and pilot evidence, rendered device QA. Existing earlier archive T118-HISTORY.md. No deployment/human playtest verified. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-118.

Recovered the owner-directed existing claim. worker/kr-arcade-t118-primrose-8c32 at 8672779410551cfc76290699e4ad886dd86ef281 adds authored variable-length street segments, four new houses across the week with persistent bloom, flat Primrose grade with slope movement contract, authored refills, adaptive Gazette, deterministic pilot and six-day actual cabinet captures at 390/768/1440. Candidate for closure only after exact-head checks and full original acceptance; no local execution or deployment verified.

Kind Robots #6422 merged 10f1bdef522923771172de34dd6cabeacd72ffc8; final head 5b87634c95b46874dde949608737f27fcbfac388 all 17 substantive checks green and optional autofix skipped. Browser job 143838527157/run 46984739512 explicitly passed all six authored weekdays/Gazettes at 390/768/1440, engine rules and deterministic input-only pilot (five completed daily reports, reached Saturday, ended at 48325 score). Slice 1 requires a deterministic week test and terminating pilot, not a campaign win. All six weekdays covered by staged deterministic tests; Sunday and depot/save are slice 2. #5676 and #5690 delivered preceding bloom and Park Loop work. No deployment verified.
<!-- note:end t-118 -->

## t-125 — Cocoa Counter depth slice 4: Campfire Canteen and the Rainbow Diner

<!-- note:begin t-125 -->
CABINETS.md section 21, Cocoa Counter (Tapper riff), slice 4 of 5: Campfire Canteen and the Rainbow Diner. The upgrade is "The Cozy Cafe Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cocoa-counter). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t125-campfire-rainbow-6f91bd at fe098b242cc1330efb6c5aae875bae4320f1895d adds Campfire Canteen log bumpers, sleepy bears/raccoon tip thieves, Big Bear Picnic order ladder, timing-based Toast the Marshmallows, secret Rainbow Diner with mixed counter mechanics/eight drinks/all five returning regulars, distinct room/music, normal and true endings, persistent Double Shift New Game+ and tests. Require exact-head green checks including continuous input-only tour and rendered cabinet evidence before completion; no local execution or deployment verified.

#6434 head e3e02a8d4cf2a8a41e49816d0ea210996515d340 passed browser captures but cabinet run 47013983469/job 143941117954 failed stale Burrow greenhouse and the Cocoa input-only tour reached the secret diner without clearing Rainbow Rush. Merged current main (includes verified #6432) into the existing branch without force, retained all five bosses and all shifts, added staggered shared attack warnings, more readable finale pacing, clock/conveyor flight prediction and life-loss replay diagnostics. Latest repair head b3d9dc42ef662e1c393f70a14d8905833f54c7f4 remains in review pending all substantive exact-head checks; continuous true-ending acceptance assertion unchanged. No deployment verified.

#6434 exact-head 91cede5cc73488108e5efbd4face6fa7f854ae7d cabinet run 47017963802/job 143954152236: browser captures passed; continuous replay reached Rainbow Rush (venue 5 shift 5), score 1119585, 101217 ticks, but last life lost to a full mug sliding off the end with moving/splitting bosses. Repair c3f47ea233e271563f6dabd7de786223aba110b8 merges current main and guards one outstanding delivery per counter in Rainbow Rush pilot, predicts crab movement, holds crab warning until in-flight deliveries resolve, grants one extra mug-bot on entering secret diner as reward for all five Golden Mugs (not on resume), and tests the reward and delivery guard. Full true-ending acceptance assertion remains unchanged. Remain in review until exact-head substantive checks green; no deployment verified.

#6434 merged 1210c9452e891cdaf75ff163f03f488d20a8ea79. Exact head a4ec970357cdaa6c5fcabd26d97f8e6d92ce09d5 all 17 substantive checks successful, optional autofix skipped. Cabinet run 47021477944/job 143966369210 passed continuous input-only six-venue tour with all five Golden Mugs, Rainbow Rush true ending, 1320250 score at 117334 ticks, deterministic repeat and final save assertions, as well as Campfire/Rainbow cabinet captures at 390/768/1440. Campfire, secret diner, normal/true ending, Double Shift and save regressions accepted. Branch prune succeeded. Unlock t-126. No deployment verified.
<!-- note:end t-125 -->

## t-126 — Cocoa Counter depth slice 5: Two baristas and the modes

<!-- note:begin t-126 -->
CABINETS.md section 21, Cocoa Counter (Tapper riff), slice 5 of 5: Two baristas and the modes. The upgrade is "The Cozy Cafe Tour". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug cocoa-counter). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t126-final-modes-4e92c1 at c1881c8a2f6326eb6fd2ca24b8a6e28b0575dcf5 implements simultaneous independent baristas, shared mugs and hand-off points, competing happy-patron counts and tip tiebreaker, deterministic UTC Daily Special, unlocked Bonus Bar, persistent per-shift medals and eight mastery goals; adds save migration and engine/browser regressions with real two-seat keyboard input at 390/768/1440. Full task scope, require exact-head substantive checks including Chromium and continuous six-venue tour before done. No local execution or deployment verified.

Full final slice verified: kind_robots#6447 merged 324b01ac (16 substantive checks, continuous six-venue replay 117334 ticks and 1320250 points, Chromium job 144020374518); registry and controls kind_robots#6450 merged 1286e7259 with 17 successful checks, catalog conductor#8382 merged 83ba85a6 with 22 successful checks. Co-op, Battle, daily, bonus, medals and mastery complete. No deployment or physical-device playtest claimed.
<!-- note:end t-126 -->

## t-108 — Burrow Buddy depth slice 3: Autumn, Winter and the deep

<!-- note:begin t-108 -->
CABINETS.md section 17, Burrow Buddy (Dig Dug riff), slice 3 of 4: Autumn, Winter and the deep. The upgrade is "The Year Under the Garden". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug burrow-buddy). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial t-108 at f68acffee145032b7d2d5287f1e36c43f476ceca on worker/kr-arcade-t108-late-gardens-3f87ac: twelve distinct authored gardens, connected cellular water flow, root blockers breakable by slumps, water effects on movement and fire, thawable frost, sliding ice, telegraphed falling icicles, Water the Roots and timed Rescue Moles objectives, season palettes and expanded regression/browser capture. CI pending. Remaining four grump types, season bosses, Warm Deep and escape, Golden Seeds/Greenhouse, endings, Second Year and continuous campaign proof. No human gate; requeue after green partial merge.

#6349 merged 26977139de14674a83644e1c7b0b76c136c2c03c; final head 125f69329f5c47ab604aa832aef8b262baf44b6a all substantive checks green, prune passed. Late gardens and terrain landed. Remaining four grumps, two season bosses, Warm Deep and escape, Golden Seeds/Greenhouse, endings/Second Year and continuous campaign acceptance. Partial, not done.

PARTIAL t-108: worker/kr-arcade-t108-winter-bce91f adds frost spider webs and telegraphed snow vole ambushes, authored Winter roster and engine tests. Return to ready after verified merge, not done. Root worm, termite crew, autumn and winter bosses, Warm Deep, escape, secret garden, endings and campaign proof remain.

Kind Robots #6393 merged e1b59bba90f56dca2878fb47d28e1d113758a5a2; all substantive final-head checks passed, prune passed, autofix skipped. Frost spiders and snow voles landed. Remaining root worm, termite crew, autumn/winter bosses, Warm Deep/escape, Golden Seeds/Greenhouse, endings, Second Year and continuous campaign acceptance. Return to ready, partial.

PARTIAL t-108: worker/kr-arcade-t108-autumn-9f37c2 at 7decab7954bbd87380c71fcee184b3bb71a2b862 adds segmented root worms, queen-led three-termite crews, telegraphed chewing of actual slump support cells, authored Autumn rosters and engine regressions. Exact-head CI pending. Remaining Autumn/Winter bosses, Warm Deep and escape, Golden Seeds/Greenhouse, endings, Second Year and continuous acceptance. Return to ready after verified partial merge.

Kind Robots #6420 merged 3c0cebc8d925c8d5a7d02212f7e72e44a975cde6. Exact head 7096803ce9b137e820a9b271ce4f4079d6649eb8: all 16 substantive checks green, optional autofix skipped, run 46979248625 passed Burrow Buddy engine, Spring pilot and Chromium contract. Autumn enemy mechanics landed. Partial: remaining Tangle, Grandmother Glacier, Warm Deep/escape, Golden Seeds/Greenhouse, endings, Second Year and continuous campaign acceptance.

PARTIAL t-108: worker/kr-arcade-t108-season-bosses-c39e6b at 3f468b1009da8fd64e6a1ab38dc059b9a959e414 adds The Tangle and Grandmother Glacier three-phase bosses at gardens 18 and 24. Slump tendrils, connected water heart, bloom grumps, telegraphed freeze waves, icicle rain and retryable rolling-boss slump finish; deterministic engine regressions. CI and full play acceptance pending. Remaining Warm Deep/Wiggleworth and vertical escape, Golden Seeds/Moonlit Greenhouse, credits/true ending, Second Year and full campaign evidence. Return to ready after verified partial merge.

Kind Robots #6424 merged 2079b80249543ed9cd580801bb9daf6c37709a06. Exact head d560b6a13a45ebb38ebb124f5ca24cf1913e96b9 all 16 substantive checks successful, optional autofix skipped; browser run 46990073067 passed actual soil and boss mechanics, Spring replay, and cabinet acceptance with six new phase captures. Tuple type repair landed before final green. Partial only: Warm Deep, Wiggleworth, vertical escape, Golden Seeds/Moonlit Greenhouse, credits/true ending, Second Year and continuous full-campaign acceptance remain. No deployment verified.

worker/kr-arcade-t108-finale-f8d291 at 344938d87dd7464fcfa604b460bde5f104f80d22 adds a 48-row scrolling Warm Deep descent and timed escape retaining dug/thawed tiles, Wiggleworth ring/season/lullaby phases, gold seed award for clean under-par special patches, twelve-prize Moonlit Greenhouse and persistent endings/Second Year remixed patches and speed. Added input-only descent/escape and greenhouse collection, staged boss transitions and cabinet captures. Full continuous campaign acceptance and final scope audit remain; return to ready after green merge unless all original acceptance is demonstrated. No local execution/deployment verified.

#6427 merged 62c0a2c9023bd400b04c6267fd17fa531c483777 but exact-head cabinet run 46995428459/job 143876393127 failed both engine and rendered acceptance: greenhouse reused the five-keepsake validator for twelve vegetables. Repair #6432 at ebae133a7ca07b61fcc8db1a6ddf8a9b52abe3a3 introduces a separate twelve-prize objective without weakening the five-keepsake rule, with negative validation tests. Remain in review; require all substantive checks including cabinet Chromium before merge. Full continuous campaign evidence remains outstanding.

#6432 merged ee89cfc573a095e46db7bf8d616c78475c951ec6. Exact head 826375df91ebb9c8b635c9715f313f10f1f0eadf all 17 substantive checks successful, optional autofix skipped; cabinet run 47012645086/job 143936708863 explicitly passed Burrow soil/boss/season-save regressions, continuous Spring input replay and rendered cabinet acceptance. The twelve-prize objective regression is repaired. Partial: scripted continuous full-year campaign and complete scope audit remain; do not mark done yet. No deployment verified.

Branch worker/kr-arcade-t108-year-4e92c1 commit 9adf518ac1acfd4e5e7c2ed5a60378b8932b4404 implements full-year input-only acceptance starting from the proven Spring replay; asserts 24 restored gardens, all 15 boss phases, descent, escape, credits and Second Year on a deterministic replay. Repairs missing water channel links, frozen frontier pilot, shed purchasing and spent Tangle slumps. Requires actual CI acceptance and scope audit before completion; do not close on a partial pass.

Kind Robots #6448 merged 4b8948d0e0ce8b54e4fb7609bcfffaad386193d2. Exact head 084a499f all 16 substantive checks successful (optional autofix skipped), including the mandatory continuous full-year input replay: 24 gardens restored, every phase of five bosses, Warm Deep descent and escape, Moonlit Greenhouse and true-ending credits, deterministic replay. Final repair: the pilot enters sealed vole/termite pockets in garden 26 instead of mirroring them. All remaining slice-3 scope (Warm Deep, Wiggleworth, escape, Greenhouse, endings, Second Year from #6427/#6432, continuous acceptance) is now landed. Locally also ran Spring, Soil, Ladder and Chromium cabinet tests. No deployment verified.
Kaizen note (nonblocking): updateVole/updateTermite gate surfacing and chewing on !moving(e.m), but crawl() re-targets on arrival in the same tick, so patrolling voles never surface and termites never chew. Pre-existing on main; worth a separate scoped fix.
<!-- note:end t-108 -->

## t-116 — Rain Catcher depth slice 3: Around the world

<!-- note:begin t-116 -->
CABINETS.md section 19, Rain Catcher (Missile Command riff), slice 3 of 4: Around the world. The upgrade is "Gardens of the World". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rain-catcher). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial world-tour implementation on worker/kr-arcade-t116-world-weather-7b4f at ab5f0964: twenty later garden waves with six new weather types and friendly festival kites, distinct skies and shot drift, four three-phase Spirits, launcher freeze/thaw, three late special objectives and expanded deterministic/Chromium tests at 390/768/1440. Remaining golden-can persistence, Rainbow Garden, Great Storm ordered-colour finale, credits/Second Season and continuous campaign acceptance. Do not close on partial merge; return to ready. No local runtime or deployment verified.

kind_robots#6456 merged dbdc5644; exact head 89fad9b3 all 17 substantive checks successful. Partial twenty-wave world weather and four new three-phase Spirits landed. Remaining golden watering cans, ordered-color Great Storm finale, Rainbow Garden, credits, Second Season and full campaign acceptance. Return to ready, not done.

worker/kr-arcade-t116-finale-f8c3 at 7101603b adds persistent Golden Watering Cans, ordered-colour Great Storm eye, all-six-can Rainbow Garden, normal and true credits, Second Season with remixed weather and persistent checkpoint, input-only full campaign replay and rendered finale/credits tests. The sixth can comes from completing the ordered rainbow finale because the authored sixth garden has no special wave. Require exact-head full continuous replay and all substantive checks, plus scope audit, before done. No local runtime or deployment verified.

Kind Robots #6461 merged 5563f7c906205904ecdaea23aed4ea4624634a2e. Exact head 08cbeba5 all 16 substantive checks successful (optional autofix skipped; one contract shard cancelled in an unrelated Monstrique step and passed on rerun). Golden Watering Cans, ordered-colour Great Storm eye, Rainbow Garden, normal/true credits and Second Season landed, and the continuous input-only campaign replay reaches credits after all 30 waves and 18 Spirit phases. Final repair: the Rain Catcher pilot follows real hail paths (wind, drift), spends umbrellas only on harmful stones and shares blooms across swarms; acceptance gates are unchanged. 12 of 14 sampled seeds finish locally. Rain Catcher Chromium test passed locally at 390/768/1440. No deployment verified.
<!-- note:end t-116 -->

## t-117 — Rain Catcher depth slice 4: Together and every day

<!-- note:begin t-117 -->
CABINETS.md section 19, Rain Catcher (Missile Command riff), slice 4 of 4: Together and every day. The upgrade is "Gardens of the World". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug rain-catcher). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t117-modes-d39e6 at f1cbd26c implements independent simultaneous Two Sights through player frames, shared launchers and chains, ranked solo Classic Storm, date-seeded five-wave Daily Forecast with persistent attempt lock and best, persistent six-garden medal board, mode menu and registry maxPlayers/blurb/howTo. Added engine two-seat/daily/medal/ending probes and browser menu/sights snapshots. Require exact-head full campaign regression and all substantive checks, plus catalog companion PR, before done. No local runtime or deployment verified.

kind_robots#6467 merged 22307003 at verified head c729cdb2, all substantive checks passed, actual Chromium job 144586976620 verified full-tour repeat, independent two seats, Classic Storm ending, daily determinism, persistent medals and 390/768/1440 captures. Catalog conductor#8395 merged 6f27e84d, all 22 latest checks passed. No deployment or physical playtest claimed.
<!-- note:end t-117 -->

## t-109 — Burrow Buddy depth slice 4: Together and endless

<!-- note:begin t-109 -->
CABINETS.md section 17, Burrow Buddy (Dig Dug riff), slice 4 of 4: Together and endless. The upgrade is "The Year Under the Garden". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug burrow-buddy). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial final slice on worker/kr-arcade-t109-coop-b719c at f8a1524b: independent two-seat input, shared terrain and resources, per-seat bubbles and objective movement, partner-safe turnip/slump warnings, second-seat collision checks and visual markers, registry maxPlayers, engine and Chromium coverage. Remaining co-op boss/escape scope audit, Deep Dig, Garden Time Trial, medals and final listing/catalog. Return to ready after green partial merge, not done. No local runtime or deployment verified.

KR #6468 merged as 3322c734f8d378e1147b8409e3cfe34f008df5fa after all 11 exact-head workflows passed, including the continuous year replay and Chromium cabinet contract. Independent two-seat input and shared hazards landed. Partial t-109 remains open for co-op boss and Warm Deep audit, modes, medals and catalog acceptance; #6470 is a follow-on PR, not yet verified.

Prior PRs #6468, #6470 and conductor#8396 verified merged green (18, 17 and 22 successful checks respectively). Final audit branch worker/kr-arcade-t109-acceptance-cc9e2 implements second-seat boss collisions, safe phase-reset handling, cooperative bubble state, shared-camera two-seat Warm Deep descent and escape, and focused tests for both-player exit/rumble, trial locks and medal persistence, plus Chromium screenshots. Requires exact-head green full solo campaign regression, engine and cabinet acceptance before done. No deployment or physical playtest verified.

Final #6474 merged 7cd96d57 with 16 successful exact-head checks, no outstanding checks; all prior modes/catalog PRs green. Completed co-op finale and trial acceptance.

KR #6474 merged 7cd96d57 after 16 exact-head successful checks (303aa683), completing two-seat finale, boss hazards, trial and medal acceptance. #6468, #6470 and conductor#8396 also merged green. Full solo replay and engine/cabinet checks green; no physical playtest or deployment claimed.
<!-- note:end t-109 -->

## t-138 — Seed Burst depth slice 3: Autumn and Winter

<!-- note:begin t-138 -->
CABINETS.md section 24, Seed Burst (Bomberman riff), slice 3 of 5: Autumn and Winter. The upgrade is "The Four Seasons Allotment". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-burst). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial slice on worker/kr-arcade-t138-equipment-cc9e2 at 54d49628: data-driven hidden equipment, Garden Gloves lob over hedges, one-plot own-bloom Wellies, 20-second Trellis Boots, faster one-hit Bumblebee Buddy, distinct sprites and engine tests. Offered in late Summer Grumpy Glade as a preview ahead of Autumn/Winter. Remaining twelve plots, seasonal terrain, six grumps, two Bonus Beds and two bosses, seasonal music and full acceptance. Return to ready after green merge, not done. No local runtime or deployment verified.

Equipment #6476 merged 35abce41 with 16 green exact-head checks. Remaining Autumn/Winter terrain, plots, roster, bonuses and bosses.

PR #6478 at cd7fcf1f adds twelve Autumn/Winter ordinary plots, wind/leaf/apple and ice/snow/pond mechanics, palette, music and staged engine tests. Partial scope; activate seasons only after new grumps, bonuses and bosses. Await full CI before merge, then return to ready.

Partial slice worker/kr-arcade-t138-terrain-4f9d1 at cd7fcf1f: twelve authored late plots, Autumn wind warnings, dandelion direction, leaf cover and rolling apples; Winter sliding ice, two-bloom snow, cracking ponds; distinct palette, sprites and two new music loops. Tests stage ordinary plots through the actual buildPlot and probe fixtures. The live campaign remains unchanged until the new grumps, bonus beds and bosses are ready, then activate all four seasons together. Exact-head CI required; no local execution or deployment verified. Return to ready after green merge, not done.

PR #6478 merged 04ad2c05. Exact head 84fce190: 17 successful checks, browser job 144759688981 successful after merge. Prior equipment #6476 green. Four-season expansion implemented and verified. No deployment claimed.

KR #6478 merged 04ad2c05, exact head 84fce190 now all 15 substantive checks completed successfully, browser job 144759688981 passed after merge. Prior equipment #6476 also green. Autumn and Winter twelve plots, six grumps, weather, two bonuses, two three-phase bosses and chain-thaw acceptance implemented. No physical playtest or production deploy claimed.
<!-- note:end t-138 -->

## t-119 — Petal Post depth slice 2: Sundays and Maple Market

<!-- note:begin t-119 -->
CABINETS.md section 20, Petal Post (Paperboy riff), slice 2 of 4: Sundays and Maple Market. The upgrade is "A Season in Blossom Valley". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug petal-post). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."
Partial PR #6484 at 9fe0a74a: Sunday events, Maple Market, six hazards and Trolley Slalom. Require fresh CI; Depot, stamps and week/Sunday checkpoints remain. Return to ready after green merge, not done.

Partial t-119: worker/kr-arcade-t119-sundays-e641c implements Sunday heavy parcels, mower and float encounters, seven authored Maple Market deliveries and distinct homes, six hazards, Trolley Slalom, artwork and input-only Sunday tests. Depot, stamps and week/Sunday save-resume remain. Require exact-head green CI then return to ready, not done. No local runtime or deployment verified.

Verified kind_robots#6484 merged at 05894daed63dbce1f63e4cc0d94615703a9483a6 (exact head
4d759b801f8507d6ebc99583c708159a118a788d: 17 success, 1 skipped). Delivered Primrose
Sunday heavy parcels, Runaway Lawnmower and Carnival Float encounters, seven Maple
Market deliveries with distinct homes, six hazards and Trolley Slalom, with input-only
Sunday pilots. Partial scope, back to ready. Remaining: Depot, stamps and week/Sunday
save-resume. Production deployment unverified.

worker/kr-arcade-t119-depot-2c84 at bc5e9874 adds the between-day Depot with spendable tips, all six upgrade categories, actual satchel/bell/cape/wheels/basket/paint effects, four daily stamp bits and week/Sunday checkpoint/continue with validated save shape. Added regression assertions and actual Chromium Depot and stamp-book captures at 390/768/1440. Requires exact-head green and inspection of screenshots before completion. Full week stamp book navigation remains part of t-121.

Slice 2 complete across kind_robots#6484 and #6505. The latter merged at 5e068ef8ba7f09cefb9392ce9652072f2f466e76 with exact head 4b0f7395859cb8142257d9185f03775e655ddfa4, all eleven implementation workflows and branch janitor successful. Sunday input pilots, Depot purchase/limits, persistent daily stamps, Sunday and week checkpoints, and real cabinet Depot purchase at 390/768/1440 passed. Cabinet browser run 47310011290 preserved screenshot artifact 15828598689 (automated layout checked; no manual image inspection or production deploy verified). Full stamp-book navigation belongs to t-121. Release t-120.
<!-- note:end t-119 -->

## t-139 — Seed Burst depth slice 4: The Midnight Greenhouse and the endings

<!-- note:begin t-139 -->
CABINETS.md section 24, Seed Burst (Bomberman riff), slice 4 of 5: The Midnight Greenhouse and the endings. The upgrade is "The Four Seasons Allotment". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-burst). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial t-139: worker/kr-arcade-t139-midnight-b2d7 at ae85fc43 adds four authored dark plots, lamps, owl swoops, three-phase Grumble Blight and finite normal/true endings. Unlock with 24 regular seeds and earn true ending with 28 total, resolving circular unlock in spec. Exact-head green and full-run evidence required. Endless Allotment, Plot Trials and full campaign/device QA remain; return to ready after merge, not done.

Verified kind_robots#6496 merged at d08eb2453fb96ac0e68a33305515a86553961d9a; exact head 96cf864b7cac57a3740c80d8897242d685cbacf5 all eleven workflows completed successfully, including arcade cabinet browser and viewport checks. Four dark plots, lamps, night owls, Grumble Blight, endings and checkpoint migration delivered. Partial scope: Endless Allotment, Plot Trials, complete campaign and rendered device QA remain. No production deployment verified.

worker/kr-arcade-t139-modes-91ab at 88094271 adds post-clear mode menu, randomized shuffled-bag Endless Allotment with solo leaderboard and rising difficulty, Plot Trials with per-plot elapsed time records and retry, validated save migration and isolation of the Tour checkpoint. All exact-head checks required; original full campaign and device acceptance remain until actually verified. No local execution.

Verified kind_robots#6500 merged at 0a2fec15c43f6649106430d4a388a287e2a9bfb2, exact head 9fc816745e118ad95a03bfe4a73ec74c27f77121 with all eleven implementation workflows green and branch janitor green. Extra modes and isolated checkpoint records delivered. The Chromium workflow's actual steps do not include a Seed Burst-specific rendered-device replay, and full campaign acceptance remains unverified; return to ready for that evidence rather than prematurely closing.

worker/kr-arcade-t139-qa-d47f at dd248b6f adds the Midnight music, night owl audible tell and lamp/sad-seed pilot behavior. Adds a staged last-boss input-only regression plus Seed Burst-specific Chromium captures and bounds checks across all 37 stages, endings, medal board, shed and modes at 390/768/1440. Exact-head CI and resulting artifact required; staged finale is not a full uninterrupted Tour replay. No local runtime or production deploy verified.

Verified kind_robots#6507 merged at 519d97d3cfbb4e1eb751aa3b1feb8e5dac20c6c6; exact head 367fde27f468e0f814e9ed908611713b534c9e59 all eleven implementation workflows green. Seed Burst-specific Chromium step passed and artifact 15832760419 preserved all 37 staged Tour stages, menus and endings at 390/768/1440. Staged finale input regression and midnight soundtrack/tell passed. Remaining acceptance work: full continuous campaign pilot evidence, post-clear access to all season medal boards and distinct moonflower renderer. No manual image inspection or production deployment verified.

worker/kr-arcade-t139-final-5e91 at 17907cde implements distinct moonflowers, lamp-only boss blackout, and five-season medal board navigation from the shed and post-clear menu. Adds a fresh seeded uninterrupted input trace and second-instance deterministic replay; the terminal outcome explicitly distinguishes a loss from a clear and is preserved with cabinet screenshots. Require exact-head CI. Original slice rules require a deterministic pilot probe showing runs end, but a complete winning Tour has not yet been demonstrated. No local runtime or production deploy verified.

Verified all original slice 4 scope delivered across #6488, #6496, #6500, #6507 and #6508. Latest exact head 595685c49ece73eff136f845476261c895ecce31 merged at 746bf358404abcb295ae7b27746f277f01648b4f; all eleven implementation workflows plus branch janitor passed. Chromium job 145013500409 passed the specific Seed Burst step and preserved artifact 15835589143. Continuous deterministic input replay seed 3 ended after 17704 ticks at level 5, score 22620, lives 0; this is a loss, not a winning Tour. Original CABINETS.md slice rules explicitly require a pilot probe showing runs still end; staged actual-input final boss reaches true ending, normal ending separately tested. No manual screenshot inspection or production deployment verified. Unlock t-140 Flower Show.
<!-- note:end t-139 -->

## t-120 — Petal Post depth slice 3: Hilltop Heights, Snowdrop Village and the finale

<!-- note:begin t-120 -->
CABINETS.md section 20, Petal Post (Paperboy riff), slice 3 of 4: Hilltop Heights, Snowdrop Village and the finale. The upgrade is "A Season in Blossom Valley". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug petal-post). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Partial t-120: worker/kr-arcade-t120-late-8e21 at f6c48f3c adds 14 authored Hilltop and Snowdrop days, slope grades, ten new neighbour hazards, Hill Jump and Sledge Run, Big Wheel and Snow Plough Sunday events, ice steering and winter evening lighting. Engine tests and 28-day staged browser coverage added; exact-head CI required. Grand Delivery finale, season endings, complete late Sunday input acceptance, neighborhood-specific music and polish remain. Return to ready after merge, not done. No local execution or production deployment verified.

Partial slice merged: kind_robots#6521 squash-merged at 741f7f5c after all exact-head checks completed green (head c76cbe79). Hilltop Heights and Snowdrop Village days, hazards, bonus courses and Sunday events are on main. Still unmet from original scope: Grand Delivery finale, season endings, full late Sunday input acceptance, neighbourhood-specific music. Returned to ready, not done. No deployment verified.

worker/kr-arcade-t120-finale-19cf at f6248b97 adds Grand Delivery day 29 with all 64 houses and 23 hazard types, persistent four-week bloom archive and day-29 checkpoint, normal/true endings, missed-delivery failure, street-party bonus, four original district themes and finale/ending music, district house palettes, and separate cosmetic rng. Staged finale engine and cabinet tests added. Exact-head checks required. Late Sunday wins and uninterrupted Grand Delivery input acceptance still unverified; inspect actual CI evidence and remaining spec before done. No local execution or deployment verified.

KR #6528 merged as b0c35d549da4fc59d73f9608e885dddf0c11636c; all 16 applicable exact-head checks passed on b704c10ad2571e8241c150f35022ead7c355acb5, autofix skipped. Grand Delivery, bloom archive, endings and district music landed; staged finale and cabinet tests passed. Remaining late Sunday wins and continuous input-only Grand Delivery acceptance. Production deployment unverified.

worker/kr-arcade-t120-acceptance-83af at c1856fb3 replaces generic plough target with six fixed lamplit homes, snow walls with gaps, and square deadline; adds legal-input late Sunday clear assertions and full Grand Delivery true-ending pilot with all hazards intact. Fixed consumed packets erroneously continuing to mailbox collision, and expanded rendered boss captures. Require exact-head CI and inspect actual pilot outcome; not yet verified. No production deployment verified.

Completed original slice 3 scope via kind_robots#6521, #6528 and #6543. #6543 exact head ba601eeffcc156b2c7fc2adc89cb79fbb4bdb8f3 merged 76819ef58d13f24e41d91619a8a9fecff1d5dd37, all 11 implementation workflows passed and branch janitor 47468610754 passed. Browser run 47465874721 job 145504299845 artifact 15909509617 passed authored 28 days, late Sunday legal-input victories and Grand Delivery true ending in 18083 ticks, 64 homes, 3 lives, score 42450. Both endings and checkpoint parser validated. Human duration/physical playtest and production deployment not verified. Unlock t-121.
<!-- note:end t-120 -->

## t-140 — Seed Burst depth slice 5: The Flower Show

<!-- note:begin t-140 -->
CABINETS.md section 24, Seed Burst (Bomberman riff), slice 5 of 5: The Flower Show. The upgrade is "The Four Seasons Allotment". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug seed-burst). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t140-flower-7fa2 at 750eac4d adds local 2–4 seat Flower Show, eight arena gimmicks, colored tile ownership, two-second rival stuns with dropped seed, all three transferable spore curses, two-minute regulation followed by shrinking Last Bloom tiebreaker and results podium/rematch. Tour checkpoint and ranked score isolated. Registry blurb/howTo updated. Deterministic matches for all arena/seat combinations and specific cabinet Chromium captures at 390/768/1440 added. Exact-head CI and screenshot artifact pending; Conductor games.yaml final metadata update required after verified merge. No local execution or production deployment verified.

KR #6526 squash-merged as 0034c7ae; all 11 latest-head workflows passed, including Flower Show legal controls, all 8 arenas and 2-4 seats in real cabinet at 390/768/1440. Remaining acceptance closeout: verify original spec and update games.yaml metadata. Return ready until that is verified.

Verified #6526 final head 470729ff07e26863e89d7d58b8845e36d0ede3d9 merged 0034c7ae902684603239934655882fde968df7cd, all 11 implementation workflows and branch janitor green. Browser run 47453973939 job 145462615443 artifact 15904133754 verifies eight arenas, 2–4 seats, podium, stuns, curse handoff, save isolation and rendered cabinet at 390/768/1440. Original slice 5 acceptance and app registry verified. Final catalog metadata update on worker/kr-arcade-t140-catalog-ec83 at 2c3fe754; merge metadata PR then close. Continuous Tour pilot terminates; not a full Tour victory; physical playtest and production deployment unverified.

Completed original Flower Show scope: kind_robots#6526 merged 0034c7ae902684603239934655882fde968df7cd at final head 470729ff07e26863e89d7d58b8845e36d0ede3d9, all 11 implementation workflows and branch janitor passed. Browser run 47453973939 job 145462615443 artifact 15904133754 validates eight arenas, all 2/3/4 seats, results, two-second stuns, curse handoff, save isolation, and rendered cabinet at 390/768/1440. App registry verified; Conductor #8445 catalog metadata merged 006306a333847433fa476f4c54590d1e759fec5f after all three workflows green. Continuous Tour pilot terminates; not a Tour victory. Physical playtest, first-clear duration, and production deployment unverified. Seed Burst finite depth pass complete.
<!-- note:end t-140 -->

## t-121 — Petal Post depth slice 4: Co-op and the extra modes

<!-- note:begin t-121 -->
CABINETS.md section 20, Petal Post (Paperboy riff), slice 4 of 4: Co-op and the extra modes. The upgrade is "A Season in Blossom Valley". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug petal-post). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t121-modes-9f4c at 1f12fdfa adds Double Round independent steering and tosses, shared satchel/route/lives, difficulty selection and persistence, ranked Rush Hour repeated hazard routes, post-clear Course Challenge, four-week stamp navigation, registry maxPlayers and updated blurb. Deterministic mode tests and real two-seat browser keyboard/screenshot tests at 390/768/1440 added. Exact-head CI and original scope verification required. Final catalog update after accepted merge; do not close before then. No local runtime or production deploy verified.

Kind Robots #6558 merged 1073d5d7 with all 11 workflows successful; browser job 145533249966 passed the two-seat modes and complete Grand Delivery (64 houses, 3 lives, 42450 points). Conductor #8462 merged 92aedee7eb70ea1df587396b49107f38bd7d43d5 with all three checks successful, updating final cabinet catalog. Scope complete; production and human playtest separate.
<!-- note:end t-121 -->

## t-103 — Hedgehog Crossing depth slice 2: Leg 1 and the scrolling engine

<!-- note:begin t-103 -->
CABINETS.md section 16, Hedgehog Crossing (Frogger riff), slice 2 of 4: Leg 1 and the scrolling engine. The upgrade is "The Long Way Home". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug hedgehog-crossing). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

2026-11-22 PT: partial Leg 1 implementation under worker/kr-arcade-t-103-market-crossings-j2q9. Park Lane levels 1-5 and Market Day levels 6-10 now have separate data-defined lane rosters; Market Day introduces shopper crowds, rolling barrels and floating canal crates with new visual silhouettes and collision contracts. Added seeded-layout and ride/bonk regression assertions to test:arcade-engine. Big Crossing vertical scrolling, special objectives, music transitions, pantry and saves are still unimplemented and this nonrecurring task must return to ready after merge.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5613 merged as partial scope. Big
Crossing scrolling/checkpoints, special events, saves, visitors, Pantry and music
remain. Returned to ready; no human approval or deployment inferred.

Partial t-103: Ladybug Hunt five deliveries, Fruit Stall timed collection and sweeper retries, worm snack and magpie visitors, four region/half music loops, objective HUD and regression tests at 7222a2cc8fbd5b8f1c7a3eaf4c8f2124365a6159 on worker/kr-arcade-t103-leg-one-65b28e. Remaining Big Crossings vertical scrolling/checkpoints, pigeon flock, Burrow Pantry, region saves and rendered/full-run QA. Requeue after green merge; no human gate.

Kind Robots #6304 merged f2e24a826be11f02612eba50517b8bfb74ee64d6; all final-head d282464e checks completed green (autofix skipped). Special objectives, visitors and music landed. Big Crossing scrolling, checkpoints, pigeon flock, Pantry, region saves and full QA remain. No human gate.

Partial Market Day slice on worker/kr-arcade-t103-pigeons-b89c. Added the pigeon ruffle and scatter hazard with a safe wait and updated the attract pilot. Restored lost hoglet escorts on Market Day floating crates. Both Hedgehog contracts, targeted TypeScript and chromium at 390/768/1440 passed. Big Crossing scrolling/checkpoints, Pantry, region saves and full-run QA remain. Return to ready after verified partial merge.

Kind Robots #6378 merged at eab8dc7230ad28af1906c17b281e0e6bb367f2cf. All 17 substantive final-head checks passed; optional autofix skipped. Market Day flock, safe warning and crate escorts landed. Big Crossings, Pantry, region saves and full run QA remain.

worker/kr-arcade-t103-journey-28bc at 71ab50c2 implements 36-row continuous Ring Road and Fair using shared lane behaviours, two internal checkpoints, following hoglets, acorn currency, pantry purchases, versioned region-start saves and resume. Added real input checkpoint regression, pantry persistence and dedicated Chromium captures. Exact-head checks required. Distinct roundabout and carousel behavior, full pantry effects (lantern, sniffer and extra dash in regular crossings), and uninterrupted Big Crossing clear remain to verify or finish before done. No local runtime or production deploy verified. Return to ready if partial.

Kind Robots #6532 merged at 6a529d674d3415be45bfd92b1300f20494793c75 (exact head 66e4fae279202c2dc13e4f5a148570af0ec7ad08: 17 success, 1 skipped). Ring Road and Fair Big Crossing, checkpoints, acorn pantry and region saves landed. 2026-12-05 intent audit: task had stayed in review after the merge; returned to ready. Remaining per the note above: distinct roundabout and carousel behavior, full pantry effects in regular crossings and an uninterrupted Big Crossing clear. Production deployment unverified.

worker/kr-arcade-t103-acceptance-4b8e at 0911dedc adds circular Ring Road traffic, carousel seats with actual carry physics, oscillating bumper cars, extra dash reserve and cooldown, next turtle dive sniffer hint, and lantern-lit Fair/night boards. Time-expanded pilot plans legal hops against projected fixture and lane movement. Added input-only full-crossing victory tests with genuine hazards and screenshots of both fixtures, plus dash charge assertion. Exact-head CI and actual clear results required before done. No local runtime or production deployment verified.

kind_robots#6577 merged squash 65bfc93ae46337fe8dfb653508cde4d40975f369 after all exact-head checks passed on 5afd44a4 (16 success, 1 skipped), including the Hedgehog Crossing contract with input-only full 36-row Ring Road and Fair clears against live hazards, and the Chromium cabinet job. This closes the remaining items recorded after #6532 - distinct roundabout and carousel behavior, extra dash, sniffer and lantern pantry effects, and uninterrupted Big Crossing clear. Physical playtest and production deployment unverified.
<!-- note:end t-103 -->

## t-104 — Hedgehog Crossing depth slice 3: Legs 2 and 3, the Old Orchard and the endings

<!-- note:begin t-104 -->
CABINETS.md section 16, Hedgehog Crossing (Frogger riff), slice 3 of 4: Legs 2 and 3, the Old Orchard and the endings. The upgrade is "The Long Way Home". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug hedgehog-crossing). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

worker/kr-arcade-t104-country-a92e at 80d289d9 adds Railway and Canal and Farm Fields (crossings 11–20), eight new lane types with timed train, lock, swan and sprinkler behavior, sheep/duck/barge platforms, Signal Box and Round-up, Swing Bridge and Harvest scrolling fixtures, district backgrounds and four music loops. Tests include country board and phase contracts, full input-driven Big Crossing clears, and 390/768/1440 browser captures. Exact-head CI pending. Partial slice: Frozen Pond, River Gorge, Old Orchard, Hidden Meadow and Spring Return remain, as does original scope verification of country mechanics. Return ready after merge. No production deploy verified.

KR #6587 merged 7569a4bbf09adaeecc09b851a249743101aa241a; all eleven exact-head workflows and branch janitor succeeded on 4f5ed4f89b816ac416bc5c0f4bc74df505853c9f. Country district mechanics and browser cabinet regression passed. Partial: Frozen Pond, River Gorge, Old Orchard, Hidden Meadow, Spring Return and remaining scope verification. Production unverified.

worker/kr-arcade-t104-storm-58d1 at 7a41db87 adds Frozen Pond and River Gorge, eight storm lane types, Lantern Walk and Rescue, scrolling Thaw and Flood, district music and palettes, Old Orchard with timed burrows, prowling fox and shared snow deadline, six-acorn Hidden Meadow, normal/true credits and persistent Spring Return reverse-region route. Added deterministic storm input-win and finale state-transition assertions and three-size rendered states. Exact-head CI pending. Full original scope verification still needed: actual storm clear results, special objective gameplay, all-acorn collection and uninterrupted Orchard/Meadow acceptance; rope sway and skater weaving presently visual only and snowplough banks move with vehicle. Do not close before acceptance and any gaps are addressed. No production deployment verified.

KR #6608 merged 543785ab39712475605d253cf63fd3e56d055c1c; all eleven exact-head workflows passed on eec2d14de44cdfe5bbb790a1f78f8c47bf759868. Storm regions, Old Orchard, endings and Spring Return delivered; remaining special objective and full uninterrupted Orchard/Meadow verification and mechanic gaps in previous review note. Partial, production unverified.

KR #6608 merged 543785ab at exact head eec2d14d with all eleven workflows and branch janitor green. New branch worker/kr-arcade-t104-accept-92c4 at e257a3ff makes rope bridge sway affect riders and projected landings, skating bots collide across lanes, snowplough banks persist and expire independently of vehicle position, Orchard apples have a shadow and impact clock, and train warning sound fires on the warning phase. Bumped Big Crossing followers can be recollected. Added physical/projection regression assertions and explicit lane-suite execution in browser workflow. Exact-head CI pending. Full uninterrupted Orchard/Meadow victories and special objectives still need verification, and original scope gaps should be resolved before done. No local execution or production deployment verified.

KR #6623 merged 39c14074cd8a14edd5b486edcf74e5c09fb38f19 on exact head 550cf94d3a6e367f65a82a80fe1dcb4619d5ec89, all eleven workflows green. Browser contract 47589376301 verifies all six full input-driven Big Crossing clears, each with four lives: 555, 671, 640, 526, 676, 620 ticks respectively. Physical sway, skater collisions, persistent snowbanks and apples verified. Full special-objective and orchard/meadow input acceptance remains; golden parade acquisition and remaining original-scope gaps still need verification. Production unverified.

worker/kr-arcade-t104-finale-d671 at 8d03efe7 adds a goal-aware legal-input pilot with time-expanded traffic and platform forecasts; acceptance drives all four country/storm special crossings and uninterrupted normal and true finale from region-start save fixtures, no direct progress mutations during play. Restores railway snapping log and renders regional guests at true ending. Exact-head CI required; actual victory results not yet verified. Six-acorn save is a fixture, not proof of earning all six in live play. Remaining original scope must be checked before done. No production deployment verified.

KR #6626 merged 92b124eb at 02:02 UTC (head 4434061b) before its Arcade Cabinet Browser Contracts job finished; that job then failed ("complete special crossing 13 with genuine input", run 47594747147). Later main-based runs pass (run 47619850509, 07:05 UTC): legal-input special crossings 13, 18, 23 and 28, the normal finale, and the true ending on seed 17 (the pilot tries several seeds). The intent audit of 2026-12-06 returned the task to ready because the claim produced no follow-up for almost six hours. Remaining: earn all six golden acorns in live play rather than from a fixture, and verify the rest of the original slice-3 scope. Production unverified.

Kind Robots worker/kr-arcade-t104-golden-d83e59ac at ec5b0601 fixes Big Crossing checkpoint retries losing previously rescued hoglets; snapshots only genuinely collected origins and restores them on retry. Added checkpoint input regression and instrumented all six existing live crossing acceptance probes with follower totals and golden-acorn award invariants. No local execution; exact-head CI required. Full six-acorn live acquisition and remaining original scope audit still pending; return ready after green merge unless full scope separately verified.

KR #6684 merged b609df4f40dde196b5b446ace1bfa740a2c5978a. Eleven exact-head workflows passed including cabinet browser contracts; checkpoint parade restoration delivered. Full six-acorn live acquisition and original scope audit remain. Return ready.

KR branch worker/kr-arcade-t104-parade-c7f493ab at 831c3df5 shares actual follower landing physics with an optional full-parade forecast pilot; original pilot remains unchanged in intent. Strict acceptance attempts all six Big Crossings with genuine input and no seeded followers/acorns. Prior exact-head run 47648151180 cleared all six but earned zero goldens. New acceptance not executed locally; do not merge until all exact-head checks pass. Remaining scope audit and campaign continuity still require evidence; return ready unless complete.

Original CABINETS.md section 16 slice 3 scope verified across merged PRs #6587, #6608, #6623, #6645, #6684 and #6691. Railway/Canal, Farm, Frozen Pond and Gorge lanes and special crossings, six scrolling crossings, Old Orchard, normal and true endings and Spring Return implemented. #6691 merged 29dc55234047fface82e8b36f830b9433000c0ef after all eleven exact-head workflows passed on d4bddc1b234bbd972719f592660ccf5f3019155c. Browser run 47658543195, job 146112199368, confirms all six Big Crossings independently earn their golden acorns using legal input (seed 4; 1054, 1444, 638, 698, 645, 616 ticks; origins 35,24,12 intact); special crossings 13,18,23,28 pass; normal finale and continuous Orchard-to-Meadow true ending pass; three-size browser captures. Spring Return transition covered by deterministic suite. Independent crossing proofs and a checkpoint-start finale are not a single uninterrupted 36-level campaign; overall cabinet full-run readiness remains part of final t-105 acceptance, not a new task. Production deployment unverified.
<!-- note:end t-104 -->

## t-105 — Hedgehog Crossing depth slice 4: Endless and together

<!-- note:begin t-105 -->
CABINETS.md section 16, Hedgehog Crossing (Frogger riff), slice 4 of 4: Endless and together. The upgrade is "The Long Way Home". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug hedgehog-crossing). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

KR worker/kr-arcade-t105-modes-36fba927 at 1630166a implements Endless Hedgerow from seeded mixed 36-row sections, date-seeded Daily with separate board key via existing score APIs, Classic board, shared-world 2–4 seat co-op with separate parade/hop state, persistent per-crossing medals and regional medal UI. Registry maxPlayers and description updated. Added deterministic daily, save isolation and independent seat input assertions. Exact-head checks and actual browser acceptance still needed; full-run mode QA, regional medal validation, games.yaml update and any remaining mechanics must be verified before done. No deployment performed.

All original slice 4 modes implemented and merged at 3943337f421f8bee52d4a32ba1832aeec49d35fc. Exact-head d673b82d0ac8c4a101826ae3c1ac5fc347b98c7b passed 12 workflows, including cabinet browser contracts 47707830449 and branch janitor 47711138055. Legal-input Endless probe reached section 3 with 11000 points; all six Golden Acorn crossings and both finales passed independently; deterministic Daily, save isolation, co-op controls and medals covered by regression tests. Registry and catalog updated; companion conductor PR #8506 merged at 97be13fe61eca9985f66a5024301c13c73036fca after all 3 checks passed. Browser checks at three sizes passed. Uninterrupted full 36-stage campaign and live deployment not claimed; original slice acceptance is complete.
<!-- note:end t-105 -->

## t-133 — Gloom Invaders depth slice 2: Spring and Summer

<!-- note:begin t-133 -->
CABINETS.md section 23, Gloom Invaders (Space Invaders riff), slice 2 of 4: Spring and Summer. The upgrade is "A Year of Weather". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug gloom-invaders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

2026-11-21 PT: Spring/Summer calendar foundation under review: six authored months, three fronts each, playable calendar select, two season-start checkpoints, and deterministic regression assertions. The Spring and Summer bosses, special-front goal mechanics, courier powers and Seed Shed remain to do; do not close t-133 as complete when this first slice merges.

2026-11-21 PT: Kind Robots PR #5531 (Spring/Summer calendar foundation) merged after
reviewer fix 59e2c235 widened the verifier's Game type to GloomMode (vue-tsc TS2345 on
chooseMode('calendar')). Partial slice: returned to ready. Remaining: April Shower
Mother and Cumulonimbus Rex bosses, special-front objective effects, May wind sock/kite
courier power-ups, between-season Seed Shed, full half-year QA/pacing.

Partial Spring/Summer slice: implemented the Paper Plane courier in Calendar mode with five collectible power-ups, extra-beam and prism firing, umbrella repair, slowed rain, solar flare, HUD feedback, and a deterministic cabinet verifier. Branch worker/kr-arcade-t-133-20261122T060900Z-a47c. Remaining t-133 scope includes both bosses, special-front objective effects, Wind Sock, Seed Shed, and campaign QA; task must return to ready after this PR merges, not be marked done.

Paper Plane courier and five buffs merged as partial Spring/Summer increment; remaining April Shower Mother and Cumulonimbus Rex, special-front mechanics, Wind Sock, Seed Shed and campaign QA.

April Rainbow Hour now awards a prism shot every fourth cheered cloud during its special front; the counter resets on each front. Partial slice, with bosses, Seed Shed and other objectives remaining.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5669 merged as partial scope. Season
bosses, remaining objectives, Wind Sock, Seed Shed and half-year QA remain. Returned to
ready; no human approval or deployment inferred.

Kind Robots branch worker/kr-arcade-t133-kite-4f92ab8e at 38e206ef4 implements May Kite Festival with three separately hittable moving kites and independent mystery prizes; preserves ordinary single-kite behavior. Regression assertions cover individual hits, scores, movement, front resets and classic behavior. CI not yet run. Partial t-133; bosses, Wind Sock, remaining special fronts, Seed Shed and half-year QA still outstanding. Return ready after verified merge.

Kind Robots #6660 merged as 6bf6a35594a77f23faac3d4312a628047c4e084b after all eleven final-head PR workflows passed. May's three-kite festival is implemented and regression-tested. Seasonal bosses, remaining special fronts and spring/summer acceptance remain.

Kind Robots branch worker/kr-arcade-t133-bosses-a83e6b4d at 7113cfce adds both seasonal encounters with three phases, spout targets, splitter shower, timed sunflower sunburst, walking lightning, diver gusts and shielded hail heart. Existing front numbering and save checkpoints retained; deterministic phase and transition tests added. CI not yet run. Partial t-133: Wind Sock, Picnic, Heat Haze, Seed Shed, season presentation and half-year acceptance remain. Return ready after verified merge.

KR #6722 merged as 044d8eb3dc4d1410a3a08502bf9ae2363fc3bd54; all eleven exact-head PR workflows and branch janitor passed at 571473b4d99c2c06be2111185bb2e00719d59510, including Arcade Cabinet Browser Contracts 47723785986. Both seasonal bosses delivered. Partial task: Wind Sock, Picnic, Heat Haze, Seed Shed, season presentation and half-year acceptance remain. Production deployment not verified.

KR worker/kr-arcade-t133-season-fronts-b73e1a90 at 753ac8fc187cdefcd5f2ceb64d2dce4da73a903c adds the May Wind Sock with telegraphed lateral gusts, July Picnic health and bonus, August Heat Haze shimmer and seasonal sky/music. Deterministic test assertions added; CI not yet run. Partial t-133: Seed Shed and full half-year acceptance/pacing remain. Return ready after green merge.

KR #6754 merged 50c541f8560e1f3c6d96898c2fad9d4b9cb3bc07, exact head ca258d198b1a3916c25df962a43464820e67f9da; all eleven PR workflows passed including Contract Tests 47793780678 and Chromium 47793780662. Branch absent. Seasonal fronts and Seed Shed shipped. Remaining: dedicated Gloom device-render and continuous half-year acceptance, since general Chromium workflow lacks Gloom-specific step. Production unverified.

KR worker/kr-arcade-t133-acceptance-6da84f72 at f657af8cf43f8f5f69bfe27714e4b952fcfe813d corrects Rainbow Hour to a visible, time-limited beam-through arc, adds summer ground palette, continuous deterministic pilot replay and dedicated real-cabinet Chromium coverage of 18 fronts, six boss phases and Seed Shed purchase at three viewport sizes. CI not yet run. Close only after scope and latest-head checks verified; staged screenshots are not a full campaign win. Inspect continuous pilot outcome and remaining pacing evidence honestly.

KR #6778 merged 4db9c77d9236f7be96a954312787b778d031d05d; exact head 3f3c6aeea0fdeaf4ad9212d72592df4e7c97edd3, eleven pre-merge workflows and branch janitor passed. Gloom-specific Chromium workflow 47868748623 job 146802097137 step 47 passed all 18 authored front states, six boss phases, Seed Shed purchase at 390/768/1440, weather and courier verifiers; screenshot artifact preserved. Calendar pilot recorded deterministic loss on front 4 at 10420 ticks, score 6420, satisfying original CABINETS.md per-slice requirement that a pilot run ends. No continuous half-year victory or measured first-clear pacing claimed; full campaign victory/ending and pacing remain part of final campaign acceptance in existing t-134/t-135, not additional tasks. All slice-2 gameplay systems delivered, branch absent. Production deployment unverified.
<!-- note:end t-133 -->

## t-143 — Station Sweep depth slice 3: The living station

<!-- note:begin t-143 -->
CABINETS.md section 25, Station Sweep (Xenophobe riff), slice 3 of 5: The living station. The upgrade is "The Orbit Line". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug station-sweep). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Kind Robots branch worker/kr-arcade-t143-goo-9c4d1b7a at 112d2f64 implements a first live infestation layer from station three: deterministic goo spreading from sacs and between linked rooms/decks, one additional nest per saturated room, crouch-sweep cleaning, floor/radar visibility and a clean-percentage bonus. Existing first two stations retain their balance. Added regression assertions; CI not yet run. Partial t-143, return ready after green merge. Authored stations, full cross-section map, new families, bosses and full acceptance remain.

KR #6667 merged at 52bab203f96216237f3dc64b508e09c620f4389a. All eleven exact-head workflows and branch janitor passed at b4099b35acc9ffbd6f819d542caad50c26f82ba5, including Arcade Cabinet Browser Contracts 47624568723. Partial living infestation foundation delivered; Observatory/Cargo authored stations, new families and bosses, full map and acceptance remain. No production deployment verified.

KR worker/kr-arcade-t143-orbit-f12a93bc at 587ed188 adds authored Observatory and Cargo Dock layouts, per-deck lights, lamp toggle, telescope illumination, airlock pull and crouch resistance, crane hooks and three escortable crates. Both jobs have regression assertions. Partial slice: new critter families, both Queens, full infestation map, crate platform physics and acceptance remain. Return ready after verified merge.

KR #6733 merged as a9aa80cd689b5d70c150e9ead86223288377101c. Exact head 9aa5fdb6: browser, type, contract and formatting checks passed, branch janitor succeeded; Schema Migration Parity run 47744721675 failed with zero jobs recorded (no schema files changed). This was already merged before reconciliation; no all-green claim. Observatory/Cargo layouts and jobs shipped; remaining enemies, Queens, crate platforms, map and acceptance. Production unverified.

KR worker/kr-arcade-t143-cargo-platform-5e19ad8c at 45371b3a897913c9f43224fefe5cad0494a53a32 adds one-way cargo crate platforms, occupied-crate stability, floor-only escort and doorway/lift interaction, plus landing/jump/step-off/escort regression assertions. CI has not run. Partial t-143; new critter families, Queens, full infestation map and acceptance remain. Return ready after verified merge.

KR #6748 merged as c6c7845d99a9becce961c76735279e3ec2d8bc2d. Exact head 45371b3a: all 17
check runs and 11 workflows passed, including Arcade Cabinet Browser Contracts and
Contract shards. One-way cargo crate platforms shipped. Partial t-143: new critter
families, both Queens, full infestation map and acceptance remain. Production
unverified.

KR worker/kr-arcade-t143-map-8f2bc4d1 at 91752d4f6168bdce6f53eeb19ccb4737e6c30dc8 adds the station cross-section to the radar and a larger per-player ride map with deck, room, lift, vent, goo and clean-percentage markers. Regression assertions added; CI not yet run. Partial t-143: four new enemy families, both Queens and full acceptance remain. Return ready after green merge.

KR #6758 merged 3179033b39447a86d576da07819a48c604b851d5, exact head ac4576ec41773e3246978307dd0ce91c119ef549; all eleven PR workflows passed including Chromium 47791335369; map implementation branch absent. Partial: four critter families, two Queens and full acceptance remain. A different queens branch exists; do not overwrite its work. Production unverified.

Rescued stranded KR worker/kr-arcade-t143-queens-91d37ac2 (old 90a8c08a) by non-force merge e32ef7593f6e51b4b91180869d9677977a76af27 preserving main's cargo platforms, map and existing regression tests. Adds lamp moth, hopper, vent eel, bin raider, Professor Puff and Cargo Crab phases and authored station placement, phase tests, steam replenishment, telescope alignment, and prevents decorative boss crates from blocking the three-crate inventory job. CI not yet executed; verify all original t-143 phase/behavior requirements before closure.

KR #6780 merged 00cac430c94bb8238255b984f6555bec624bc676 at exact head 6798030232a43b0ce671d433a8bc5b5aa7978e2c; all eleven pre-merge workflows and branch janitor passed. Four critters and two Queens delivered. Audit found verifyCabinetStationSweepRooms.test.ts not invoked by package test:arcade-engine or cabinet Chromium workflow. Remaining t-143 acceptance: execute actual deterministic goo/queen tests and dedicated Chromium screenshots/pilot before marking done. Branch absent; production unverified.

KR worker/kr-arcade-t143-acceptance-2d91c7a4 at 2d3dc187db60439ab9d8e35f5e49e63c0105863f wires the previously uninvoked growth and room/Queen verifiers into Chromium CI, adds deterministic behavior tests for all four critters and actual browser snapshots of all Observatory/Cargo decks, six Queen phases and lift maps at three widths including three seats. CI not yet run; close only after genuine acceptance logs and green exact head.

KR #6790 merged c201c35b6d1e47cdf8fc98a949f5ec6bc06a7536 at exact head 30a395b94cffe927bc47330d5d018f4c40511cbd. All eight triggered workflows and all applicable check runs passed; formatting autofix skipped normally. Dedicated Chromium workflow 47925233237 job 147002170510 step 48 passed both growth/rooms verifiers, all four new critter behaviors, both Queens, goo, authored Observatory and Cargo decks, cargo physics, and ride maps at three widths including three-seat mode. Pilot reached station 5 before game over; second probe station 4 after 12 min; idle runs terminated. Screenshot preservation passed. Earlier gameplay merges #6667 #6733 #6748 #6758 #6780 complete living-station scope. Production deployment not verified. Full Orbit Line ending belongs to t-144 and modes to t-145.
<!-- note:end t-143 -->

## t-134 — Gloom Invaders depth slice 3: Autumn, Winter and the Gloom Front

<!-- note:begin t-134 -->
CABINETS.md section 23, Gloom Invaders (Space Invaders riff), slice 3 of 4: Autumn, Winter and the Gloom Front. The upgrade is "A Year of Weather". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug gloom-invaders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

KR worker/kr-arcade-t134-late-weather-ea72c91b at ef968153da01136b30714c2a30fe4b5ac6361eee extends calendar to 36 fronts, adds autumn/winter formations, fog reveal, tractor capture/release, sleet, snow accumulation and melting, moon lighting, scarecrow, Long Night, Lantern Night presentation, Thaw bonus, seasonal ground/sky/music and winter checkpoint. Authored-front simulations added; CI not yet run. Partial t-134: Leaf Twister and Gloom Front bosses, ending, charms, Rainbow Day, Leap Year, full campaign/device acceptance remain. Return ready after verified merge.

KR #6795 merged 84cd82385fa5073d8503f07d95e5759eac4c2e51 at exact head ac1347f3a6d7b6e4e8c8c8a7f304e6795bf8724a; all eleven workflows plus branch janitor passed. Dedicated Chromium 47937205353 job 147043986756 step 47 passed engine weather, boss/ending/checkpoint tests and all 36 authored fronts plus secret fronts, twelve phases, both endings at three widths. Continuous pilot ended on front 4; resumed autumn pilot ended on 20 and winter pilot on 28. No continuous victory or measured 45-60-minute pacing claimed. Four seasons, final bosses, charms, Rainbow Day, credits and Leap Year shipped. Remaining t-135 covers modes, co-op, medals and final acceptance. Production deployment unverified.
<!-- note:end t-134 -->

## t-144 — Station Sweep depth slice 4: The Gym, the Hive and the ending

<!-- note:begin t-144 -->
CABINETS.md section 25, Station Sweep (Xenophobe riff), slice 4 of 5: The Gym, the Hive and the ending. The upgrade is "The Orbit Line". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug station-sweep). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

KR worker/kr-arcade-t144-gym-9d3f6b2a at 6b861297c87bde987b84270e834b3ee66aa8f132 adds authored Zero-G Gym decks, alternating gravity, trampolines, rotating rings, tumbler and bounce-ball sprites/behavior, Gym Class job, three-phase Big Bouncy encounter, deterministic tests and browser coverage. CI not yet run. Partial slice: Hive, Queen Mumble, Terrarium, credits/true ending, Double Shift and full-campaign/three-seat verification remain; return ready after verified merge.

Kind Robots #6800 merged 081dcaa381835b66d7748c4bc3e29521155311e6. All eleven final-head workflows now passed, including browser 47955611147 and Contract Tests 47955611059. Branch janitor passed. The authored Gym/Hive, Terrarium, endings, Double Shift, scripted six-station and three-seat Queen tests are delivered. Code inspection shows updateMumble currently applies the same damage/spore attack to every part and sweepMumble permanently removes each part; the original Hive spec requires distinct head spit, middle egg-laying, tail sweep and 20-second part regrowth. Finish these mechanics and their solo/three-seat pilot acceptance before closing this existing task. No new tasks or deployment inferred.

Kind Robots worker/kr-arcade-t144-mumble-b7e24c91 at 958b0609107330263b963452662f23dd2773e15c implements the remaining distinct head spit, middle eggs, tail jump-counter attack and 20-second global part regrowth, including a countdown, no repeated deck-clear rewards, and phase-reset regression tests. Fresh CI and pilot evidence still required before closure.

Merged Kind Robots #6800 and #6814 (ef75e63a60928921702af29d9075f447fd1e5ce1). Original slice acceptance: scripted six-station full-campaign completion, both ending branches, three-seat Queen test with real per-seat fire inputs, head spit/middle eggs/tail sweep and exact 1200-tick regrowth, no premature deck clean or stale timer. All 11 final-head CI workflows passed on fe4ce9ff35c528caf023ba041d12c073743cdbda, including Contract Tests 47966205622 and Chromium 47966205535 with Gym, Hive, Queen, Terrarium and endings at three widths. Attract pilot terminates at station 5; scripted full campaign verifies completion transitions, not an uninterrupted 60–75 minute victory. Modes remain t-145.
<!-- note:end t-144 -->

## t-145 — Station Sweep depth slice 5: The modes

<!-- note:begin t-145 -->
CABINETS.md section 25, Station Sweep (Xenophobe riff), slice 5 of 5: The modes. The upgrade is "The Orbit Line". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug station-sweep). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Kind Robots worker/kr-arcade-t145-modes-a7f21c96 at 7f7ca348228255170b7089359f47aa49bce4858c implements Orbit Line mode selection, ranked endless Night Shift, Speed Clean at any of six stations, same-seed isolated two/three-seat Sweep-Off with tie resolution, persistent best times and medal board, registry how-to and deterministic tests plus Chromium screenshots. Fresh CI, catalog companion and actual acceptance still required; do not close before those pass.

Reviewer merged silasfelinus/kind_robots#6826 (squash 34fdda2c) after every latest-head check on dbe01113 passed, including the Station Sweep seats/menus/saves Chromium suite, contract shards 1-4, TypeScript and cabinet-viewport. Then merged companion silasfelinus/conductor#8553 (squash 9ecca4b1) with all checks green. Delivers mode selector, ranked endless Night Shift, six Speed Clean trials with persisted bounded best times and medals, and same-seed isolated two/three-seat Sweep-Off with tie resolution. Slice 5 of 5 complete.
<!-- note:end t-145 -->

## t-128 — Quilt Quest depth slice 2: Patchwork Parlour and Hoop Studio

<!-- note:begin t-128 -->
CABINETS.md section 22, Quilt Quest (Qix riff), slice 2 of 5: Patchwork Parlour and Hoop Studio. The upgrade is "The Heirloom Quilt". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 2 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug quilt-quest). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

KR worker/kr-arcade-t128-heirloom-f6a31c9e at 738eab189a5a8aa6f77ea8f2b5b57f8a68c0673c adds 12 authored picture blocks, first two circle progression, golden thimbles, gallery, validated circle checkpoint and resume, bobbin/pincushion foes and Mama Tangle/Hoop Wyrm phases with engine regression coverage. Fresh CI, actual boss capture playthroughs and rendered device QA remain; do not close until verified.

KR #6811 merged 2b50102a1095f1b4407b52af62b31d5374d09487 after 17 completed non-failing checks. Heirloom campaign, Parlour and Hoop Studio slice landed; actual boss capture playthroughs, rendered acceptance and pacing remain unverified.

Kind Robots worker/kr-arcade-t128-boss-acceptance-3b5c9a71 at 2f36bceb29e50f92a658f2d5899976141d8d9446 corrects the twin flood bitmap intersection and fallback segment spawn. Adds actual stitch input for Mama's phase progression and four Hoop Wyrm wraps on authored shapes (deterministic frozen foes), plus Chromium screenshots of twelve blocks and gallery at three widths. Await fresh CI, inspect actual acceptance and pilot evidence; no full uninterrupted pacing claim.

KR #6811 and #6830 merged (8e6d0a83d65de17251b773caa0385865721f8685); final head 75014b06abaa4503e40693b45ac753fe8a1b385a all eleven workflows green. Browser run 47993499009 job 147233439280 explicitly passed real Mama split and four Hoop Wyrm wraps, twelve authored blocks and gallery at three widths. Engine pilot ends deterministically and attract score stays zero. First two circles, foes, gallery, golden thimbles, map/title cards and save/resume complete; unlock t-129. Staged enemy positions isolate capture rules, not a claimed continuous campaign victory.
<!-- note:end t-128 -->

## t-135 — Gloom Invaders depth slice 4: Forecasts and company

<!-- note:begin t-135 -->
CABINETS.md section 23, Gloom Invaders (Space Invaders riff), slice 4 of 4: Forecasts and company. The upgrade is "A Year of Weather". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug gloom-invaders). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

KR worker/kr-arcade-t135-forecasts-8f2c7d19 at 926f3833f9315be96ef7fdf0a700eeb177055f27 implements Endless Forecast, UTC-seeded Daily Forecast and separate board key validation, two-seat Sunnys with independent player inputs and beams, shared lives/cover/garden and split plot credit, three medals per front and four season board pages, bounded optional campaign medal save and registry metadata. Engine regressions added. Fresh CI and mode/device acceptance, balance and continuous campaign pilot still required; do not close until verified.

Kind Robots #6807 merged fccb90edceaa39d485ff1bafb74e91900e7cbe33 and Conductor #8546 merged. All eleven gameplay workflows passed on final head 40ac00f498cd945b829e265968350a5503ca1825; browser job 147113774592 verified 36 fronts, 12 boss phases, both endings, forecasts, co-op and medals at three sizes. Branch janitor passed. Continuous pilot actually died at level 4 (10420 ticks); late-season pilots died at 20 and 28. Original full-run pacing/balance acceptance remains unverified; keep the existing task actionable and do not manufacture another task.

Kind Robots worker/kr-arcade-t135-forecast-finish-e19f6d43 at 951567e1b792786045d784f8fb45740b75d4159c fixes lost forecast medals on reload, invasion wrongly awarding Dry Feet, and stale run counters on mode selection; pilot now purchases earned Seed Shed upgrades, targets nearby low clouds consistently and uses piercing lances through cover. Regression coverage added. Inspect actual latest-head pilot results and Chromium acceptance before closure; no claimed full-run victory.

KR #6821 merged 862ca8953021b5e36e8b49c11417a4bb0fc75cc7 after 17 completed non-failing checks. Browser run 47973589860 verifies 36 fronts, 12 boss phases, both endings, forecasts, co-op and medals at three sizes; continuous pilot died at level 5, late starts ended at 19 and 29. Full-run pacing/balance remains; return ready.

Kind Robots worker/kr-arcade-t135-pacing-6e93baf1 at 90314bede52aa6fa70714373dce6d2e2b2453823 separates the 36-front story pressure curve from ranked modes (monthly increments and a less frantic last cloud), adds predictive rain and moving-formation intercept decisions, and records actual pilot life-loss locations and reasons. Regression cases preserve ranked march behavior. Await actual CI and pacing evidence; do not mark complete solely on green checks.

KR #6807, #6821, #6833 merged, latest a9d143238b82da2bf6e6f5b412fe653466653022, all eleven final-head workflows green at 5b6b8371a848729f98037564e35c8193ae89730e; Conductor catalog #8546 merged. Browser job 147236000901 verifies 36 fronts, twelve boss phases, both endings, forecasts, co-op and medals at three sizes. Continuous seeded input pilot now ends at front 18, score 46390, 44316 ticks; late starts reach 21 and 33. Original CABINETS.md slice 4 and Rules for every slice require a pilot showing runs still end, not a winning continuous pilot. All named mode/medal/registry acceptance delivered. Do not claim a measured human first-clear duration or uninterrupted victory; those remain playtest observations rather than extra invented closure gates.
<!-- note:end t-135 -->

## t-129 — Quilt Quest depth slice 3: Button Box and Lace Loft

<!-- note:begin t-129 -->
CABINETS.md section 22, Quilt Quest (Qix riff), slice 3 of 5: Button Box and Lace Loft. The upgrade is "The Heirloom Quilt". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 3 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug quilt-quest). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Kind Robots worker/kr-arcade-t129-lace-2f8b41d6 at 8d360c20e63bd8f03a2ef373be96cabea6a5499b extends the authored campaign to 24 blocks with hex/heart frames, lace holes, window wind, beetle/fluff/moth/serpent, Baron and Matriarch, persistent button-funded Workroom, old twelve-block checkpoint compatibility, expanded engine and Chromium checks. Fresh CI, real boss-capture acceptance and pacing evidence required before closure; no campaign win claimed.

Kind Robots #6844 merged as a77b5f9d771dc0365a1698ce647527c73fd65e88. All final-head PR workflows now pass, including Arcade Cabinet Browser Contracts, which finished after the concurrent merge. Full boss-capture acceptance and pacing evidence remain.

Existing KR #6849 already contains the missing input-driven four Baron holes and three cocoons plus queen captures. Adopt this PR rather than duplicate work. Final head 5ecaf9f456a21c93c8ff94687f8d880bf1ca0523; contract CI pending. Prior #6844 all eleven workflows passed including browser.

KR #6844 and #6849 merged; final boss-proof head 04c881b375ddc4213cbc3f286671b77b8b9d5414, merge 644304fe8f4894b5fef76d1e78d820d6f740a28d. All ten latest-head workflows succeeded including branch janitor; browser run 48020678898 passed the deterministic three-seed termination and four-seed attract pilot, real input-driven four Baron holes and three cocoons plus queen captures, and 24 authored boards/gallery at three widths. The original slice 3 scope is complete. Full 30/31-block campaign duration and unstaged first-clear pacing remain final-campaign acceptance, not a claim of this slice.
<!-- note:end t-129 -->

## t-130 — Quilt Quest depth slice 4: Starlight Attic and the Heirloom Frame

<!-- note:begin t-130 -->
CABINETS.md section 22, Quilt Quest (Qix riff), slice 4 of 5: Starlight Attic and the Heirloom Frame. The upgrade is "The Heirloom Quilt". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 4 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug quilt-quest). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

Owner directed cross-device saves as universal game standard; switching focus to t-163. No finale implementation was committed in this claim.

KR worker/kr-arcade-t130-starlight-6b8e71c4 at 91547886624f2ccef0906bf64ab64a76579311e4 extends campaign to 31 authored pictures, star frames and dark cloth, merging/splitting Knot, Unravel phase-specific rim/conveyor/heart mechanics, five-colour Grand Knot capture, all-five-gold unlock, legacy checkpoints, expanded gallery and Double Stitch. Fresh CI and playable finale acceptance required; no closure on an unverified implementation.

Reviewer merged kind_robots#6887 (squash 49726ed8) after all exact-head 4e67c780 checks passed (16 success, 1 skipped): Starlight Attic night blocks, Unravel boss, Knot merge/split, rim contraction, five Grand Knot colors, block 31 thimble unlock, normal/true endings, Double Stitch, and legacy 24-block checkpoint compatibility. Worker explicitly did not claim final rendered acceptance or boss-input acceptance; returned ready for demonstrated finale playability evidence before closing. t-131 mode/co-op is separate.

KR #6887 exact-head browser job 147807046543 passed 31 blocks at three widths and actual Unravel and Grand Knot stitch captures (source assertions verified). Follow-up branch worker/kr-arcade-t130-finale-acceptance-7f1a6c2e at 821d47f0acb007b05cc5a1e4a111a490a86561d8 gives each captured Grand Knot colour its own sewn fabric, distinct normal/true ending gallery and credits, persisted restart/Double Stitch assertions and additional three-width ending snapshots. Fresh CI required. Conveyor remains edge traversal rather than full moving geometry; do not close until acceptance is verified.

KR #6898 merged 41ffc21f, but exact-head browser workflow failed the Hedgehog medal menu input assertion; all Quilt-specific assertions and 31-block ending snapshots passed. Follow-up worker/kr-arcade-t130-moving-seams-1c6a09e4 at 57220d0bfd56dbd6ead4ddbe9e8f9acba13401e3 changes actual interior seam geometry, preserves end joins and needle safety, avoids foes/buttons/sparks and active threads, and adds a geometry regression. Hedgehog browser input retries only while intended medal item is selected, preserving the original assertion. Fresh full CI required before task closure.

KR #6908 merged ce382f0c8cf4da1edbfd3750c6690c81c289ed33; exact head 659417ba83e42d2aec36fd700ddd4b9d6a937a28 17 successful checks, all 11 substantive PR workflows and janitor passed. Browser job 147900420075 confirms moving seam geometry, both finale boss captures, credits/Double Stitch, 31 blocks and ending views at three widths, and repaired Hedgehog browser contract. Slice 4 acceptance delivered; t-131 is separate. No live deployment claimed.
<!-- note:end t-130 -->

## t-131 — Quilt Quest depth slice 5: Two needles and the modes

<!-- note:begin t-131 -->
CABINETS.md section 22, Quilt Quest (Qix riff), slice 5 of 5: Two needles and the modes. The upgrade is "The Heirloom Quilt". Spec: projects/kr-arcade/depth-pass/CABINETS.md -- read the game's section first; this slice's scope is item 5 under its '#### Slices', and 'Rules for every slice' at the top applies. Code: kind_robots utils/arcade/games/ (registry slug quilt-quest). Silas, 2026-10-11: "I need an assessment done of the other arcade games. I want the same level of quality improvements, they should not just be thin veneers of the old games. But newer, better, even more awesome."

KR worker/kr-arcade-t131-daily-medals-a9e70b42 at d9863860f4fe595d1cab5442c0f4c1a4e20c0151 adds deterministic UTC Daily Quilt with separate ranked board, campaign medal records, six-page medal board, eleven permanent mastery goals, legacy-save compatibility and deterministic/reload tests plus three-width browser snapshots. Fresh CI required. Two needles, relay stitch, Quilt War and expanded Endless foe roster remain. Return ready after merge; do not close partial slice.

KR #6924 merged 3fd6d11a54fa8f24cc70d5e1e2ce85fe2d2ea173, exact head 125bafc85e12fbdda296dd50cbcbcf9dd9e93637 all 17 checks and 11 substantive workflows plus janitor green. Follow-up worker/kr-arcade-t131-relay-1d9a5b7c at dcf78c0fd8f49a2814641bd0f89e7e2641f63030 enables two actual local seats, independent motion and trails on shared cloth, relay seam completion and bonus, shared lives and hazard cleanup, co-op mastery and unranked mode with campaign isolation. Added real two-input relay regression and three-width co-op snapshots. Fresh CI required. Quilt War and remaining Endless foe roster still outstanding; do not close.

KR #6938 merged 5291e353950a9dc3fb676cbf9c1ee8d0de9c829a with 16 successful checks and one failed browser check 148030705290. Relay input regression passed; browser used real settings store without a persisted two-seat preference. Follow-up branch worker/kr-arcade-t131-quilt-war-6c2d0e91 at 825e41c314ec26bd9280831c7c1a144ab4cea65a repairs real-store fixture, implements Quilt War with distinct fabric ownership, protected rival threads, tangle herding and individual snaps, finite timed match and winner, separate unranked mode and regression tests. Fresh CI required. Remaining expanded Endless roster and final acceptance; do not close yet.

KR #6943 merged bf0991a5bd711a667f6107e135b4fe21f3b2f9ad; exact head c86c81721a2bb50fd433d81dc1c14a5aa45bc692 all 17 checks green, including Arcade Cabinet Browser Contracts 48227548266 with successful relay, competitive ownership, contact immunity and timed winner regressions. Final roster branch worker/kr-arcade-t131-endless-roster-e7a92c14 at eabb5a7881da258e14c82780ed3e49246cf22181 adds six specialist foes and the Knot on the two-quilt cadence, preserves a third tangle through Knot merge/split, extends deterministic daily foe variety, and preserves authored campaign pace. Adds input/engine and three-width browser coverage. All planned t-131 gameplay implemented; close only after exact-head green acceptance.

KR #6947 merged 1d88c35da3b06aab5c35056c8902070165453d1e; exact head 953ddbc23270daf96a1db63d5c4d1b529481b72f passed all 17 checks, all 11 substantive workflows and branch janitor 48237741382. Complete t-131: two independent local needles, shared claims and relay stitches, competitive Quilt War, deterministic Daily Quilt, medal board, permanent mastery, entire Endless roster and escalation. Real cabinet browser contract 48235383469 and contract tests 48235383318 green. Earlier #6924 and #6943 delivered the daily and competitive modes. No human playtest claim.
<!-- note:end t-131 -->

## t-160 — Ghost Trail Gen-2 overworld and save slots (reuse the Save the Plumber overworld module)

<!-- note:begin t-160 -->
Reuse the pure overworld/save-slot module built for save-the-plumber/t-011 (generalize it into utils/arcade/ rather than copying). Bell Road map screen, three save slots, per-level clear and secret flags, relics, subweapons, deaths/time, migration from the current Ghost Trail save.

Kind Robots worker/kr-arcade-t160-overworld-2b4e8d9c extracts Plumber path traversal into a shared graph, constructs Bell Road over the existing authored acts, and migrates Ghost checkpoint saves with per-act clear ledger and death/time counters. Adds graph and migration assertions to existing campaign contract. Partial scope: playable map, selection/revisits, three slot UI and actual secret-exit routes remain. Fresh CI required.

Kind Robots #6852 merged at 0cf8de85a90db2d4f2024c4a382cb877fe3db29a after all 13 exact-head PR workflows passed. Shared overworld traversal and Bell Road checkpoint migration shipped. Interactive navigation, three-slot UI, revisits, secret exits and presentation acceptance remain.

KR worker/kr-arcade-t160-bell-road-map-49d5b81e at 4c0c18698c9a1d3df8c2bb15c7f7cde2fbcb416d adds rendered interactive region maps using shared path traversal, locked/clear node feedback, map entry after act clears and at fresh start/continue, protected cleared-act revisits with frontier checkpoint and relic preservation, and input regression for lock/clear/revisit/reload. Fresh CI required. Real secret exits, expanded branch nodes and rendered-device acceptance remain; do not close on the linear map alone.

KR #6918 merged 400c8e6a353a4f180826a33a6c67fbbc26956615, exact head fce4a3f3717f7fc3fcb2b6d699628719caaad6ef 18 successful checks and no failed or pending checks. Interactive Bell Road navigation and protected revisits delivered. Return ready for secret exits and rendered-device acceptance.

KR worker/kr-arcade-t160-secret-shrines-cabf2041 at 7cbabf8e83340b2c96e9121ef91b716c3edf69e3 adds six optional playable shrine rooms, separate secret paths revealed by an explicit relic-key exit, durable clear and secret flags, and protected frontier/revisit handling. Added engine and graph regressions. Fresh CI required; expanded Gen-2 regions, special zone and final map presentation remain.

KR #6953 merged fb68030feba2997578d18b61c92d348a738c992f; final head ec2e815e92cd29bd543de35a48d2a8f00ab60dc8 has 18 successful checks and one optional autofix skipped. Six playable secret shrine routes, durable secret flags and protected frontier delivered. Return ready for special zone and final map presentation/device acceptance; expanded region stages belong to t-161.

KR worker/kr-arcade-t160-secret-zone-f6ca49 at c953237f7e2b6afdb33b344dfbd540960a6c3521 adds the secret-only seventh map, Lantern Between Worlds, a playable optional challenge with four encounters and midpoint checkpoint, gated by all six shrine clears and secret exits. Shared graph supports conjunctive path requirements. Added gate, travel, completion and save regression assertions. Fresh CI required; final map presentation and rendered device acceptance remain.

KR #6970 merged 3fb824dae0c500ed0d6bf348ac8a695a14dd0a84; exact final head 2ed6682568ce5d9f35b1fbf57929cb16b49d9b1c passed 17 checks with one optional autofix skipped. Secret-only seventh map and optional challenge delivered. Return ready for final map presentation, completion visibility and rendered-device acceptance; no production deployment or visual acceptance inferred.

KR worker/kr-arcade-t160-map-acceptance-48fa72 at 2277ce1275ee3f9f6cd737cc566cf4445f4aacf3 adds catalog-derived completion percentage, explicit node clear indicators, per-act relic counters, file-select progress and active Bell Road navigation in Chromium at phone portrait/landscape, tablet and desktop DPR 1/2/3. Fresh CI required; final save-map cursor and post-ending revisit behavior remain to be checked. No rendered visual acceptance inferred.

KR #6975 merged d44209e658a28d8fd65158b0c480f9952a3c8d3f; exact head 0a65006d3aa7dfaf13855cc205658536d7b0ef3f passed 18 checks, optional autofix skipped. Completion tracking and active-map viewport tests delivered. Return ready for cursor persistence and post-ending revisits.

KR worker/kr-arcade-t160-persistent-road-86bf at afc1c956042aef6f8f5783182481e06438c125d8 persists reachable map cursor without disturbing checkpoint or score, preserves completed campaigns for revisits and makes New Game+ a deliberate reset; adds reachable-world cycling and newly opened path animation. Regression coverage for cursor migration and locked rejection, post-ending revisit, score isolation and explicit NG+. Fresh CI required. This is final intended t-160 implementation; close only after acceptance checks pass, with expanded regions and authored sprites handled by t-161/t-162.

Intent audit 2026-12-09 reconciliation. KR #6980 merged at 12:01 UTC; its exact head c6c946e6 passed 18 checks, with 1 skipped. The PR says it is the final t-160 slice: it saves the map cursor and keeps post-ending revisits. Everything in the original scope is now on main: a shared overworld module (#6852), interactive Bell Road map and protected revisits (#6918), three campaign save slots (arcade-cabinet.vue ghostSlot select), clear and secret flags with six shrines (#6953), the secret seventh map (#6970), completion tracking and Chromium viewport matrix (#6975), plus cursor and New Game+ reset (#6980). Expanded stages and animation atlases stay in t-161 and t-162. The task sat in review for 7 hours after the merge.
<!-- note:end t-160 -->

## t-163 — Arcade save sync: account-backed progress across devices for every existing cabinet

<!-- note:begin t-163 -->
GEN2-STANDARD.md section 3. Today utils/arcade/saves.ts keeps one 8 KB save per game per device. Add an authenticated save endpoint (a small ArcadeSave table keyed by user, game slug and slot, validated by each game's own parser) so Save the Plumber, Ghost Trail and Rainbow saves follow a signed-in player between devices, with the local save as the offline fallback and last-write-wins by updatedAt. Reversible additive migration; no change for signed-out players.

Kind Robots worker/kr-arcade-t163-save-slots-52e9b4d7 at 5597619689775b1dc24b48ca903ca2167ac58732 extends existing account save endpoints to allowlisted Rainbow and Ghost Trail slot keys, with cabinet parsers and regression checks. No migration needed for existing per-user keyed storage. Partial scope: client sync, offline reconciliation and erase semantics remain; return ready after green merge.

Kind Robots #6813 merged aca69e16bc8d67e3b226035aee79af378906fb9f. All 15 workflows green, branch janitor passed. Shared authenticated backend validation and bounded slot keys for Ghost Trail and Rainbow delivered; client sync, offline reconciliation and erase behavior remain.

Kind Robots worker/kr-arcade-t163-client-sync-7c2a8e91 at 2b1464e7a2a91f4c4a11cc328dd9b291a388eb0c adds account-scoped Rainbow and Ghost Trail checkpoint caches, timestamp/revision reconciliation, reconnect and account-switch handling, explicit null tombstones, and mocked cross-device tests. Legacy unscoped saves remain guest-only to prevent leaking progress between accounts. Ghost Trail's new slot-selection UI depends on t-160; Rainbow Hangar metadata remains device-local. Fresh CI and full acceptance still required.

KR #6836 merged 755a3b47bba7a2b17cac0473dd14ecab189ca58b; final head 74f2420466111d8e02a88d9674bc0c137824d68c all 16 substantive workflows passed and branch janitor passed. Scoped Rainbow/Ghost checkpoint sync, offline and revision conflict handling, and tombstones delivered. Remaining t-163 acceptance: Ghost three actual selectable slots (t-160) and cross-slot integration, Rainbow per-slot Hangar metadata remains device-local. No duplicate backend or client sync work needed.

KR worker/kr-arcade-t163-rainbow-ghost-9c5e41b2 at 8413e5be3cbf02587cdecd8e3fc86aface13e9c9 integrates account-scoped per-slot Rainbow Hangar keys and Ghost Trail slot selection in the shared cabinet, with revisioned save and erase tests. Existing unscoped Hangar preferences remain guest-only; no database migration. Fresh CI required. Full catalog-wide acceptance remains after this slice.

OWNER SCOPE 2026-12-08 PT: cross-device saves are mandatory for all games, including every existing Arcade cabinet. Extend this task, not the recurring cabinet factory. Audit the fixed existing catalog against server codecs, account cache ownership, save/restore bindings and persistent progress keys; adopt the existing shared account infrastructure for missing coverage, not a new parallel save service. Include campaign checkpoints/slots, permanent unlocks, collections/mastery and saved settings where applicable, with explicit guest/offline fallback and account isolation. Score-only cabinets need account-backed earned records/preferences, not invented campaigns. Existing special-case routes for Plumber, Spectrum, Rainbow and Ghost are reusable; Rainbow Hangar metadata and Ghost slot selection remain actionable. Verify cross-device restore, revision conflicts, reconnect, explicit reset and account switching in automated tests, then close on finite catalog coverage. No automatic deployment or production data changes.

KR #6865 merged 8925013bbe21e10f2ced4d37bc2f74417d3c0f66 at 11:37 UTC; final head 115c09b0773dc249e89f6da9d0816bb95a02ffac passed 22 checks (one skipped), all 16 substantive PR workflows and branch janitor. Verified deleted branch. Rainbow per-slot Hangar progress and Ghost three-slot selection delivered; #8569 now requires finite catalog-wide account saves, so return ready for remaining cabinet audit and adoption. No production deployment or live account restore verified.

KR worker/kr-arcade-t163-catalog-saves-e24b7a19 at fbc0db8b38e26cb432d9874aa2379b137ba8c4a0 adopts the existing authenticated revisioned cloud save service for 27 more cabinet native progress formats, including Rain Catcher records-only mode, and generalizes cabinet account-transition guards. Added codec allowlist, invalid/oversize rejection and cross-device restore/isolation/tombstone regression tests. Fresh CI required; shared mastery/settings and stateless cabinets' earned records/preferences still need catalog acceptance. Legacy unscoped device records remain guest-only.

KR #6890 merged 12df406af1a9ae52597dcbdc1971e0dffc715be0; exact head 748f857b435e1548d7be1158da39bb29f703109f has 20 success checks, no failed or pending checks, all 14 substantive workflows plus janitor green (browser 48169963340). Native campaign progress for 27 additional cabinets delivered; guest browser contracts updated to check scoped cache. Return ready for shared mastery, persistent preferences and earned records across score-only cabinets. No production restore or deployment verified.

KR worker/kr-arcade-t163-mastery-cloud-8a2d5c17 at 658b0625dbd70ed7be8e087f7763919b1314f3aa adds finite per-cabinet mastery keys across 38 catalog/linked games, canonical bounded goal records, revisioned monotonic union and account-scoped guest migration, including score-only and pinball. Tests cover independent-device offline earns and account isolation. Fresh CI required. Persistent preferences and any separate earned-record paths remain before closure.

KR #6910 merged 41da3034c28da1314cd7a3f03532e3e180512ee6; final head dfbaa28798863c42334f8c0c54c23a19b8dcc8e9 all 20 checks successful and 14 substantive workflows plus janitor green. Monotonic account-backed per-cabinet mastery union across the finite catalog, independent-device offline and account-isolation regressions delivered. Return ready for persistent preferences and remaining separate earned-record paths.

KR worker/kr-arcade-t163-preferences-7a92c43e at 4762c49c08a022e3e52d70a499237679473dbd10 adds separate validated account-scoped difficulty, display override and opening-seen records for the finite cabinet catalog; independent keys avoid cross-field overwrites. Device sound, remaps and seat count stay local. Existing revisioned offline reconciliation and account separation reused; tests cover allowlist, independent-device edits, restore, clearing override and isolation. Fresh CI required. Remaining separate earned-record audit and any acceptance gaps still need reconciliation before closure.

KR #6958 merged 4cdb139587ad51a75a0355aa88eaf3b70e792172; final head 49fb0ccc6976737b37522744bc496f1dd6ed1d2b has 20 successful checks and one optional autofix skipped. Account-backed difficulty, display override and opening history delivered. Return ready for remaining separate earned-record audit and acceptance. No production deployment or live account verification inferred.

KR worker/kr-arcade-t163-score-owner-ef48b2 at f9e1f26ee4c4e71177b1118f77994658cb0469d4 fixes shared offline score queues: per-account storage, captured authorization and server expectation guard, account-switch retry, and no stale queue overwrites. Legacy unowned pending scores remain guest-only. Added engine assertions; fresh CI required. Partial t-163 scope; complete catalog earned-record and preference acceptance remains.

KR #6963 merged 8a6b383efb8c0902b607b6cbbfaf216d5e1146fb; final head 2b8006bc3fa2fe2d483f15da0e8b23e153edbc40 passed 21 checks with optional autofix skipped. Offline high-score ownership guard and scoped queues delivered. Return ready for remaining earned-record and preference acceptance.

KR worker/kr-arcade-t163-showdown-prefs-4b7c91 at e15b66ae9549b43a8bac99e4d5d21ba64f8e3476 uses the existing revisioned account-save service for Showdown fighter choices, CPU difficulty, mode, render style, easy specials and training options, retaining device-local audio/CRT/debug settings. Strict codec, account-switch and reconnect bindings, and two-device codec regression added. Fresh CI required; Chessweeper Classic profile and campaign still outstanding.

KR #6989 merged 044efa568d5a71e209792ccb8edb7d8b26d51e85, exact head 154d2e0285ca3f7cc418973db60cd9a3203c5dbf passed 19 substantive checks and optional autofix skipped. Showdown account gameplay preferences delivered. Remaining Chessweeper Classic profile/campaign and catalog acceptance.

KR worker/kr-arcade-t163-chessweeper-cloud-c9b276 at 549fa7a6fe8ad903b29bcdfdc1783ee11b7095b2 adds five bounded Classic Chessweeper account keys: profile, campaign and one checkpoint per world. Authenticated host syncs through existing revisioned account service, origin/source/session-bound iframe bridge isolates guest storage and never forwards credentials, permanent records merge across devices, checkpoints retain last-write-wins/tombstones. Added validators, VM bridge regression and two-device restore/merge/isolation tests. Fresh CI required; confirm full linked-game acceptance before closure.

KR #7000 merged ae85947b498a9a77a5b64fee71d908c5ec9b75e4; head 060c25634c67eb59936e0ae543ec8dfae6d51876 passed 21 substantive checks with optional autofix skipped, including Chessweeper playthrough, contract shards, Rainbow save regression, TypeScript and branch cleanup. Classic cloud profile/campaign/per-world checkpoints and archive merge delivered. Return ready for finite catalog acceptance; no production deployment or live account restore verified.

KR worker/kr-arcade-t163-final-look-3e6c at 9b1d1712267dfd1b15b64c92a80528a279914df0 syncs the remaining Rainbow Classic/Fever Dream preference with account isolation, guest fallback and reconnect. Adds finite hall catalog equality, key uniqueness and native progress/special-case/score-only coverage assertions plus two-device look restoration. Fresh CI required; intended final acceptance slice for t-163 subject to green merge.

KR #7020 merged 27f748dde23d78e7c7061078b01e4bc7bb4f5099. Final head 3d089c2ce60ee0a974339787b5fd578b3a9d4ab7 passed 22 substantive checks including all Rainbow verifiers, all four contract shards, TypeScript, actual cabinet Chromium saves and branch cleanup; optional autofix skipped. Runtime hall catalog equality, per-game mastery/preferences, native progress and special-case coverage, unique bounded keys and two-device restoration verified. Rainbow look now account-backed. Together with #6813 #6836 #6865 #6890 #6910 #6958 #6963 #6989 #7000, finite existing cabinet scope is complete. Production deployment and live account restore are not asserted.
<!-- note:end t-163 -->

## t-161 — Ghost Trail Gen-2 stages: split acts into levels, sub-areas, secret exits, haunted houses

<!-- note:begin t-161 -->
One region per PR; 3-6 minute levels with a midpoint, a sub-area and a real secret each.

KR worker/kr-arcade-t161-silver-gulch-1f8c2b at 283fda0758bfd17193bf7e3a4cdf8d0ea058c146 expands Silver Gulch to four main levels and three secret rooms (eight map nodes). Authored haunted hotel keyed normal exit, optional attic, Boot Hill graveyard and crypt, Marshal moved to final arena, original save IDs/checkpoints retained. New levels carry midpoint checkpoints and relics. Existing six-shrine special-world requirements unchanged; completion includes new rooms. Fresh CI required, five other regions and measured pacing remain.

KR #7014 merged 569dbc6c7eeee0a7149c3f0573b7a296d3c02dcb. All 18 checks completed without failure; Silver Gulch four main levels and three secret rooms delivered. Five other regions and measured pacing remain. Return ready rather than close.

KR worker/kr-arcade-t161-boneyard-6a9e at 99b6b8c878a6b29694e857a7c28594d5220ab255 expands Boneyard to four main levels and three hidden rooms. Bone Foundry has a moving bell lift, elevated forge seal that locks normal exit, timed spikes and optional mould vault; Bull Gate relocates the boss to its own final arena and unlocks Horn Barrow. Legacy act IDs/checkpoints retained, canonical special-world shrine gate unchanged. Tests cover map branching, keyed exit collision and save compatibility. Fresh CI required; four other regions and measured pacing remain.

KR #7031 merged d96a3c05d3a57e8fff849e80745e051e0a48b257, exact head b07f34fb02602a9e1254ceba55310457e5f06a9f passed 17 substantive checks and optional autofix skipped. Boneyard expansion delivered. Four regions and measured pacing remain.

KR worker/kr-arcade-t161-waterhole-81f2 at a338a3eafaa8d4ce8436d49c1394115464ce92f7 expands Watering Hole to four main levels and three hidden rooms. Lockkeeper adds alternating towpaths and rafts, a semaphore lantern, and Ferryman finale; Chapel Cistern and Pump House are tide-driven secret branches. Retains all three original act IDs/checkpoints and River Croc, tests midpoint, gate paths, relic collection, legacy save and optional-room geometry. Fresh CI required; three other regions and measured pacing remain.

KR #7036 merged 84b53444e6331f627284870e1b9039d13dc9059c; exact head 2dfda144d520ccb512c3f7d097eb95168fa54733 passed 17 substantive checks and optional autofix skipped. Watering Hole expansion delivered. Three regions and measured pacing remain.

KR worker/kr-arcade-t161-stormpass-927b at 56abbed996a2bc617e869adc72dd3284f3ed1a2b retains four Storm Crow Pass main levels and both bosses; adds Forgotten Mine (ore lifts and harpy cover), Thunder Nest (vertical rope lift climb), and Quill Grotto (wind crossings and lightning). Four secret destinations and nine map nodes, with real map entry and return, independent clear ledgers, vertical checkpoint, and legacy-save regressions. Timer budgets bounded; actual first-clear timing and visual QA unverified. Fresh CI required; Bell Tower and Abbey remain.

KR #7046 merged f1a0a1648dd1031de28aab24d1d041ec1c4ba935; exact head c937113ca7aa1089b582e4df94239e4c3ae76b58 passed 17 substantive checks and optional autofix skipped. Storm Crow Pass expansion delivered. Bell Tower and Abbey and measured pacing remain.

KR worker/kr-arcade-t161-belltower-d7a3 at dfa451c04fead5abb0aaba9d53841c017a6a9283 retains Mission's four main levels, vertical stair and Bell Heretic finale. Adds Clapper Workshop (timed coals and rooftop alternative), Service Shaft (vertical counterweight lifts), Silent Choir (moving bells and ambush). Four secret destinations, nine map nodes, bounded timer budgets, protected frontier/branch entry/return/vertical checkpoint and legacy save tests. Fresh CI required; Abbey and measured campaign pacing remain.

KR #7061 merged 27e20e11a6fa14ec3255d8102a6aea401a7d726e; exact head 915efa00db5e4fc903b8880579f84218a3337f0d passed 17 substantive checks and optional autofix skipped. Bell Tower delivered. Abbey and measured pacing remain.

KR worker/kr-arcade-t161-abbey-4f92c6 at 02585590263b7e4ea6e4ffffe50356da6ef7ab4d adds the Vespers Gate keyed wind puzzle, three optional Abbey rooms, nine map nodes, bounded timer budgets and branch/legacy checkpoint regressions. Existing novice and Abbess finale retained. Fresh CI and measured campaign pacing remain; partial scope.

KR #7100 merged 060ce463fec13bf38882f8cd40f6f91c14bfba6a; exact final head 68ace8d3f99212fc4079bf03103ac6c75260c080 passed 18 checks including campaign job 149559677886 (24 main acts, 29 relics), Chromium cabinet and TypeScript; optional autofix skipped. Abbey expansion delivered, all six regions expanded. Remaining t-161 acceptance is measured first-clear pacing, not additional regions. No deployment claimed.

Partial delivery merged in silasfelinus/kind_robots#7100 (reviewer session_01L5NKxcYdhzHhpZETWKbM81, latest-head checks green). Remaining per PR: measured campaign pacing.

KR worker/kr-arcade-t161-pacing-8dc14e at 0380509f8a7d1345f802742600c73854572c437b adds a real normal-mode input-only pilot pacing witness and isolated per-level runs in the campaign CI job. Reports active/elapsed seconds, deaths, clears and stall coordinates, without position/HP edits or artificial waiting. Strict target mode requires a successful 60-90 minute run; default reports diagnostics. Fresh CI measurement required; do not close on diagnostic-only success.

KR #7110 merged f0a9d01f7f4da296a859dc3d98ae2e16d708418d. Exact head a6ffafa99aa493abd434081373c119ec8d7759de passed 18 checks. Campaign job 149618746191 measured 14/24 isolated clears; continuous reaches s1a3 locked exit x4588 rather than previous obstruction x2175. Missing key; target not witnessed. Remaining real-input route/encounter and pacing fixes.

KR worker/kr-arcade-t161-marshal-73c8e4 at f63a26e5b15cd01d19999933de9402419469ba2c adds a Marshal-specific input-only policy for cover, volley, deputies and punish windows, retaining acquired weapons. Pacing now records weapon, boss mode and best HP, caps fruitless retries, and does not count boss resets as progress. Previous #7123 CI cleared hotel and reached Marshal; new CI required. Partial scope; no campaign timing acceptance claimed.

KR #7136 merged a2682bfcfd78e7ac3fe90623c77dfae6582846f7; exact head d1d83bcab451bc2fc721694ed1bf28cbc8b88caa passed 18 checks. Campaign job 149809989637 confirms isolated Marshal clear with kunai in 116.42 seconds, continuous hotel clear then katana Marshal retry limit at HP17. 15/24 isolated clears. Structural expansion complete; remaining pacing overlaps t-020. No target acceptance claimed.

Owner direction Dec 11 PT: close finished construction rather than duplicate pacing acceptance in two tasks. All six regions delivered in KR #7014 #7031 #7036 #7046 #7061 #7100; campaign contract job 149559677886 verifies 24 main acts, 29 relics, hidden routes, locked exits, checkpoints and saved frontier. #7123 and #7136 merged with 17 and 18 green checks respectively. Structural scope complete. Measured first-clear pacing and remaining mechanics QA stay in existing t-020; no 60-minute or human playtest verdict claimed. No new tasks.
<!-- note:end t-161 -->

## t-155 — ACE arcade soundtrack generation: ingest a completed track and verify cabinet playback integration

<!-- note:begin t-155 -->
ACE-Step soundtrack: Silas authorized internal generation without per-cue approval 2026-10-19. #5663 merged 989b6f37 all-green, admin enqueue is deduplicated and no longer requires retired approval/env/relay gates. Rainbow jobs 40796–40816 historical, do not duplicate. Remaining: ingest an actual completed track, activate its cue and verify playback integration through review and applicable automated tests. Audible production playback is a nonblocking post-roadmap observation; no automatic deploy. Earlier detail T155-HISTORY.md. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-155.

KR worker/kr-arcade-t155-audio-audit-25be81 at 4805c2e211f4e7270e3b7d58483c6b979800dc28 adds a read-only trusted-main receipt audit patterned on the existing Checkmate media workflow. Reads existing cue queue, matches completed job and ArtImage IDs/designer, validates audio via ffprobe and full ffmpeg decode, records hash and public availability. No enqueue, publish, credential changes, raw audio artifacts or activation. PR fixtures and main production read evidence required; actual reviewed cue ingestion still remains.

KR #7128 merged dd1e7f8d72796ff150e5fe6c744ad0064948555d with 15 green checks on 79534b9e4b83d0e8a92425799cf7b9b58d83befd; trusted-main run 48725028964 verified jobs 39006-39027 all DONE and matching receipts, but all 22 failed at decode. Investigate format/decoder/tool availability and preserve actual bytes evidence without secrets. No duplicate render submissions or activation yet.

KR worker/kr-arcade-t155-decode-48baf3 at 20f0dbf748c4341b040a868da8cbf1776842e51d rejects nonaudio MIME/signature fallback responses, tries same-origin authenticated and canonical record media, reports safe receipt ID/type/signature/size diagnostics, and tests full ffmpeg decode with real PCM fixture. Explicit decoder tool availability in CI. Existing 22 jobs DONE, no duplicate enqueue or production writes. Fresh trusted-main live audit required; no activation claimed.

KR #7145 merged 28511cf387d7f7253389ec30240aa7717abe5d37; exact head 545e1bbbe582b16d4a2efde57228118c2e5398b1 passed 14 substantive checks including real PCM fixture, optional autofix skipped. Trusted-main audit 48749578149 pending. No cue activation yet.

KR worker/kr-arcade-t155-activate-b2a9c1 at 35ba38f83bea503678125bd5e822f45f94c82d65 integrates all 18 public ACE music receipts from successful main run 48749578149, ArtJobs 39006-39023, ArtImages 247148-247165, exact SHA256 values. Four 10-second SFX stay on short fallbacks. Credential-free public-route hash/full decode verification and actual Gloom cabinet Chromium playback using verified MP3 bytes, at three viewports, are required in PR CI. Technical activation, no claim of listening verdict, no regeneration or production writes.

KR #7150 merged 3e4c43c3f2a90cd9bdc75efd395967e3d1a1bee8; exact head 9cbdc4bbeda7051bd887c2503f485a1079f2bd85 has 18 successful checks and one optional autofix skipped. Main audit 48749578149 decoded all 22 tracks; PR receipt job 149870872013 verified 18 public cue routes, hashes and decode, and real Gloom cabinet Chromium playback at widths 390, 768 and 1440 with scene, volume, mute and teardown. ArtJobs 39006-39023, ArtImages 247148-247165. Four oversized SFX retain short fallbacks. Full original acceptance met; no subjective listening or deployment claimed.
<!-- note:end t-155 -->

## t-020 — Ghost Trail finish: sound, HUD, balance and agent-owned campaign/device QA

<!-- note:begin t-020 -->
2026-10-22 PT: held behind the Gen-2 upgrade (m9; GEN2-STANDARD.md). Balancing and timing the Gen-1 six-stage loop would be spent on a structure Silas has asked to replace; this agent QA runs on the Gen-2 Bell Road once t-160 lands.
Replace placeholder sounds with authored ambience/combat/music; playtest boss tells, attack cooldown, save/resume and secrets, verify DPR/pixel/HD, phone/tablet/desktop and keyboard/gamepad/touch. Verify authored progression and pacing with reproducible agent-run campaign tests; target >=60 minutes for a first successful clear without artificial waiting. Actual unfamiliar-player timings are a nonblocking post-roadmap human playtest observation. [...]
[Earlier history (1,921 chars) archived verbatim to projects/kr-arcade/T020-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
2026-10-11 later: River Croc, the abbey rescue, Storm Crow lightning and THE CLIFF ROAD shipped (kind_robots#3496, #3497); the campaign is 18 acts and 21 relics. Remaining here: agent-owned device/input and campaign QA. Human timed playtesting follows the master issue handoff.

KR worker/kr-arcade-t020-key-pilot-5d0e93 at a3c27b94d10831f619a457e952e1a70aa42f7a99 adds an input-only hotel staircase route to the existing pilot, mirrored-direction jump prediction for retreat without position writes, and reports collected relic IDs in timing output. Addresses t-020 agent-owned campaign QA after the t-161 geometry fix moved the stall to the locked exit. Fresh CI required; no clear or pacing acceptance claimed. Partial scope.

KR #7123 merged 0d9344c21fb620f6018cfcac5a89879241d30eab; exact head 73bd327336cc895c87ff6ab1acbe3e93e97a3bcd passed 17 checks. Campaign job 149697172314 independently clears 15/24 and continuous clears hotel with actual key in 59.37 active seconds. Continuous stalls Marshal after 945 deaths; pacing target not witnessed. Remaining boss pilot, agent QA, audio; no physical-device or deployment claim.

KR worker/kr-arcade-t020-marshal-9bc71e at 7a32fb39e394e88ceb59d5e2508f7f0478b70bd7 gives acquired katana a dedicated normal-input Marshal spacing policy using actual iai crescent reach, retreat before guard expires and early low-lane aim dodge. Adds direct engine input-policy assertions and bounded per-death diagnostics to the real campaign witness. No damage, health, timing, progression or invulnerability changes; fresh CI required, no campaign clear or pacing acceptance claimed. Previous normal run 149809989637 reached s1a4 with katana, best HP17, 19 deaths, 15/24 independent clears. Partial scope.

kind_robots#7162 merged at 11:54 UTC (squash 0cd6107) after latest-head checks completed green: Ghost Trail normal-input pilot uses the katana crescent reach, retreats after the stroke and reads the Marshal low-lane tell earlier, with input-policy assertions and bounded campaign death diagnostics; no damage, health or progression changes. Partial t-020 scope: full campaign clear, pacing acceptance and remaining device QA remain.

2026-12-11 PT (Silas-directed close-out session): DONE. KR #7162 merged 0cd61079 (Marshal iai policy + death diagnostics) and KR #7169 merged 0349ffff (all 19 latest-head checks green): the normal-mode pilot (ordinary input frames only) clears all 24 acts independently and the continuous campaign reaches won in 2656.6 active s (~44.3 min, 38 deaths), confirmed in CI job campaign on ff4361dd. Every earlier stall was a pilot limitation, not a level defect. Real defect fixed: fire taps bypassed weapon cooldown (katana guard re-armed every 6 ticks, Zuzu unhittable); taps now buffer up to 6 ticks, regression test. Audio: finale and ending play their authored loops (ownScore in soundtrackMixer), new code-synthesized ambience bed per world (ghostTrail/ambience.ts), recorded level/level-2/boss tracks already verified. Device/rotation/keyboard covered by t-164 (KR #7121). targetWitnessed stays false only on the 3600 s floor because the pilot is near-optimal; per this task's note, first-time-player pacing is a nonblocking human playtest observation. Ambience levels unheard by ear.
<!-- note:end t-020 -->

## t-164 — Cross-game responsive resolution, render-budget and character-readability contract (issue #4062)

<!-- note:begin t-164 -->
Silas-directed 2026-10-23. Begin with shared Arcade display fit and backing-pixel budget, actual height/width responsive bounds and regression tests at phone landscape/portrait, tablet and desktop DPRs. Follow with genre-specific camera and sprite legibility improvements for Save the Plumber, Rainbow Princess, Ghost Trail, Zuzu Showdown, classic cabinets and Memory Dungeon, without changing deterministic gameplay or forcing square memory boards into 16:9. Full acceptance and per-game follow-up specification: kind_robots issue #4062.

First implementation slice staged in worker/kr-arcade-t164-display-fit-p8g6: shared height-aware screen fit and explicit HD/mobile backing pixel budgets, exercised by Zuzu Showdown's display contract tests. Remaining game-by-game visual QA and animation/content standards tracked under kind_robots#4062.

PR kind_robots#4065 merged 2026-10-23 PT, completing only the initial display-fit slice. Reopen for Silas's requested completion of issue #4062; remaining rendered-device, legibility, FPS, input and cross-game audits must be verified before closing.

Browser DPR 1/2/3 cabinet viewport matrix, dedicated CI screenshot artifacts, and four-budget display contract staged in worker/kr-arcade-4062-viewport-matrix-a71b. This is another engineering slice, not complete acceptance of issue #4062.

PR silasfelinus/kind_robots#4138 merged as b5e9063d795494d86f086612e49e69a6908e9032 after all 14 checks completed successfully on its final merged branch; viewport tests 21/21 passed and 21 screenshot artifacts uploaded. Source issue #4062 deliberately remains open. Remaining required work: improve small-phone sprite/ship readability, audit camera/telegraph/controls on every game, test Showdown and Memory Dungeon with real browser/zoom, profile active render p50/p95 performance and quality fallbacks, and complete agent-owned device and accessibility acceptance; human playtest feedback follows the finite roadmap. Requeue t-164 rather than marking it done.

2026-11-15 PT: Brick Bloom mobile touch-control slice committed on worker/kr-arcade-t-164-brick-bloom-touch-bb61ae (376a93a). Swipe/drag paddle input, no gameplay D-pad or permanent A/B cluster, contextual action buttons, mobile browser viewport test. This is one slice of the broader t-164 cross-game audit; requeue after safe PR merge.

Brick Bloom mobile touch UI slice merged 2026-11-15 in silasfelinus/kind_robots#5215 (squash 5dfd29aebe0823c30019c15f027dd88bfab6e5fb). Paddle now accepts captured touch drag/swipe; persistent D-pad and A/B controls are suppressed during normal gameplay, while contextual Launch/Skip/Curl and full Potting Bench menus remain accessible. The real cabinet Chromium viewport matrix covered 390x844 at DPR 1,2,3 and passed; screenshot artifact 14161727709 visually shows a clear paddle area. On the final PR head, all 15 substantive GitHub checks completed successfully; only optional Push Prettier autofix was skipped after autoformat. Requeue this non-recurring cross-game t-164 for remaining camera, readability, and other-game device audits. Keep kind_robots issue #4062 open; no production deployment was attempted.

2026-11-15 PT: Brick Bloom follow-up touch ergonomics committed as f5f882c on worker/kr-arcade-t-164-paddle-slide-lane-a73c09. Adds dedicated full-width finger lane beneath the playable canvas with portrait/landscape sizing, keeps canvas drag available, and extends real Chromium viewport matrix to phone/tablet/landscape with lane geometry and paddle-direction checks. Requeue broader kr-arcade/t-164 viewport audit after safe PR merge.

Brick Bloom thumb-slide lane follow-up merged 2026-11-15 PT as silasfelinus/kind_robots#5220 (squash c4f0a1948b95473f6dd3f7a0c48a5cd1d50fc835). The game now reserves a full-width, generously tall finger strip below the scaled playfield, maintains canvas dragging, and adjusts strip size for landscape. Real Chromium browser test exercised 390x844, 768x1024, 1024x1366 and 844x390 at DPR 1/2/3, verified unobstructed layout and paddle travel; screenshot artifact 14163208317 visually inspected. All 15 substantive PR checks green; optional Prettier autofix skipped. No deployment attempted. Keep broader cross-game issue #4062 open and return t-164 to ready for remaining viewport/readability/QA work.

2026-11-22 PT: implementation slice on worker/kr-arcade-t-164-adaptive-render-k7m2: HD Arcade canvas now samples actual render cost and adjusts backing-store budget in measured windows; Pixel mode and deterministic simulation unchanged. Added regression tests for slow frames, recovery, spike rejection and backing-size safety. The cross-game viewport/legibility issue #4062 remains open for browser QA.

Reviewer (scheduled, 2026-11-23 PT): #5623 conflicted with main on package.json
test:arcade-engine. It is rescued as kind_robots#5668 with the same four files: main's
test list plus the adaptive-budget test, which passes locally. #5623 closes as
superseded once #5668 merges green.

Reviewer (scheduled, 2026-11-23 PT): kind_robots#5668 merged on all-green CI (925afff6)
and #5623 is closed. The adaptive HD render budget is on main. Cross-game viewport and
readability QA (issue #4062) remains, so t-164 goes back to ready.

Responsive display safety slice: reject invalid resize measurements before they reach the canvas backing store; regression matrix covers zero, negative and nonfinite viewport inputs. Broader issue #4062 remains open.

2026-11-26 PT, Silas-directed finite-roadmap clearing: verified
https://github.com/silasfelinus/kind_robots/pull/5672 merged as partial scope. Cross-
game readability, viewport, input and measured performance acceptance remain. Returned
to ready; no human approval or deployment inferred.

Partial t-164 slice: Spectrum's clear-stage area cutoff reproduces a floating control overlay at 810x1016 with safe-area insets. Implemented strict clear-stage opt-in, packed portrait system chips, a themed control deck, and planner/browser resize regression coverage in kind_robots commit 7ab5225b827c61c14a584d52010de8ea33a3bdc1. Requeue t-164 after green merge; no deployment or full cross-game acceptance inferred.

Verified kind_robots#6155 merged at 6a26236a; all substantive final-head checks passed, including cabinet Chromium 141333785663, viewport 141333749115 and TypeScript 141333718370. Spectrum tablet overlap slice delivered; remaining cross-game visual and performance scope remains open under issue #4062. No deployed visual claim.

Partial help-card legibility slice on worker/kr-arcade-t164-help-8bf2. Fixed register text overflow in Spectrum, Ribbon Riders, Brick Bloom and Lantern Swarm, and vertical crowding in Rover Ramble. The arcade-engine contract passed after fixing all five. Cross-game visual, input and performance acceptance remains under kind_robots#4062.

Kind Robots #6376 merged at 9493106025a32479bf6e69c5e8b78e8803409def. All 16 substantive final-head checks passed and the autofix check skipped. The five cabinet help cards and Spectrum mastery hints fit at phone, tablet and desktop widths. Broader game legibility, input and performance acceptance remains under kind_robots#4062.

Partial device readability slice on worker/kr-arcade-t164-clearstage-5d3a. Rain Catcher and Hedgehog Crossing use the existing clear-stage touch layout so system, direction and face controls do not cover the game display. Fifteen real-cabinet Chromium configurations passed across portrait, compact landscape, tablet and DPR 1/2/3. Larger cross-game acceptance remains under kind_robots#4062. Return to ready after a green merge.

Kind Robots #6379 merged at e5659709811fbc3692f70b3dd3539706f6db680c. All 17 substantive final-head checks passed; optional autofix skipped. Rain Catcher and Hedgehog Crossing touch controls now sit off the playfield. The 51-case viewport matrix and the updated floating-control regression passed. Issue #4062 remains open.

KR worker/kr-arcade-t164-matrix-6c7a at f5d72ae04904674186f23fcf3027face6669f456 extends actual cabinet Chromium viewport matrix with active Rainbow render-call and frame-cadence p50/p95 measurements (120+ samples each), backing-pixel floor/cap and advancing simulation assertions across compact phone DPR1, four-seat tablet DPR2 and desktop DPR3. Headless measurements are not physical-device FPS certification. Fresh CI required; broader game-by-game readability, device/input and remaining visual acceptance remain.

KR #7051 merged a065485ef0887dfa962e9a257ec4959cf8dfa640. Exact head ccf1c77d310e45702675b394e2dc1d6a7a933844 passed 14 substantive checks; optional autofix skipped. Chromium job 148968752670 passed 60 cabinet configurations and measured 120 frame intervals for each Rainbow profile: phone solo p50/p95 16.7/16.8 ms and 129600 pixels; tablet four seats 16.7/16.8 ms and 2073600 pixels; desktop DPR3 16.7/33.4 ms and 3240000 pixels. Draw-call p95 0.5/0.7/0.5 ms. No physical-device FPS certification. Remaining cross-game visual/readability and device/input acceptance; keep #4062 open.

KR worker/kr-arcade-t164-rotation-91be7c2a at c53fa6372c18584466569eb559f639c1552f2ba1 adds actual active Rainbow run portrait-to-landscape-to-portrait browser regression at DPR 1/2/3. Checks unchanged engine instance, advancing simulation, visible controls, backing budget and hostile shot size; saves rotation screenshots. Connector static review only; CI required. Partial t-164 scope, return ready after green merge.

KR #7091 merged bee2467b4f8e0cf8a0256096d5261a4cd438fdeb. Verified exact head c53fa6372c18584466569eb559f639c1552f2ba1: 14 substantive checks passed, optional autofix skipped. Real cabinet viewport job 149508081206 passed live Rainbow rotation at DPR 1/2/3. Remaining cross-game QA; no deployment or human-device acceptance claimed.

KR worker/kr-arcade-t164-ghost-6c18f4 at 8f31acd60939f21483b4e7f6d7b03d008839fc35 enters the actual first Ghost Trail level through the map, dismisses its title card normally, verifies same live engine and advancing simulation across portrait-landscape-portrait at DPR 1/2/3, stage/control bounds and backing cap, real keyboard movement after each rotation and screenshot capture. JavaScript helper parsed; real browser CI required. Partial t-164 scope.

KR #7121 merged f8da2f46bd9bef0f58ed6ed7b23db955ce20ba6b; exact head 8f31acd60939f21483b4e7f6d7b03d008839fc35 passed 15 checks including Chromium cabinet-viewport job 149651288872. Real live Ghost Trail rotation and keyboard movement at DPR 1/2/3 delivered. Remaining cross-game/device acceptance; no physical device or deployment claimed.

KR worker/kr-arcade-t164-final-matrix-a7c2de at f381463224ddfe9620c33cc7e94cf579a7803c2f adds real standalone Showdown stage to browser fixture, normal title/select/VS/fight input, portrait-landscape-narrow-tablet viewport and pause/resume tests at DPR1/2/3, responsive touch-pad/button dimensions, screenshots and backing cap. Scoped four-file diff reviewed. Fresh real Chromium CI required. Existing 60 cabinet and showcase cold-open matrix retained. Memory Dungeon square grid remains separate acceptance; no physical device or literal browser zoom claim.

KR #7148 merged a600567d6f8482f3e5ef51890e94c2e788571882; exact head abaee395a2903a4f0fb65600e881a76e21fd7120 passed 17 checks with optional autofix skipped, including cabinet viewport job 149866823760. Showdown actual fight rotation covered. Remaining Memory Dungeon square-grid acceptance and any uncovered device/zoom criteria; no physical-device claim. Partial scope, return ready.

KR worker/kr-arcade-t164-square-f8a2e4 at 6b190e00445272853348f70d5dd2f25312677106 makes warm/night Hoshimori eight-by-eight maps square with a bounded pan viewport and minimum 44px cells. Extends actual-stage browser fixture across eight phone/tablet/desktop profiles with DPR1/2/3, final-cell reachability, no document overflow, keyboard progress and screenshots. Scoped four-file change, fresh browser CI required. Briar, independent match-grid and literal browser zoom acceptance not claimed; partial scope unless additional evidence satisfies them.

Reviewer merged kind_robots#7157 (Memory Dungeon square, touch-sized Hoshimori warm/night 8x8 maps) as c9eee641f3b0fdb2518c9eeb4e06066dc1bcf91f from exact head f087fd4bd5adaab3325c25aea583a6c9b9864c2e; all 16 latest-head checks completed (15 success, Prettier autofix skipped). Partial t-164: Briar maps, the independent match-grid and literal browser-zoom acceptance remain, so the task returns to ready. Production and physical-device layout unverified.

2026-12-11 PT: DONE. KR #7167 merged b748b6a6 (all checks green incl. 133 Briar map/grid browser cases in CI): Briar Camp, Dark Briar and Briar Collision 8x8 maps square with >=44 px cells and bounded pan; Dark Briar reveal, vault and combat grids size independently; named 200%-zoom cases (CSS-layout zoom emulated as halved viewport at doubled DPR) for Rainbow, Ghost Trail, Save the Plumber and Memory Dungeon; in-browser adaptive-quality check (backing store 3,240,000 -> 2,073,600 px with gameplay state unchanged); docs/arcade-display-contract.md updated. #4062 criteria 1, 2, 4, 5 covered by merged tests; criterion 3 (silhouette/contrast/telegraph lead time) and physical devices are human playtest observations, not agent tasks (owner direction 2026-12-10). Noted for playtest: combat board's fifth weapon needs a scroll at 720x450 zoom; Ghost Trail 4:3 stage ~250 CSS px at zoom; Save the Plumber in-level heroine camera check belongs to the save-the-plumber roadmap.
<!-- note:end t-164 -->

## t-192 — Painted gameplay art for the 31 code-drawn cabinets: backdrops, player, foes and pickups through the shared painted-art layer

<!-- note:begin t-192 -->
Silas, 2026-12-11 PT, in session, after the readiness audit found 32 of 33 cabinets draw gameplay entirely in code: "yes actually on doing art, it'll only take 30 -60 minutes to generate". Extends his 2026-11-25 PT direction (t-191) that painted art replace every canvas-drawn slot. Scope: every catalog cabinet except Superkate's Spectrum (already painted) and Zuzu: Ghost Trail (t-162). Per cabinet, 1-3 playfield backdrops plus player, main foes/obstacles and key pickups on white ground keyed by utils/arcade/paintedArt.ts, drawn through drawPainted with the existing code-drawn art as fallback; presentation only, no gameplay, hitbox, timing or RNG change. Ledgers: projects/kr-arcade/art/CABINET-PAINTED-{A,B,C,D}.yaml. Done when renders are delivered, reviewed, wired, and each cabinet is screenshot-checked in play at phone and desktop widths.

2026-12-11 PT status: all 252 requests submitted by hand (consume_art_requests_to_media.py --live --submit-only; never re-submit) and by 15:00Z every ArtJob was DONE. Groups B and D (128) are delivered at /images/arcade/<cabinet>/<name>.webp (GET 200; HEAD returns 404 there, always use GET). Groups A and C (124) were DONE but still 404 at the arcade path: check whether media offload lagged or stalled (ArtImage imagePath null -> inline-image file route per reference notes) before re-delivering. KR draft PR #7171 (branch claude/modest-faraday-3ybxfg) holds all wiring for 31 cabinets via utils/arcade/paintedArt.ts drawPainted with code-drawn fallback, plus per-group manifest tests pinned to these ledgers; presentation only. Group D reviewed 29 renders (battery-maze, brick-bloom, burrow-buddy, part of gloom-invaders), none rejected. Remaining: rebase #7171 on main; fold paintedPixelSprite.ts and paintedSpriteBox.ts into paintedArt.ts with opaque-bounds trimming; download and review every render (reject text, wrong subject, non-white sprite ground); screenshot each cabinet in play at 390x844 and 1440x900 (serve /images locally from downloaded files) and tune framing; merge when green; then mark done and close m13.

2026-12-11 PT connector checkpoint: KR #7171 remains draft. Commits 72126eec0, f6d6a641 and fd43b6ad consolidate paintedPixelSprite.ts and paintedSpriteBox.ts into paintedArt.ts, remove the old modules, migrate all A/B callsites and remove fixed growth padding (preserve health-dependent scale). CI queued/in progress at fd43b6ad; no merge. Main was already an ancestor at inspection. GET attempts to kindrobots.org and media.acrocatranch.com failed DNS (HTTP 000) in this sandbox, not evidence of a production 404. No duplicate submission or re-delivery. A/C offload diagnosis, actual render review and phone/desktop in-play screenshots remain required.

2026-12-12 PT: ROOT CAUSE of the A/B/C 404s found. All 252 ArtJobs are DONE and every
file is at its /images/arcade path, but groups A, B and C (191 ArtImages) were saved
isPublic false, as their ledgers say (is_public: false). The /images route gates by
ArtImage and answers 404 to signed-out players, so guests get the code-drawn fallback.
Group D was saved public and serves. All 252 renders were downloaded (A/B/C with the KR
token) and reviewed on contact sheets: 251 approved, 1 rejected (sink-suds pest-sponge
reads as a famous cartoon sponge; that pest keeps its code-drawn sprite; KR #7171 commit
730eb9d6 drops it). Record: art/CABINET-PAINTED-REVIEW.yaml with every ArtImage id. All
31 cabinets were played through the real cabinet fixture in headless Chromium with the
renders served locally, at 390x844 and 1440x900: painted art draws in play with no page
errors and no framing faults (Kind Pinball opens on its 3D table, so its painted 2D
table was not exercised). KR #7171 marked ready; every latest-head check at 730eb9d6
green. Remaining: merge #7171 (an auto-mode merge was refused pending owner approval)
and set isPublic true on the 190 approved A/B/C ArtImages (PATCH /api/art/image/{id};
ids in CABINET-PAINTED-REVIEW.yaml with public: false; the production write is waiting
on owner approval). Then mark A/B/C rows done, close t-192 and m13.

2026-12-12 PT DONE: KR #7171 merged as 42ee4bc5 after all latest-head checks passed.
With Silas's approval in session, the 190 approved group A/B/C ArtImages were set
isPublic true, and an unauthenticated GET confirmed all 190 at /images/arcade/... (0
failures). All 251 approved renders are now live to guests; the rejected sink-suds pest-
sponge stays private and its pest stays code-drawn. A/B/C ledger rows are marked done.
m13 closed.
<!-- note:end t-192 -->

## t-162 — Ghost Trail Gen-2 animation: Zuzu and enemy pose-to-pose WAN atlases

<!-- note:begin t-162 -->
Replace the code-drawn Zuzu with a painted, many-frame atlas (CAMPAIGN-BLUEPRINT.md action list: idle 6, walk 8, jump 3, fall 2, attack 5, throw 4, crouch 2, hit 4, poncho-loss 6, death 8) using white-ground key poses plus WAN first/last-frame clips (GEN2-STANDARD.md section 6; the zuzu-pinball T019 croc recipe). Canon guardrails: koala, stern, kasa, rust poncho with orange zigzag, katana hilt over the RIGHT shoulder; never mirror a frame that flips the katana.

KR worker/kr-arcade-t162-atlas-5e1b94 at d92da068a3f51a93d3be654f0105e366b91fb5c5 adds reviewed-atlas playback with exact facing and poncho state matching, frame counts, foot pivot, dimension validation, procedural fallback, and tests. The manifest intentionally has no unreviewed assets; 36 hero poses and eight enemy design images are DONE in round 2 but lack review and delivered clips. Actual WAN animations, enemy atlas integration and verified delivery remain. No token available for private ArtImage review. CI required; partial scope.

KR #7106 merged 6f0626e4734f261218b6c0875c2e013a457b7a51. Exact head 74aee385e8402c2a961c226a945b149508b92463 passed 21 checks. Playback infrastructure merged; reviewed delivered WAN hero and enemy atlases still required.

Conductor worker/kr-arcade-t162-left-poses-2f901b at a8f5e8b1d15b3117739691f8d90f3766f9c2168b adds a 36-cell auto-submit Kontext ledger for all missing left-facing Zuzu poses, two unique seeds per action, same locked source 242395, correct anatomical right shoulder on far side, no mirroring. Original DONE right-facing ledger untouched. Render/review receipts and WAN atlas integration remain; no generated clips or completed asset claim.

Conductor #8682 merged 1f331205cbf252e16be18614afe14d13962c4b9b; exact head 14b181b8fbbd1fcb08c6b62518a00ac270b034a6 passed all 17 checks including authoritative art prompt preflight. 36 left-facing pose requests are in main; actual render receipts, review and WAN atlas delivery remain. Partial scope, return ready.

2026-12-11 PT: Conductor #8697 merged b7a41cf2: review of all 77 delivered key/enemy images (projects/kr-arcade/art/GHOST-TRAIL-GEN2-REVIEW.yaml: hero 34 approved/35 rejected, enemies 4/4; every cut key drew two swords; Kontext ignored requested facing on ~half the cells, so pairs are same-facing as rendered, never mirrored; katana hilt rises behind the back on the side away from the face, as locked profile 242193), GHOST-TRAIL-GEN2-CLIPS-1.yaml (26 WAN 2.2 A14B first/last-frame clips, auto_submit) and GHOST-TRAIL-GEN2-KEYS-3.yaml (32 Kontext gap-fill keys incl. single-katana cut). These are lanes/subjects ledgers: renders land at /images/generated/..., fetch by ArtImage id. Remaining: confirm the sweep submitted both ledgers, review every clip frame, matte white, align foot pivots, pack one atlas per facing/poncho/action and register in VERIFIED_HERO_ATLASES (heroArt.ts; ZuzuPose lacks crouch/hit/poncho-loss/death, needs a small contract extension), wire enemy atlases via foeArt.ts, then author CLIPS-2 from KEYS-3 (cut both facings, right crouch/hit/poncho-loss/exposed walk, enemy tell/attack). Do not wire static keys as repeated frames. Silas 2026-12-11 PT: table the Arcade close until this animation exists.

KR worker/kr-arcade-t162-pose-contract-98c4f7e2 at d2a30d176a66129924410a867ed73ac17ca77741 extends ZuzuPose and the minimum-frame atlas contract for crouch, hit, poncho-loss and death, with clamped one-shot progress and exact-facing/poncho tests. Partial scope: no unreviewed atlas registration. Auto Art Generate run 48778816528 confirmed submission of 26 WAN ArtJobs 82546–82571 and 32 Kontext ArtJobs 82572–82603; scheduled run 48805045179 still reported all pending at 14:51Z. Latest committed ledgers have no ArtImage IDs. Sandbox cannot resolve the media host, KR_API_TOKEN absent; no resubmissions. Actual clip review, packing, enemy atlas wiring, CLIPS-2 and runtime transition integration still required.

Kind Robots #7173 merged as 75bb859a3d9cd38d60409d85691b91348e671a9a after all 12 latest-head workflows passed. The one-shot hero atlas pose contract is in main. Reviewed art delivery and atlas registration remain. Partial t-162.

2026-12-12 PT: all 58 CLIPS-1/KEYS-3 ArtJobs are DONE. Every clip frame and key was
reviewed (art/GHOST-TRAIL-GEN2-REVIEW.yaml clips_1_review, keys_3_review). KR #7206
(branch claude/dreamy-euler-o9c6xy, head 3bbf272a) registers the first ten
VERIFIED_HERO_ATLASES: poncho-on idle 6, walk 8, jump 3 and fall 2 (airborne-only
frames), ground throw 4. Each facing comes from its own clip, never mirrored. White
ground and shadow are keyed out, cells are 160x144 with the foot pivot at (80, 138), and
scale 0.25 gives the 30 px hero. Idle runs at tick/10 and jump/fall at tick/8. A new
test checks every registered file. Seen in play in Chromium at 390x844 and 1440x900, on-
model. Still code-drawn: cut (all 8 KEYS-3 cut keys drew a second sword or an empty
paw), airborne throw, crouch/hit/poncho-loss/death (not drawn at runtime yet), and every
poncho-off action. art/GHOST-TRAIL-GEN2-CLIPS-2.yaml (auto_submit, 7 WAN clips,
preflight clean) targets right exposed walk, exposed jump/fall and throw in both
facings, and a single-katana cut retry. Next: merge #7206 when green; once CLIPS-2
renders, review, pack the poncho-off atlases (add a poncho argument to hero()) and cut;
then wire enemy atlases via foeArt.ts from the approved foe loops and keys.

2026-12-12 PT: CLIPS-2 reviewed (GHOST-TRAIL-GEN2-REVIEW.yaml clips_2_review): 5
approved, both cuts rejected (blade drawn while a second hilt stays on his back). KR
#7223 registers the ten poncho-off atlases (idle, walk, jump, fall, throw, both
facings), so all movement art for both costumes is painted. Cut stays code-drawn. Next:
GHOST-TRAIL-GEN2-KEYS-4 removes the sword from the four clean idle keys, KEYS-5 poses
cut ready/slash from the approved sword-free keys, then CLIPS-3 animates the cut.
Crouch/hit/poncho-loss/death are not used at runtime.

2026-12-13 PT: KEYS-4 reviewed (keys_4_review): all 8 'unarmed' edits clean, all 8
'empty-sheath' edits failed. KEYS-5 poses cut ready/slash (one katana, in the paws,
nothing on his back) from unarmed idles 289206, 289210, 289214, 289218. KR #7223 merged
e0dbcd8e: poncho-off movement atlases live. Next: review KEYS-5, then CLIPS-3.

2026-12-13 PT: KEYS-5 reviewed (keys_5_review): 9 approved, clean single-blade ready
keys for left (289259), right exposed (289263) and left exposed (289267); every right-
poncho cell drew a second sword or guard. CLIPS-3 animates the cut for those three
(first and last frame = the ready key). KEYS-6 retries right-poncho ready keys one-
handed from unarmed 289206. Then pack and register the four cut atlases.

2026-12-13 PT: CLIPS-3 reviewed (clips_3_review). KR #7266 merged c915b86c: poncho-off
katana cut atlases live for both facings (289283 right, 289291 left), one blade every
frame. Left-poncho cut 289281 is packed and waits for its right pair (the atlas test
requires both facings). KEYS-6 reviewed (keys_6_review): 289303 approved. CLIPS-4
animates the right-poncho cut from it; then ship the poncho-on pair and close t-162.

2026-12-13 PT: CLIPS-4 reviewed (clips_4_review): 289311 approved. KR #7281 merged
bc91141e: poncho-on katana cut atlases live, so Zuzu's painted hero set is complete
for both costumes and facings (idle, walk, jump, fall, throw, cut; crouch/hit/poncho-
loss/death are not drawn at runtime). t-162 stays open for its enemy half: no foe
atlas is wired yet (foeArt.ts is all code-drawn). Enemy scope, from foes.ts phases of
the four Gen-2 designs: ghost float (rise/walk/sink), coyote prowl (walk), crow flight
(walk), gunslinger walk, aim tell and fire/rest. CLIPS-1 already has approved ghost
float 289180 and coyote prowl 289145 (both packed). GHOST-TRAIL-GEN2-FOE-CLIPS-1 makes
the crow flight loop and gunslinger walk loop. The gunslinger's approved aim loop
289181 and fire key hold the gun at shoulder height (~30 px) while foes.ts fires at
chest height (y-14) from a hip-draw tell, so GHOST-TRAIL-GEN2-FOE-KEYS-1 makes hip-draw
keys; a FOE-CLIPS-2 round then animates his hip aim loop and shot. Then: review, pack
per foe phase, add a foe atlas path in foeArt.ts with the code-drawn foe as fallback
(mirroring allowed for foes; muzzle tell glint re-anchored to the painted gun; the
painted crow carries the existing bundle bake), verify in play, close t-162. The ten
campaign-roster foes have no Gen-2 designs and stay code-drawn (not in t-162).

2026-12-14 PT: DONE. Enemy half delivered. FOE-CLIPS-1 crow flight loop 289484 approved;
KR #7303 merged b7364cca (crow-fly atlas, centre pivot, bundle hung from the painted
talons). Gunslinger walk 289495 and all four FOE-KEYS-1 hip-draw keys rejected
(foe_clips_1_review, foe_keys_1_review: Kontext kept the gun at chest/shoulder height),
so FOE-CLIPS-2 re-rolled the walk and FOE-CLIPS-3 animated the hip aim and shot from
the approved walk keys, which already hold the gun at the hip. Approved walk 289523,
aim 289525, shot 289539 (foe_clips_2_review, foe_clips_3_review). KR #7320 merged
59d8c4f6: slinger-walk/aim/fire on one cell and pivot, muzzle tell on the painted barrel
at the bullet's spawn height, shot over the 24-tick smoke beat; verified in Chromium at
390 and 1440. All four Gen-2 foe designs and Zuzu's full hero set now draw painted
atlases with code art as fallback. m9 closes with it.
<!-- note:end t-162 -->

## t-193 — Create and display two distinct exterior side panels for every Kind Robots Arcade game

<!-- note:begin t-193 -->
Resubmitted by Silas (2026-12-22 PT). Every existing playable Kind Robots Arcade game gets two distinct original painted cabinet panels, one for the open left side and one for the open right side of the exterior cabinet container, outside the play screen. Start with Dune Digger Dash as the visual acceptance example, then cover the whole Arcade play catalog, including non-code-drawn cabinets, without reviving the game factory. Cross-check runtime cabinet slugs against games.yaml; keep an explicit coverage list so every playable game is accounted for. Respect existing visibility and preview access.
Check prior requests and usable deliveries before submitting destination-bound art jobs. Author a coordinated pair of different portrait compositions for each game, using its own characters, motifs and palette. Do not mirror, duplicate or split one illustration to stand in for a second image. Use original Kind Robots art with no logos or lettering baked in. Generic shell art, title-card crops, attract art, canvas backgrounds and sprites are not substitutes. Keep generated drafts private until approved for publication. Reuse existing valid per-game exterior assets if any.
Add shared optional exterior art slots to the playable cabinet, driven by per-game metadata, not just hall thumbnails. Keep canvas size, input, controls, scores and navigation intact. Show both sides on roomy desktops; use a compact treatment or hide decoration rather than squeezing the play canvas on phones/tablets or obscuring touch/fullscreen play. The narrow top and bottom exterior strips can be plain black: do not commission art for them or cover the marquee title, controls or playfield. Missing art falls back safely but does not count toward completion. Verify game-specific art is visible on the actual desktop Dune Digger Dash play route, compare with a second different game, check desktop and 390px mobile layouts, and verify two different assets (left and right) for every game before closing. t-192 is already complete; it delivered in-game artwork, not cabinet sides.

Partial implementation on worker/kr-arcade-t193-exterior-art-ebf8c1b4 at 0e07faa52a45dff0a44c8841b70d1439ab0c2cd1: exact 39-pair private art registry, admin-authorized read-only API, and native cabinet layout with separate left/right margins. Local Node verification passed all 78 ledger IDs and invalid slugs. Linked/preview surfaces and live image delivery remain unverified; return ready after merge rather than mark done.

Kind Robots PR #7857 merged (85a823d1160077619a343b44535d810bb62f1a5e); all four latest-head workflows completed successfully and branch removed. Separate authorized left/right cabinet art registry and native cabinet render are on main. Linked/preview surfaces, actual private image delivery and desktop/mobile rendered verification remain outstanding; return ready, not done.

Owner approved public cabinet model and finished panels only. Kind Robots branch worker/kr-arcade-t193-public-c47a at 0329319f4 adds a curated read-only endpoint for 78 non-mature finished panels; leaves Art Queue, game permissions, and raw originals unchanged. Exact panel allowlist test and scoped formatting passed. Live and linked routes remain to verify.

Completed the finite 39-cabinet exterior art rollout. Kind Robots #7857/#7861 and Holodeck #431 are merged; Holodeck release a2416b30 is verified on public and tailnet with room healthy and fast checks plus exact full browser regression https://github.com/silasfelinus/holodeck/actions/runs/51839481405 green. Audited 39 canonical entries and 78 distinct valid public WebP hashes on both Kind Robots and the live Holodeck proxy with sequential requests. On real guest Chromium, Dune Digger Dash and Kind Pinball each decoded two different side panels at 1440x900; the 390px Dune view hid decoration without squeezing the 344px play area. The public Holodeck arcade showed Dune's real shell and two panels, started the actual standalone game same-tab, and Back restored the cabinet position with no hosted guest session POST. Both linked games and labeled previews use the fixed catalog; no private assets or account access were published. All three Soundscape doors remained functional. Physical headset playtest is a separate handoff, not an asserted result.
<!-- note:end t-193 -->
