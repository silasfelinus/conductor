# MONSTRIQUE — Saga growth budget

_2026-11-29 PT · t-010 · author-facing planning note. Measured numbers come from Kind Robots
`utils/scripts/verifyMonstriqueEndingsScrapbook.test.ts` (contract shard 4), which plays every
chapter to its fixpoint in both editions and prints the table below. The limits at the end are held
by that test. **Human playtest numbers come later in t-012/t-013 and replace the estimates here.**_

## What was measured

The test runs a greedy graph search per chapter: from the chapter's start it takes every action
that finds something new (a clue, flag, topic, item, question or favour), walks to the next room
when a room is exhausted and stops when nothing new is left. That is a **completionist** run: every
optional look, favour and joke line is found. It counts:

- **finds**: actions that found something new;
- **words heard**: dialogue words on those actions (refusal jokes not counted);
- walks and refused tries (reported by the test; the search's own wandering, not a human's).

| Ch | Chapter | Rooms (new) | Hotspots (new) | Finds general / mature | Words heard general / mature |
| --- | --- | --- | --- | --- | --- |
| 1 | The Last Call | 9 | — | 87 / 109 | 2,156 / 2,789 |
| 2 | Beach Hex | 6 | 29 | 124 / 159 | 3,510 / 4,526 |
| 3 | Brine Bottoms | 7 | 33 | 147 / 185 | 4,408 / 5,365 |
| 4 | Silver Bite | 6 | 30 | 163 / 201 | 5,447 / 6,425 |
| 5 | Six Decades of Screams | 5 | 28 | 193 / 228 | 6,716 / 7,628 |
| 6 | Last Call Again | 3 | 18 | 170 / 196 | 6,300 / 7,016 |
| | **Total** | 36 | | **884 / 1,078** | **28,537 / 33,749** |

The mature edition adds about 20% (flirts, romances, mature-only lines). Romance and favours never
gate a clue, so the general edition holds the whole case.

## Play-length estimate

Model: reading at 180 words a minute, plus about 16 seconds per find (choosing a verb and a target,
walking, and one wrong try on average before the right one).

| Ch | Completionist, general | Completionist, mature | First run, story only (≈55%) |
| --- | --- | --- | --- |
| 1 | 35 min | 45 min | 20 min |
| 2 | 53 min | 68 min | 30 min |
| 3 | 64 min | 79 min | 35 min |
| 4 | 74 min | 89 min | 40 min |
| 5 | 89 min | 103 min | 50 min |
| 6 | 80 min | 91 min | 45 min |
| **Game** | **≈ 6.6 h** | **≈ 7.9 h** | **≈ 3.5–4.5 h** |

Chapter One's 35 minutes sits inside the kit's Vignette band (20–40 minutes), which is a useful
sanity check on the model. The whole case is a Saga in length (a campaign across sessions), while
the kit spec stays at Vignette tier on written allowances until playtests earn promotion.

Uncertainties: the reading rate, how many wrong tries a real player makes (the Thimbleweed-style
hint lines keep this low), and replays for the five finale endings (each extra front page is about
5 minutes from the Chapter Six save). t-012/t-013 should time real runs per chapter and per edition
and replace this table.

## Growth budget

Silas, 2026-11-29: "Go ahead and add limits as needed" — MONSTRIQUE raises its own limits as a
per-game allowance; other games keep the shared caps. These are the current ceilings. Raising one
is a written decision here first, then the code allowance and the test together.

| Dimension | Now | Ceiling | Where it is enforced |
| --- | --- | --- | --- |
| Chapters | 6 | 6 (a seventh needs Silas) | test `SAGA_BUDGET.chapters` |
| Badges | 41 | 41 (per-game allowance) | `MAIN_GAME_ACHIEVEMENT_ALLOWANCES`, test |
| Kit endings | 11 | 11 (allowance) | kit spec `allowances`, test |
| Kit scrapbook moments | 15 | 15 (allowance) | kit spec `allowances`, test |
| Scrapbook ledger pages | 55 | 80 | test `SAGA_BUDGET.ledgerPages` |
| Title trailer shots | 9 | 12 (kit beats 3–5) | test |
| New rooms per chapter | 3–9 | 8 (the motel hub excepted) | this note |
| Finds per chapter, general | 87–193 | 220 | this note |
| Words heard per chapter, general | 2.2k–6.7k | 7,500 (≈ 90 minutes with play) | this note |
| Art per chapter round | 12–20 jobs | 24 jobs (rooms, figures, portraits, plates) | ART-PIPELINE.md rounds |
| Cutscene panels per chapter | ≤ 10 | 12 | ART-PIPELINE.md rounds |
| Ending plates | 1 per filed ending | 1 per ending | ending ledgers |

What the ceilings mean in practice:

- **More content goes into replay depth, not more chapters.** The five finale endings, the ledger
  and the idol arcs are where new material belongs: side cases of at most 60 minutes, new ledger
  pages, more idol cards. A seventh chapter is a new Saga decision for Silas.
- **The finale is the longest a chapter should get.** Chapters Five and Six already run 80–90
  minutes completionist. New puzzles in either should replace, not add.
- **Kit tier promotion is playtest-backed.** The Playbook Kit spec moves from Vignette to Standard
  or Saga only when t-012/t-013 timings and feedback land; until then the allowances above carry it.
- **Scrapbook growth is cheap and safe.** Ledger pages are general-safe, earned from existing
  evidence and never gate a clue; the 80-page ceiling leaves room for the Studio's editorial pages
  without turning the scrapbook into a checklist.

## Related

- STORY-BIBLE.md "Endings" and "Kit growth"; FRANCHISE-HISTORY.md (the seven eras).
- Kind Robots: `utils/monstressConvention/epilogues.ts` (finale consequences),
  `utils/monstressConvention/scrapbookLedger.ts` (eras, cast, secrets, Odette's deals),
  `utils/monstrique/trailer.ts` (title trailer).
