# LEARNING-REPORT.md — task-outcome summary

Generated: 2026-12-09T21:51:05Z

Aggregated from the append-only `LEARNING.yaml` ledger. The Reviewer consults this before creating kaizen tasks — systematic weaknesses beat generic improvements (AGENTS.md § "Learning ledger").

## Overall

- Closed tasks recorded: **1533**
- Outcomes: blocked: 19, cancelled: 2, done: 1512
- Success rate: **99%**
- Average passes on successful tasks: **0.2**

## By project

| Project | Closed | Success rate |
|---|---|---|
| ai-art-academy | 73 | 99% |
| alexa-integration | 6 | 100% |
| animation-manager | 25 | 96% |
| animation-studio | 2 | 50% |
| appmaker | 11 | 100% |
| approval-portal | 2 | 0% |
| art-archive | 34 | 100% |
| art-generator-connect | 3 | 100% |
| brainstorm | 26 | 96% |
| butterfly-gallery | 33 | 94% |
| challenge-center | 16 | 100% |
| checkmate-chaos | 4 | 100% |
| chessweeper | 1 | 100% |
| coat-dance | 10 | 20% |
| coloring-book | 47 | 100% |
| comet-city-academy | 16 | 100% |
| conductor | 152 | 100% |
| conductor-app | 4 | 100% |
| crystal-street | 1 | 100% |
| cthulhuquarium | 54 | 98% |
| davinci | 8 | 100% |
| dead-air | 2 | 100% |
| deepheart | 5 | 100% |
| digital-storefront | 29 | 100% |
| dream-cycle | 31 | 100% |
| ecosystem-map | 5 | 100% |
| emperor-of-dust | 13 | 100% |
| every-villain-tactics | 11 | 100% |
| game-of-captains | 11 | 100% |
| global-ui | 14 | 100% |
| humboldt-impropriety-calendar | 1 | 0% |
| humboldt-scoop | 1 | 100% |
| humboldt-scoop-cms | 22 | 95% |
| interface-vision | 141 | 100% |
| kapowarr | 52 | 100% |
| kind-economy | 11 | 100% |
| kind-oracle | 1 | 100% |
| kind-pinball | 1 | 100% |
| kind-radio | 1 | 100% |
| kind-robots | 79 | 99% |
| kindrobots-unraid | 9 | 100% |
| kr-arcade | 48 | 100% |
| kr-solitaire | 1 | 100% |
| lora-ingestion | 11 | 100% |
| mandarin-tutor | 16 | 94% |
| media-watchlist | 12 | 100% |
| memory-dungeon | 42 | 100% |
| mermaids-of-venice | 3 | 100% |
| model-builder | 85 | 100% |
| mona-salai | 1 | 100% |
| monstress-convention | 5 | 100% |
| mural-design | 1 | 100% |
| music-mentor | 1 | 100% |
| music-video | 2 | 100% |
| newsfeed | 20 | 100% |
| packmaker | 10 | 100% |
| playbook-kit | 2 | 100% |
| rainbow-bullet-hell-space-princess | 26 | 100% |
| rainbow-butterflies | 21 | 100% |
| ruler-hooked | 46 | 100% |
| save-the-plumber | 5 | 100% |
| scene-animator | 3 | 100% |
| serendipity | 3 | 100% |
| shifting-desks | 10 | 100% |
| sketchy | 3 | 100% |
| slime-city | 18 | 100% |
| storybook | 46 | 100% |
| storymaker | 1 | 100% |
| superfamous | 9 | 100% |
| superkate-hairstyle-ai | 18 | 100% |
| superkate-services-calculator | 12 | 100% |
| tarot-studio | 5 | 100% |
| taskmaster | 3 | 100% |
| text-generation | 8 | 100% |
| tzaddik-gallery | 26 | 100% |
| weird-humboldt | 23 | 100% |
| zuzu-pinball | 4 | 100% |
| zuzu-shifting-lands | 6 | 100% |
| zuzu-showdown | 9 | 100% |

## By kind

| Kind | Closed | Success rate |
|---|---|---|
| content | 20 | 55% |
| software | 1513 | 99% |

## Failure categories

| Category | Count |
|---|---|
| quality | 55 |
| actionable | 23 |
| transient | 18 |
| scope | 3 |

## Kaizen targets

- project `coat-dance` — 20% success over 10 closed tasks; aim the next kaizen task here
- kind `content` — 55% success over 20 closed tasks; aim the next kaizen task here
- failure category `quality` — 55 occurrences; look for the shared cause across its records
- failure category `actionable` — 23 occurrences; look for the shared cause across its records
- failure category `transient` — 18 occurrences; look for the shared cause across its records
- failure category `scope` — 3 occurrences; look for the shared cause across its records

## Recent lessons

- 2026-12-09 `checkmate-chaos/t-017` — Reuse account-scoped settings and the shared sound engine rather than adding competing persistence or audio systems.
- 2026-12-09 `global-ui/t-032` — A PR merged after a session's merge refusal still needs a follow-up done event; check merged_at before treating review as pending.
- 2026-12-09 `conductor/t-218` — Close the canonical task in the same session as the merge; a merged PR left in review keeps a finished project flagged by settle_inactive_projects.
- 2026-12-09 `conductor/t-215` — Deliberate art re-renders need an explicit supersedes_round marker so duplicate checks stay strict for unmarked resubmissions.
- 2026-12-09 `checkmate-chaos/t-026` — Keep authenticated ephemeral presence separate from durable game revisions; verify the latest head rather than a historical CI failure before removing draft status and merging.
- 2026-12-09 `deepheart/t-039` — Exercise stock depletion and duplicate hand cards through the real command path; keep balance tuning separate from merchant acceptance.
- 2026-12-09 `deepheart/t-040` — Use deterministic isolated browser fixtures for rare boss reward paths; separate mechanics acceptance from statistical balance targets.
- 2026-12-08 `checkmate-chaos/t-014` — Separate launcher prerequisites from downstream feature acceptance to avoid roadmap dependency cycles.
- 2026-12-08 `deepheart/t-048` — Validate unique catalog IDs, art keys and starter references before the engine consumes a new rules version.
- 2026-12-08 `superfamous/t-015` — Paired full-content samples distinguish policy omissions from mechanical defects. Preserve explicit final QA residuals instead of allowing indefinite numerical tuning to block implementation.

---
_Auto-generated by `scripts/build_learning_summary.py` at 2026-12-09T21:51:05Z_
