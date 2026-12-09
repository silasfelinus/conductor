# Weekly Site Audit — 2026-12-09

Read-and-report run per `projects/global-ui/SITE-AUDIT-AGENT.md`. No live HTTP requests, builds or
kind_robots changes. Kind Robots was read at `main`@`b52a2f4e` (2026-12-09 02:43Z) via
`git ls-tree origin/main` and the GitHub REST tree API; last week's baseline was `e265726c`.
Conductor roadmaps were read at `main`@`127aa97f`. Writes: this report only.

## Scope

Active/continuous projects per `project-overrides.yaml`: **21** (22 last week): interface-vision,
animation-manager, dead-air, dream-cycle, kr-solitaire, kind-oracle, pocket-pet-robot,
save-the-plumber, robot-sound-garden, kind-trivia-trail, kind-lantern-garden,
robot-species-sorting-quiz, kind-daily-riddle, kr-arcade, kind-nonogram-gallery,
robot-paper-boat-regatta, kind-sliding-tile-gallery, superfamous, deepheart, checkmate-chaos and
kind-radio. Playtest, paused, retired and finished projects were skipped. Same four passes as last
week:

1. Every `server/api|server/utils|components|stores|pages|utils|composables` `.ts`/`.vue` path named
   in an open task (`ready`/`claimed`/`review`/`waiting`/`needs-human`/`blocked`), checked for
   existence on main.
2. Every `/api/...` route named in an open task, matched against `server/api/**` (dynamic segments,
   `index` and method suffixes allowed).
3. Bare `PascalCase.vue` component names and `use*Store` names in open tasks, matched against
   file basenames and `stores/` definitions.
4. New `pages/`, `server/api/` and `stores/` files between `e265726c` and `b52a2f4e`, each traced
   to its introducing kind_robots commit and a roadmap task.

## Gaps

Passes 1–3 found **no misses**. The single pass-2 hit is a false positive: dream-cycle t-045 cites
the file name `/api/conductor/progress-history.get.ts`, and
`server/api/conductor/progress-history.get.ts` exists.

**Carry-over:** last week's three reconciliation tasks are all still `ready` and unclaimed after
seven days. The workers they were meant to protect can still pick the stale tasks behind them:

- kind-oracle t-012 (Kind Oracle tasks vs the shipped Kind Tarot reader; t-007/t-009/t-010 still
  open).
- playbook-kit t-030 (stale t-003/t-004 notes; t-008 work already on main).
- dream-cycle t-045 (t-041 vs the shipped progress-history route).

No new task was filed for these. They already exist; they just need a taker.

## Orphans

kind_robots added 9 pages, 26 `server/api` routes and 25 stores/store helpers since `e265726c`.
All trace to a roadmap task or project:

- `checkmate-chaos/*` (6 routes), six `checkmateChaos*` stores, `pages/admin/checkmate-chaos.vue`
  and `pages/checkmate-chaos-invite/[id].vue` → checkmate-chaos (collections #6614, admin review,
  preview/match art).
- `superfamous/*` (3 routes), four `superfamous*` stores, `pages/play/superfamous.vue` and
  `pages/admin/superfamous.vue` → superfamous (online matches #6919, Legacy campaign).
- `online-matches/*` (3 routes), `onlineMatchStore`, `helpers/onlineGameMatch.ts` and
  `helpers/onlineMatchSession.ts` → game-of-captains "Shared authenticated online match service and
  reconnect" (#6613, #6714), adopted by deepheart's shared multiplayer contract task.
- `game-of-captains/*` (2 routes) and `pages/admin/game-of-captains.vue` → game-of-captains.
- `deepheart/admin-review.post.ts`, `pages/admin/deepheart/deck-review.vue` and
  `pages/play/deepheart.vue` (moved in "Reorganize Play and Admin Retired navigation") → deepheart.
- `villain-tactics/admin-review.post.ts`, `pages/admin/villain-tactics*.vue` and two
  `villainTactics*` stores → every-villain-tactics (admin cast bible #6436).
- `kind-radio/art|tune` and `kindRadioStore` → kind-radio (global header radio #6848).
- `memory-dungeon/combat-art/[id]` (#6766), `memoryDisplayStore` (t-068, #6536), `memoryDuelStore`
  (#6804) and `memoryProfileStore` (#6857) → memory-dungeon.
- `slime-city/guest-claim|guest-match|tower-victory` (#6437) and four Slime City store/helper files
  → slime-city.
- `art/slots/choices|review` (#6540) → shared Art Slots delivery path used by Conductor art tasks.
- `admin/save-the-plumber/art-deliver.post.ts` (#6407) → save-the-plumber Gen-2 art delivery.
- `tarot/interface-art.get.ts` (#6595) → tarot-studio.
- `spaceCouchExpeditionStore` (#6643) → space-couch-redshirt.
- `helpers/campaignSlotCloud.ts` (#6836) → kr-arcade t-163 (campaign account saves).

No untracked surface this week.

## Proposed follow-up tasks (0 of up to 3)

None. No new gap met the bar, and the three most useful reconciliations from last week are still
open. Filing more of the same kind would only add to an unworked queue.

## Summary

21 active projects cross-checked against kind_robots `b52a2f4e`. No missing surfaces, no stale file
references and no untracked new surfaces. Last week's three reconciliation tasks (kind-oracle
t-012, playbook-kit t-030, dream-cycle t-045) are still unclaimed.
