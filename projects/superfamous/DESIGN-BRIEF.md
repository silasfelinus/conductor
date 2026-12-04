# Superfamous: design brief and review (2026-12-03 PT)

*With great power comes great publicity.*

**Status:** design reviewed; a small playable experiment is next. Nothing here approves mass art or full production. That waits on the owner gate (roadmap t-010), after Silas has played the experiment.

**Sources:** Silas's rough draft of 2026-12-03 (17 sections; the condensed copy first filed on the master issue is kept in [ISSUE-6475-ROUGH-DRAFT-2026-12-03.md](ISSUE-6475-ROUGH-DRAFT-2026-12-03.md)), the [reuse audit](REUSE-AUDIT.md), and the predecessor briefs in `projects/villain-tactics/`. Master issue: [kind_robots#6475](https://github.com/silasfelinus/kind_robots/issues/6475).

Everything under "Rules v0.1" and "Recommendations" is an agent proposal to be tested, not owner direction. Owner direction is the first section only.

## Locked owner direction

- A competitive superhero-building board game. You start as a nobody and finish as a distinctive hero, villain, antihero or influencer. The winner is the most famous, not the most good. Morality and fame are independent.
- Every game is independent: no persistent characters, inherited powers or progression advantages. The final character is a souvenir only.
- Standard: about 20 minutes, provisionally eight escalating rounds, two to four human or CPU players, asynchronous multiplayer, one grand villain. Legacy: a longer self-contained run on the same rules (Slay the Spire, Slime City Tower).
- Six attributes: Strength, Psychic, Magic, Intellect, Agility, Rizz.
- Powers are discovered, never granted automatically, and should change rules instead of adding numbers.
- Each round players secretly allocate Action Tokens (and Plot Armor) to a shared board of opportunities. Uncontested claims succeed; contested ones are superhero duels with a small random factor. **No bonus for bidding less.** A one-point Plot Armor hedge must be worth making.
- A psychic power really does show opponents' committed plays first. Ordinary players never see hidden information.
- The existing 48-character roster is the shared NPC deck and the pool the grand villain is drawn from. Players draft NPCs into their own relationship slots, nemesis included; nobody assigns NPCs to an opponent. Draft, assign, gain the ability. No relationship meters in Standard. Romance respects compatibility and consent.
- The grand villain changes the whole game, not only the last round, and heroes and villains both have reasons to confront them.
- Presentation: a premium digital adaptation of a physical board game. The board is the interface. Painterly human heroes, Art Deco, a SUPERFAMOUS hillside sign, tactile pieces, single screen on desktop, tablet and phone. No gacha gloss, no web-app menus.
- Reuse the Prom of Doom, Every Villain Tactics and Villain Tactics work. Destroy no code, asset or save.
- Prove the game is fun with a small experiment before mass art or full implementation.

## The review in short

The game inside the draft is a simultaneous blind-allocation game in which your build changes what you can win and how you win it. That core can carry repeated 20-minute games if three things hold: the best spots are the contested ones, losing a duel still moves you forward, and opponents' builds are open enough that you can guess where they are going. The mind game is "will they come here?", which is the part of the Game of Malkav worth keeping.

The risk is the weight around the core. The draft has eleven opportunity types, five relationship slots, five resources and a score that pays for nearly everything a player can do. Eight rounds in 20 minutes is 150 seconds a round including reveals, so most of that would never be read, and on a phone it would not fit. The recommendation is to keep every owner decision, strip the bookkeeping around it, and prove the loop with bots before drawing anything.

## Answers to the draft's fifteen questions

| # | Question | Recommendation |
| --- | --- | --- |
| 1 | Is the bidding loop compelling? | Yes, with three supports: a runner-up reward on every contested card, open tableaus with sealed bids, and a board small enough that players must collide (players + 3 cards). |
| 2 | Duels that entertain without delay | Take no extra input. Everything is committed in the sealed bid, so async never waits on a duel. The show is the reveal: a three-beat comic panel written from templates by what decided it (outclassed, outworked, saved by the script, upset). |
| 3 | Action Tokens vs Plot Armor | As drafted both are "+1 to a duel". Make them different: tokens are tempo (refilled each round, spent win or lose); Plot Armor is scarce insurance (counts double in a duel, **comes back if nobody contests you**, and is also your shield against the villain). The refund is what makes a one-point hedge correct play. |
| 4 | More psychology, dice tricks, other duel rules | One addition only: a tied duel goes to nobody and the villain's Doom rises. Dice manipulation belongs to powers, not the base rules. |
| 5 | Fair psychic reads with several psychics | Two-phase commit. Everyone seals a bid. Each reader then sees a snapshot of one opponent's sealed tokens and may move up to two of their own. All readers adjust at once from the same snapshot, so no reader sees another's adjustment. Details below. |
| 6 | Losing bids | The runner-up takes the card's smaller printed reward. Every loser gains a Grudge (+1 in their next duel against that winner). Tokens and Plot Armor spent are still gone, so the risk is real. |
| 7 | Runaway specialists, engines, Rizz | Raising an attribute costs its new level. Each card names its own attribute, so a specialist is strong on about a sixth of the board. Advanced powers need two attributes. Credits score nothing at the end. Rizz gets one fame power like every other attribute, and Renown comes from deeds, not from Rizz itself. |
| 8 | Discovering and combining powers | A face-up Power Row of four from a shuffled deck. Winning a Discovery card lets you take one you qualify for. Four powers at most per hero. One card can carry a heroic and a villainous face. |
| 9 | Balancing NPC roles and nemeses | Nemesis effects are symmetric (they hit the owner too), announced at round start before anyone bids, and usable once. The owner's edge is timing. Later the owner can cash the nemesis in with a final showdown for Renown. |
| 10 | Villain pressure without one strategy | Each round the villain adds a Scheme card. Unclaimed, Doom rises. Claimed, the winner picks Foil (heroic) or Hijack (ruthless), so both alignments want the same card for different pay. Doom taxes Renown unless you burn Plot Armor; it never ends the game early. |
| 11 | What fits on a phone | Six attributes as one badge, four powers, three relationship slots, three support cards, four counters (tokens, Plot Armor, Credits, Renown) and morality as a dial on the portrait. Board of five to seven cards in a grid; opponents as collapsed strips. |
| 12 | Is scoring coherent? | Not as drafted; it is a point salad. Score deeds (headlines earned in play), small printed star values on what you built, three award categories drawn per game, and a share of the finale. |
| 13 | Deckbuilding or tableau? | Tableau. No personal deck or hand. Variety comes from shared decks: which villain, which powers, which NPCs and opportunities turn up. Silas already called this on 2026-12-03: "It's a bidding game." |
| 14 | Replace Villain Tactics? | Decided by the owner on 2026-12-03: Superfamous replaces it as the roadmap. It is a new game in its own namespace and route; the Villain Tactics code and routes stay untouched. |
| 15 | What to cut | See "Cut or deferred" below. |

