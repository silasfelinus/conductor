# Weekly Site Audit — 2026-12-02

Read-and-report run per `projects/global-ui/SITE-AUDIT-AGENT.md`. No live HTTP requests, builds or
kind_robots changes. Kind Robots was read at `main`@`e265726c` (2026-12-02 08:37Z) through the
GitHub REST tree and contents API, so another agent's branch in the local checkout did not affect
the result. Conductor roadmaps were read at `main`@`2826be8a`. Writes: this report and three
roadmap task additions.

## Scope

Active/continuous projects per `project-overrides.yaml`: **22**, down from 29. ruler-hooked,
monstress-convention, deepheart, crystal-street, tarot-studio, bespoke-abode and others moved to
`playtest` and were skipped. Same three passes as last week, plus one new pass:

1. Every `server/api|server/utils|components|stores|pages|utils|composables` `.ts`/`.vue` path named
   in a roadmap task, checked for existence.
2. Every `/api/...` route named in an open task (`ready`/`claimed`/`review`/`waiting`/`needs-human`/
   `blocked`), matched against `server/api/**`. Dynamic segments and method suffixes are allowed.
3. Bare component file names and `use*Store` names in open tasks, matched against basenames.
4. New: open tasks whose stated work already exists on kind_robots main. The check diffs the
   main tree against last week's audited SHA (`8e17dd2c`) and traces each new surface back to a
   task.

## Gaps

Passes 1 and 2 found no real misses. The three path hits are `done` and carried over as history:
interface-vision t-001 and t-094, and playbook-kit t-002. All are explained in the 2026-11-11 and
2026-11-18 reports.

Pass 3 found one stale reference:

- [playbook-kit] surface `shifting-desks-endings-gallery.vue` is named in t-004 (`ready`) but is
  not in the code. kind_robots#4663 (2026-11-02, "Unify progress collection menus across five story
  games") removed it in favour of the Personnel Archive. The same PR consolidated Prom's Yearbook
  and Scrapbook, which t-003 (`ready`) still describes as separate.

Pass 4 found open tasks whose stated work has already shipped. A worker who claims one of these
would rebuild existing code:

- [kind-oracle] t-007 (`/play/oracle`), t-009 (admin preview) and t-010 (first playable slice) are
  open, and t-006 is `blocked`. Meanwhile the Kind Tarot reader `pages/play/tarot.vue` (tarot-studio
  t-011 and t-018, kind_robots#6003 and #6282) ships a public reader. It uses this project's
  `utils/oracle` engine and content, and three public decks have full 78-card faces and backs.
  t-006's unblock condition (a design approved in the studio) looks met. Whether to fold the project
  into tarot-studio is Silas's call, as t-006 notes.
- [playbook-kit] t-008 (`ready`) asks for `utils/playbook/kit.ts` and for `KIT_PLAYBOOKS` to be
  registered in `PLAYBOOK_GAMES`. Both exist on main: `buildKitPlaybook` landed in kind_robots#4251,
  and `utils/playbook/games.ts` spreads the kit specs. That code is also t-013's stated remainder,
  apart from live-overlay support.
- [dream-cycle] t-041 (`ready`, filed 2026-11-25 12:10Z) asks to serve project progress from the
  committed history projection. kind_robots `e0bdae05c8` (2026-11-25 11:23Z) already added
  `server/api/conductor/progress-history.get.ts`, which reads `readConductorProjection()`, and
  `pages/admin/project-progress.vue`. `/api/conductor/progress` reads the stored projection too.

## Orphans

kind_robots added 7 pages, 81 `server/api` routes and 18 stores between `8e17dd2c` and
`e265726c`. All but one trace to a roadmap task or a project document:

- `bespoke-abode/*` (save, shares, contest, requests) and two stores trace to bespoke-abode
  t-001..t-018 (playtest).
- `tarot/*`, `collectibles/[set]/*`, `rooms/*` messages and `groupChatStore`/`collectibleStore`/
  `tarotReaderStore`/`tarotSoundStore` trace to tarot-studio t-011..t-021.
- `slime-radio/*`, `slime-city/feedback|admin-review|pvp/turn-email` and three Slime City stores
  trace to slime-city t-082 and dream-cycle t-043 (playtest Alpha feedback, admin review
  #6230).
- `game-saves/[game]` and `gameSaveStore`/`questStore` trace to the shared save and quest board
  adoption tasks (memory-dungeon t-081 and 15 others).
- `every-villain-tactics/private-drafts` traces to every-villain-tactics t-011. The note already
  records kind_robots `278f096909`.
- `*/account-save` routes (crystal-street, deepheart, monstrique, tarot), `crystalStreetArtStore`,
  `deepheartAccountStore`, `monstriqueSoundStore`, `monstrique/cutscene-panels` and
  `stores/helpers/plumberCloud.ts` trace to each game's save, sound and art work. The games are
  crystal-street, deepheart, monstress-convention and save-the-plumber.
- `promPatrolArtStore` traces to comet-city-academy t-008 (kind_robots#6236 and #6302).
- `conductor/progress-history` traces to dream-cycle t-041 (see Gaps).
- `stores/gameHeaderPins.ts` comes from kind_robots#6235, dashboard game pins. It is referenced
  only in passing by slime-city's settings task. No task needed.
- **`pages/admin/lora-studio.vue`, `server/api/lora/training/**` (21 routes) and
  `stores/loraTrainingStore.ts`** (kind_robots `ffdbd1ae7d`, 2026-11-28) have no roadmap task. They
  are documented in `projects/comic-creator/docs/lora-training.md`, `ops/home-server/README.md`
  (`lora_train_agent.py`, opt-in `kr-lora-train`) and `.github/workflows/lora-studio-export.yml`.
  The owning projects (lora-ingestion, kind-robots, comic-creator) are not active, so no task was
  filed. Noted only.

## Proposed follow-up tasks (3 of up to 3)

All three are roadmap reconciliations, which are cheap and reversible. Each one stops a worker
from rebuilding code that already exists:

- **kind-oracle t-012**: reconcile the open Kind Oracle tasks with the shipped Kind Tarot reader
  and write a fold-in recommendation for Silas. It builds nothing and retires nothing.
- **playbook-kit t-030**: reconcile the stale t-003 and t-004 adoption notes and the shipped
  Studio kit adapter (t-008, t-013) against kind_robots main.
- **dream-cycle t-045**: verify t-041 against the shipped progress-history route, then close or
  narrow it.

## Summary

22 active projects cross-checked. No missing surfaces. One stale file reference and three open
tasks whose work has already shipped (kind-oracle, playbook-kit, dream-cycle). One untracked new
surface (LoRA Studio) in an inactive area. Three reconciliation tasks filed.
