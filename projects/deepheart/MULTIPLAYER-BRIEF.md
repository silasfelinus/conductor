# Deepheart: deckbuilding delves (2026-12-04 PT)

## Owner direction
Preserve the current party crawler as Classic Solo. Build a new multiplayer dungeon-delving deckbuilder with the satisfying Dominion play/draw/buy/discard/shuffle cycle, fighting monsters from hand and competing for loot/experience while descending. Also build a distinct Slay the Spire-inspired solo run using the same card evolution mechanic. Existing fifty-character roster, forty-enemy bestiary, art and dungeon lore are starting material, not mandatory story gates. Keep the existing moral tradeoffs and personalities where they produce interesting choices. Use original names, text and art.

## Proposed competitive prototype
2–4 delvers, human or CPU, each with an asymmetric hero and small starter deck. Begin with a proposed 10-card deck, five-card hand, one action and one buy plus printed effects; resources include attack, guard and gold, earned rather than free. Phase order: play action cards (draw/chain when allowed), assign attack/guard against a visible monster or room, buy cards from shared market, discard played/unplayed cards, refill hand (shuffle discard only when draw pile runs out). Acquired cards go to discard unless explicitly stated. Allow enough basic actions to avoid hands that do nothing. Killed monsters provide treasure and XP; failed fights cause wounds/fatigue with recoverable costs, not player elimination. Shared market and monster row allow drafting competition and tactical denial; test alternate turn order fairness. Descend when the shared floor's objective is fulfilled (or bounded round clock), deeper floors unlock stronger cards and monsters. Three depth bands, escalating bosses, end at final boss/round cap; provisional score from banked loot and XP with clear anti-double-counting, explicit ties. Prototype 25–40 minutes; simulate snowballing, stall and viable noncombat buys. Don't hardcode final numbers before balance evidence.

## Card evolution (common to both new modes)
Stable card family IDs, per-copy instance IDs, three tiers with independently authored rules/art. Proposed trigger: earned XP spent at camp/upgrade opportunity or explicit card effect; replace the selected copy in place, never silently grow deck size, never lose ownership or duplicate a card. Test upgrades in all legal zones, caps and resuming upgraded cards. Meaningful branching or tier tradeoffs may be tested; no permanent collection/grind required. Cards include attack, defense, utility/draw, resource, companions and equipment; treasures/curses may clog deck. Market and encounter content seeded per run; store content/rules version. Minimum experiment 6 hero starts, 24 distinct card families, 12 monsters, 3 bosses and 8 room/event cards; reuse existing art then commission missing tier/card backs, portraits, environments, loot and bosses. Broader roster/bestiary integration after proof.

## Solo Delve
Separate roguelike mode, not Classic Solo renamed. Seed a branching route of monsters, elite fights, treasure, merchants, campfires, puzzles and bosses; encounter hand/energy/guard, visible monster intentions, persistent HP, reward draft, buy/remove/evolve cards, relics or companion bonuses. Three layers with distinct bosses and victory/defeat; death ends run, save/resume between actions. Share card definitions, card instance/evolution, deterministic shuffle and effect primitives with competitive mode; use separate economy, turn rules, progression and enemy AI so neither mode is shoehorned into the other. No ongoing multiplayer requirement for this solo path.

## Presentation and completion
Illustrated single-screen launcher: Classic Solo, Solo Delve, Versus CPU, Online, Settings, Achievements, Quests, tutorial. Board centers on the dungeon and monsters, player hand at bottom, shared market and opponents visible without clipping; click card for details/evolution. Art-led dungeon atmosphere not a text form. Admin deck/bestiary review by type/tier, unique art, feedback and regeneration via standard ArtJobs. Reuse delivered canon assets; no placeholders counted as final. Test deterministic seeds, varied market/monsters, card conservation, no infinite draw/action loops, legal targeting, resource accounting, fairness, human/CPU legal action parity, classic save regression, mobile/tablet/desktop. Follow shared multiplayer contract in game-of-captains/MULTIPLAYER-FOUNDATION.md. First playable CPU and solo runs before content expansion; finish full online and solo modes and return to playtest/normal only with evidence.

## Latest owner acceptance requirements (2026-12-04 PT)
Owner clarification (2026-12-04 PT): Asynchronous play with CPU and/or humans and strong art-first play design are core requirements, not optional polish. Every online match supports any valid mixture of human and CPU seats, including one human plus CPUs. Durable turn state and turn inbox distinguish your turn/waiting/finished; CPU turns advance without requiring another human online; save after every accepted action and resume across devices/days. Show a concise visual recap of missed actions, then the next legal choices; never require all participants online simultaneously. The first playable board is an art-led single-screen game, not a web-app layout. Use original delivered painted assets, large readable art-led game pieces and controls, no SVG art, clipping or page scroll; verify phone/tablet/desktop. Design and verify this from the first playable slice.