## Rules v0.1 (what the experiment tests)

**Setup.** Two to four players. Each is dealt two Origin cards and keeps one (two starting attribute levels and a small trait; the six existing origin sets are the source). Start with 3 Plot Armor, 2 Credits, morality 0. One NPC becomes the grand villain and takes a Scheme archetype. Three Award cards are revealed.

**Round.** Reveal players + 3 opportunity cards and the villain's Scheme card. The Day Job is always open and never contested (one Credit per token), so nobody is ever locked out. Tokens per round: 3, 3, 4, 4, 5, 5, 6, 6. Everyone seals one bid: tokens split across cards (each card has a minimum of 1 to 3), with Plot Armor added to any card they are on. Reveal, resolve, take rewards, buy from the market, advance Doom.

**Opportunity cards** are one type with a tag: Training (raise the printed attribute), Discovery (take a power), Recruit (draw three NPCs, keep one, assign a role), Patrol, Media, Market. Patrol, Media and Scheme cards offer a heroic and a ruthless resolution, chosen with one tap after winning; that choice is the only thing that moves morality.

**Showdown.** Card's attribute + tokens + 2 per Plot Armor + power and NPC modifiers + one Clash die (faces 0, 0, 1, 1, 2, 3). Highest claims the card, second takes the runner-up reward, every loser gains a Grudge. A tie goes to the villain: nobody claims, Doom +1.

**Plot Armor.** Returned if the card turns out uncontested. Otherwise spent. Also discarded to ignore a Doom strike, and worth double in the finale. Few sources during play.

**Morality.** Runs from -5 to +5 in three readable tiers: Villain (-3 or lower), Antihero, Hero (+3 or higher). Tiers gate some powers and relabel roles (Sidekick or Henchman).

**NPC roles.** Three slots in the experiment: Sidekick, Love Interest, Nemesis. Each NPC prints a base effect and a reinforced bonus per role; two tokens from a bid reinforce one of your own filled roles for good. Love Interest is available only where the existing relationship data allows it.

**Grand villain.** Any of the 48 characters paired with one of about six Scheme archetypes, plus one signature twist of their own. Round eight adds the Final Confrontation: all bids count together against a threshold that grows with Doom. Stop the villain and Renown is shared by contribution. Fail and the villain takes first place in the standings, with the players ranked behind them.

**Psychic read (Precognition).** Twice per game. Phase A: everyone, the reader included, seals a full bid. Phase B: the server shows the reader one chosen opponent's sealed tokens (not their Plot Armor) and the reader may move up to two tokens. All readers act in Phase B at once from the Phase A snapshot. A reader who times out keeps the Phase A bid. The target learns afterwards that they were read. Phase B exists only in rounds where someone pays for a read, so ordinary rounds stay single-step.

**Scoring.** Renown = headlines earned in play + star values on powers, NPCs and support cards + awards + finale share. Unspent Credits score nothing.

## Cut or deferred

- Personal decks, hands and card evolution (cut).
- Nemesis's Partner and Super Team / Syndicate slots (held for Legacy, or added back if the experiment shows room; owner decision 1).
- Injuries, relationship meters, loyalty, autonomous personal enemies (cut from Standard).
- Separate patrol, quest, moral encounter and media systems (one Opportunity card type with tags).
- Headquarters, lairs, sponsors, publicists, fan clubs, vehicles and artifacts as categories (one Support card type with a keyword).
- 48 bespoke villain scenarios (48 characters over about six Scheme archetypes).
- Credits are the first resource to cut if the simulation shows they are inert.

## The experiment

**E1, paper proof (no interface, no art).** A deterministic, seeded rules engine and five bot styles (specialist, generalist, engine builder, fame rusher, villain hunter), 10,000 four-player games per rules variant. Variants: Clash die on or off, Plot Armor refund on or off, tie rule, board size, Credits on or off, three slots or five. Proposed pass marks:

- No bot style wins more than 35% or fewer than 15% of four-player games.
- 30 to 60% of claimed opportunity cards involve a showdown.
- The winner was not leading after round five in at least 25% of games.
- Each attribute is the winner's highest in 10 to 25% of wins, and a Rizz-first bot beats no other single-attribute bot by more than five points.
- Hero, antihero and villain winners each take at least 20% of wins.
- A player gains nothing in fewer than 10% of player-rounds.

**E2, first playable.** One human against one to three CPUs on a single screen, a full eight rounds, existing art only: 3 villain schemes, 12 NPCs with three role effects each, about 24 powers, about 24 opportunity cards drawn from Prom of Doom patrols and cases, a small support market and a text dossier at the end. Unlisted route. Pass marks: a learned game finishes in 20 minutes, and the board reads at 390 px wide without sideways scrolling.

