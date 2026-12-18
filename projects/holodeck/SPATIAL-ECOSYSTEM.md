# Kind Robots as a spatial world

Owner expansion, 2026-12-16 PT. Holodeck is the spatial manifestation of the
Kind Robots website: every active, authorized front-end experience should
have a meaningful physical destination or station. This is an additional
milestone in the existing project, not a new game, identity or runtime.

## Owner scope decision (Silas, 2026-12-18 PT): Slime City is the native VR game

"Slime City is the one we care about. All games should have a room. But
actually modified to play in vr: slime city only."

- Every active game still gets a themed room (or justified grouping) with the
  actual game playable on an in-room screen/table session (mode 1 below).
- Only Slime City is adapted for native VR play (modes 2 and 3): t-049 builds
  its card/lane adapter, t-052 its native gameplay. It is the priority game.
- Space Couch keeps its custom couch room and screen/table voyages (t-050) but
  is no longer the priority native pilot; its native gameplay (t-051) is
  cancelled. Native card/board/gesture adaptations described below for other
  games are out of scope; their walkable themed set dressing stays.
- Art Studio and Hybridizer are creative tools, not games, and keep their
  workbench scope (t-058/t-059).

This section supersedes conflicting priority or native-adaptation wording
elsewhere in this file.

## A world, not a sitemap made of doors

Use the current Kind Robots resolved navigation, active Project presentation
and route/permission policies as source of truth. The repo's
content/channels/{home,arcade,projects,admin} definitions and
stores/helpers/navigationAccess.ts / navigationRouteAccess.ts are discovery
inputs, not a substitute for current authorized resolution. Audit all live
user-facing surfaces, aliases and visibility by role; dynamic project routes
must be included. Each inventory row resolves to a unique room, shared room
with named station, native private utility/fallback, or explicit exclusion
with reason (retired, internal, redirect, unsafe to share). Do not resurrect
retired apps. A combined destination still has individual traceable entries.
No raw account, payment, wallet, admin, mature or personal screens in shared
rooms; sensitive actions remain private and require the source application's
normal confirmation. Never weaken ACL, maturity, privacy or authentication.
New/changed pages need coverage drift tests and a private authorized fallback.
Do not hard-code a second canonical sitemap in Conductor.

Suggested grouping (design defaults, not a claim every route is active):
- Nexus Port: Home, navigation, friends/social stations; private account alcove.
- Infinite Archive / Dream Studio: Dreams, art, resources, creation and galleries;
  reuse t-032 Endless Gallery and t-033 private Butterfly Gallery.
- Kind Arcade: real cabinet hall, attract art and actual existing games.
- Kind Tarot: a quiet reading room with deck table and private horoscope/chart.
- Game quarter: individual themed rooms for each active game, not a generic
  list of portals. Connected tabletop hall for casual gathering.
- Private command/workshop wing: authorized Admin and production tools;
  screens and receipts stay local to the authorized operator.

## Three compatible modes

1. Screen/table: a real, interactive existing game or page on a cabinet,
   room screen or themed table, with private flat-browser fallback. Use a
   supported first-party integration/companion surface and exact allowlisted
   origins/routes. Verify framing, CSP, browser/XR focus and input; if embedding
   is unsupported, open the actual authorized page through a safe companion
   rather than defeating security headers. A URL, static screenshot or portal
   alone is not completed immersive play.
2. Native table: readable 3D cards, decks, tokens, dice and boards with
   grab/inspect/select/place, seated reach, controller/touch/keyboard
   alternatives and optional reduced motion. A source-game adapter maps legal
   actions and sanitized state into the spatial view; never implement a second
   rules engine. Hidden cards/bids are per-player views on the server (not
   client-hidden shared objects). Shared effects contain public information only.
3. Embodied beats: animate authorized outcomes in the environment with
   original/rights-cleared art, props, characters and audio. Preserve source
   turn order, RNG, outcomes, saves, collections, economy, rewards, quests,
   achievements, multiplayer and mode boundaries. Skip/reduce animations;
   reconnect reconstructs from authoritative state, not by rerolling.
   No new rewards or duplicate mutations when effects replay. Do not invent
   network multiplayer where the source mode is local; an explicit authorized
   source-game capability/adapter is needed first.

Use stable game IDs and revisions; real character/catalog IDs are resolved
at runtime. Never forward bearer tokens to arbitrary pages or expose private
hands, saves or birth data to spectators. No second economy, arbitrary script
execution, credential injection, third-party assets without clearance, or
new public deployment. Keep 3D assets in the approved existing pipeline.

## Space Couch room (former priority destination; native play cancelled 2026-12-18)

Source verified: content/channels/arcade/game-of-captains.md and
utils/playbookKit/games/spaceCouch.ts. Route /play/game-of-captains, stable
identity game-of-captains. Classic Solo and six-round Expedition are separate
modes with separate saves. Current Expedition supports 2–4 couches, CPU or
local pass-and-play; prestige wins, discoveries break ties; private alien
clues, selectable captain/crew, encounters and one outfitting action.