## Master issue lifecycle (owner direction, 2026-12-05 PT)
Keep Kind Robots issue #5256 open and unflagged during the rebuild, even though Classic Solo previously reached handoff. Conductor remains active at normal priority. Only after t-027 and all finite expanded-scope work are verified may the project return to playtest and the master issue be flagged/closed. This does not authorize publication.

## Owner direction: one coherent delve (Silas, 2026-12-06 PT)
Verbatim, after the first look at the 2026-12-06 playtest handoff: "The entire gameplay loop is confused. This is supposed to be a dominion style drafting game, but I think the memo changed. We should be picking a crew which gives us a starting deck, but we started with 4 crew and I think 2 is sharper. Then each crew members gets five starter cards. Then there should be a collection of cards to purchase to upgrade your deck, and monsters to fight to get treasure. And renown, Cards are added to the deck as you progress, with increasingly difficult challenges. Help make this all make sense!" Same message: "We can ditch the classic solo. Versus delve and online are the same, you can choose humans or cpus, the next screen should handle that, the vs mode should be first link. Then solo delve, then collections". Classic Solo leaves player paths; Versus CPU and Online merge; this supersedes "Preserve the current party crawler as Classic Solo" above.

Agent diagnosis: the 2026-12-04 brief produced three different games (the Classic party crawler with four companions and menu combat, a Slay the Spire route for Solo Delve, and the Dominion-style Versus), and the Versus board showed hand, market, monsters and rooms as one paged strip of five choices, so the Dominion table never appeared on screen. Each delver's 10-card starter differs from the others by only two cards, and the score mixed loot and XP while XP also paid for evolutions.

### Proposed rules (agent proposal; t-034 asks Silas to confirm or redirect, work proceeds meanwhile)
One ruleset and one table for both seatings. Versus seats one to three rivals, CPU or friends; Solo Delve is the same table with no rivals.
- **Crew:** draft two delvers. Each brings five starter cards shaped by their role (a Guardian brings guard, a Rogue gold and draw, and so on, with one signature card each), so the 10-card starting deck is the crew. Delvers stay unique in Versus.
- **Turn (Dominion):** draw five; play cards for attack, guard, gold and actions; fight one monster from the monster row or clear one room; buy one card from the market row; discard everything and draw five. Bought and earned cards go to the discard pile and arrive when the deck reshuffles.
- **Rewards:** a defeated monster pays treasure (gold now, or a treasure card into the deck) and renown. Renown is the score, kept as tokens rather than cards. A monster you fail to kill hits back with a wound card that clogs the deck.
- **Upgrades:** evolving a card is bought with gold (an alternative to buying a new card), so there is one currency and no separate XP. Tier art stays as delivered.
- **Escalation:** three layers. Market and monster rows draw from the current layer; defeating the layer boss opens the next layer with stronger cards, tougher monsters and bigger renown.
- **End:** Versus ends when the Hollow King falls or the round cap is reached; most renown wins, with ties shared. Solo wins by defeating the Hollow King before the lanterns run out (round cap), and renown is the run's score for replay.
- **Kept from the old modes:** the 50-delver roster as crew, the bestiary as monsters, encounter and room art as rooms, the fairy court and romance plates as collectibles (mature gating unchanged). Classic Solo code, saves and achievements are retained but reachable only from Admin.

### Owner rulings (2026-12-07 PT)
Verbatim: "We should just kill solo delve . The closest we should have is the game vs cpus. But in general, we shall just work on single matches for now. We might make the slay the spire style single player when we have a fully tight game. I say drop xp. I think renown should be earned from cards you've gained and kept in hand, but unlike d9minion, cards that earn renown also should do things for your deck. So a monster defeated adds a new card to your deck. That card is worth renown, but also has some sort of benefit when played, so they aren't dead in the water. Also, defeating monsters is meant to be the main gameplay loop, so we can't just disincentivize it right away."

These replace the matching lines of the proposal above:
- **Modes:** single Versus matches only, against CPUs and/or friends. Solo Delve is retired; a Slay the Spire-style solo may return once the match game is tight.
- **No XP.** Upgrades are paid for with gold as a buy, and certain monsters award a free upgrade as their prize.
- **Trophies are renown:** defeating a monster adds its trophy card to your deck. The card is worth renown and also plays (attack, guard, gold or draw for its layer), so it never clogs the deck the way Dominion victory cards do. Renown counts every trophy card you own at the end: hand, deck, draw and discard (confirmed).
- **Fighting stays the main loop. Fights are automatic by the numbers:** you can fight a monster only when your hand's attack meets its strength, and then it is defeated. No partial damage, no failed attacks, no wounds.

