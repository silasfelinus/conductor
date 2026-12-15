# LEARNING-REPORT.md — task-outcome summary

Generated: 2026-12-15T21:25:10Z

Aggregated from the append-only `LEARNING.yaml` ledger. The Reviewer consults this before creating kaizen tasks — systematic weaknesses beat generic improvements (AGENTS.md § "Learning ledger").

## Overall

- Closed tasks recorded: **1565**
- Outcomes: blocked: 19, cancelled: 2, done: 1544
- Success rate: **99%**
- Average passes on successful tasks: **0.2**

## By project

| Project | Closed | Success rate |
|---|---|---|
| ai-art-academy | 73 | 99% |
| alexa-integration | 6 | 100% |
| animation-manager | 26 | 96% |
| animation-studio | 2 | 50% |
| appmaker | 11 | 100% |
| approval-portal | 2 | 0% |
| art-archive | 34 | 100% |
| art-generator-connect | 3 | 100% |
| brainstorm | 26 | 96% |
| butterfly-gallery | 33 | 94% |
| challenge-center | 16 | 100% |
| checkmate-chaos | 6 | 100% |
| chessweeper | 1 | 100% |
| coat-dance | 10 | 20% |
| coloring-book | 47 | 100% |
| comet-city-academy | 16 | 100% |
| conductor | 152 | 100% |
| conductor-app | 4 | 100% |
| crystal-street | 2 | 100% |
| cthulhuquarium | 54 | 98% |
| daily-dream-studio | 2 | 100% |
| davinci | 8 | 100% |
| dead-air | 2 | 100% |
| deepheart | 7 | 100% |
| digital-storefront | 29 | 100% |
| dream-cycle | 31 | 100% |
| ecosystem-map | 5 | 100% |
| emperor-of-dust | 13 | 100% |
| every-villain-tactics | 11 | 100% |
| game-of-captains | 11 | 100% |
| global-ui | 14 | 100% |
| holodeck | 1 | 100% |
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
| kr-arcade | 49 | 100% |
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
| pocket-pet-robot | 1 | 100% |
| rainbow-bullet-hell-space-princess | 26 | 100% |
| rainbow-butterflies | 27 | 100% |
| ruler-hooked | 46 | 100% |
| save-the-plumber | 11 | 100% |
| scene-animator | 3 | 100% |
| serendipity | 3 | 100% |
| shifting-desks | 10 | 100% |
| sketchy | 3 | 100% |
| slime-city | 18 | 100% |
| storybook | 46 | 100% |
| storymaker | 1 | 100% |
| superfamous | 10 | 100% |
| superkate-hairstyle-ai | 18 | 100% |
| superkate-services-calculator | 12 | 100% |
| tarot-studio | 5 | 100% |
| taskmaster | 3 | 100% |
| text-generation | 16 | 100% |
| tzaddik-gallery | 26 | 100% |
| weird-humboldt | 23 | 100% |
| zuzu-pinball | 4 | 100% |
| zuzu-shifting-lands | 6 | 100% |
| zuzu-showdown | 9 | 100% |

## By kind

| Kind | Closed | Success rate |
|---|---|---|
| content | 20 | 55% |
| software | 1545 | 99% |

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

- 2026-12-15 `save-the-plumber/t-074` — When two courses extend the same shared pinned-art scripts in parallel PRs, expect a list/count conflict. Merge main into the later branch and rerun every batch's synthetic cabinet fixture before relying on auto-merge.
- 2026-12-15 `save-the-plumber/t-071` — Pinned art registration on main may precede self-hosted API rollout. If dry-run reports HTTP 400 after a newly registered keeper, verify deployment and retry the failed main acceptance job rather than opening a no-op PR or leaving review parked. Closure requires installed SHA and cabinet witnesses.
- 2026-12-15 `save-the-plumber/t-070` — Exact pinned non-overwriting delivery plus served SHA and actual canvas witnesses closes the course without a repeated human gate.
- 2026-12-14 `holodeck/t-008` — Native WebXR select and real emulated controller input verify authoritative shared placement more reliably than simulated DOM clicks; retain explicit packet-expiry and revision tests.
- 2026-12-13 `text-generation/t-021` — A host receipt's metric anomalies (0 deliveries, 6 tok/s) were collector and timing artifacts hiding a real timeout; read per-job rows before tuning, and make the drill stub reproduce the host's measured latencies (cold load) so timeouts are exercised locally.
- 2026-12-12 `animation-manager/t-022` — Two-file bookkeeping invariants (release ledger + daily date) belong in one script that writes both and re-checks the invariant, not in prose reminders.
- 2026-12-12 `text-generation/t-022` — When a requested admin surface reuses existing components, add a managed mode (hide duplicate composer, expose reuse) instead of forking the component; keep admin-only request detail out of the owner-visible job shape.
- 2026-12-12 `save-the-plumber/t-052` — Verify optional-stage original artwork reaches the actual draw path rather than relying on a registered asset URL; retain world fallback and inspect real-media captures.
- 2026-12-12 `save-the-plumber/t-026` — Record source issue numbers as issue URLs or bare issue numbers rather than repository-number shorthand in done notes, because the task-event parser treats shorthand as PRs. Verify landscape video crop on live devices.
- 2026-12-12 `text-generation/t-020` — Todo creation had no shared permission helper (each route copied the owner check); extracting one and reusing it in POST /api/todos is what made "through the canonical path" checkable.

---
_Auto-generated by `scripts/build_learning_summary.py` at 2026-12-15T21:25:10Z_
