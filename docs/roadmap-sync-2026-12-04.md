# Roadmap ↔ GitHub issue and art-placement sync, 2026-12-04 PT

This is a one-time reconciliation record, requested by Silas in session on 2026-12-04 PT. It covers all 34 projects in `docs/agents/master-issues.yaml`, plus 5 non-indexed projects with art ledgers. Conductor stays authoritative. This file records what was found and changed; it is not a task queue.

## Owner decisions this session

- **Rebel Button stays `active`, and its issue stays closed.** #4878 was reopened by mistake and closed again the same day. Silas's 2026-11-12 "doesn't need to be an issue" stands; the exception is recorded in `master-issues.yaml`.
- **Playbook Kit is `finished`** ("kit should be closed"). This translates his 2026-11-12 close of #4875. Its admin nav link was already under Retired.
- **Continuous projects keep their closed issues.** That covers animation-manager, dream-cycle, interface-vision and dead-air. His words: "they are continuous, not inactive. inactive means no development. continuous means that they met a standard of development, and are now likely getting incremental improvements via the daily dream system."
- **Admin nav cleanup.** Tzaddikim, Slime City Review and Radio, Superfamous Deck, Memory Encounter Atlas, Capes Bible and Monstrique Studio move under Retired. Each is reached from its game's own admin link instead (kind_robots#6533). That PR also adds the missing admin links for Memory Dungeon and Monstrique.

## Issue ↔ roadmap discrepancies fixed

| Project | Found | Fix |
|---|---|---|
| slime-city | Silas reopened #4535 at 11:25 UTC. The playtest sync re-closed it at 11:39, because the `keep_master_issue_open` hold had been lifted while t-108..t-119 were still open. The same thing happened on 2026-12-03. | Hold restored; #4535 reopened |
| shifting-desks | Ending art t-041 was untouched since 2026-11-22. Reviews t-046 and t-049 were stale for 16-18 days with no PR. | t-046 and t-049 returned to ready with reconfirm notes; hold added; #4150 reopened |
| emperor-of-dust | t-074: 42 rerolled plates rendered but never curated or wired, untouched since 2026-11-22 | Hold added; #4142 reopened |
| game-of-captains | 216 finished renders never curated or wired | New t-048 and t-049; hold added; #4182 reopened |
| chessweeper | t-011 sat in review for 11 days, but kind_robots#5647 had merged on 2026-11-23 | t-011 done with PR evidence |
| playbook-kit | Conductor still showed `active` after Silas's 2026-11-12 close | Set to `finished`; removed from priority.yaml |
| rebel-button | Issue closed while the project is `active` | Owner exception: the issue stays closed (briefly reopened in error) |

All other indexed projects already agreed: active ones are open, and playtest ones are flagged and closed with only `playtest_iteration` quest-board work open, per Silas's 2026-12-03 rule. Paused and retired projects keep their closed issue of record.

## Art: did every render find its forever spot?

About 33.5k ledger cells across 34 projects were checked. Each game was checked against its own delivery mechanism: receipt maps, manifests, static files, media-host HEAD checks, `entity_art` bindings, and ArtJob-id maps. Stale PENDING/RUNNING/blank cells in 9 ledgers were refreshed with `enqueue_art_requests.py --status`. Every one was DONE, and its ArtImage id is now recorded.

**All placed** (or only expected trials and rerolls left over): zuzu-gamebook, zuzu-pinball, storybook, crystal-street, bespoke-abode, hybridizer, rainbow-bullet-hell-space-princess, cthulhuquarium, hopeful-hues, ruler-hooked, tarot-studio, monstress-convention, kr-arcade, interface-vision, deepheart, weird-humboldt (except event slots, below), and the retired comet-city-academy, every-villain-tactics and villain-tactics. The retired projects' art is recorded in their ledgers, and Superfamous reuses Comet's.

**Rendered but not delivered or wired** (recorded on the owning task):

- save-the-plumber t-024: 12 skies and vistas already referenced by code return 404. Also t-025 (cutscene loops) and t-032/t-033 (Kelpglass and Boneyard tiles).
- memory-dungeon t-023, t-045 and t-080: 25 Earth photos, 16 Hoshimori gallery faces and 8 Briar quest plates return 404.
- game-of-captains t-048 and t-049: 86 renders for existing slots, and 130 that need a slot or a recorded retirement.
- emperor-of-dust t-074: 42 rerolls, plus one quest failure plate with no usable take.
- slime-city t-112 (6 signature powers) and new t-120 (5 token moods).
- superfamous t-027, t-034 and t-021: prototype UI (28), event deck (16), card kit and tokens (64). Not yet bound.
- hybridizer new t-012: the delivered homepage highlight isn't wired.
- shifting-desks t-041: the art exists; per-ending badges for 8 endings remain.
- playbook-kit t-009 and t-017 (finished project, history only): 19 Lantern Ferry plates, and the Ecotone weekend-event slots, which have no display spot.

**Owner calls, resolved the same day** (Silas: "we'll need new art for anything missing ... submit new art and clear"):

- deepheart: the game is being rebuilt for multiplayer. The 41 private romance plates (275221-275261) may become a rare collectible (CONTROL.md). There is no unlock-screen gap.
- New renders submitted for every missing slot, in follow-up ledgers dated 2026-12-04:
  - Space Couch: the 51 consequence outcomes that were never commissioned (`game-of-captains/art/CONSEQUENCES-MISSING-2026-12-04.yaml`, jobs 81108-81162). Wiring is under t-048 and t-049.
  - Emperor: q-d42-cave-forage-failure v4 (job 81087, ArtImage 286268; the hungry revolutionaries are still missing, so curate it), plus notice, success and failure plates for the 3 quests that never had art (jobs 81088-81096). Ledger: `emperor-of-dust/art/QUESTS-GAPS-2026-12-04.yaml`; export and wire under t-074.
  - Memory Dungeon: earth-10, earth-21 and earth-30 (jobs 81097-81099), from the game's own chronicle.ts prompts. Ledger: `memory-dungeon/art/EARTH-CHRONICLE-GAPS-2026-12-04.yaml`; deliver them under t-023.
  - Zuzu Showdown: the coyote ending, retaken from a head-and-shoulders crop so Kontext can't redraw the missing hand (jobs 81148, 81151, 81154 and 81157). Ledger: `zuzu-showdown/art/COYOTE-ENDINGS-2026-12-04.yaml`. To ship one, copy the keeper under its `coyote-ending-N` key in T021-ENDINGS.yaml.
  - Shifting Lands: the 9 outcomes rejected three times, 2 takes each (jobs 81163-81180). The prompts were rewritten to name a few animals with their faces described, with bare unmarked surfaces so no lettering appears. Ledger: `zuzu-shifting-lands/art/OUTCOME-RETAKES-2026-12-04.yaml`, under t-044.
  - Downward Mobility: the 8 missing per-ending badges (jobs 81100-81107). Ledger: `shifting-desks/art/ENDING-BADGES-2026-12-04.yaml`; wire them under t-041.
- Cleared as spares, kept in the ledgers with no action owed:
  - Crystal Street arcade and week key art.
  - The 21 Zuzu Gamebook KEEP motifs.
  - The Rainbow guardian poses and the X4 card and foreground.
  - The kind-oracle and pocket-pet-robot style trials, parked until those games exist.