Start with a proper red upholstered couch spaceship under its invisible
force bubble, starfield and a diegetic captain's console. First playable
slice: choose/resume an actual voyage, see source crew seats and meters,
select an eligible officer and a destination, resolve an encounter and an
outfit action, save/resume without divergence. Use companion controls until
the source permits authorized native actions. Then make the couch grow as
seats/modules are purchased, let crew avatars occupy real seats, put a
distress signal or planet in front of the couch, open a little holodeck door
for encounter tableaux, and stage alien discoveries as private-then-public
reveals only when the rules allow. A casino encounter is fictional in-game
currency only; do not connect real-world gambling or payment. Separate
Classic and Expedition, preserve private clues and turn boundaries. Use
seated stationary staging, moving stars instead of forced camera motion,
and optional comfort fades. Existing rules decide dice, fatigue, credits,
prestige and endings; visuals follow confirmed receipts. Prove a seeded
voyage/Expedition start-to-finish, not just a room demo.

## Other first-wave game rooms

| Experience / verified route | Themed room and native beats |
| --- | --- |
| Kind Arcade /play/arcade | Walkable retro cabinet hall, cabinet selection, live game controls and existing score submission. No duplicated leaderboard. |
| Kind Tarot /play/tarot | Shuffle/draw/place the actual deck and spreads, inspect upright/reversed art and meanings, preserve the daily draw and reversal settings. Private readings/chart by default; reflection, not factual predictions. Birth details remain in the browser as in source. |
| Slime City /play/slime-city | Neon five-alley gutter arena, private hands, card placement and animated clashes/evolutions from source outcomes; preserve CLASH/Tower/deck/collection and Meat rules. No hardcoded card count or stale game balance. |
| Superfamous /play/superfamous | Celebrity city studio with seven-location board, sealed bids, tokens and showdown comics; miniature scenes for revealed threats and powers. Never expose private bids or starting hands; City Versus/Legacy stay distinct. |
| Zuzu Shifting Lands /play/zuzu-shifting-lands | Illustrated five-land journey table, reachable roads, cards, dice, skills and trials, evolving dioramas and saved journal. Do not conflate Homestead with the expedition. |
| Downward Mobility /play/shifting-desks | Paranoid corporate office with files on the desk, PAL, cost choices, dice, signed Forms, Successor and 90-Day Review beats; preserve Daily Memo and source consequences. Stable project slug shifting-desks. |

Inventory other active games (including Deepheart, Checkmate Chaos and other
current Arcade/Play experiences) rather than assuming a stale list. Each
gets a themed playable room or explicit approved grouping and a recorded
native adaptation plan. Card/board games receive physical interactions and
at least one complete source-authoritative gameplay loop with spatial beats;
other games keep working screen/cabinet controls and receive meaningful
spatial adaptations where appropriate. Split per-game work from the shared
adapter, so separate PRs can advance concurrently. Use existing game
art/rules and tests; no standalone reimplementations.

## Six additional named destinations (owner follow-up, 2026-12-16 PT)

These are explicit m9 deliverables, not optional examples or additional
standalone games. Creative rooms may share the workshop wing but each has a
distinct named destination and usable workflow. Slime City holds priority (2026-12-18).

| Destination | Functional first slice and native spatial adaptation |
| --- | --- |
| Art Studio | /art (content/art.md): real browsing, collections and authorized creation/remix; easels, light table, gallery walls and private creator tablet with actual job receipts. |
| Hybridizer | /play/hybridizer: two specimen chambers, real fusion/discovery, inspect and recursively combine existing hybrids; display pending art honestly. |
| Cthulhuquarium | Source tank experience, then an uncanny aquarium shop with creature inspection, feeding, cleaning and summoning driven by existing confirmed actions. |
| The Ruler Is Hooked | /play/ruler-hooked: royal fishing pier, accessible controller casting, Fishopedia, advisor decisions and kingdom table; source catches and endings remain authoritative. |
| Crystal Street | /play/crystal-street: 1986 Halloween neighborhood, day destinations and night card table, staged nightmare outcomes; retain source week and WIP boundaries. |
| Memory Dungeon | Connected themed dungeon/stage and sea destinations, legal exploration, encounter outcomes and chronicle; preserve private progress and source routes. |

Route references for Art Studio, Hybridizer, Ruler and Crystal Street were
checked against Kind Robots content at discovery; t-044 must resolve current
routes, roles and modes for all six, including Cthulhuquarium and Memory
Dungeon. Existing creative permissions, maturity filtering, ArtJobs, game
rules, RNG, saves, economies and awards remain authoritative. No private
art or account data in shared room state; no duplicate queue, automatic
paid inference, new engine or unsupported multiplayer. Each room has a
bounded independent task (t-058–t-063), with functional source interaction,
native controls, fixture evidence and reconnect/authorization tests.
t-057 depends on all six. Original representative playtest is unchanged.

## Acceptance and rollout

First parallel wave: route coverage inventory, safe surface adapter, shared
room template, arcade and tarot, Slime City native adapter and Space Couch
screen/table room. Then the other game rooms (screen/table play) and
coverage completion. The original Nexus Port
representative private playtest remains valuable before all this is complete.
Final expanded-scope readiness requires every active page accounted for and
the listed game loops verified; no open-ended human subjective gate.

Test parity with source rules using seeded/fake account fixtures and existing
game tests; two users plus desktop/Quest 2 controller simulator, real headset
evidence only when actually observed. Test authorization loss, private hands,
unavailable game/service, failed embedding, input focus, interrupted turns,
reconnect/revision, repeated actions, save compatibility and safe fallback.
Measure VR-readable text/reach, framerate and memory with a representative
multi-room route. No live accounts, economy, private media or deployment
changes implied by this roadmap. The canonical roadmap remains the single
Conductor ledger (m9); Kind Robots retains runtime and presentation authority.