Silas plays E2 and decides (t-010). Only then do full content, production art, multiplayer and Legacy begin.

## The profile page (owner direction, 2026-12-03)

Silas, verbatim: "Inspiration for the layout! I want it to be inspired by the old MySpace websites. The game is about reputation, we should lean into it: the MySpace friends list should be the model for the role assignments"

The game is laid out as an old social profile page, and that page is also the player's tableau. Inspiration only: no MySpace name, logo or copied assets ship.

| Profile page | Superfamous |
| --- | --- |
| Profile picture, name and headline | The hero: alias, origin, morality tier |
| Friend count | Renown, shown as fans |
| Top Friends | Role assignments. Each slot is a role. The order means nothing |
| Interests and details tables | Attributes, powers and support cards |
| Friend comments | Headlines, NPC reactions and table chat |
| Bulletins | The opportunity board and the grand villain's scheme |
| Contact box on someone else's page | Drafting an NPC into a role |
| Custom profile themes | Cosmetic rewards from quests and achievements |
| Profile song | The music setting |

Why it suits the design: a Top Friends list is public by nature, so every rival's cast is readable at a glance. That is the open information the bidding game needs, at no cost in screen space.

Top 4 is the Standard cast: Sidekick, Love Interest, Nemesis and the Grand Villain, who is in everyone's list from the start. Top 8 is Legacy: the same four plus the Nemesis's Partner and a three-person Super Team or Syndicate. This matches decision 1.

**Correction (Silas, 2026-12-03 PT, afternoon):** "You went a little overboard with friend rankings and roles switching. We want the design of MySpace, but a role is a role. Unless it gets swapped around by someone with mind control powers or something. Don't overcomplicate a drafting game, is all I'm saying, we already have a lot of moving parts"

So the friends list is a look and nothing more. A role is fixed once someone takes it. There is no ranking, no cost for changing the cast and no reordering. The earlier proposals for ranked slots and for a cost on dropping a friend are withdrawn. The only way a role moves is a rare power that says so, such as mind control swapping two of a rival's roles. Renown still shows as a fan count, which is presentation only.

### Reinforcing a role (owner direction, 2026-12-03)

Silas, verbatim: "We should have a mechanic where allocating resources in draft to a friends role should upgrade it, and each npc should have an upgraded bonus if the role has been reinforced."

A role is still a role. Reinforcing does not move anyone; it makes the role they hold stronger.

- **How.** In a sealed bid a player may put Action Tokens on one of their own filled roles. Draft cost: two tokens. Nobody else can bid on your cast, so it resolves like the Day Job, with no showdown.
- **What it does.** The role becomes reinforced for the rest of the game. One step, not a ladder of levels.
- **Two lines per role.** Every character prints a base effect and a reinforced bonus for each role they can hold. The reinforced line is a bigger version of the base line, so there is nothing new to learn. Example, Strength sidekick: "Once a round, win a tied Strength showdown" becomes "Once a round, win any tied showdown."
- **Limits.** The Grand Villain slot cannot be reinforced. A role swapped by a power such as mind control keeps or loses its reinforcement as that power says; the draft default is that reinforcement stays with the slot.
- **Why it earns its place.** It gives a late-game use for tokens that is about the cast a player chose, and it makes the choice of who to recruit matter twice.
- **What the simulation must watch.** This is a second uncontested place to put tokens, next to the Day Job. If bots reinforce instead of contesting, the contest rate drops and the game gets quieter. E1 reports the reinforce rate and the contest rate with and without it, and tunes the cost. If two tokens is too cheap, the fallback is to allow reinforcing only on Recruit cards.

The 30 draft reinforced lines (five roles by six attributes) are placeholders in the Kind Robots deck, to be replaced per character under t-012.

## Latest correction: signature powers only (2026-12-03 evening)

**Follow-up owner approval:** character redesigns are approved for development. Players should be able to acquire new powers, but the extent is unresolved. Test native evolution with same-tier borrowing and a bounded additional flex slot; do not lock the design to native-only or treat any active-slot cap as final. See SIGNATURE-EVOLUTION.md. No additional generic catalogue or production gate clearance.

Owner limits the game to three signature powers per character, each with hero and villain versions: 144 power identities / 288 faces. No additional generic pools; the old 300 target and distribution are withdrawn. Focus on interesting, playable characters whose powers and forms have a recognizable silhouette and mechanical identity. See [SIGNATURE-EVOLUTION.md](SIGNATURE-EVOLUTION.md) for the draft 48-track workshop. Native tracks first; earlier unpicked-character borrowing is not expressly withdrawn, so same-tier borrowing is a comparison variant, not an extra slot. Each face changes an actual decision, not merely die count; the tier and alignment rules, costs and caps are tested in the experiment. The production gate remains intact.

## Becoming someone: starter pick and three forms (owner direction, 2026-12-03)

Silas, verbatim: "Another idea: the game starts with the user picking from a choice of power and affinity to get one of the starter npcs (each user gets a different set to choose from, so can choose at same time). Npcs that become players have starting stats and one superpower at level 1, which could be unique to them, or could be part of the pool. Then when they reach certain stat goals, they get a second power and then a third, entering their second and third variations (we'll need more exiting art for each version...and maybe a different one depending on morality)."

**What already exists** (checked against kind_robots on 2026-12-03):

- Six powers by eight affinities is 48, and that grid is the cast. One power plus one affinity always lands on exactly one character.
- Every character already has a named signature power with a description and a cost. That is the level 1 power, and it is unique to them.
- Portraits: a "before" portrait for 47 of the 48, a hero ending for 48 and a villain ending for 47. Only one or two characters have a middle portrait.

**Proposed rules.** These replace the Origin cards in Setup and the Power Row in answer 8. They are for the experiment to test, not adopted.

