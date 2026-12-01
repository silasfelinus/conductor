# Slime City card fun pass (2026-12-01)

Owner direction from Silas, 2026-12-01 PT, after opening about twelve packs with superkate. Only the two of them play right now. He will follow up with card-by-card notes; those notes refine this plan and win over anything here that conflicts.

> "we have a problem with gear, and to a lesser extent traps, still not feeling as fun as the fighters. They rarely seem to provide interesting questions, and are often just: does or does this not have the power to make a difference in destroying the opposing creature. ... most of them have felt like gear, and it's underwhelming. The problem is that gear still feel less powerful than a full slot blocked, as it invariably means I am now dedicating two cards to one lane, which must get at least a two card gain to break even. So we need funner gear and a better gear/character ratio."

The rest of the message, in short: mythics should feel mythic. Reset the collection so alliance decks build only from the base faction set, keeping cards already opened from packs. Tap effects and the more interesting mechanics aren't getting played. Mobility does almost nothing; it would suit the catgirls. Add cards that upgrade cards in hand or graveyard, and a Scorch-style late bloomer (Solforge's 0/8 dud that is clutch at level 2 and giant at level 3). Each faction gets holy-fuck cards and ways to remove them. Bloodfairies get a charm mechanic. Lizard armor works. Anarkiss needs wow cards, and its Volatile rule must be spelled out. Widen the gap between levels so threes are impressive and every L3 has a wow factor. Add a few cards that trash cards from a deck, and ways to change the number of starting cards.

## What the numbers showed

| Fact | Value |
| --- | --- |
| Catalog | 300 cards: 114 fighters, 92 spells, 51 traps, 43 gear |
| Pack pool before this pass | 130 cards, **18 fighters (14%)**; rare slot was 78% non-fighters |
| Base collection before reset | 170 = six 20-card starters (120) + 30 faction padding + 20 mercenaries |
| Gear effects | 28 of 43 gear are `grant` (hand a keyword to the wearer); the rest are flat +power/+armor |
| Traps | all 51 use the same snare handler: 32 deal damage + stun, 19 deal damage |
| Volatile | fixed burst of 1 (2 on a few cards, hard cap 2) to the fighter across, else the rival boss. Level and power boosts do not change it; only Sparkler Corset gear adds splash at L2/L3 |
| Tap abilities | 19 fighters across 300 cards |
| Mobility (`shift`) | 2 uses in the whole catalog |
| Upgrade other cards (`promote`) | 2 uses, hand/deck only; nothing touches the discard pile |
| Deck trash, hand-size change, charm, mythic rarity | none exist |
| Level curve | median fighter L3 is ~2.1x its L1 stats; 38 of 114 fighters have no authored L2/L3 stage (stats only) |

## Landed now (kind_robots, slime-city/t-077)

1. **Collection reset.** The base is exactly the six 20-card starter decks (120 cards, five of them carrying one mercenary). The 50 padding cards (30 faction, 20 mercenary) are pack unlocks again. Older saves drop them once, stamped `collection: 2`; anything opened from a pack is kept, and a relocked card opened later stays owned. Saved decks that held a relocked card are trimmed by the existing client collection check. I locked the 20 mercenaries too, reading "only buildable from the base faction set" literally. Restoring them is a one-line change in `baseCollection.ts`.
2. **Fighter-forward packs.** The rare slot is a fighter two packs in three and the middle slot is always a fighter while the pool has one, so a pack is now at least half fighters on average, up from about one card in seven.
3. **Volatile spelled out.** Card faces read `Volatile N: deals N when it dies.` (faces have a 160-character limit). The glossary gives the full rule: who it hits, and that level and boosts do not change it.

## Workstreams (tasks t-078 to t-081)