Follow-up verbatim (2026-12-07 PT): "Sure, pay upgrade, or upgrade should happen automatically with certain monsters defeated as a prize. Yes I meant hand/deck/draw/discard. No wounds. Monster fights should be automatic based on numbers. No fails as it shou,d just work or they can't fight them"

### Owner direction: crew of four, merchant and dungeon (Silas, 2026-12-07 PT)
On the Versus setup screen: "This screen needs to be much better designed. Come on. Four way screen split. Large, easy to read. Whole space. Friend avatars and or some coy filler images."

On the first match screen (crew draft over the monster row): "This first screen is unclear. What do the top monsters do? We need a smarter arrangement of crew. I think we should both reconsider the starting hand and deck size, and decide what heroes bring to the table. I really like the idea of each hero bringing their own cards to the deck. I don't need it to be five and five, or even only five, and we might want to consider stats and what makes a crew unique. Cards can be weapons or coins, yes? We use weapons to fight monsters, we use coins to buy gear. Can gear be stacked? It kinda makes sense if we have a crew, but can gear be used as money? Ooh, gear should be burnable for money, or be worth renown at end of game. Some cards are utility, draw discard, upgrade cards? We should use ideas from dominion, they have great ideas for different cards. So in a turn, they go shopping first? Spend money, buy gear. Is there a buy limit? Should there be? Then go fighting. If we have a pool of monsters. Maybe three?with level bosses buried randomly ever so often down the deck? So at the start there needs to be seed8mg of merchant shop and seeding of the dungeon deck. Maybe merchant drafts are done similarly. Say there are five merchant items and three monster piles (random numbers. Flexible). We need elements of magic, magic items, things that really change the game, you should ideally get those defeating the level bosses, but maybe they show up in shop or in encounters. We might want to consider spells or other specials. Easily something to be found in the crew decks. So basically we are using dominion ideas, but the flow involves setting up your deck engine early, by choosing your crew, and then developing variation by crafting your deck and getting treasure. There should be a way to trash cards. Probably an option in the merchant shop. At the beginning of the game, we need to choose the crew. Instead of our group of fifty flat. I think the users should choose each one from a set of four from that class. If we go back to four crew, then we can have muscle, magic, support, wildcard? Then we can be sure that each starter deck has necessities like money and attacks, since each group will parse out the proper elements. Each choice is important."

#### Proposed rules, content version delve-competitive-6 (agent proposal answering the questions above; t-041 is the soft checkpoint, work proceeds meanwhile)
- **Crew of four, one per class.** The 50 delvers split by role into four classes: Muscle (Guardian, Paladin, Warrior, Monk: 15 delvers), Magic (Mage, Warlock, Necromancer, Druid: 13), Support (Cleric, Bard, Alchemist, Scholar: 12) and Wildcard (Rogue, Ranger, Artificer: 10). Each seat picks one delver per class from a private offer of up to four, dealt without overlap between seats. Muscle guarantees weapons, Support guarantees coins, Magic brings spells, Wildcard brings tricks such as trash, scout and steal.
- **Each delver brings their own cards.** There are three starter cards per delver: two class staples and one personal signature card, for a 12-card deck and a hand of 5. Each delver also has one crew passive, a small always-on rule such as "your first weapon each turn +1 attack". The passive makes a crew unique without adding stats screens.
- **Card kinds.** Weapons give attack, coins give gold, and spells cost an action and change the turn: draw, extra actions, extra buys, trash, or play the next card twice. Gear (armour, tools and trinkets) plays free and stacks, because a crew of four wears a lot. Gear is not money, but it can be **burned** from hand for its gold value, or kept for its **renown at the end**. Trophies from monsters keep their t-036 rules.
- **Turn order is free.** Draw 5, then play cards, fight and shop in any order before ending the turn. This lets treasure won from a monster be spent in the same turn, and lets a player shop first when that is the better move. **One buy per turn** by default; spells and some gear add buys. Fights stay automatic: attack meets strength, then the monster is defeated.
- **Merchant.** Five merchant slots are seeded at setup from a larger merchant deck, so each match has its own market, as in Dominion's kingdom. A slot refills when it sells out. The two basics, purse and blade, are always for sale. The merchant also offers **trash a card for 1 gold**, once per turn. Upgrades keep the t-036 rules.
- **Dungeon.** There are three monster piles, with only the top card face up and fightable. The dungeon deck is built per layer, and each layer boss is shuffled into the lower half of its layer. Rooms and encounters (treasure, shrines, a travelling merchant) are mixed into the piles. When a layer's cards run out, the next layer opens.
- **Magic items.** A defeated boss offers a choice of two magic items, game-changing cards such as a blade that plays your next weapon twice or a lantern that draws an extra card every turn. Magic items appear rarely in the merchant and in encounters.
- **End.** The match ends when the Hollow King falls, when the dungeon is empty, or at the round cap. Renown from trophies, kept gear and magic items decides the winner.
- **Screens.** The Versus setup is a four-way split with one large quadrant per seat (t-037). The crew draft is its own full-screen step with four class columns, before any dungeon is shown. The table labels its areas ("Dungeon: beat with attack", "Merchant: buy with gold") so the monster row explains itself (t-030).