- **Deal.** Each seat gets two affinities that no other seat holds (eight affinities, up to four seats) and three of the six powers. That is six possible characters per seat, no clashes, and everyone picks at once.
- **Start.** The character's signature power at level 1, their lead attribute at 2 and a second attribute at 1.
- **Chosen characters leave the NPC deck.** The grand villain is drawn from the rest.
- **Three forms.** Nobody (one power), Rising Star (two) and Superfamous (three). Draft goals: level 3 in any attribute, then level 5 in one or level 4 in two. E1 sets the real numbers, aiming for the second form around rounds three to four and the third around rounds six to seven for a typical player.
- **Three powers per character.** Every one of the 48 has a level 1, a level 2 and a level 3 power. Reaching a form gives a power of that level.
- **Open powers.** A character nobody is playing leaves all three of their powers open for anyone to take at the matching level. In a four-player game that is 132 open character powers. A player can always take their own.
- **How powers are offered.** A short face-up row of open powers for each level, refreshed each round. This is the Power Row from answer 8, kept simple: reach the form, take one from the row or your own.
- **Morality shows in the last form.** The third form has a hero look and a villain look. An antihero takes whichever side of zero they are on.

**Why it suits the game.** Character individuality from the first click, which the draft named as a priority. Setup with no waiting. Two big visible moments per game. And it reuses 48 identities, 48 signature powers and about 142 portraits.

**Risks for the experiment to watch.**

- *Snowballing.* Goals reward whoever trains fastest. The existing pass mark (the winner was not leading after round five in at least 25% of games) covers it. Add: every bot style reaches the second form in at least 90% of games, and the third in 40 to 70%.
- *Sameness.* Countered by the open powers: at each form a player chooses between their own power and what is in the row.
- *Never transforming.* A game where a player never changes form feels bad, so the second form must be close to certain.

**Historical power-pool proposal (superseded by the 2026-12-03 evening correction below)** (Silas, 2026-12-03 PT, afternoon: "That gets us a starter pool of 48 level 1 powers, level 2, and level 3. I think we should aim double that list for 300-ish total powers").

| Source | Count | State |
| --- | --- | --- |
| Character powers: 48 characters, levels 1 to 3 | 144 | The 48 level 1 powers exist with names and descriptions. 96 to write |
| Power pools: 6 powers, 4 per level | 72 | Proposed. Villain Tactics has 24 power-pool cards to adapt |
| Affinity pools: 8 affinities, 3 per level | 72 | Proposed. Villain Tactics has 32 affinity-pool cards to adapt |
| Wild cards, including the mind-control role swap | 12 | Proposed |
| **Total** | **300** | 48 written |

One caution, in the spirit of not overcomplicating: 300 powers must not be 300 rules. Build them from about twenty effect patterns that scale with level, so a level 3 power is a bigger version of something the player has already read. Each character's three powers should be one pattern growing. The experiment needs only a small slice of this; the full list is production work behind t-010.

**Art.** Five portraits per character cover it: first form, second form, hero and villain third forms, and the existing partner portrait. Forms one and three mostly exist in the older style. The 48 second-form portraits do not exist (96 if the second form also splits by morality; recommendation: it does not, the first costume is the same whichever way you lean). Redrawing every form in the new style is 240 renders, which is mass art and stays behind t-010. A four-image pilot of one character (art/EVOLUTION-PILOT-ROUND-1.yaml) tests the look now.

## The playable Versus build (owner direction, 2026-12-03)

Silas, 2026-12-03 PT: "Ok. So we need decks for the event draws. We need quests (which can come from prom of doom). All quests should have art. Decks should have things like drawing roles. I want a playable build of the vs mode. Can you make it happen?"

This is built now in Kind Robots (roadmap t-033) and does not replace the experiment: it is the first thing to play, and the simulation and the tuned playable (t-006, t-008) still follow. "Quests" is read as the quest cards players bid on. An agent played it in a headless browser at 1280 and 390 px wide: a three-seat match against two CPUs through all eight rounds with a reload in the middle, and the first round of a two-person pass-and-play match. Nothing scrolled sideways at 390 px.

**The decks.**

- Quest deck, 30 cards, five per attribute. Each has a title, a line of text, a Renown value of 2 or 3, a heroic and a ruthless ending, and its own existing Prom of Doom art (encounters, incidents and districts). No two quests share an image.
- Event deck, 38 cards: 18 training (three per attribute), 9 role draws (three each for Sidekick, Love Interest and Nemesis), 6 media and 5 market. Event cards show interim existing plates until the event art round (t-034) is curated.
- A role draw is an event card. Win it to draw three characters and keep one in that role; it needs at least two tokens. If the role is already filled the winner takes 1 Renown instead.
- The scheme sits on the board every round and the Final Confrontation replaces it in round eight.

**The match as built.** Two to four seats, each a person or a CPU, on one device; several people pass the device behind a cover screen. Each seat picks a starter from a hand of six. Eight rounds with 3, 3, 4, 4, 5, 5, 6, 6 tokens. Each round shows the scheme, two quests and one event per seat. A sealed bid is tokens per card, Plot Armor per card, Plot Armor bought at 2 Credits each and one optional reinforce for two tokens. Leftover tokens work the Day Job.

**Where the build departs from rules v0.1, and why.**

