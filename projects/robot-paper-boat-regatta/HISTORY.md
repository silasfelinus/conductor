# robot-paper-boat-regatta — task history archive

Full `note:` prose for completed robot-paper-boat-regatta tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-003 — Build the deterministic race simulation module with tests

<!-- note:begin t-003 -->
Per DESIGN-BRIEF.md build plan step 1: pure simulation (part traits, lane
rules, two scripted rivals, tick log) plus unit tests. No UI yet.

2026-12-13 PT (session 20261213T2150Z-regatta-sim-f2m7): kind_robots#7295 (branch claude/youthful-faraday-f2m7fg, head 906dc20daa7687f843c2108005e21306c4583a1a, squash auto-merge enrolled) adds utils/paperBoatRegatta/simulation.ts. Parts: three sails, three hulls, three cargo plus an empty hold; overload costs speed. Willow Run stream (length 120) with Fast Run, Slow Reach and Eddy Bend lanes of contiguous current segments. Rules: fast gives +2 and boats with steadiness under 2 lose it every other tick; slow drifts, with +1 breeze for big sails; eddy gives +1 at steadiness 4 or more and otherwise spins at 1. Two scripted rivals, Bolt Gull (kite/canoe, Fast Run) and Tug Tock (square/barge/acorn, Eddy Bend). It also has a per-tick log, deterministic tie-breaks, a ribbon flag and positionsAt for replay. verifyPaperBoatRegatta.test.ts (npm run test:paper-boat-regatta, contract shard 4) passes locally, covering an exhaustive 108-entry sweep: 10 entries win, across all lanes and sails. ESLint, Prettier and strict tsc are clean on the new files. CI pending at handoff. Done after verified merge (full t-003 scope); balance readability is a playtest question, and the builder UI and race page are t-004/t-005.

kind_robots#7295 squash-merged d53910a003df0b96d0d943729f2968a28d5857ee at
2026-12-13T22:14Z from head fb7ce472009f3908f698f8f8f97da7727b728066. A CI fixer commit
on that head satisfied noUncheckedIndexedAccess in the simulation and test. All latest-
head checks succeeded: TypeScript, contract shards 1-4 (shard 4 runs test:paper-boat-
regatta), Contract verifiers, Changed-file Prettier, layout-contract and the production
image build; prune was still running. Full t-003 scope delivered: a pure deterministic
simulation plus tests, with no UI. The builder UI and race page continue in t-004/t-005.
<!-- note:end t-003 -->
