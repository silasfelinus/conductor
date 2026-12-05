# Checkmate Chaos reuse audit

Task checkmate-chaos/t-001. Owner-confirmed title: **Checkmate Chaos**.
Slug: `checkmate-chaos`. Master issue: kind_robots#6555.

## Reuse without replacing Chessweeper

The original game remains playable at /play/chessweeper. Keep its scripts,
save keys, routes, scores, asset files and project identity unchanged. Read-only
reuse of owner-directed original art is appropriate; do not import external
franchise assets. New game branding, cards and encounters have their own IDs.

### Art ledger

Paths below are relative to the existing /images/chessweeper/ runtime root.
Source: Kind Robots public/chessweeper/art-pack.json (blob
4aab32677d5d1cab5bb656ed17058d104f2a381b), board-art.js and endings.js.

| World | World plate | Board (ArtJob) | Piece atlas (ArtJob) | Action plate (ArtJob) |
| --- | --- | --- | --- | --- |
| Sugarbomb Kingdom | sugarbomb-kingdom.webp | sugarbomb-board.webp (76472) | sugarbomb-piece-atlas.webp (76602) | sugar-rush-action-scene.webp (76605) |
| Ashen Checkmate | ashen-checkmate.webp | ashen-board.webp (76473) | ashen-piece-atlas.webp (76603) | ashen-laststand-action-scene.webp (76606) |
| Jackpot Apocalypse | jackpot-apocalypse.webp | jackpot-board.webp (76474) | jackpot-piece-atlas.webp (76604) | jackpot-double-or-nothing-action-scene.webp (76607) |

The manifest records the original owner-supplied ChatGPT art pack, and
historical live verification of world plates and boards on 2026-11-22.
Atlases/action plates are marked delivered, not freshly HTTP-verified in this
audit. Inspect atlas tile alignment and contrast before runtime binding.
The twelve ending plates use ending-{sugar,ashen,jackpot}-{mate,sweep,arena,fallen}.webp;
the manifest still marks those requests queued. Do not count them as delivered
without new receipts. Existing highlight.webp and icon.webp identify Chessweeper;
commission distinct Checkmate Chaos launcher, highlight, icon, card backs,
card faces, badges, and any missing story plates. Never rename the source art.

### Narrative adaptation

Source: public/chessweeper/campaign.js, endings.js, progression.js and
Conductor projects/chessweeper/DESIGN-BRIEF.md. Preserve the world identities,
not the minefield/disc mechanics. Each original world has four chapters,
two pacts, trials and four endings. Adapt the chapter arcs:

- Sugar: The First Sprinkle, Taffy Trap, Glitter Rebellion, The Sugar Crown.
  Candy court, licorice king, Royal Shelter/Glitter Dare.
- Ashen: The Ash Gate, The Bell Toll, The Furnace Choir, Iron Judgment.
  Cathedral, iron sentinel, Ember Vigil/Iron Oath.
- Jackpot: Opening Odds, The Tilt Pit, High-Roller Alley, The Final Spin.
  Neon house, House Insurance/High Roller. No real-money wagering.

Adapt prose and puzzle objectives to chess/card outcomes. Minefield and arena
endings cannot be copied as reachable objectives. Use checkmate, authored
objective success and loss/retry branches. Never read or modify the original
campaign localStorage key kindrobots:chessweeper:campaign:v1.

## Rules foundation

Kind Robots utils/chessweeper/chessEngine.ts (blob
ae772d949cacbb464232aa36cc27eba5b2cbb7c6) provides a pure 0x88 position model,
attack detection, makePosition, pseudoMoves, legalMoves, notation,
repetitionKey and drawByMaterial. Its initial position and castling logic are
orthodox, using fixed king/rook locations and king displacement of two.
Do not silently reuse these as Chess960. Build a separate typed engine under
utils/checkmateChaos with explicit rook-origin rights, validated FEN and
deterministic Chess960 start generation. Reuse/adapt pure helpers only with
regression coverage; retain existing Chessweeper behavior. Existing tests:
utils/scripts/verifyChessweeperSeededEngine.test.ts. The seededEngine.ts
nextRandom/nextInt functions are candidates for deterministic shuffling;
minefield and disc stepping are not shared game rules.

Require legal complete turns, including mandatory modifiers, before committing
a move. Use the same rule implementation for CPU, UI hints and server commands.
No hidden opponent information in CPU views. Classic and Chess960 are
card-free. Rules timing, deck limits and card costs belong to t-002.

## Integration map

| Requirement | Existing implementation to reuse |
| --- | --- |
| Async CPU/friend matches | utils/multiplayer/match.ts and docs/shared-multiplayer.md: canonical commands, deterministic transitions, filtered views, revision and idempotency; server persists and authorizes |
| Persistence and notifications | server/utils/slimeCityPvp.ts and server/api/slime-city/pvp/[id]/command.post.ts: authenticated identity, transactional compare-and-swap, notification after commit; use a separate game record, not Slime City tables |
| Global saves | utils/gameSaves/registry.ts, stores/gameSaveStore.ts, components/saves/kr-save-panel.vue, /api/game-saves/[game]; register unique versioned local keys and questStorageKey, never store authoritative private multiplayer state in the browser envelope |
| Quests | utils/quests/registry.ts, stores/questStore.ts, components/quests/kr-quest-board.vue; register game-specific daily/weekly/evergreen events and stable award IDs |
| Admin feedback | pages/admin/slime-city-review.vue, stores/slimeCityAdminReview.ts, server/api/slime-city/admin-review.post.ts; adapt private AGENT Todo write with authenticated admin guard, stable card ID and deduplication |
| Navigation | content/channels/arcade/chessweeper.md is legacy example; use requested Play channel for new game, separate admin tab and launcher link |
| Optional header pin | components/navigation/game-header-pin.vue and workspace-header.vue; register new game independently, no default forced pin |
| Project bootstrap | docs/conductor-projection.md and server/api/conductor/sync.post.ts; Project.conductorSlug is the join; Kind Robots owns route, title, channel, tab and artwork; use existing project creation path, never add presentation fields to Conductor overrides |
| Sound | public/chessweeper/soundscape.js has thematic synthesized audio; evaluate adaptation into separate game settings rather than importing window event wiring |

## Verification and handoff

This is a source-level inventory, not live QA. The referenced files and manifest
were inspected on main; no runtime changes, DB writes, new ArtJobs, migrations,
or asset duplication were performed. Live URLs, current ending delivery,
device layout and full integration behavior remain t-019–t-021 verification.
The next tasks are t-002 (rules contract), then t-003 (orthodox/960) and t-014
(launcher), with original art production and story adaptation following their
declared dependencies. No human gate is required for this audit.
