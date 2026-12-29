# Bog Witch: the rules as played

The brief fixes the shape of the game. This page is the version the engine plays, with the reason for each thing the
brief left open. Numbers live in kind_robots `utils/bogWitch/engine.ts` (`RULES`, `BOG`) and `utils/bogWitch/cards.ts`;
if this page and the code disagree, the code is what people are playing.

## A match

Two to four witches, six nights, then the most Renown wins. Every night: dusk, forage, draft, bewitch.

**Dusk.** Turn over new market cards: two more than there are witches. The lantern moves one seat on, and its holder
forages first. From the second night, whoever has the least Renown starts with one wisp.

**Forage.** In turn, draw one card from the shared bog or keep your harvest and stop. You must draw at least once. Curses
are worth nothing. Your third one tonight is a Bogburst: you lose the whole harvest and are out until dawn.

**Draft.** In the order they stopped, witches claim one market card at a time and pay for it, round and round, until
everybody is done. A wisp pays for any ingredient.

**Bewitch.** Everybody's potions brew and their leftovers become stew (1 Renown for every two). Then, in the order they
stopped foraging, each witch may play one hex on a rival. A hex earns you 2 Renown besides what it does.

**The sixth night is the Great Bog Sabbath.** Potions and stew count double. Then each familiar still with you is worth
2 Renown. If the top is level, more familiars wins; still level, the crown is shared.

## What the brief left open, and what was chosen

| Question | Chosen | Why |
| --- | --- | --- |
| Who draws when? | One card each in turn, from one bog. | Stopping first has to mean something, and every draw is a small event for the whole table. Nobody waits for a rival's whole turn. |
| Who starts? | The lantern moves on one seat a night, from a random seat. | Measured: no seat wins noticeably more than its share. |
| What happens when the bog runs out? | Everything drawn on earlier nights is shuffled back in, in the middle of a night if need be. | The bog carries over from night to night, so counting cards pays, as the brief wants. |
| When is the market seen? | At dusk, before foraging. | Knowing you need one more bone is what makes the next draw tempting. |
| How does it refill? | It doesn't. Unclaimed cards sink for good and new ones come at dusk. | Greedy witches really do face fewer cards. With four witches it is six cards for six nights, exactly the thirty-six. |
| How many cards may you claim? | As many as you can pay for, one at a time in turn. | First choice matters every time round, not once. |
| Do leftovers carry over? | No. They become stew. | Nothing to track between nights, and a big harvest is never wasted, so pushing on always has a reward. |
| What does a Bogburst leave you? | Nothing that night, though you still play a hex you had saved. | The brief says the haul is lost. The kindness comes at the next dusk instead. |
| Can the last witch catch up? | A wisp at dusk, and a sixth night that counts double. | Without them, last place before the final night almost never won (about 2 matches in 100 with four witches), and one of his achievements asks for exactly that. |
| Does a familiar matter late? | Each is worth 2 Renown at the end. | Without it nobody wanted one after the third night. |
| A fourth familiar? | Send one home. | Keeps his limit of three. |
| How are hexes kept from bullying? | One played each a night, and nobody can be hexed twice in one night. | His cap, plus the other half of the same worry. |
| When do hexes land? | After everybody has brewed. | You choose a target knowing the night's real standings, and a potion never lands on top of a hex you couldn't have foreseen. |
| What is a hex worth to the one who plays it? | 2 Renown, always. | Hexes about tomorrow would be dead cards on the sixth night. |
| How do you pay? | The game pays for you: the exact ingredient, then the most plentiful, wisps last. | Never a menu about mushrooms. |

## Changes to his six cards

Names, effects and costs are his, except two that measured as the weakest cards in the game:

- **The Hat That Knows Too Much** costs 1 bone and 1 wisp, not 2 bones and 1 wisp.
- **The Dramatic Opossum** also gains 3 Renown for the performance when it saves you.

## CPU witches

All five are given only what a person in their seat could see, never the order of the bog, and draw the same cards. Each
weighs what the harvest could buy tonight against the chance of losing it.

| Witch | How she differs |
| --- | --- |
| Granny Rot | Stops early, likes potions |
| Mad Mabel | Draws when the odds say stop |
| Auntie Newt | Values familiars, more with each one |
| Petunia the Petty | Overpays for hexes |
| Mother Mire | Counts what is left in the bog, gets bolder when behind |

Difficulty is how well they think, never what they draw. **Beginners** look one card ahead, misjudge often and
ignore what rivals will take. **Old hands** look two ahead and slip a little. **Ancients** look two ahead, count
every card and don't slip.
