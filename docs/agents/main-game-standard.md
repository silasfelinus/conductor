# Main-game quality standard

Silas, 2026-11-11 PT, in session:

> Our games should all have a base standard of quality: a settings menu, save/load,
> achievements, some sort of scrapbook, multiple endings, in most cases, customizable
> characters (with exception for early zuzu gamebooks), and multiple hooks to get the user
> to keep replaying: unlockables, persistent save states, branching pathways, etc.
> Three achievements was the standard for arcade games, those are smaller scale. We want our
> main games to have 12 plus achievements. There's no reasonable limit, some games may have
> them tied to each ending, but let's not go overboard.

**Current direction (2026-11-26 PT):** fully develop the intended game before handing it to humans for playtesting. This is an agent-owned evidence standard, not another subjective approval gate. Publication and final human acceptance remain separate.

**Owner direction (2026-11-26 PT):** Completed generated art is presumed present for roadmap acceptance. Do not retain subjective human approval, manual art inspection or human playtesting as finite build tasks or graduation prerequisites, including older project-specific acceptance wording (e.g. Deepheart t-012 and t-016–018). Finish integration and agent-owned automated QA, then graduate; record unavailable manual art checks as handoff observations rather than requiring a human to perform them. Known concrete failures still require repair. Independent release/publication and security-sensitive approvals remain separate and unchanged.

**Owner direction (2026-11-27 PT):** Delivered implementation that meets the intended scope, passes code review and applicable automated checks, and has no known material defect is sufficient for finite roadmap acceptance. Do not keep tasks open merely because a current production deployment, physical device, signed-in session, audible playback, screenshot refresh, or manual art/URL inspection is unavailable. Record those observations as nonblocking playtest handoff notes; distinguish tests actually run from expected behavior. Do not invent a human approval or claim a live check passed. Missing functionality, pending mandatory renders, concrete defects and failing applicable checks remain actionable. This does not authorize deployment, publication, account mutation, or bypass of real safety gates.

## Which games

**Main games** are the full-length, story or campaign games:

