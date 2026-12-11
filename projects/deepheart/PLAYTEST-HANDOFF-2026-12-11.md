# Deepheart: playtest handoff, 2026-12-11 PT

Silas asked on 2026-12-11 PT, during the last m8 roadmap task (t-047): "assess that we actually met our planned tasks, fill in any missing gaps, and then close the last task". This file records that assessment, the gap closed and what human playtesting should look at. It is a handoff, not an approval: human playtesting, any later balance changes and public release are separate.

## Intended game (m8, "one coherent delve")

- One competitive deckbuilding match against CPU rivals and/or friends: Versus first, then Collections. Classic Solo and Solo Delve are retired from player paths, and old saves are preserved.
- **v6 rules (`delve-competitive-6`):**
  - Draft four delvers, one per class (Muscle, Magic, Support, Wildcard), from private seeded offers. Each brings two class cards and a signature card, for a 12-card start, plus a crew passive. The deck cap is 15 and the hand is 5.
  - Three dungeon piles per layer, with the boss buried in one pile and encounter rooms mixed in. Combat is automatic by numbers: guard covers missing attack, and there are no wounds.
  - Trophy cards are worth renown and also play. Monsters ripen by +1 renown per round, up to +2.
  - A five-slot seeded merchant sells weapons, coins, spells and gear. Gear scores renown or burns for gold. Magic items come from bosses and the Travelling Merchant.
  - Trash and burn make room in the deck. Wildcards can claim a monster or steal gold.
  - Trailing crews get catch-up: first pick of the merchant at each new layer, discounts and turn-start supplies.
  - The match ends after round 9, when the Hollow King falls, or when the Ember Deep is empty.
- Results podium, win/loss record, leaderboard, turn ribbon and rival-turn feed. The illustrated How to play guide matches the channel tutorial sidebar.

## Assessment of the planned m8 tasks

| Task | State | Evidence |
|---|---|---|
| t-028 front door | done | KR #6737 |
| t-029 crew draft (v5 crew of two) | done | KR #6738; superseded for new matches by t-038 |
| t-030 one Dominion table | done | KR #6941, #7001 |
| t-031 Solo Delve on the table | cancelled | Silas 2026-12-07 PT: kill Solo Delve |
| t-032, t-035, t-037 re-home progress, retire Solo Delve, four-way seat split | done | KR #6767 |
| t-033 anthro art canon audit | done | KR #7043 |
| t-034 rules checkpoint | done | Silas's 2026-12-07 PT rulings |
| t-036 trophy cards and renown | done | KR #6761 |
| t-038 four-class crew | done | KR #6896, #6906 |
| t-039 merchant and card kinds | done | KR #6914, #6927, #6964 |
| t-040 dungeon piles and bosses | done | KR #6941, #6955 |
| t-041 crew/merchant/dungeon confirmation | cancelled | nonblocking verdict task (owner direction 2026-12-10 PT) |
| t-042 results screen | done | KR #6891, #6935 |
| t-043 win/loss record | done | KR #6900 |
| t-044 leaderboard | done | KR #6979, #6983, #7006 |
| t-045 turn ribbon and rival feed | done | KR #6913 |
| t-046 v6 playtest harness | done | KR #6932, #6948, #7035 |
| t-047 interesting-choices pass | done (this closeout) | KR #6969 through #7137, then KR #7149 |
| t-048 v6 card list | done | KR #6886 |
| t-049 human playtest of v6 | cancelled | the post-gate human playtest (this handoff) |

### Gap found and closed: v6 was not what players got

Every m8 v6 task had shipped, but `competitiveRulesFor()` still returned `delve-competitive-5` for a new match. Local CPU and online play therefore created v5 matches, with a two-delver crew, no merchant piles and no gear. Only tests and the balance simulator reached v6; the t-047 notes say "v6 not default", and promotion had been deferred from t-038 and t-040 without an owner. The in-game rules guide also still taught v5.

KR #7149 closes this:

- New local and online matches use v6. Saved v1 to v5 matches replay under their own catalog.
- Quests, achievements and scrapbook credit v6 matches. The v6 Versus contract earns all 22 local achievements over 60 save-by-save matches, and replays earn nothing. Brannoc and Thessaly are both Muscle, so "Room in the House" now counts drafting each of them across matches.
- "It Had Teeth" also counts the v6 Sealed Chest, and Heavy Pockets is 11 gold in v6, at the same rarity as 20 gold in v5.
- The rules guide and sidebar are rewritten for v6, with a new "Rivals and catching up" section.
- The browser matrix now drafts a four-class crew in a local CPU match at 390, 768, 1440 and 1920 px.
- All 119 v6 card, delver, monster and room art keys resolve to delivered raster art.

Merge receipt: KR #7149 merged 23147f0f50c1a5915d9c6d3360065cf268ca6b66 at exact head 1afa487d6cd8d46221df911362bc221ec8d98065 (2026-12-11T09:34:50Z): 22 successful checks including TypeScript, Deepheart online viewport matrix 48750957020, balance formats A-D 48750956958 and mixed-seat MariaDB, one skipped autofix. New local and online matches are v6; v1-v5 saves replay; v6 Versus credit, rules guide and sidebar updated. No deployment verified.

## Balance against the t-046 targets

Latest matrix: 48736749974, after KR #7137, 1,680 matches. The game ships format A (four delvers, three cards each, a 12-card start). Results are competitive-only, any style against the field.

| Target | Format A | Met |
|---|---|---|
| A never-fight gear plan wins at least 30% | 38.75% | yes |
| "Biggest" is not the best style | the house CPU is strongest | yes |
| At least 1.5 lead changes per match | met in the #7137 run (3.23 in the #7119 run) | yes |
| Mean winning margin under 25% of the winner's renown | 0.213 | yes |
| Fewer than 15% of fight steps are dead | 12.66% | yes |
| At least 70% of turns offer two or more meaningful options | met in the #7137 run (98.81% in the #7115 run) | yes |
| No playstyle wins more than about 60% | 67.5% (the house CPU) | near miss |
| The King falls in 50 to 70% of matches | 73.5% | near miss |
| A match against CPUs lasts under 15 minutes | not measured with people | playtest |

The all-field numbers include the deliberately weak thin and maximiser styles, so they spread wider: strongest 77.92%, margin 0.366. They are kept as diagnostics, not as targets.

## What to watch in human play (optional feedback, not gates)

- **Is the house CPU too strong a rival?** It is the best of the styles tested (67.5% against the field). That suits a CPU opponent, but a match with three house CPUs may feel lopsided.
- **Does the Hollow King fall a little too often?** At 73.5%, most matches end on the King rather than at the round cap.
- How long a 2, 3 and 4-seat match takes against CPUs, and whether the "take the King when ahead" tension reads at the table.
- Whether the four-class draft, gear burn, ripening and Wildcard claim are understandable from the How to play guide alone.

Record actionable findings as `playtest_iteration: true` tasks. Balance retuning, any new mode (the Slay the Spire-style single player stays deferred) and public release are separate decisions.

## Not verified in this session

- Production deployment. kindrobots.org redeploys from main, but no live signed-in match was played here.
- Real art in the browser matrix. That harness serves fixture image bytes by design. Art delivery was checked by key resolution and by the earlier art audits (t-033, the art ledger).