### Owner direction: full rules assessment, game over, records and fun (Silas, 2026-12-07 PT)
"We need a full assessment of rules, everything added to the tutorial sidebar with images and section breaks. We need clear choices: if defeating the third boss triggers the end game accounting? Do we have a good game over screen? Are we properly tracking wins and losses. Do we have a leaderboard? Is the layout of turns making sense, and how we display the other turns? We'll need playests once we're got the game loop planned. The crew powers, how many cards are given, etc, plus merchant, costs. And overall strengths and values of monsters and treasure will all need a lot of tweaking, and since this all just got planned, I doubt all the cards are even written yet. Not all crewmembers need to contribute 5 cards. I do think a 15 card deck is about as high as we want to go. But we need to test out different cpu playstyles and crew formats. And also, is it fun? Are there interesting choices, so it is'r just buy the biggest gear and fight the biggest monster you can take every turn. Interesting choices are important."

#### Rules assessment (agent, 2026-12-07; live content delve-competitive-5, kind_robots#6761 and #6767)
**The rules as they stand.** The tutorial sidebar and the in-game How to play panel now carry them as eleven illustrated sections (kind_robots `utils/deepheart/rulesGuide.ts`, `content/channels/arcade/deepheart.md`):
- **Setup:** 2 to 4 seats. A snake draft gives each seat a crew of two delvers, and each delver brings 5 cards (4 basics plus a signature), so everyone starts with 10 cards.
- **Turn order is fixed:** play, then fight, then shop.
  - You start the turn with 1 action and 1 buy. Treasure and trophies play free.
  - You can fight any monster whose attack meets its strength; there is no partial damage.
  - Guard opens rooms for gold, and some rooms grant a free upgrade.
  - Shopping is one buy from the market (costs 2 to 6), or an upgrade for 3 or 5 gold plus the buy.
- **Dungeon and scoring:**
  - There are 9 rounds; a new layer opens every 3 rounds and replaces the monster row, rooms and market.
  - Bosses have strength 10, 15 and 20 and are worth 3, 5 and 7 renown. Ordinary monsters are worth 1, 2 or 3 renown by layer.
  - The deck cap is 60.

**Answers to the direct questions.**
1. **Does the third boss trigger end-game accounting? Yes.** The Hollow King falling ends the match at the end of that round, so every seat gets the same number of turns. Otherwise the match ends after round 9. In 3,000 simulated matches the King fell in 32%. Proposal: keep this rule, but make it a real decision.
   - The CPU should weigh whether it is ahead before ending the game.
   - The results screen should say how the match ended.
2. **Is the game over screen good? No.** Today it is a heading ("Victory" or "The rivals prevail") and one line of scores. The proposal (t-042) is a results screen with:
   - a podium of crew portraits;
   - a per-player renown breakdown by layer and by boss, plus gear and magic items in v6;
   - how the match ended, the three biggest moments, and the win/loss record change;
   - Play again (CPU), Rematch (online) and Back.
3. **Are wins and losses tracked properly? Partly.**
   - Local CPU matches feed quests and one-time achievements, but no running win/loss count is kept.
   - Online matches store each player's outcome on the server, but no record is shown.
   - The proposal (t-043) is a record per player, kept separately for CPU matches (by seat count) and online matches, with best renown and boss kills. It would show in Collections and on the results screen.
4. **Is there a leaderboard? No.** The Arcade has a precedent (the aquarium species leaderboard). Proposal (t-044, after t-043):
   - The leaderboard ranks online results only (wins, win rate over a minimum number of matches, best renown), with a friends view and a global view.
   - CPU results stay as personal bests, since the server cannot verify a local match.
