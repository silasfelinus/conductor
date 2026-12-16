# Weekly Site Audit — 2026-12-16

Read-and-report run per `projects/global-ui/SITE-AUDIT-AGENT.md`. No live HTTP requests, builds or
kind_robots changes. Kind Robots was read at `main`@`c0ffe82b` (2026-12-16 02:36Z) via
`git ls-tree origin/main`; last week's baseline was `b52a2f4e`. Conductor roadmaps were read at
`main`@`cb2fc5e`. Writes: this report and one roadmap task.

## Scope

Active/continuous projects per `project-overrides.yaml`: **18** (21 last week): interface-vision,
serendipity, dead-air, dream-cycle, kr-solitaire, kind-oracle, pocket-pet-robot, save-the-plumber,
robot-sound-garden, kind-trivia-trail, kind-lantern-garden, robot-species-sorting-quiz,
kind-daily-riddle, kind-nonogram-gallery, robot-paper-boat-regatta, kind-sliding-tile-gallery,
daily-dream-studio and holodeck. Playtest, paused, retired and finished projects were skipped. Same
four passes as last week:

1. Every `server/api|server/utils|components|stores|pages|utils|composables` `.ts`/`.vue` path named
   in an open task (`ready`/`claimed`/`review`/`waiting`/`needs-human`/`blocked`), checked for
   existence on main.
2. Every `/api/...` route named in an open task, matched against `server/api/**` (dynamic segments,
   `index` and method suffixes allowed).
3. Bare `PascalCase.vue` component names and `use*Store` names in open tasks, matched against file
   basenames and `stores/` definitions.
4. New `pages/`, `server/api/` and `stores/` files between `b52a2f4e` and `c0ffe82b`, each traced to
   its introducing kind_robots commit and a roadmap task or project.

## Gaps

Passes 1–3 found **no misses** (2 file paths and 3 API routes cited in open tasks; all exist). Open
tasks mostly describe surfaces in prose, so these passes cover little; pass 4 is where this week's
finding is.

**Carry-over closed:** last week's three unclaimed reconciliation tasks (kind-oracle t-012,
playbook-kit t-030, dream-cycle t-045) are all `done`.

## Orphans

kind_robots added 7 pages, 140 `server/api` routes and 35 stores/store helpers since `b52a2f4e`.

Traced to a roadmap task or project:

- `daily-dream-studio/*` (34 routes), `dailyDreamRequestStore`, `dreamArtSetStore`,
  `compactArtPromptStore`, `artFixedReferenceStore`, `art/entities/.../compact-prompt` and
  `art/fixed-references` → daily-dream-studio t-002/t-003/t-004 and onward (#7112, #7140, #7161).
- `serendipity/*` (11 routes) and nine `serendipity*` stores → serendipity (#7118, #7133, #7158).
- `art/queue/mesh-*`, `art/queue/command-summary`, `holodeckStore` and `pages/admin/holodeck.vue` →
  holodeck t-013 (#7382, #7383, #7390).
- `text-jobs/*` (10), `text-schedules/*` (3), `lora/*` (2), `textJobStore` and
  `pages/admin/text-manager.vue` → text-generation t-013, t-017–t-020 (#7114, #7139, #7208–#7213).
- `users/me/command-center-layout`, `commandCenterStore` and `pages/admin/command-center.vue` →
  kind-command-center t-001 (#7374).
- `fundraisers/*`, `admin/fundraisers/*` and `fundraiserReviewStore` → kind-economy (#7195).
- `rainbow/*` (7) and `v1/mission/pitch-*` (5) → rainbow-butterflies / rebel-button (#7183, #7193,
  #7196).
- `checkmate-chaos/*` (2), three `checkmateChaos*` stores, `useCheckmateChaosWorkspaceArt` and
  `pages/play/checkmate-chaos.vue` → checkmate-chaos (#7125, #7151).
- `deepheart/*` leaderboard → deepheart t-044 (#6979); `superfamousOnlineStore` → superfamous.

Untracked (Silas-direct work, no roadmap task):

- **Chat Friend** — `chat-threads/*` (15), `chat-calls/*` (7), `partner-memories/*` (4), five
  `chatFriend*` stores, five `chatCall*`/`chatWakeEars` helpers and `pages/admin/chat-friend.vue`
  (#7425, #7429, #7437, #7441, #7446). It ships browser voice calls, Kokoro worker voices, art-claim
  holding during calls and a "hey Serendipity" wake word. That overlaps open Serendipity voice and
  video-chat tasks (t-025, t-026, t-028, t-032, m16), which never mention it. **This is the one
  orphan with collision risk**: a worker on those tasks could build a second wake word, speech queue
  or GPU pause path.
- Wiki (`wiki/*`, `admin/wiki/*`, `wikiStore`, `pages/wiki.vue`, `pages/admin/wiki.vue`) and the
  public API docs page (`api-docs`, `apiDocsStore`).
- Agent Bluesky/Moltbook accounts and AT Protocol OAuth (`agent-profiles/*`, `oauth/*`; #7188,
  #7191).
- Play game registry and GameAppearance links (`game-appearances/*`, `gameAppearanceStore`; #7248,
  #7253).
- Media-share offload of Content (`admin/art-media/offload-batch`; #7249).

These four are self-contained features with no open roadmap task touching them, so no
reconciliation was filed.

## Proposed follow-up tasks (1 of up to 3)

- **serendipity t-056** (ready, reversible, notes-only): reconcile the open Serendipity voice tasks
  with the shipped Chat Friend voice stack, so each task says which surface it builds on or
  replaces.

## Summary

18 active projects cross-checked against kind_robots `c0ffe82b`. No missing surfaces or stale file
references. Last week's carry-over reconciliations are all done. Of 182 new surfaces, all but five
Silas-direct features trace to a roadmap project. One of those, Chat Friend, overlaps open Serendipity
voice work, and serendipity t-056 was filed to reconcile it.