| Rules v0.1 | As built | Why |
| --- | --- | --- |
| Players + 3 opportunity cards | Seats + 2 cards (two quests, one event per seat), plus the scheme | With players + 3 only 19 to 34% of claimed cards were contested |
| Origin cards at setup | The starter pick from a hand of six | Later owner direction (Becoming someone) |
| One opportunity type with tags | Quests and events are two decks | Owner direction: quests have their own deck and art |
| Training raises the printed attribute | The winner may raise the printed attribute or their own power's attribute | The Superfamous form was nearly out of reach otherwise |
| Scheme threshold unspecified | Half the seats rounded up, plus one every three rounds | Schemes were thwarted only 20% of the time and Doom ran to 10 |
| Finale threshold grows with Doom | Seats times (2 + half of Doom), Plot Armor counts 4 | Evens the stop rate across seat counts |
| Role effects as free text | Eight typed effects by the character's attribute, each with a bigger reinforced version | The text on the card is generated from what the engine does |
| Nemesis as a modifier | The Nemesis shows up once a round on a card of their attribute and must be beaten | Makes the role an event at the table, not a number |
| Powers change a rule | One placeholder pattern: extra Clash dice by power level | The 300-power pool is not written yet |
| Seats keep the player's name | Every seat is named for the character they picked, with a You or Player badge | Headlines read in the third person |
| Discovery, support market, psychic read, scheme archetypes | Not in the build | Scope of a first playable |

**First simulation numbers.** 150 CPU-only games per seat count, one bot style. This is a smoke test, not the t-006 simulation.

| Measure | 2 seats | 3 seats | 4 seats | Brief's mark |
| --- | --- | --- | --- | --- |
| Claimed cards that were contested | 47% | 57% | 61% | 30 to 60% |
| Winner was not leading after round five | 23% | 46% | 37% | at least 25% |
| Hero-tier winners | 53% | 59% | 49% | at least 20% |
| Villain-tier winners | 46% | 41% | 43% | at least 20% |
| Antihero winners | about 1% | about 0% | about 8% | at least 20% |
| Tied for first | 5% | 6% | 7% | |
| Quests nobody bid on, per game | 1.8 | 1.3 | 1.1 | |
| Doom at the end | 7.2 | 8.3 | 8.9 | |
| Villain stopped | 54% | 58% | 62% | |
| Schemes thwarted | 45% | 37% | 40% | |
| Reinforces per seat | 0.86 | 0.90 | 0.97 | |
| Roles filled per seat | 1.2 | 1.3 | 1.4 | |
| Winner's Renown | 41.9 | 36.0 | 34.1 | |
| Reached Rising Star | 95% | 94% | 94% | |
| Reached Superfamous | 46% | 47% | 55% | |

**What the numbers say.**