- Slime City
- Ecotone: Weird Humboldt
- Zuzu Gamebook
- Zuzu: Shifting Lands
- Emperor of Dust
- Rainbow Bullet Hell Space Princess
- Save the Plumber
- Shifting Desks
- Memory Dungeon
- Terrors on Crystal Street
- The Ruler Is Hooked
- Cthulhuquarium
- Villain Tactics (`villain-tactics`), replacing retired Prom of Doom and Every Villain Tactics
- Space Couch (`game-of-captains`)
- MONSTRIQUE (`monstress-convention`)
- Deepheart (`deepheart`)
- Bespoke Abode (`bespoke-abode`; a decorating sandbox, so themed contests, the collection book and photo album stand in for story endings and branching)
- Checkmate & Chaos (working title, `checkmate-chaos`)
- Bhop Ring (`bhop-ring`)
- Finders Keepers (`finders-keepers`; played inside Holodeck, in a headset and on desktop)
- WizBattle (`wizbattle`; Slime City competitive mutation arena in Cube World, XR and flat)
- Alien Midwife (`alien-midwife`; VR and 2D puzzle comedy, one fifteen-minute delivery first)
- Alchemy Lab (`alchemy-lab`; 300-element discovery puzzle laboratory in browser and Holodeck; collection completion rather than campaign endings)
- Bog Witch (`bog-witch`; press-your-luck and drafting card game, flat and VR; its brief rules out a campaign, so story endings and branching don't apply)
- Kind Tarot (the public `tarot-studio` reader at `/play/tarot`; Silas, 2026-11-27 PT. The admin studio stays a non-game tool.)

A new full-length game joins this list when it's created. Paused or finished main games
(Zuzu's Lair, Zuzu Showdown) meet the standard if they're reopened.

**Arcade cabinets** (`kr-arcade`) and small toys keep the smaller arcade standard: three
achievements. They still need complete gameplay, generated art and icons, art-first single-screen presentation, front page, settings, sound/music, account progress and an appropriate collection/history. Full-length Arcade campaigns use 12+ achievements.

**Coming cross-project goal (Silas, 2026-11-27 PT):** a front-end group chat for people and an
earn-only gacha layer (daily rewards, a collectible card set of mixed rarity, unlockable card backs
and a scrapbook of collected cards and backs) will become a goal for all projects. Kind Tarot is the
test case. Its implementations are shared and project-agnostic: kind_robots
`utils/community/rooms.ts` + `components/community/kr-group-chat.vue` for chat rooms, and
`utils/collectibles/` + `components/collectibles/kr-collectible-board.vue` for collectible sets. A
project adopts them by registering a room or set; it does not fork them. The requirement is not yet
in force for other projects; don't open retrofit tasks until Silas confirms the test case.

**Universal account saves (Silas, 2026-12-08 PT):** Cross-device account saves are required for every playable game, including existing and new Arcade cabinets and small games. This supersedes the non-Arcade limitation below for saves only; quest and other main-game requirements are unchanged. For signed-in players, persist meaningful game-owned progress (campaign checkpoints and slots, earned unlocks, collections and persistent player settings where applicable) through an existing validated account-save route or the shared service. Guest/device saves remain an offline fallback; never leak one account's progress to another. Stateless score-only games retain their earned records and preferences rather than inventing campaigns. Verify save on device A, restore on device B, reload, offline/reconnect, conflict handling and reset isolation with automated tests. Existing projects use their existing save/standard/QA tasks where possible; add only a bounded task for a demonstrated uncovered gap. For Kind Arcade, t-163 owns the finite catalog-wide save audit and adoption; no recurring task or new cabinet scope.

**Shared save and quests (Silas, 2026-12-01 PT):** "I would like each game to share save load, and have
daily weekly and evergreen quests. Non-arcade games..." (the message ended there; read as: every main
game, not arcade cabinets, for quests; the 2026-12-08 directive extends saves to all games). Both are shared and project-agnostic, and a project adopts them by
registering, not forking:

- **Save and load:** kind_robots `utils/gameSaves/registry.ts` lists the storage keys that hold a
  game's progress; `stores/gameSaveStore.ts` keeps them in the signed-in player's account through
  `/api/game-saves/[game]` (the existing `ArcadeCabinetSave` table, no schema change) and
  `components/saves/kr-save-panel.vue` is the settings panel. When a device and the account hold
  different progress the player chooses; nothing is overwritten silently. Games that already keep an
  account save through their own route meet this without change.
- **Quests:** `utils/quests/registry.ts` holds one book per game with daily, weekly and evergreen
  quests; games report metrics through `stores/questStore.ts`; `components/quests/kr-quest-board.vue`
  is the board. Days and weeks reset at midnight Pacific, weeks on Monday. The reward is quest stars
  for now; what stars buy is Silas's open call.

Prom of Doom and Every Villain Tactics are the reference adoptions (kind_robots#6361). Slime City
already has all three quest tiers and an account save. Every other main game carries one adoption
task in its own roadmap, marked `playtest_iteration` so it never blocks a playtest handoff.

## Default new main-game roadmap contract (2026-12-04 PT)

Owner direction: these requirements are assumed for every new full-length Kind Robots game.
Include finite tasks and acceptance evidence from the first roadmap, even when a request
does not repeat them. This extends the earlier main-game standard; it is not a retrofit
order for completed, retired, or already-in-playtest games and does not apply wholesale
to small arcade cabinets or non-game tools.

- Asynchronous multiplayer with friend invites, CPU opponents where applicable, resumable
  sessions, turn notifications, privacy, server validation and rematches. For a genuinely
  solo-only design, record the explicit owner-approved exception rather than silently omit it.
- Art-first, single-screen title/launcher and main gameplay; original splash, cards, icons
  and other visuals; all promised modes reachable from the launcher; Play navigation,
  one Kind Robots Project record, optional dashboard icon toggle in persistent Settings.
- Owner/admin-only launcher link to a review surface for game content and artwork, with
  per-item comments, stable IDs, submit-and-continue, actionable deduplicated Conductor
  Todos and review status. Reuse the Slime City workflow; enforce authorization server-side.
- Tutorial mode, multiple selectable visual skins, original/rights-safe music and sound,
  accessible settings, 12+ achievements, daily/weekly/evergreen quests, collectible scrapbook,
  shared global account saves, cross-device resume and notifications.
- Use shared registries and services rather than project-specific forks. Story games use
  the existing Playbook Kit where appropriate. Reuse suitable generated art; no SVG art.
- Full original gameplay/content/art integration and adversarial automated QA for all modes,
  CPU, asynchronous matches, account isolation, and responsive layouts precede playtest/normal.
  No intermediate subjective signoff or prototype-only graduation. Publication/deployment
  and genuine human safety gates remain separate.

## The standard

1. **Title screen.** It offers New Game, Continue, Settings, Scrapbook and Achievements. The
   MONSTRIQUE console (kind_robots#4848) is the reference.
2. **Settings menu.** Reachable from the title screen and during play. At minimum:
   - music and sound volume
   - text size and reading speed
   - reduced motion and high contrast
   - reset progress, with a confirmation step

   Settings persist between visits.
3. **Save and load.**
   - Progress autosaves, and Continue picks up exactly where the player left off.
   - A page reload never loses progress.
   - Run-based games keep their unlocks permanently, separate from any single run.
   - Signed-in players get persistent global account-backed saves and unlocks across devices using the existing shared save service or verified equivalent. Local/guest storage is the offline fallback, not a substitute. Test reload, cross-device restore, account isolation and reset.
   - Saves are versioned, so updates never wipe them.
4. **Achievements: 12 or more.**
   - Each is a live Achievement record created through the site's achievements API, with a
     unique `triggerCode` prefixed by the game slug.
   - Each is awarded in game and shown with `components/achievements/game-achievement-strip.vue`.
   - Mix story, skill, discovery and completion achievements. Tying some to endings is fine,
     but don't overboard: usually 12–30.
   - Verify actual award, deduplication, persistence and displayed generated original badge/icon art. Use automated award/persistence tests; collect authorized live-account evidence when available, not as a closure gate. No automatic deployment.
5. **Scrapbook.** A persistent collection of what the player has found:
   - endings earned
   - characters met
   - art unlocked
   - a page for each finished run (choices, losses, outcome)

   Unfound entries show as locked silhouettes with an "X of N found" count. It survives new
   runs, rewinds and reloads.
6. **Multiple endings.** Several earned endings, each with its own text and **its own painted
   plate** queued through a conductor art ledger. One generic "THE END" doesn't count.
7. **Customizable characters**, in most cases. Choose or design the player character (name,
   look or portrait, and stats where the genre has them), and the story adapts to who the
   player is.
8. **Replay hooks: at least three.** Pick from:
   - unlockables that carry into the next run
   - persistent saves or new game plus
   - branching paths
   - seeded or randomized content
   - difficulty modes
   - collectibles
   - alternate starting characters

9. **Art-first single-screen console.** One composed primary screen, with substantial art and controls/choices immediately adjacent. No scroll-dependent primary gameplay, document-like pages, modal maze, placeholder skeleton or admin chrome. Test phone, tablet portrait/landscape, desktop and short-wide layouts. Internal accessible collection panes may scroll.
10. **Original generated artwork AND icons.** All player-facing illustrations, portraits, backgrounds, items, sprites, effects, cards, title/ending plates, collection art, achievement badges and thematic UI icons use original generated art. No SVG art or SVG icon sets, emoji stand-ins, stock substitutes, programmer-drawn placeholders or CSS shapes masquerading as illustrations. Functional layout, meters, focus outlines, hitboxes and semantic text remain functional UI. Reuse suitable original generated assets. Verify successful render receipts with concrete ArtImage IDs (or committed generated files), expected asset coverage and runtime bindings. Queued, running or failed jobs are not acceptance. Assume successful renders with concrete asset IDs are delivered unless there is affirmative evidence of a missing or broken asset; authenticated URL checks and visual curation are helpful when available, not blockers for finite roadmap closure. Preserve licensing, mature/privacy and security gates.
11. **Sound and music.** Original or approved rights-safe soundtrack, gameplay and UI cues, working volume/mute controls, looping/transitions, browser gesture unlock and persistent settings. Verify playback and controls with automated tests and review; collect audible observations on the accessible build when available. Existing completed Prom/Tactics audio is sufficient until human testing; do not reopen merely for subjective taste.
12. **Complete gameplay and adversarial testing.** All promised stages, enemies/bosses, encounters, routes, choices and endings are playable. Test from New Game through real conclusions, alternate/adverse decisions, losses, retry/reload, resource extremes, device input and accessibility. Record reproducible seeds, screenshots and defects. Fix critical/high failures and material art/UX gaps, rerun tests. A prototype, single vertical slice, green CI, metadata count or drained art queue is not full readiness.

## Card and gameplay art delivery verification

Owner direction (2026-12-08 PT, Space Couch missing-card regression): a populated art ID, a manifest count, or one successful sampled image does not establish complete delivery. For each playable art-bearing catalog entry, resolve its actual runtime source and verify that the image loads and decodes at its intended surface. Report missing manifest keys, failed requests, and undecodable images by stable card/asset ID. Cover every catalog entry, not just the randomized opening hand. Preserve access and maturity gates; repair delivery rather than bypassing them.

Fixture-based browser tests may verify layout and gameplay with clearly identified test images, but cannot establish actual delivered art. A delivery audit must use the real runtime manifest and raster bytes, without substituting fixture pixels or silently accepting absent image elements. For live-dependent assets, record the actual audit result separately from CI and never describe an unavailable check as passed. A demonstrated missing asset remains actionable until repaired and rechecked; do not close it on the basis of metadata alone. Apply this standard to existing game art regression work and future playtest handoffs; do not manufacture unrelated retrofit tasks.

## Character exceptions and decisions (Silas, 2026-11-11 PT)

- **Zuzu Gamebook keeps its fixed protagonist, Zuzu.** No character customization. Every other
  item in the standard still applies.
- **Zuzu: Shifting Lands gets a character creator with adjustable stats.** This is what sets it
  apart from the gamebook.
  - Playable characters include **Zuzu** and **Jeffery Mittens** (the young raccoon looter
    from Book One).
  - Encounters adapt to who is playing. For example, a player can't play a fennec sibling and
    then meet the siblings as strangers.

Any other exception to item 7 is Silas's call. Record it here when he makes one.

## How agents apply it

Audit each applicable row once against actual main/runtime evidence: Met, Partial or Missing, exact evidence, responsible existing task ID and next finite action. Keep the table in the existing audit/spec or linked acceptance document, not every task note. Use existing standard, art, build and QA tasks; add a finite task only for an uncovered requirement. Keep original art ledgers and auto-submit; never duplicate jobs.

Handoff requires all applicable rows verified, finite original build/art/content/QA resolved, no missing required render receipts or runtime bindings, or known critical/high defects, and inspectable automated run evidence. Include available device evidence; unavailable live or physical-device observations transfer to playtest. Then use the existing playtest/normal and master-issue procedure. Do not require a human verdict first. Do not deploy/publish automatically. Preserve explicit prior owner waivers; no new exceptions without owner approval. Do not automatically reopen projects already in playtest.

Optional machine-checked evidence: a roadmap may declare a top-level `game_standard:` block with `sidebar_entry` (tutorial sidebar registration path), `delivered_art` (delivered raster image URLs/paths, never SVG), `endings` (authored count, at least 1), `achievements` (at least 12; a documented owner exception goes in `achievements_exception`) and `save_store_key` (persisted progress key). When present, `scripts/playtest_readiness.py` validates it; gaps hold only that project's master-issue handoff and are reported by `validate_roadmaps.py` and `sync_playtest_master_issues.py` without failing the whole sync. Absent blocks keep today's task-state check.

## Active project acceptance ownership

Existing scopes to reconcile, not another task ledger. Live roadmaps own task state, dependencies and claims.

| Project | Existing completion scopes |
| --- | --- |
| Rainbow Bullet Hell Space Princess | t-044 standard, t-012 story/audio, t-022/030 art, t-013 full local co-op QA, t-042 reconciliation; t-014 verified handoff; release separate |
| Save the Plumber | t-028 standard, t-005 traversal, t-021–023 worlds, t-012/024–026 art/audio, t-027 Maker, t-013 QA; t-014 verified handoff; release separate |
| Kind Robots Arcade | Finite cabinet depth slices and existing display/audio/device tasks; 3 achievements per small cabinet; t-163 universal cabinet account saves and cross-device acceptance |
| Memory Dungeon | t-068 standard, t-025–028/047/077 maps/dungeons, t-075/076 art, t-079 opening, t-078 endings, t-080 delivery/device readiness, existing balance tests |
| Villain Tactics | t-068–t-093 unified build, 48 kits, art, admin, VS, Graduation Run, quests/saves; t-094 settings/audio; t-090 standard audit and full QA; t-095 mandatory playtest/normal handoff and issue #6389 closure. No human approval gate. |
| Terrors on Crystal Street | t-024 standard, t-004/005 art, t-016 Jess slice plus complete-game coverage, t-011 verified handoff; release separate |
| MONSTRIQUE | t-015 standard, t-003–010 story/rooms/art/endings, t-014 art, t-011 security, t-012 QA; t-013 verified handoff; release separate |
| Kind Tarot (`tarot-studio`) | Playable digital reader at /play/tarot (Silas, 2026-11-28 PT: print and giftshop are off this roadmap): t-011 reader, t-012 settings/sound/music, t-013 achievements (12), t-014 group chat, t-015 collectibles/daily rewards/backs/scrapbook, t-016 collectible art, t-019 reader personalities in three tones, t-004 deck art, t-018 full art interface, t-017 standard audit, t-009 acceptance QA; t-020 verified playtest handoff. The admin studio is the non-game production tool for t-004 |
| The Ruler Is Hooked | t-067 standard, t-047/057/058 art, t-048 fairness/economy, t-050/061 device QA, t-051 readiness; t-032 cancelled obsolete human gate |
| Playbook Kit | Shared infrastructure: t-003–007 adoptions, t-008/013 adapter, t-009/017 art, t-026 review. Provide standard through shared components, preserve engines/saves. No revived daily challenge |
| Rebel Button | Small game: t-001 brief, t-003/004 foundation, t-005 finale/full 100-press loop; 3 achievements, global progress, generated icons, front/settings, audio and discovery/history equivalent. t-002 soft gate |
| Deep Heart | t-012 delivery audit, t-016–018 bestiary/environments/relationships, t-013 adversarial/device QA, t-014 graduation. Recheck all standard rows against existing build tasks |

Non-game tools use equivalent full-workflow, generated visuals/icons, accessible art-led design, persistent account state, settings and adversarial functional QA. Don't invent RPG features, achievements or endings for an admin production tool.
