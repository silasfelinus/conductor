# Essentialize — brief

**Twenty games, one toolbox.** Same functionality, fewer maintained lines, fewer
places for bugs to hide, less context for agents to read. Games keep distinct
personalities, not distinct plumbing.

This is a finite code-reduction initiative in Kind Robots, not open-ended
housekeeping. It ends when the roadmap's milestones are done and t-012 measures the
result against [the baseline](BASELINE-2026-12-18.md).

## Rules against architectural bloat

- No new abstraction without migrating its existing consumers in the same PR.
- No legacy implementation kept alongside its replacement.
- No line reduction through compressed formatting, and no deleting legitimate tests
  or authored content to hit a number. The Prettier ratchet stays as it is.
- No change to a game's aesthetics or mechanics: sound palettes, themes, art,
  rules and pacing stay per-game.
- Extend existing shared infrastructure (`stores/helpers/`, achievements, quests,
  saves, narrative, `kr-choice-hand`) before creating anything competing with it.
- Preserve existing saves, achievements and player preferences, including their
  localStorage keys and formats.
- Follow Kind Robots `AGENTS.md`: stores own state and persistence, machinery goes
  in `stores/helpers/`, stateless cross-domain code in `utils/`, and no root
  `composables/`.

## PR scorecard

Every Essentialize PR body reports, from `git diff --numstat` against its base:

- lines deleted, lines added, net lines eliminated
- duplicate implementations eliminated (name them)
- affected games and surfaces
- the verification actually run (typecheck, behaviour checks, equivalence harness
  output, browser checks), not just what should pass

## Verifying a consolidation

A behaviour-preserving extraction should be shown to be one. For engines and pure
logic, run an old-versus-new equivalence harness against the base commit (mock the
platform API, drive both through the same sequence, compare outputs). The harness is
evidence for the PR body, not a permanent CI check, in line with the lean-CI rule.
Note any intentional difference explicitly.

## Where the duplication is

See the hotspot table in the baseline. Prime suspects from the original proposal:
sound and music, game settings, save games, achievements, quests, scrapbooks,
visual novels, board games, arcade, artwork, and tests. The baseline adds two
measured hotspots the proposal did not list: `components/screenfx/` and the
`server/api/comfy/` generation routes.
