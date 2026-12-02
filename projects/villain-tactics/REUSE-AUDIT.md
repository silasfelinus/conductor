# Villain Tactics — reuse audit (2026-12-02 PT)

What survives from Prom of Doom (`comet-city-academy`), Every Villain Tactics (`every-villain-tactics`) and Slime City, based on a read of Kind Robots `main` at 9eccafdd. Paths are in Kind Robots unless noted.

## Verdict in one line

Keep all of the **people, story data and art**; keep Slime City's **rules shape, evolution-as-data idea and Tower run structure**; leave the **grid-tactics engine and the 30-day day/night loop** behind (they stay playable at their old routes, untouched).

## Slime City: infrastructure

| Piece | Where | Decision |
| --- | --- | --- |
| Clash battle rules (5 lanes, 2 plays, lane strikes, L1→L3 on play, hand discard, seeded commands) | `utils/slimeCity/clash.ts` | **Shape reused, code not shared.** Clash is hard-wired to Slime City: closed `TeamId`/`Keyword` unions, ~108 card-ID special cases and a global catalog. Villain Tactics has a lean engine with the same shape (`utils/villainTactics/battle.ts`); Slime City is in playtest and is not refactored under it. |
| Evolution DSL (stages as data, generated rules text) | `utils/slimeCity/evolutions/dsl.ts` | **Principle reused**: VT effects are a smaller, typed vocabulary in the same style. Porting more DSL actions (choose-one L3, death triggers) is t-004. |
| CPU | `chooseClashCpu` | Re-done as a 1-ply evaluator (`utils/villainTactics/cpu.ts`). |
| Tower run (12 floors, routes, modifiers, relics, drafts, removal, upgrades, authored encounters, bout resume) | `utils/slimeCity/allianceTower.ts`, `towerEncounters.ts`, `towerBoutSave.ts` | **Pattern for Road to Graduation** (t-073/t-076). Shredder's Blessing and Double Exposure are exactly the Shrink Ray and Auto-Evolver gadgets. Its code depends on Slime City `TEAMS`/packs; port it rather than import it. |
| Bespoke quests, saves, scrapbook and settings | `utils/slimeCity/progression.ts`, `storySave.ts`, `endings.ts` | **Not reused**: VT uses the shared registries instead (`utils/quests`, `utils/gameSaves`, `utils/achievements`, `utils/collectibles`, `utils/community/rooms.ts`, Playbook Kit settings/scrapbook). |

## Prom of Doom + Every Villain Tactics: content

| Asset | Where | Use in Villain Tactics |
| --- | --- | --- |
| 48 identities (names, pronouns, backstory, student/hero/villain personas with stats, focus, method, decisions, sidekick and romance lines) | `utils/cometAcademy/identityArcs.json` | **The roster.** Leads, partners, card names and flavor. In use in v1. |
| 48 powers + origins/affinities | `utils/cometAcademy/specialPowers.json` | Signature card names; affinity → card family. In use. |
| Rivals, foil, two partner candidates per preset | `utils/everyVillainTactics/personalCasts.ts` | **Versus presets** (chosen partner joins you, the other joins the foil). In use. |
| 48 henchman species + captains | `utils/cometAcademy/villainHenchmen.json` | Villain crew cards (in use); Graduation monsters. |
| 48 lieutenants (offer/surrender/defection) | `utils/everyVillainTactics/lieutenantTerms.ts`, `signatureLieutenant.ts` | Act 1 bosses / elites. |
| Signature tactics (family, damage/heal/guard/pull/suppress/mark) | `utils/everyVillainTactics/powers.ts` | Source for the eight card families; authored card twists (t-004). |
| Campus/town map (24 sites, graph) and district encounters | `utils/cometAcademy/cityMap.ts`, `districtEncounters.ts`, `lateLocations.ts` | Graduation map nodes and mystery scenes. |
| Night cases, mission offers, villain omens, 8 masterminds + accomplices, prom finale | `nightCases.ts`, `missionOffers.ts`, `villainSigns.ts`, `campaign.ts` | Mysteries, Act 3 bosses, ending beats. |
| Relationship model (trust, courting, romance, triads, compatibility) | `utils/cometAcademy/relationships.ts` | Bond/date-night state (t-075), trimmed to the partner. |
| Shared unlock ledger (presets first) | `utils/cometAcademy/originGates.ts` | Keep as is; add a Graduation run key (t-074/t-077). |
| Science Wing Lockdown scenes | `utils/everyVillainTactics/scienceWingScript.ts`, `personalScienceScenes.ts` | Mad Science Lab flavor. |
| Narrator/relationship contract | conductor `projects/every-villain-tactics/NARRATOR-REWRITE.md` | Still governs partner narration and consent. |

## Art (nothing re-rendered that already exists)

| Set | Count | Use |
| --- | --- | --- |
| Public identity portraits `/comet-city-academy/identities/<sig>/…` | 288 (48 × student, outcomes hero/villain/partner/betrayal/student) | Leader, partner and signature card art (v1, 48/48 with fallbacks) |
| Private hero/villain reveals | ~95 (`PAINTED_EVT_REVEAL_ART`) | Higher-quality leader art (needs the authenticated art store) |
| Private lieutenant + henchman paintings | ~96 (`PAINTED_EVT_SUPPORT_ART`) | Crew cards, elites |
| Arena paintings | 106 (`mapArt.ts`, verified receipts) | Battle backgrounds by venue |
| Districts, incidents, encounters, endings, finale plates, mastermind portraits | ~55 public | Graduation map nodes, mysteries, bosses |
| Student moods, recruit emotions, relationship/patrol/location receipts | ~250 private | Mystery and date-night scenes |

**New art needed** (t-089 and the origin waves): basic card faces (hero/villain variants), origin tricks, decision cards, hero crews, bond scenes, gadgets, node tokens and lab scenes.

## Left behind (still playable at the old routes)

Grid/LOS tactics (`combat.ts`, `training.ts`, `studio.ts`, `stageRules.ts`, lair maps), the level and cutscene editor, the 30-day day/night loop (`rules.ts`), EVT checksummed saves and the per-origin battle scripts. The scripts remain a story mine for mysteries and boss scenes.

## Old roadmaps

Both projects are retired, not erased: their roadmaps, histories and task receipts stay intact, and their open work is superseded by this project unless re-homed here. Re-homed: preset/partner/rival casting, henchman crews, lieutenants, the shared ledger, the narrator/consent contract, and identity art. Not carried over: 48 six-level Crossfire scripts, 96 tactical levels, the community level editor, and the 30-day patrol/anchor/ending content (mined later as mysteries, not rebuilt).