5. **Does the turn layout make sense, and are other turns shown? Not yet.**
   - The rival strip shows only a portrait and a score.
   - CPU turns resolve instantly, with no record of what was killed or bought.
   - Online has a Catch up recap, but local play has nothing comparable.
   - Proposal (t-045):
     - A turn ribbon shows the round (x of 9), the layer and whose turn it is.
     - Each rival's turn plays back as a short feed, for example "Corvin defeated the Skeleton Footman (+1 renown), bought Cleave". The feed uses the same recap data as online Catch up.
     - Tapping a rival opens their trophies and crew.
     - v6 also frees the turn order (t-039).

**Is it fun? Playtest harness evidence.** kind_robots `npm run playtest:deepheart` played 3,000 two-seat matches, 100 per pairing, with seats alternated. The playstyles:
- **cpu:** the house CPU.
- **biggest:** fights the strongest monster it can and buys the priciest card.
- **buyer:** never fights.
- **engine:** buys draw, actions and gold for three rounds.
- **thin:** upgrades instead of buying cheap cards.
- **random.**

| vs the field | cpu | biggest | thin | engine | random | buyer |
|---|---|---|---|---|---|---|
| overall win rate | 74% | 69% | 67% | 66% | 16% | 8% |

Findings:
- **"Biggest" is nearly optimal.** The plain maximiser wins 52% head to head against the tuned house CPU and is even with the engine and thin styles. This confirms your worry: buying the biggest card and fighting the biggest monster is about as good as any plan.
- **Renown has only one source.** It comes only from monsters, so a player who never fights wins 0 to 5% against any sensible style. Buying is never a scoring choice in its own right.
- **Games snowball.** There are 0.68 lead changes per match, and the mean winning margin is 8.5 renown against a mean score of about 10. Whoever leads early usually wins.
- **There are dead turns.** 28% of fight steps offer no fight or room at all, and only 59% offer two or more options.
- **Most matches run to the cap.** 68% end on the round cap; the King's 7 renown is rarely in reach.

**What would create interesting choices** (proposals to build into v6 and test with the harness; t-047):
- **A second route to renown.** Gear stacks, burns for gold now, or is kept for renown at the end (your idea). The tension between scoring now and having a stronger deck is the Dominion green-card tension, which trophies lack today because they always play.
- **Monsters ripen.** A monster nobody takes in a round gains +1 renown, up to +2. The choice is to take a small monster now or let it ripen and risk a rival taking it.
- **A 15-card deck cap, with trash and burn to make room.** Every buy becomes a slot decision, and thin and fat decks become different plans.
- **Boss choices.** A defeated boss offers a choice of 2 magic items (already proposed). The King ends the match, so a trailing player should hold back.
- **Rooms that trade, not just pay:**
  - a shrine that trashes a card;
  - a library that upgrades a card;
  - a travelling merchant that sells one magic item at a premium;
  - a gamble room that draws a curse or a treasure.
- **Light interaction.** Wildcard delvers can claim a monster (a rival must beat strength +2 to take it next turn) or steal 1 gold. Curses already exist as a card kind.
- **Catch-up.** The player furthest behind picks first in each layer's merchant refresh.

**Targets for the harness before human playtests** (any style vs the field):
- No playstyle wins more than about 60%.
- "Biggest" is not the best style.
- A never-fight gear plan wins at least 30%.
- At least 1.5 lead changes per match.
- Mean winning margin under 25% of the winner's renown.
- Fewer than 15% of fight steps are dead.
- At least 70% of turns offer two or more meaningful options.
- The King falls in 50 to 70% of matches, and match length stays under 15 minutes against CPUs.

**Crew formats to compare** (t-046, after t-038). The deck cap is 15, and not every delver brings 5 cards:
- **A:** 4 delvers × 3 cards = a 12-card start.
- **B:** 4 delvers bringing 4 (Muscle), 3 (Support), 3 (Magic) and 2 (Wildcard) cards = a 12-card start.
- **C:** 2 delvers × 5 cards = a 10-card start (today's format, as a control).
- **D:** 3 delvers × 4 cards = a 12-card start.
- Hand size is 5 in every format. Each format is measured on the targets above, on starting-hand dead rate (no attack or no gold) and on the first-buy turn.

**Content still to write (t-048).** The v6 card list does not exist yet:
- 4 class staple cards (one per class);
- a signature card and a crew passive for each draftable delver (12 delvers today; up to 50 cast);
- about 20 merchant cards across weapons, coins, spells and gear, with burn values and renown values;
- 6 to 10 magic items;
- encounter rooms, including the trading rooms above;
- monster strength and renown tables for three piles per layer.

Human playtests (t-049) come after the harness meets the targets. They are the post-gate playtest, with you and the kids playing full matches.
