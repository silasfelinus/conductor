# Superfamous: reuse audit (2026-12-03 PT)

What carries forward from Prom of Doom (`comet-city-academy`), Every Villain Tactics (`every-villain-tactics`), Villain Tactics (`villain-tactics`) and Slime City.

**Basis:** this is built on the Villain Tactics audit of 2026-12-02 (`projects/villain-tactics/REUSE-AUDIT.md`, a read of Kind Robots `main` at 9eccafdd) and the Conductor roadmaps. Kind Robots code was not re-read for this pass. Task t-001 verifies every row against current `main` and replaces the descriptions with real IDs. Paths are in Kind Robots unless noted.

## In one line

Keep all of the **people, story and art**. Keep the **sealed-allocation idea and the bidding heart** Villain Tactics arrived at. Leave the **personal decks, card evolution, grid tactics, 30-day loop and permanent unlocks** where they are, still playable and untouched.

## Retain as is

| Existing work | Where | Use in Superfamous |
| --- | --- | --- |
| 48 identities: names, pronouns, backstory, student / hero / villain personas, sidekick and romance lines | `utils/cometAcademy/identityArcs.json` | The shared NPC deck and the grand villain pool. Persona lines become role flavor. |
| 288 public identity portraits (48 characters across student, hero, villain, partner, betrayal outcomes) | `/comet-city-academy/identities/<sig>/` | Role-specific NPC card faces with no new renders: hero outcome for Sidekick, villain for Nemesis and grand villain, partner for Love Interest. |
| About 95 private hero and villain reveals | `PAINTED_EVT_REVEAL_ART` | Grand villain reveal and finale art. |
| Eight masterminds with accomplices, portraits and finale plates | `utils/cometAcademy/campaign.ts` | The first grand villain schemes. |
| 48 henchman species with captains; 48 lieutenants; about 96 paintings | `villainHenchmen.json`, `lieutenantTerms.ts`, `PAINTED_EVT_SUPPORT_ART` | Henchman and Scheme cards; lieutenants as mid-game threats. |
| 106 arena paintings; about 55 district, incident, encounter and ending images | `mapArt.ts` and public sets | Opportunity card art and board backdrops. |
| Narrator and relationship consent contract | conductor `projects/every-villain-tactics/NARRATOR-REWRITE.md` | Governs which NPCs can be a Love Interest. |
| Roster editorial contract (varied ages, bodies, silhouettes, comic personalities) | conductor `projects/villain-tactics/HERO-REDESIGN.md` | Still governs how the 48 are presented. |
| Shared registries: quests, game saves, achievements, collectibles, community rooms, Playbook Kit settings and scrapbook | `utils/quests`, `utils/gameSaves`, `utils/achievements`, `utils/collectibles`, `utils/community/rooms.ts` | The main-game standard, with no bespoke copies. |
| Dimensional painted style ("style A") on the Krea 2 lane, chosen 2026-12-03, and the roster renders in rounds 2 and 3 | conductor `projects/villain-tactics/art/` | Starting house style and NPC card art candidates. |

## Adapt

| Existing work | Where | Becomes |
| --- | --- | --- |
| 48 signature powers with origins and affinities | `utils/cometAcademy/specialPowers.json` | The discoverable power deck, re-statted with attribute and morality requirements. The six origins become Origin cards. |
| Signature tactic families (damage, heal, guard, pull, suppress, mark) | `utils/everyVillainTactics/powers.ts` | A small typed vocabulary for power and NPC effects. |
| Night cases, mission offers, villain omens, district encounters, 24-site city map | `nightCases.ts`, `missionOffers.ts`, `villainSigns.ts`, `districtEncounters.ts`, `cityMap.ts` | The Opportunity deck: Patrol, Media and Scheme cards, each with a heroic and a ruthless resolution. |
| Relationship model (trust, courting, romance, compatibility) | `utils/cometAcademy/relationships.ts` | One flag per NPC: can be a Love Interest or not. No meters. |
| Authored rival, foil and two partner candidates per character | `utils/everyVillainTactics/personalCasts.ts` | Pair bonuses between NPCs on one tableau, and the source for Nemesis's Partner in Legacy. |
| Villain Tactics quest-allocation engine and one-ply CPU (hidden allocation, simultaneous reveal, renown race, seeded commands) | `utils/villainTactics/battle.ts`, `cpu.ts` | The nearest existing code to sealed bidding. Reuse the patterns; share code only if it comes free of card assumptions. |
| Villain Tactics rising action count and partner team-up card | conductor `projects/villain-tactics/DESIGN-BRIEF.md` | The token curve (3 to 6) and the Love Interest duo effect. |
| Gadgets (Shrink Ray, Auto-Evolver and others) and their nine tokens | Villain Tactics brief and `CARDS-ROUND-1` | Support market cards, re-statted. |
| Slime City challenge and save infrastructure | `utils/slimeCity/` | Asynchronous sealed multiplayer. Port the pattern; Slime City is in playtest and is not refactored. |
| Slime City Tower (floors, routes, modifiers, relics, drafts) | `utils/slimeCity/allianceTower.ts`, `towerEncounters.ts` | Legacy mode structure. |
| Science Wing scenes and per-origin battle scripts | `scienceWingScript.ts`, `personalScienceScenes.ts` | A story mine for encounter and headline text. |

## Archive (kept, playable, not carried forward)

- Grid and line-of-sight tactics, the level and cutscene editor, 96 tactical levels and the 48 six-level Crossfire scripts.
- The 30-day day/night loop and academy timetable.
- Villain Tactics personal decks, 20-card lists, the three-level evolution catalogue, the deck builder and the Graduation Run as designed.
- Permanent identity unlocks and the presets-first unlock ledger (`originGates.ts`). Superfamous games are independent, so nothing reads it; existing saves are untouched.
- Every Villain Tactics checksummed saves.

## Open items for t-001

- Which Villain Tactics art jobs are still queued, and which finished renders fit Superfamous cards. Stop only work that has no use here.
- Pick the experiment's 12 NPCs, 24 powers, 24 opportunity cards and 3 villains by real ID.

Checked 2026-12-03: no open Kind Robots pull request builds the superseded card battler.
