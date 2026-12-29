# Bog Witch: balance results

Measured on 2026-12-28 PT with the rules in [RULES.md](RULES.md): 14,300 automated matches between CPU witches, 12,000 of
them the main run (4,000 each with two, three and four Old hands, a random cast each time). Run it again after any
change with `npm run balance:bog-witch -- <matches> <witches> <damp|murky|drowned> <first seed>` in kind_robots; the main
seeds start at 100001, 200001, 300001 and 400001.

## Against the targets in the brief

| Target | Result | Met? |
| --- | --- | --- |
| Bogbursts in 15–25% of player rounds | 16.4% with two witches, 17.1% with three, 17.7% with four. Mad Mabel 24–26%, Granny Rot 12–14%. | Yes, at the low end |
| Minimal first-player advantage | Two: 48.9 / 51.0%. Three: 32.6 / 34.2 / 33.3%. Four: 24.7 / 26.0 / 25.2 / 24.2%. | Yes |
| No dominant strategy | No fixed habit beats judgment. Against three thinking witches (fair share 25%), always stopping at two curses wins 15%, always pushing to seven ingredients 12%, stopping at the first curse 2%. A thinking witch wins 25%. In the main run no card's owner wins more than about 1.55 times a fair share. | Yes, for the strategies tried |
| No player elimination | Everybody plays all six nights. | Yes, by the rules |
| Waiting under 15 seconds | In 95 of 100 waits, others make at most 2, 4 or 7 moves (two, three, four witches). Against CPU witches at the steady pace that is up to about 6 seconds. | Against CPU witches, usually. With people it depends on them |
| Match of 15–20 minutes | 123, 181 or 237 decisions a match. Not measured in minutes. | Needs people |
| Learned in under two minutes | Not measured. | Needs people |

## Other things worth knowing

- Better thinking wins: with the same taste in every seat, Beginners win 18%, Old hands 39% and Ancients 42% (900 matches).
- Last place before the sixth night still wins 32% of the time with two witches, 16% with three and 9% with four.
- The winner averages 45 to 47 Renown, about 9 to 14 ahead of second. One to three matches in 100 end in a shared crown.
- An average kept harvest is 6.3 to 6.7 ingredients. More than half of witches bank ten or more at least once a match, so
  the achievement A Fungus Among Us is easier than it sounds.
- With four witches, Mother Mire (31%) and Auntie Newt (29%) win most and Petunia the Petty (19%) least.

CPU witches are not people. These numbers show the rules hold together; whether it is tempting, funny and worth another
round is for the playtests.