### t-078: engine primitives the new cards need
Add these to the evolution DSL and the CLASH handlers, with CPU scoring, replay determinism and tests:
- **charm** (Bloodfairies): take a rival fighter and put it in an empty friendly alley, stunned, with power 0 until your next turn (it is enamored). It fails if you have no empty alley. Limit it by level or life, e.g. L1 charms life ≤4, L3 any non-mythic.
- **prowl** (catgirls mobility keyword): once per turn, before striking, step to an adjacent empty alley. Pairs with `shift` effects that push or pull rivals.
- **trash** (deck mill): remove the top N cards of a deck from the match, yours or theirs. Self-trash payoffs (Undertow drowning their own archive) make it a question rather than pure hate.
- **hand size**: a lasting +1/-1 to a side's draw (Exchange futures, Undertow fog), plus an opening-hand modifier (start with 4/6/7) from a card or power.
- **promote from discard**: return a played card from the discard pile to hand at +1 level, or level up a card in hand. Extends the current `promote` to cover hand, deck and discard.
- **answers to big cards**: `banish` (leaves the match, no death triggers) and `devolve` (drop a fighter one level and lose that stage's abilities). Every crew needs access to at least one.
- **late-bloomer curve**: allow a crafted L1 of 0 power with high life and a steep L2/L3 (beyond today's chimera/juggernaut tweaks), for the Scorch-style card.

### t-079: gear and trap redesign (fighters first, again)
Principle: a gear card has to be worth a whole play slot, never a tax that stacks two cards in one alley.
- **Target ratio:** at least 60% fighters in each 40-card crew (today 15-17 of 40), at most 4 gear and 4 traps per crew. Convert the surplus into fighters, following the t-051 pattern (Shredders, Spiked Choker, Razor Spurs, Ninth Life Collar).
- **Gear that asks a question:** gear that jumps to an adjacent ally when its wearer dies (no 2-for-1 loss); gear that works as a weak fighter if played into an empty alley (a "rig"); gear that grants a tap ability (choose to give up the strike for an effect); gear whose payoff depends on placement (wearer between two allies, or alone).
- **Cut flat stat sticks.** Plain +power/+armor gear and `grant`-only gear either get a rider that creates a decision or become fighters. Ironjaw armor stays; Silas called it thematic and working.
- **Traps:** today there is one trap handler. Make traps vary by what they do to the victim: push it to another alley, charm it, trash a card, steal a level, or fire on a condition other than "next foe here".

### t-080: mythic tier and "holy fuck" cards
- Add `mythic` rarity. The rare slot upgrades to a mythic about one pack in eight. Mythics get a distinct frame.
- Two mythic or holy-fuck cards per crew plus two mercenaries, each with an L3 that changes the board, plus at least one answer card per crew (banish/devolve/charm/trash) that can deal with them. Starting concepts; Silas's card-by-card notes override:
  - Catgirls: a prowl mythic that strikes from any empty alley; a "nine lives" matriarch who returns once at L3.
  - Bloodfairies: a headliner who charms the strongest rival at L3; an encore card that promotes cards from the discard pile.
  - Ironjaw: the Scorch-style late bloomer (a 0-power cold egg with high life → hatchling → apex lizard whose L3 arrival hits the whole row).
  - Anarkiss: a ringmistress whose presence doubles every Volatile burst; a final-act firework that bursts everyone. Gives the crew its wow cards.
  - Undertow: a drowned archive that trashes from both decks and grows from it; a fog that shrinks the rival hand.
  - Meat Exchange: a futures broker that adds a card to your hand each turn and takes one from the rival at L3; a contract that steals a level.
  - Mercenaries: a graveyard promoter; a neutral banisher.
- Mythic art is pre-approved under the standing Slime City art direction. Queue it once the card set is settled.

### t-081: wider level curve and an L3 wow on every fighter
- Raise the L3 budget and caps (follower budget L3 22 → ~26 and 38 → ~44, life and attack caps to match). Re-run the CLASH CPU sweeps and hold every crew at 45-55%.
- Give each of the 38 fighters with no authored stage an L2/L3 with a real ability. Audit the rest for L3 stages that are only stat bumps with a small rider.
- Decide whether Volatile should scale with level (burst 1/2/3). Recommended: yes for Anarkiss fighters, paid for out of their budget, with the ringmistress mythic as an amplifier. Settle it in the sweeps.
- Tap visibility: Silas noted taps are not getting played. Make tap-ready fighters obvious on the board and in the hand preview, and make sure the CPU uses taps so they appear in play.

## Gates
Reversible content, balance and progression work. The collection reset was owner-directed. No deployment, schema, real-money economy or publication change is authorized. Fun acceptance stays with Silas (t-014).