- Antihero is a losing place to finish. The Paragon and Notorious awards and the finale both pay for an extreme, and nothing pays for the middle. This fails the brief's mark and is the first thing for t-006 to fix.
- A seat fills only one or two of its three roles in a game, so the Top Friends list is rarely full. More role draws, or a cheaper one, is the obvious test.
- Reinforcing happens about once per seat, so the two-token cost is neither ignored nor automatic.
- The winner's Renown falls as seats rise while the spread between first and last grows.
- Putting one token on every card beat the first CPU in 71% of two-seat games. The CPU now plays wide in about four rounds in ten. That removes the edge at three and four seats (23% and 21% of wins, level with the same seat using the CPU's own bids) and leaves some at two seats (55% against 35%). 300 games per case. Two-seat play is the weakest table and needs its own look.
- Rising Star arrives in almost every game, often by round three. Any attribute at 3 may be too cheap a goal.
- Two marks sit at the edge: the two-seat comeback rate is 23% against a mark of 25%, and four-seat contests are 61% against a ceiling of 60%. With 150 games each, both are within noise.
- One bot style cannot say whether any strategy dominates. No claim is made about the bot-style marks or the attribute marks.

**The table (owner direction, 2026-12-03 evening).** Silas, on screenshots of the first build: "I definitely have issues with the artistry of the layout, this looks very much like a web app, not a video game digital board game"

The match was rebuilt to be played on a table (kind_robots pull request 6498). Nothing in the rules changed.

- The shell takes a night theme for the length of a match.
- Board cards are painted 5:7 cards on a playmat, each with a ribbon for its kind, an attribute gem and its prize shown as pieces.
- A player picks up a card and places tokens and Plot Armor on it. Tapping a stack takes one back.
- A tray under the board holds the card reader, the player's pool, their Top Friends and Seal bid.
- Seats are medallions with Renown, tier, armor, Credits and role medallions. Rounds are pips and Doom is a track beside the Grand Villain.
- The reveal stamps each card with its outcome and the winner's medallion. News and the final standings are a tabloid.

Agent interpretation: the profile-page look belongs to the menus and the deck console. On the table it survives as the Top Friends role slots and the tabloid. If Silas wants the table itself to read as a profile page, that is a change to make.

Open on the look: lettering uses system display faces because the repo ships no web fonts; pieces do not animate between pool and card; there is no sound; event cards and the setup poster still use interim plates.

## Decisions for Silas

Nothing below blocks the experiment; each is a recommendation that stands unless redirected.

1. Three relationship slots in Standard, with the other two held for Legacy.
2. Score from deeds, star values, three awards and the finale; Credits worth nothing at the end.
3. If nobody stops the villain, the villain takes first place and players rank behind.
4. Tied showdowns go to the villain.
5. The grand villain is any of the 48 over about six Scheme archetypes.
6. Start from the dimensional painted style chosen for Villain Tactics on 2026-12-03, on the Krea 2 lane, and confirm it at the gate.
7. The concept images named in the draft (Armello-style board, hillside sign) are not in either repo; t-007 needs them attached to #6475.
8. Top 4 in Standard and Top 8 in Legacy, with the Grand Villain in everyone's list. The list is a look only: a role is a role.
9. Settled by Silas 2026-12-03: every character has a level 1, 2 and 3 power, open to others when nobody plays that character. Still open: the split of the second 150 powers (72 power-pool, 72 affinity-pool, 12 wild) and building all 300 from about twenty effect patterns.
10. Powers are offered in a short face-up row per level; Discovery cards go, since forms now grant powers.
11. The second form looks the same for heroes and villains; only the third form splits by morality.
12. Reinforcing a role is one permanent step for two tokens, uncontested, and the Grand Villain slot is excluded. The simulation tunes the cost.
13. The board is seats + 2 cards, not players + 3, on the first simulation's evidence.
14. Quests and events are two decks, and a role draw is an event card.
15. Antihero winners are near zero in the first simulation. Recommended: an award for the middle of the morality track, tested in t-006, before any other change.
16. Two-seat games reward spreading one token everywhere. Recommended: a smaller board at two seats, tested in t-006.

## Baseline standard

The new-creation baseline (front end, settings, global save, achievements, daily, weekly and evergreen quests, scrapbook, group chat, collectible art) is planned in the production milestones. Two constraints follow from the design: quests and achievements pay cosmetic and scrapbook rewards only, never an in-match advantage, and the collectible art is the souvenir dossier or comic cover of a finished hero.


## Latest Rizz relationship upgrade rule (2026-12-03 PT, 22:48)

**LATEST Rizz relationship direction (Silas, 2026-12-03 PT, 22:48; verbatim):** "Each point of rizz should let you put a point to relationship role upgrades. Enough points upgrade them to level 2 or 3 version." This supersedes the two-action-token, one-step reinforcement mechanic. Prototype: lifetime investment budget equal to current Rizz (unused points banked), recruited role starts at level 1, one point unlocks level 2 and three cumulative points unlock level 3. Allocate independent of action tokens, sealed alongside a bid and active on resolution. Fixed roles; no upgrade to shared Grand Villain. Thresholds and lifetime timing are proposed, not owner-specified. Three tiers for all approved personal roles; author distinctive effects per NPC and test balance against other attributes. Kind Robots #6495 implements Standard/Versus prototype, not full content, Legacy or profile parity. No production gate clearance.

Example: Rizz 4 can fund one level-3 role (3 points) and one level-2 role (1 point), or all three Standard roles at level 2 with one point banked toward level 3. A point invested is permanent; extra Rizz gained through training increases the budget, not a recurring payout. New bids do not spend Action Tokens on relationship upgrades. Preserve legacy reinforcement in existing saves. This is a balance hypothesis, not a finalized economy. Admin and profile must eventually expose each role's three levels; relationship rewards should create real tactical variety, not simply multiply fame. Measure Rizz specialization alongside the other attributes and avoid double-counting Renown.


## Six-attribute draft experiment (2026-12-04 PT)

**LATEST draft direction (Silas, 2026-12-04 PT):** "Drafting conflicts should involve the stat that relates. So if two people choose the social networking draft option, then they battle rizz in a flame war." Owner proposes six draft spots, one for each stat, and asks whether three or four selections per player are more fun, including the possibility of no conflicts. Attribute-matched resolution is required; six distinct attribute lanes and selection counts are the experiment direction, not a finalized quota. Recommended prototype: six competitive illustrated cards, exactly one per attribute each round, rotating actual quest/event rewards; separate cooperative villain scheme (not a seventh competitive lane), eight rounds initially, up to three distinct competitive bids per player, retain escalating token budget and ability to concentrate or abstain. Compare four selections, especially two-seat, and a two-selection alternative at larger tables. No forced showdown merely to satisfy a quota. Preserve current Rizz relationship upgrades, sealed bids and meaningful card attribute labels. Distinguish thematic showdown names from mechanical minigames; one common resolution with attribute-specific presentation. No production gate clearance.

Current main as inspected: eight rounds, two quests plus one event per seat, and a cooperative scheme/finale; ordinary card resolution already uses the printed attribute but no guarantee of one of each attribute. The board is therefore five to seven total cards including the scheme. The new experiment keeps one clear opportunity per attribute even at two seats. Ensure deck generation supplies each attribute deterministically, avoids repeating cards until its available pool is exhausted, and preserves a reasonable mix of training, role recruitment, quests, media and market opportunities across a match. Rizz should always use the matching stat when social networking is contested. Not every Rizz opportunity needs to recruit, and role recruitment can also use other attributes when fiction supports it.

| Attribute | Example opportunity | Showdown presentation |
| --- | --- | --- |
| Strength | Rescue a collapsing building | Feat of strength |
| Psychic | Investigate a disappearance | Battle of minds |
| Magic | Acquire an occult artifact | Spellcasting duel |
| Intellect | Invent a gadget | Battle of wits |
| Agility | Intercept a fleeing criminal | Rooftop chase |
| Rizz | Social networking | Flame war |

Use card attribute + committed Action Tokens + Plot Armor + applicable power/role modifiers + bounded Clash luck. No underbid bonus. Unopposed ordinary eligible claim succeeds without artificial opponent (existing nemesis effects may still trigger). Avoid separate interactive minigames requiring more asynchronous reaction phases. Preserve existing minimum requirements and compare their tuning rather than replacing every bid with a mandatory one-token selection.

**Illustrative collision math:** with two players choosing distinct lanes uniformly and independently, exact two choices each gives 40% no overlap and 0.667 expected contested lanes; exact three gives 5% no overlap and 1.5 contested lanes; exact four guarantees at least two contested lanes and averages 2.667. At three players exact three choices gives 3 expected contested lanes; at four it gives 4.125. Real choices correlate with skills, rewards and strategy, so these are not observed gameplay rates. A maximum (rather than mandatory) of three allows concentrated bids, villain contributions and unopposed rounds. Four forced selections can create busywork and weak hedges, especially with three starting Action Tokens, so test only with compatible budgets. Record rewards and meaningful progress per player as well as conflict counts; do not optimize for conflict at the expense of agency.

Start at eight rounds, keep the escalating 3/3/4/4/5/5/6/6 token budget, and test up to three distinct competitive bids; compare two and four caps with the same budget and exact quota variants with explicitly adjusted budgets. Aim for an enjoyable mixture of contested and uncontested opportunities, not guaranteed battles. Consider a minimum of three tokens for a major late-game reward if spread-bidding still dominates. Do not silently change the scoring, alignment or Rizz role system.


## Six fixed activities, sign-based alignment and the villain's crew (2026-12-04 PT; latest)

**LATEST six activities, evolution and morality (Silas, 2026-12-04 PT):** Six fixed activities with fixed PvP stats: Social Networking (Rizz), Fight the Villain (Strength), Night Patrol (Agility), Training Montage (Guts), Research & Development (Mind), Tempt Fate (Occult). Owner: "the listed attribute is what is challenged player to player if they both conflict for the spot. The actual draw can impact." Mind merges intellect/psychic, Occult replaces Magic, Guts covers resilience; preserve origin/affinity identities. Social Networking draws three NPCs directly, choose one for an open compatible role, no extra social deck. Allocate Rizz to personal roles, 3 cumulative points for level 2, 6 for level 3, superseding 1/3. End-round stat allocation and evolution; exact universal stat grants and stat cap undecided. Morality automatically follows actual actions; latest correction: "I think the hero or villain doesn’t need a -3 barrier. Just, if it drops below to -1 or up to +1". Negative is villain, positive hero, zero neutral. Resolve alignment changes at round boundary, flip power faces and relationship presentation (same identities/levels), theatrical personal tableau changes with cherubs/devils. Zero face handling is a tuning question, not a third authored face. Heroic Sidekick/Team and villainous Henchman/Team, Love Interest's expression and rival's opposite alignment change with player alignment. Recommend omit personal rival's partner from friendship slots; owner raised doubt, not final slot count. Grand Villain's actual henchmen are independent threats, reuse existing crews. Prioritize real signature powers over mass content. See latest DESIGN-BRIEF.md; production gate unchanged.

This supersedes rotating attribute lanes, 1/3 Rizz thresholds and the +/-3 morality thresholds above.

| Activity | PvP contest | Reward |
| --- | --- | --- |
| Social Networking | Rizz / flame war | Draw three NPCs, keep one in an eligible open personal role. |
| Fight the Villain | Strength / clash | Foil or hijack a scheme, encounter a real henchman, earn Renown and affect shared pressure. |
| Night Patrol | Agility / chase | Draw illustrated encounter; choices and consequences. |
| Training Montage | Guts / contest of nerve | Earn one chosen stat point; apply at round end; evaluate character-specific form goals. |
| Research & Development | Mind / battle of minds | Equipment/support draw. |
| Tempt Fate | Occult / mystical showdown | Eligible borrowed signature power or transformative encounter, no generic pool. |

Resolve sealed bids with round-start stats and faces; resolve reward decisions; allocate earned stat points; aggregate morality deltas; apply stat upgrades, evaluate form and alignment once at round end. Positive morality (>=1) hero; negative (<=-1) villain; zero neutral. Retain numeric range -5..5 initially. New powers/role effects apply next round. Neutral is not a third power face; test retaining last active face vs a clear neutral default. No automatic Renown or refresh of limited-use powers for crossing zero. Exact free stat grants, cap and Rizz budget cadence remain open; old cap 5 cannot achieve 6 lifetime invested points. No additional morality resource or manual alignment selection. Both alignments pursue Renown.

Make a change of alignment theatrical: personal board skin, cherubs/devils, portrait and power faces, sidekick/henchman, hero team/villain team, love interest expression and opposite-alignment rival. Keep assigned NPC IDs, slot ownership and investments. No forced replacement, extra recruit or romance reset. Respect consent and reduced motion. Recommend omit the personal rival's partner role; owner raised doubt, exact Legacy count open. Keep grand villain and their henchmen separate from Top Friends. Use actual existing authored crews as encounter threats. Start with one visible crew/scheme modifier, pressure on the board, reward for foiling or hijacking. Villain players can undermine a competing villain for fame without becoming good by default. Exact shared contribution/Strength winner interaction and finale remain prototype questions. No seventh competitive activity.

Implement in order: six-activity and attribute contract with versioned saves; small real power subset with both faces; round-end stat/role/morality transitions; one crew/scheme prototype; test two/three/four seats and role attainment. Full authored catalogue and production stay behind existing gate.


## Threats attack the draft board (2026-12-04 PT, 01:40)

**LATEST threat direction (Silas, 2026-12-04 PT, 01:40; verbatim):** "henchmen and minor threats blocking and maybe temp destroying draft spots is a real threat for players." Threats visibly occupy, obstruct or temporarily disable the six fixed activities rather than only changing Doom. Actual Grand Villain crew is independent of personal relationships. Prototype one shared threat at a time, with publicly announced affected lane before sealed bids. A blocked lane offers confrontation instead of its usual reward; a destroyed lane temporarily cannot be selected and automatically restores after a short announced duration. Proposed recovery via Fight the Villain (Strength PvP), with threat-specific encounter effects; heroic foil and villainous hijack both can restore access. Keep a recovery path always available, prevent permanent or cascading lockout, and allow ordinary unopposed wins. Exact durations, rewards, threat count and strength are test hypotheses, not final owner decisions.

Recommended experiment: six activity locations remain visible throughout the match. Ordinary = normal reward. Occupied = an illustrated henchman or minor threat replaces the usual reward with a confrontation, using the lane's fixed stat for any player conflict; defeating the threat grants Renown and restores the activity for the next round. Temporarily destroyed = the normal activity is unavailable for a clearly announced short period (start with one round); automatically restore or repair early through Fight the Villain. If the Strength lane is targeted, the recovery encounter remains selectable there. Resolve damage, occupation, expiration and restoration at round boundaries, never invalidate sealed bids. Separate the actual encounter challenge from the player-vs-player stat. No private threat targeting or additional obligatory reaction phase.

Example threats (design hypotheses, reuse actual crew art/IDs during implementation): saboteur shuts Research & Development; rumor syndicate occupies Social Networking; haunted gym obstructs Training Montage; street gang occupies Night Patrol; portal anomaly disrupts Tempt Fate. Some threats merely alter rewards or increase cost. Use a single active shared threat initially, later consider scaling with Doom. Avoid crippling a single specialist repeatedly; never permanently remove a lane or reward failure with an unavoidable cascade. Both alignments can foil a competing antagonist; villainous hijack can clear a threat without automatically becoming heroic. Reward the player who actually clears it; all players benefit from reopening the activity. Test whether free-riding is a fun strategic choice rather than an unbeatable exploit. These are proposed mechanics, not executable code or approved final numeric tuning.


### Signature power interaction: Invisibility

Owner power idea (2026-12-04 PT): "invisibility: can use occupied or destroyed draft locations as if they were available." Add an explicit typed activity-access override to the signature power experiment. An eligible invisible character may bid on the original activity and receive its ordinary reward despite occupation or destruction. Bypass does not clear the threat or repair the location for others. If multiple eligible players access the original activity, resolve their conflict with its fixed PvP attribute; no automatic victory, no hidden-bid information leakage, no extra reaction. Ordinary confrontation/repair remains available separately under the threat rules. Test occupied and destroyed cases, simultaneous eligible users, normal reward routing, save/replay, timing and CPU parity. Exact character assignment, tier, alignment faces and usage cap remain open; no generic additional power identity.


Owner clarification (2026-12-04 PT): Reality Manipulation (restore a destroyed draft location for everyone) and Mind Control (redirect a henchman to another eligible location) are approved power concepts alongside Invisibility. Intangibility and Technopathy are explicitly rejected as functional powers for this game; do not add them as separate access-override mechanics. Distinguish private access, public restoration and threat relocation. Preserve sealed bids; resolve public location changes before the next draft, never invalidate commitments. Assign these within existing signature tracks, not an extra generic pool; tier, cost, timing and alignment details remain open.


## Content-first production order (latest owner direction, 2026-12-04 PT)

**LATEST content-first development direction (Silas, 2026-12-04 PT):** Establish the decks, then finalize the characters (starting stats and hero/villain versions of all three signature powers), then game logic/layout, then card artwork, then bells and whistles. Rename the Occult draft activity **Explore the Unknown** (replaces working name Tempt Fate). Content contracts: NPC recruitment deck, threat/henchman deck, Night Patrol encounter deck, gadget deck (Mind research), Explore the Unknown deck (Occult discoveries, bargains, eligible signature-power acquisition), and the signature power catalogue (144 existing identities, two faces each; no extra generic pool). Training earns a stat point without requiring a separate deck. Reuse illustrated encounters, crews and support concepts from predecessor games; define executable effects, timing, limits, eligibility, reward and moral consequences before producing new art. Author the full roster's stat goals, three-tier signature faces and distinct relationship effects; validate a small playable slice before locking numerical balance. Agent recommendation: work data-first but test a minimal resolver alongside representative content, so unworkable powers are caught before all 288 faces are finalized. Full production and mass art gate t-010 is not explicitly cleared. Existing prototype and preview assets are reusable, not final mechanics.

1. Deck contracts and content inventories: NPCs, threats, encounters, gadgets, Explore the Unknown, signature powers. Each card has stable ID, source, actual effect, eligible targets, limits, timing, consequence, and art reference. No separate social or training deck needed initially.
2. Character contracts: all 48 starting-stat profiles, progression goals, three signature tiers with both alignment faces, role levels and scheme/crew links. Preserve stable character IDs; origins/affinities provide flavor, not competing stat systems.
3. Implement and test rules and layout. Validate representative powers while drafting the full catalogue: sealed choices, fixed stat contests, reward routing, threats, progression, relationships and sign-based morality. Resolve systemic conflicts before mass production. Then full balance and player-count/device QA.
4. Final card and character artwork after mechanics and card presentation are settled. Reuse existing art until then.
5. Presentation polish, music, sound, animations, achievements, scrapbook, daily quests and remaining main-game standards after the core is demonstrably playable. Human playtesting and production approvals remain separate.

This establishes priorities, not an invented deck-size target, new production approval, or a claim that any of the new decks are implemented.


## Character pitch editorial contract (latest owner direction)

**LATEST character writing direction (Silas, 2026-12-04 PT; verbatim):** "I actually think short and interesting backstories are helpful. We want a solid paragraph or two. It should be fun. Think wild, god hates astronauts, image comics, I love creative backstories. Heck, one of our characters is a dimensionally shifted samurai koala. We want fascinating and fun and memorable characters. Every time someone plays this game, I want them to be amused at whatever the hero pitch is." Supersedes any interpretation that backstory is unimportant or should be omitted. All 48 characters need one or two substantial, funny, original paragraphs (not generic lore or just a power list). Write absurd, offbeat independent-comic premises with sincere character motivation, memorable contradictions, and a reason for either hero or villain evolution. Preserve the dimensionally shifted samurai koala, existing identity IDs, distinctive nonhuman silhouettes and origin/affinity; no copying other comics' characters, wording, or worlds. Character pitches should be accessible at selection and in admin review, with no long compulsory reading during bids. Treat strong backstories and interesting mechanics as parallel acceptance criteria. Draft and review privately; existing production gate remains intact.

Every pitch answers: what is their unforgettable premise; what do they sincerely want; how did their abilities arise; what complication makes them more than their costume; why could the same person become a hero or a villain? Prefer comic specificity over lists of adjectives. The joke should come from character and situation, not identity or disability. Use one or two readable paragraphs; avoid repetitive origin templates and generic destiny language. Hero/villain faces should express the same person differently, not replace their biography. Read pitches alongside stat goals and the three-tier power tracks, so story, art and gameplay support one another. Keep player-facing reading optional after selection. Do not mark character content complete based on catalogue text alone.
