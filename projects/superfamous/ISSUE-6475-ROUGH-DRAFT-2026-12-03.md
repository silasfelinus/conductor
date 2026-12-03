# Superfamous: rough draft as first filed on kind_robots#6475 (2026-12-03 PT)

Archived copy of the master issue body before the design review rewrote it. It is the first agent condensation of Silas's 17-section rough draft and is kept as the record of his direction. Current design: [DESIGN-BRIEF.md](DESIGN-BRIEF.md).

---

# SUPERFAMOUS — rough design & roadmap

*With great power comes great publicity.*

**Status: design exploration / critique-first.** Owner direction, December 3, 2026: Superfamous is the new plan, replacing Villain Tactics (#6389), which itself followed Prom of Doom (#4181) and Every Villain Tactics (#4407). This is a fresh game, not a rename of the old card battler. Preserve predecessor code, saves, illustrations and authored material. Do not interpret this draft as approval to implement every suggestion or commission a full art catalog. The next design agent should independently critique it, propose improvements and identify a small playable experiment before committing to production.

## Vision
A competitive superhero character creator disguised as a digital board game. Start as a nobody with fledgling abilities and spend a game becoming a distinctive hero, villain, antihero or influencer. Discover powers, build an engine of relationships and equipment, compete over opportunities, confront a shared antagonist and fight for attention. Being good and being famous are different things. Save the city, exploit it, or become its biggest problem; make sure somebody gets the headline.

Inspirations: Dominion (purchases/engine building), Smash Up (combinatorial variety), Hearthstone and SolForge (distinctive powers), Vampire: The Eternal Struggle's Game of Malkav (psychological uncertainty, not its underbid rule), Slay the Spire and Slime City Tower (extended runs), Armello (elegant digital tabletop presentation). Do not force traditional combat decks or evolution mechanics into this game.

## Established owner direction
- Name: **Superfamous**. Satirical, playful, colorful superhero celebrity culture; morality independent of Renown.
- Every game is independent. No persistent playable characters, inherited powers or metaprogression advantages. The final character may be a souvenir only.
- Standard: approximately 20 minutes of active play, escalating rounds, CPU and asynchronous multiplayer. Legacy is a longer self-contained roguelike version using the same core rules, not persistent character progression.
- Six attributes: Strength, Psychic, Magic, Intellect, Agility, **Rizz**. Start with one or two levels in initial specialties. Attributes influence duels and unlock powers.
- Discoverable powers have requirements combining attributes, morality and possibly NPCs, items or encounters. They should change the rules, not simply inflate numbers. Example: Psychic 2 + Magic 1 unlocks eligibility for Astral Projection. Vampirism is a negative-morality power concept. Psychic information power: see opponents' plays before making one's own choice.
- Each round, receive bid/action tokens and secretly allocate them to shared opportunities: power-up, attribute improvement, NPC draft, support deck, patrol, quest, media opportunity, confront villain/henchmen, etc. Use existing Prom of Doom patrol and quest material.
- Contested opportunities resolve as superhero duels tied to a relevant attribute. Skill matters, with a small random element so underdogs have a chance. Plot Armor is a separate spendable resource for duels, villain confrontations and disruptive effects. **No underbid/counter bonus for spending less.** A one-point hedge must remain worthwhile.
- The existing 48-character roster is the shared NPC deck, including the pool from which the grand villain is selected. Players create their own protagonists instead of selecting one of the 48.
- Players draft and assign NPCs to their OWN relationship slots, including their personal nemesis and nemesis's partner. No opponents assigning hostile NPCs to others. All personal NPC roles confer usable benefits. The grand villain alone is an automated shared antagonist.
- NPC role labels can change with morality. Roles: sidekick/henchman, romantic interest, personal nemesis, nemesis's partner, super team/syndicate. Each NPC has a distinct effect depending on its role. Nemeses and their partners can block another player's actions or create strange game-wide changes, e.g. everyone gains Plot Armor. Keep assignments simple.
- Final Renown combines powers, support points and accomplishments, especially fighting the grand villain and henchmen. Endgame must feel like the player has built a unique superhero with a history and supporting cast.
- Visual direction: elegant, painterly, tactile adaptation of a physical board game. Armello-like sophistication without anthropomorphic characters; preserve the SUPERFAMOUS Hollywood hillside sign. Colorful but not Hearthstone/gacha gloss. No web-app menus; counters look like counters, cards like cards, and the board is the interface. Fit mobile/tablet/desktop.

## Provisional mechanics to challenge
**Round:** reveal illustrated opportunities and villain activity; replenish tokens; commit bids and Plot Armor privately; reveal/resolve contested opportunities; grant rewards and encounter choices; buy/develop assets; advance antagonist and round. Eight rounds and two to four players are initial hypotheses, not finalized limits. Consider actions escalating 3/4/5/6 across pairs of rounds. Uncontested bids succeed if requirements are met.

**Duel:** relevant attribute + bid tokens + Plot Armor + power/NPC modifiers + bounded luck. No underbid bonus. Consider how bid loss, ties, multiple contestants, defensive effects and information powers work. Preserve sealed commitments, server-authoritative resolution and minimal async waiting. Psychic foresight is a genuine reveal-before-choice effect, not merely a stat buff; investigate cost, scope, timing and multiple psychics without revealing private data to ineligible players.

**Power discovery:** provisionally attributes 0–5; powers enter eligible discovery pools rather than automatically granted. Examples: Powered Armor (Intellect 3 + Strength 1, substitute Intellect in physical duels), Technomancy (Intellect 2 + Magic 2), Viral Sensation (Rizz 3, publicity), Mind Control (Psychic 3 and negative morality), Healing Touch (positive morality), Vampirism (negative morality). Explore alternate discovery routes through NPCs or events. Morality provisionally −5 to +5; heroic and villainous paths should both be viable, with changes grounded in actual choices.

**NPCs:** draft from shared pool (draw-three/choose-one is a candidate); assign an available role on your own board. NPCs should be unique within a game unless a deliberate rule says otherwise. Romance respects compatibility and consent. Team size, role capacities, activation costs and cooldowns are open. Keep Standard free of elaborate relationship meters and autonomous personal enemies. Example inventor: sidekick discounts gadgets; romance unlocks collaborative invention; nemesis disables everyone's gadgets for a round; nemesis's partner disrupts one opponent's gadget; team member produces Credits. Nemesis effects can change duel attributes, close opportunities, add Plot Armor, increase publicity or advance the villain's scheme. Global changes should be visible before affected commitments or announced for a later round; targeted effects can resolve with sealed bids.

**Grand villain:** drawn from same roster, removed from ordinary recruitment, changes the scenario through a distinctive master plan, global modifier, escalating schemes, subordinate threats and finale. A Doom Track is a candidate. Vampire outbreak, robot occupation, media spectacle, psychic manipulation and political conspiracy should play differently. Players compete for credit while deciding whether to cooperate against shared threats.

**Economy:** Action Tokens (allocation), Plot Armor (tactical investment), Credits (market purchases), Renown (score), Morality (alignment). Randomized support deck/market, equipment, headquarters, sponsors, publicists and recurring engines. Avoid unnecessary additional currencies. Investigate whether tableau building alone captures Dominion's appeal or whether a small actual deck improves play.

**Media and endgame:** patrols, powers, relationships, sponsorships, celebrity events, staged rescues and villain encounters generate attention. Optional deterministic event-based headlines, comic cover and final dossier: attributes, powers, morality, cast, equipment, accomplishments/failures, score and placement. ComfyUI can provide an optional original portrait; narration should be grounded in the actual game log, not invented accomplishments.

**Legacy:** longer branching map with more advanced powers, escalating antagonists, relationship stories and replayable endings; reuse Tower patterns. No carryover of mechanical benefits between runs.

## Reuse and preservation
Audit Prom of Doom, Every Villain Tactics and Villain Tactics: the 48 identities and existing art, patrol/quest material, settings, narrative encounters, relationship writing, and reusable UI/state code. Reuse Slime City challenge/save infrastructure and Tower architecture where appropriate. Keep historical code, data, saves, asset provenance and receipts intact. Do not continue superseded XCOM/dispatch/card-evolution feature plans simply because they were already on the old roadmap. Old master: #6389. Historical design: https://github.com/silasfelinus/conductor/blob/main/projects/villain-tactics/DESIGN-BRIEF.md

## Design review roadmap (first, not full implementation)
- [ ] Independent creative critique: identify the strongest core loop, failure modes, mechanics to remove, and alternative duel concepts. Preserve established owner choices; distinguish new suggestions from mandates.
- [ ] Specify a coherent ruleset: bidding, losing bids, Plot Armor, timing and psychic reveal protocol, villain pressure, turn budget and endgame scoring. Explore runaway engines, weak-player recovery and viable builds without automatic catch-up or punitive randomness.
- [ ] Reuse audit: inspect actual existing cast, patrols/quests, assets and systems. Identify the best NPCs for initial scenarios and role effects without creating new cast unnecessarily.
- [ ] Propose a small playable experiment and readable tabletop UI layouts (desktop, tablet, phone), informed by the Armello-inspired concept. Prioritize a complete repeatable match and meaningful choices over visual ornament.
- [ ] Present the critique, alternative rules and recommended next design to the owner. Do not treat this rough draft as a mandate for production, mass art generation, or replacement of runtime routes/data.

## Future roadmap outline (provisional, not ready for autonomous implementation)
After design direction is settled, formalize a canonical Conductor project and a scoped implementation roadmap: deterministic core and CPU vertical slice; power/attribute/morality/relationship engines; distinct grand villain scenarios; purchase/support system; asynchronous sealed multiplayer and persistence within games; Legacy; content and original art; full presentation/settings/audio/achievements/scrapbook; adversarial gameplay, balance, security and device QA; main-game-standard handoff to human playtests. No deletion of old assets/saves, no public release implied.

Candidate experiment size: four or fewer players, six attributes, eight rounds, 24 powers, three mechanically different grand villains, 12 NPCs, 24 reused/adapted encounters and a limited support market. These are deliberately adjustable.

## Questions for the fresh agent
What makes the bidding loop addictive? How do we make duels feel like superhero clashes rather than arithmetic? Are Action Tokens and Plot Armor distinct enough? How do losses feel consequential without wasting a round? How do we prevent psychic foresight, early economies or Rizz from dominating? How should attribute progression, powers, NPC roles and villain scenarios interact? Can scoring be simplified while rewarding both character development and accomplishments? Can we make the mobile board legible? What would you cut?

The goal is not to rubber-stamp these mechanics. Find the best game inside them. **Strategic depth, simplicity, replayability and character individuality over feature count.**
