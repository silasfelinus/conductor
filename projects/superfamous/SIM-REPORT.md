# Superfamous simulation report: measured baseline, 2026-12-07

**Decision: no tested configuration passes the full acceptance bar.** Retain the seven-location board, three-location bid cap, Clash die, runner-up consolation and public awards as provisional playtest defaults; do not represent these as tuned rules. The armor-spending alternative deserves a controlled follow-up, not immediate promotion. The prototype engine is executable and deterministic; balance remains a substantive design defect, not a broken CI run.

## Provenance and method

- Kind Robots [PR #6781](https://github.com/silasfelinus/kind_robots/pull/6781), final head `2996e7fba3479892fffa657231ba4c4e06f61b3e`, squash `b90e0962ff060266d8214c27f5ebedaa2ac89ce9`.
- [Final-head workflow 47831838635](https://github.com/silasfelinus/kind_robots/actions/runs/47831838635): ten successful jobs. All nine final-head PR workflows and branch janitor passed. Earlier run 47827783346 is not counted again.
- 10 configurations, each 1,000 two-seat, 1,000 three-seat and 10,000 four-seat eight-round seeded games: 120,000 games, 30 distinct variant/edition/seat cells, 450,000 player-games. Five seat-view-only deterministic CPU policies rotated through seats. Same start seed, 1, per sample; these are paired design experiments, not independent human observations.
- The complete aggregate JSONL records copied from the final job logs, with source job IDs, are preserved in [SIM-EVIDENCE-2026-12-07.jsonl](SIM-EVIDENCE-2026-12-07.jsonl). Each record includes raw counts and denominators, lane-level totals, style/attribute/alignment shares, and pass marks. The temporary workflow artifacts have a 14-day retention; this file preserves the actual aggregate evidence.
- Reproduction: check out the tested head and run `npx tsx utils/scripts/simulateSuperfamous.ts 10000 <variant> <edition>`. This is an engine simulation, not browser QA, not a human preference estimate, and not an exhaustive search for optimal strategies.

## Four-player comparison

All values are percentages except pass count. Style order: specialist / generalist / engine-builder / fame-rusher / villain-hunter. Showdown = contested ordinary claims divided by all ordinary claims, **not** fraction of contested rounds.

| Configuration | Style win shares | Showdown | Comeback | Empty player-round | Marks passed |
| --- | --- | ---: | ---: | ---: | ---: |
| baseline (e3) | 11.15 / 29.49 / 4.04 / 17.11 / 38.21 | 21.50 | 31.67 | 0.070 | 2/8 |
| baseline (e2) | 12.67 / 23.65 / 3.39 / 18.76 / 41.53 | 21.50 | 25.20 | 0.417 | 2/8 |
| no-clash-die (e3) | 11.62 / 32.92 / 3.59 / 15.78 / 36.09 | 20.80 | 31.66 | 0.067 | 2/8 |
| grudges (e3) | 11.06 / 28.72 / 4.01 / 16.90 / 39.31 | 21.37 | 31.35 | 0.076 | 2/8 |
| seeded-ties (e3) | 11.13 / 29.61 / 3.70 / 16.74 / 38.82 | 23.49 | 31.50 | 0.003 | 2/8 |
| two-locations (e3) | 19.00 / 10.52 / 1.03 / 42.73 / 26.72 | 9.46 | 23.94 | 0.016 | 1/8 |
| four-locations (e3) | 7.62 / 34.61 / 10.52 / 6.26 / 40.99 | 29.11 | 33.76 | 0.113 | 2/8 |
| no-runner-up-credit (e3) | 11.16 / 29.55 / 4.06 / 17.04 / 38.19 | 21.50 | 31.74 | 0.411 | 2/8 |
| no-unused-token-credit (e3) | 11.16 / 29.49 / 4.04 / 17.11 / 38.20 | 21.50 | 31.67 | 0.071 | 2/8 |
| spend-uncontested-armor (e3) | 12.39 / 23.27 / 4.69 / 25.20 / 34.45 | 21.09 | 26.65 | 0.072 | 2/8 |

Pass thresholds: each style 15–35% of wins; contested claims 30–60%; comeback at least 25%; each top attribute 10–25%; each winning alignment at least 20%; empty player-rounds below 10%; form two at least 90% per style; form three 40–70% per style. No configuration passes more than two marks. Two-location cap fails even comeback. Four-location cap approaches the showdown target at 29.11% but worsens strategy disparity and reduces villain-aligned winners. This changes bid breadth, **not board size**.

## Baseline by seat count

| Seats | Games | Contested claims % | No-contest rounds % | Comeback % | Grand Villain first % | Occupied lane-rounds | Destroyed lane-rounds |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 1000 | 11.22 | 49.44 | 11.40 | 6.40 | 2756 | 16 |
| 3 | 1000 | 31.63 | 0.60 | 29.60 | 0.00 | 23 | 0 |
| 4 | 10000 | 21.50 | 4.66 | 31.67 | 0.00 | 0 | 0 |

The baseline four-seat winner alignment is hero 66.86%, neutral 16.03%, villain 17.11%. Highest-attribute shares (fractional ties) are strength 25.62%, agility 25.55%, guts 5.80%, mind 14.65%, occult 10.70%, rizz 17.69%. Reinforced relationships: 6.18% of final occupied roles have at least 3 points; 1.02% have 6. These are role shares, not player shares. The four-seat baseline shows zero observed occupied/destroyed lane-rounds after resolution; this is not proof there was never pre-resolution occupation. Grand Villain wins zero out of 10,000 four-seat games (also zero in all three-seat samples); two-seat baseline is 6.4%.

### Progression and economy

Four-seat baseline form two / form three reached per style: specialist 16.40% / 4.14%; generalist 1.41% / 0%; engine-builder 100% / 100%; fame-rusher 0% / 0%; villain-hunter 47.31% / 18.99%. The engine-builder policy reliably reaches the final form while the other policies rarely do; its training priority has almost no winning payoff in this policy mixture. Style-specific training claims were not counted, so monopolization is a hypothesis rather than a measured result. This is a severe progression/utility mismatch, not evidence that every individual signature is weak.

Average player end-state: 6.48 Plot Armor, 12.07 Credits, 19.47 Renown. Spending Armor on uncontested activities instead reduces final Armor to 2.60 and raises armor spent from 1.69 to 6.36, while fame-rusher win share increases to 25.20% and villain-hunter falls to 34.45%. Specialist and engine-builder remain below target. Runner-up compensation increases final Credits from 9.61 to 12.07 while win share barely changes and zero-progress rounds drop from 0.411% to 0.070%; retain for now. Awards (edition 3 without runner-up vs edition 2 baseline) improve comeback from 25.20% to 31.74% and neutral wins from 12.61% to 16.04%, but do not achieve the alignment target. Edition 2 versus full edition 3 bundles awards and compensation, so the no-runner-up cell is the cleaner awards comparison. Neither turning off unused-token conversion nor removing runner-up Credits is equivalent to removing all Credits.

## Proposed redesign and next test

1. Fix the progression bottleneck before tuning individual powers: test a capped, meaningful advancement opportunity on a successful ordinary activity, with training still the strongest advancement route. Compare against baseline with per-seat growth, form-two/three and actual use of tier powers. Avoid automatic universal stat grants until measured. Teach bots to value attainable evolution rather than monopolizing training for its own sake, and make advancement pay off in fame.
2. Test a smaller threat bounty and/or escalating Doom on unresolved threats, with an always-available recovery action; record **pre- and post-resolution** threat occupation/duration, source-specific Renown, and villain contributions. Current four-seat policies cover most lanes and neutralize the villain too easily. Do not increase permanent lockout or allow a trailing player to hold the table hostage.
3. Preserve three-location cap as provisional; neither tested alternative meets the full bar. Do not expand board or enable grudges by default. Try an armor expenditure variant alongside the progression change, keeping separate single-factor cells. Use targeted 1,000-game smoke tests before the full 10,000-game paired confirmation. Keep current save editions immutable; proposed changes require new edition or explicit experiment-only rules.
4. Improve bot policy diversity and reduce deterministic seed/style correlation: independent seat permutations and a second seed block; give fame-rushers and generalists a rational route to training and advancement; collect role opportunity, spend, advancement and ability-use counts. Human enjoyment and fairness still need playtests.
5. Keep awards and runner-up compensation provisional. Test positive vs neutral vs negative alignment trajectories and role incentives. Neutral and villain outcomes are underrepresented even with awards.

## Remaining experimental acceptance

Not evaluated: six/eight-location board shape, complete Credits removal, five personal role slots, Rizz-first head-to-head, alternative threat allocation/budgets and relationship reinforcement thresholds, explicit liquidation versus activation policy, exact-three/four stress, per-card reward distributions, alignment transitions and pre-resolution occupation durations. The aggregate metrics cannot substitute for these. Keep t-006 open for the required structural comparisons and follow-up confirmation; full-content tuning and CPU difficulty are t-015, device/adversarial QA t-009/t-024. No new tasks needed. No claim of human approval, final art or playtest readiness.

## Edition 8 structural comparison (2026-12-07 PT)

Evidence: [Kind Robots #6832](https://github.com/silasfelinus/kind_robots/pull/6832), [Actions run 47993818990](https://github.com/silasfelinus/kind_robots/actions/runs/47993818990), exact PR head `c29a43bdd619b9dadacf91733f7d3b03207cc062`; six matrix jobs completed successfully. 72,000 completed matches across 18 cells (1,000 each at two and three seats, 10,000 at four seats per variant); raw verified job-log JSON in SIM-EVIDENCE-2026-12-08-EDITION8.jsonl. All use the same seven-location board and five policies from the earlier experiment; seat-count and seed limitations are unchanged. Capacity options affect four seats only; matching smaller-table cells are expected, not independent evidence of a treatment.

| Variant | Specialist / generalist / engine builder / fame rusher / villain hunter win share % | Contested claims % | Comeback % | Empty player-rounds % | Marks |
| --- | --- | ---: | ---: | ---: | ---: |
| per-seat-neglect | 9.18 / 16.99 / 26.98 / 31.95 / 14.90 | 19.43 | 31.04 | 0.14 | 3/8 |
| baseline | 10.68 / 29.95 / 4.72 / 17.22 / 37.43 | 21.83 | 32.91 | 0.07 | 2/8 |
| two-locations | 18.36 / 10.86 / 0.19 / 43.86 / 26.73 | 10.07 | 24.06 | 0.02 | 1/8 |
| four-locations | 7.26 / 34.78 / 10.63 / 6.37 / 40.96 | 29.56 | 34.75 | 0.11 | 2/8 |
| single-capacity | 6.51 / 19.57 / 1.76 / 30.95 / 41.21 | 52.75 | 25.76 | 0.57 | 3/8 |
| double-capacity-four | 8.38 / 28.51 / 4.51 / 18.13 / 40.47 | 14.04 | 34.13 | 0.00 | 2/8 |

No configuration meets more than three of eight marks. Per-seat neglect improves engine-builder win share from 4.72% to 26.98%, and winner alignment meets its target (47.07% hero, 20.98% neutral, 31.95% villain). However specialist falls to 9.18%, contested claims to 19.43%, and four-seat Grand Villain still wins none. It is an experimental stress condition, not a live recommendation. Single-capacity improves contested claims to 52.75% but engine-builder win share collapses to 1.76%, with seven Grand Villain-first outcomes. Double-capacity yields 14.04% contested claims and 36.28% no-conflict rounds, against 4.70% baseline. Four-location bidding brings contested claims to 29.56% but villain hunter takes 40.96%, and two-location bidding makes engine-builder almost noncompetitive (0.19%). Retain mixed capacity and three selections pending more useful progression tuning. Baseline four-seat Grand Villain-first remains zero; two-seat baseline falls to 3.8%. Edition 8 includes multiple bundled content/rule changes and is not a single-factor comparison against edition 3.

Next: distinguish CPU policy quality from game-rule quality. Expose readable personalities and difficulty, preserve sealed information, then test advancement opportunity and antagonist pressure with paired seeds. Remaining six/eight-location board shape, complete Credits removal, five personal role slots and other structural comparisons are still not evaluated. Do not close t-006 solely on these successful runs; t-015 owns live opponent implementation and full-content tuning.

## Shipped CPU policies and progression experiment (2026-12-08)

Evidence: [KR #6845](https://github.com/silasfelinus/kind_robots/pull/6845), [Actions run 48011717435](https://github.com/silasfelinus/kind_robots/actions/runs/48011717435), exact final head `13c2e776151b4176739705eac51683835a93be52`. Six jobs successful; 72,000 games across 18 cells, same seat counts and seed blocks as previous report. Raw output preserved in SIM-EVIDENCE-2026-12-08-LIVE-CPU.jsonl. New policy-driven results are not directly comparable to old experimental policy mixtures as a single-rule intervention.

| Variant / difficulty | Specialist / generalist / engine builder / fame rusher / villain hunter win share % | Contested claims % | Comeback % | Marks |
| --- | --- | ---: | ---: | ---: |
| baseline / hard | 8.16 / 24.80 / 9.78 / 36.70 / 20.56 | 37.60 | 25.50 | 3/8 |
| growth-and-training-fame / normal | 0.84 / 48.74 / 2.05 / 30.03 / 18.34 | 29.20 | 25.29 | 2/8 |
| training-fame / normal | 0.68 / 54.62 / 2.05 / 24.38 / 18.27 | 29.45 | 26.54 | 2/8 |
| baseline / easy | 7.70 / 16.16 / 1.98 / 52.92 / 21.24 | 13.92 | 24.31 | 1/8 |
| earned-growth / normal | 1.53 / 29.44 / 2.57 / 45.24 / 21.22 | 29.20 | 23.00 | 1/8 |
| baseline / normal | 1.19 / 36.29 / 2.46 / 39.30 / 20.76 | 29.45 | 27.59 | 2/8 |

No configuration meets more than three of eight marks. Normal baseline Generalist form two 2.94%, form three zero; it chooses its weakest attribute every time. Earned growth increases form three attainment to nearly 100% in the other four policies without addressing the Generalist (still zero). Normal baseline Specialist win share 1.19%, Engine Builder 2.46%, and neutral winner share 0.03%. Extra Training fame increases the already-dominant Generalist's win share to 54.62% and does not fix evolution. Combined growth and fame further reduce Specialist to 0.84%. Do not enable either experimental rule by default. Hard baseline yields 37.60% contested claims and 25.50% comebacks, meeting three marks; Easy 13.92% contested claims. The Grand Villain never finishes first in any four-seat cell. Same-difficulty mixtures do not establish relative difficulty in direct competition.

### Gadget use, four-seat Normal baseline (10,000 matches)

| Card | Acquired | Activated | Redeemed |
| --- | ---: | ---: | ---: |
| gadget-backup-suit | 6213 | 0 | 0 |
| gadget-climbing-line | 6240 | 1005 | 0 |
| gadget-dead-drop | 6181 | 4701 | 0 |
| gadget-dummy-camera | 6213 | 6213 | 0 |
| gadget-emergency-battery | 6211 | 5775 | 0 |
| gadget-field-medic | 6212 | 273 | 0 |
| gadget-impact-recorder | 6164 | 143 | 0 |
| gadget-locked-case | 6196 | 373 | 0 |
| gadget-press-pass | 6168 | 3076 | 0 |
| gadget-rescue-harness | 6226 | 2405 | 0 |
| gadget-spare-parts | 6195 | 6014 | 0 |
| gadget-telemetry-visor | 6182 | 0 | 0 |

Telemetry Visor and Backup Suit have zero observed uses and redemptions despite thousands of acquisitions. This demonstrates policy omissions (no pre-bid gadget/merchandise choices; Normal armor cap of one), not inherently unusable cards. Other gadgets have useful observed activation, and none was redeemed. Every observed encounter choice pair has at least 5% use for each branch in this cell; this does not establish equal utility. Next policy pass [KR #6851](https://github.com/silasfelinus/kind_robots/pull/6851) targets attainable evolution before diversification, competitive bid breadth, fame after evolution, neutral trajectories, and actual gear use/redemption. Matched original/tuned comparisons at seeds 1 and 10001 distinguish reproducible changes from seed effects; keep t-015 open for evaluation, further tuning, and per-card analysis. No final balance, live deployment, or human approval claim.

## Matched-seed CPU policy tuning (2026-12-08)

Evidence: [KR #6851](https://github.com/silasfelinus/kind_robots/pull/6851), [Actions run 48018194944](https://github.com/silasfelinus/kind_robots/actions/runs/48018194944), exact head `08aa283cfd75ca56c1b672c36d48f91b63299fb4`; six successful jobs, 18 cells, 72,000 matches. Normal policies paired at seed blocks 1 and 10001, Hard paired at seed 1. Raw aggregates preserved in SIM-EVIDENCE-2026-12-08-TUNED-CPU.jsonl. Edition 8 rules unchanged. The original Normal seed-1 cell reproduces the earlier baseline exactly.

| Difficulty / revision / seed | Specialist / generalist / engine builder / fame rusher / villain hunter win share % | Contested claims % | Comebacks % | Neutral winners % | Marks |
| --- | --- | ---: | ---: | ---: | ---: |
| normal / original / 1 | 1.19 / 36.29 / 2.46 / 39.30 / 20.76 | 29.45 | 27.59 | 0.03 | 2/8 |
| normal / original / 10001 | 1.17 / 36.11 / 2.84 / 39.40 / 20.48 | 29.60 | 27.66 | 0.03 | 2/8 |
| normal / tuned / 1 | 27.89 / 29.66 / 4.04 / 19.68 / 18.73 | 35.65 | 30.99 | 17.30 | 4/8 |
| hard / tuned / 1 | 15.73 / 22.07 / 11.93 / 29.88 / 20.39 | 36.21 | 28.48 | 17.17 | 4/8 |
| normal / tuned / 10001 | 29.51 / 28.74 / 4.34 / 19.08 / 18.33 | 35.68 | 31.05 | 16.55 | 4/8 |
| hard / original / 1 | 8.16 / 24.80 / 9.78 / 36.70 / 20.56 | 37.60 | 25.50 | 0.04 | 3/8 |

Tuned Normal improves Specialist from 1.19% to 27.89% (second seed 1.17% to 29.51%), Generalist form-two from 2.94% to 100% (second seed 2.91% to 100%), and contested claims from 29.45% to 35.65% (second seed 29.60% to 35.68%). Comebacks exceed 30% in both tuned Normal cells. Neutral winner share improves from 0.03% to 17.30%/16.55%, not yet the 20% mark. Tuned Normal and Hard pass four of eight marks, compared with two and three respectively in original seed-1 cells. Form-three attainment overshoots for most policies and Engine Builder still wins too rarely (4.04%/4.34% Normal, 11.93% Hard). Four-seat villain-first remains zero. Do not confuse successful CI with achieving all numerical targets.

### Gadget use

Four-seat Normal seed-1 tuned Telemetry Visor: 5,766 acquisitions, 923 activations and 3,061 redemptions; Backup Suit: 5,869 acquisitions, 1,404 activations and 3,375 redemptions. Both were unused in the matched original cell. Seed 10001 reproduces usage: Visor 884 activations and 3,162 redemptions of 5,814 acquisitions; Suit 1,524 activations and 3,347 redemptions of 5,820. These count card transactions, not unique players. Neither card needs a speculative buff to make its existing effect usable.

Next: target Engine Builder's conversion of resources into Renown, preserve viable alternatives to a single strong attribute, and test meaningful antagonist pressure with bounded recovery. Do not add unrestricted growth or Training fame, rejected in the previous report. Final adversarial validation remains t-024; no human approval or deployment claim.

## Competitive Engine Builder and finale targets (2026-12-08)

Evidence: [KR #6855](https://github.com/silasfelinus/kind_robots/pull/6855), [Actions run 48023524985](https://github.com/silasfelinus/kind_robots/actions/runs/48023524985), exact head `f72654e3db6a3653fc3c572884bd915b485aed30`. Five successful jobs, 15 aggregate cells and 60,000 matches. Full raw counts in SIM-EVIDENCE-2026-12-08-COMPETITIVE.jsonl. The tuned baseline reproduces previous seed-1 results. All cells use edition 8 and seed 1.

| Variant / difficulty / revision | Specialist / generalist / engine builder / fame rusher / villain hunter win share % | Neutral winners % | Villain first % | Mean contribution | Mean target | Marks |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline / normal / tuned | 27.89 / 29.66 / 4.04 / 19.68 / 18.73 | 17.30 | 0.00 | 34.52 | 8.01 | 4/8 |
| finale-target-six / normal / competitive | 15.29 / 17.68 / 44.03 / 10.38 / 12.62 | 30.92 | 0.41 | 37.98 | 24.00 | 5/8 |
| finale-target-four / normal / competitive | 15.29 / 17.70 / 44.07 / 10.31 / 12.63 | 30.97 | 0.00 | 37.98 | 16.00 | 5/8 |
| baseline / normal / competitive | 15.29 / 17.70 / 44.07 / 10.31 / 12.63 | 30.97 | 0.00 | 37.98 | 8.00 | 5/8 |
| baseline / hard / competitive | 8.50 / 13.45 / 48.76 / 16.51 / 12.78 | 31.71 | 0.00 | 34.22 | 8.02 | 5/8 |

Competitive Normal passes five marks (contested claims, comebacks, alignment, empty rounds, form two), up from four. Engine Builder conversion overcorrects: 44.07% wins at Normal and 48.76% at Hard, but final-form attainment drops to 0.91% and 2.08%. Both revisions have significant remaining style/form imbalances. Next isolate the narrower policy change: retain the earlier training preference until form two, cap armor expenditure between the previous two and new four, favor additional scoring only after the engine has developed, and retain the useful public-power and recruitment decisions. Test against a matched tuned and competitive control rather than adding broad stat grants or Training fame. Do not claim full balance closure on the basis of a higher count of marks alone.

Finale targets: four-seat Normal competitive average contribution 37.98 versus average target 8.00/16.00/24.00 for base targets 2/4/6; 9,967 of 10,000 games in the target-four cell finish with pressure zero. Raising the target alone to six produces only 41 villain-first results per 10,000 (0.41%), with no meaningful threat pressure improvement; retain live target two until pressure/recovery is tested. The three-seat target-six cell yields 1.3% villain-first and two-seat zero. Since the target affects only the finale, the matched competitive cells have identical pre-finale contribution and pressure. Future antagonist work should compare actual pressure persistence and neglected-lane incentives, not merely inflate the final threshold. No experimental rule adoption, deployment or human signoff claimed.

## Bounded CPU baseline for full-build development (2026-12-08)

Evidence: [KR #6876](https://github.com/silasfelinus/kind_robots/pull/6876), [Actions run 48065735732](https://github.com/silasfelinus/kind_robots/actions/runs/48065735732), exact final head `693112795dfaa337ac627c0ce506fa5c7e547688`, merged `0fcdbd2bc8daa0242bfc8f2399fe1415158cad7b`. Four successful jobs, 12 cells, 48,000 matches; cumulative recorded experiment runs 444,000 matches (includes matched repeated controls, not unique seeds). Raw aggregates in SIM-EVIDENCE-2026-12-08-BALANCED.jsonl.

| Difficulty / seed | Specialist / generalist / engine builder / fame rusher / villain hunter win share % | Contested claims % | Comebacks % | Neutral winners % | Marks |
| --- | --- | ---: | ---: | ---: | ---: |
| normal / 10001 | 20.10 / 20.11 / 34.18 / 12.96 / 12.65 | 37.93 | 39.74 | 27.01 | 5/8 |
| normal / 1 | 19.08 / 20.90 / 33.81 / 12.66 / 13.55 | 37.96 | 39.25 | 27.53 | 5/8 |
| hard / 1 | 11.01 / 17.30 / 36.75 / 20.12 / 14.82 | 37.47 | 35.05 | 26.56 | 5/8 |
| easy / 1 | 7.96 / 15.45 / 2.74 / 52.11 / 21.74 | 13.99 | 25.01 | 7.96 | 2/8 |

Normal Engine Builder win share is 33.81%/34.18%, inside the 15–35% target in both independent seed blocks, down from 44.07% in the competitive revision. Its final form is attained in 98.38%/98.31% rather than 0.91%; this restores viable evolution but overshoots the desired 40–70% range. Specialist and Generalist are near 20% each; Fame Rusher and Villain Hunter remain modestly below 15%. All five Normal styles exceed 99% form-two attainment, and the three alignments meet the 20% minimum in both blocks. Hard also passes five marks but Engine Builder remains slightly above 35%; Easy deliberately makes weaker decisions and remains uneven. All four-seat cells still have zero villain-first outcomes. Same-difficulty samples do not prove head-to-head difficulty ordering.

**Chosen development baseline:** keep the merged balanced CPU revision and edition-8 default mechanics. Do not adopt experimental finale targets or growth/fame switches. Full-content CPU implementation is usable: three difficulties, five distinct temperaments, private seat-view-only decisions, previously unused gadgets demonstrably activated or redeemed, and repeatable substantial improvements across 2/3/4 seats. The prototype numerical targets are not fully met. Record residual tuning (style spread, leading attribute share, final-form attainment, antagonist pressure and comparative difficulty) explicitly under t-024 and preserve t-006's structural experiments. Further tuning is not an implementation prerequisite for async/Legacy. Final balance, actual device/account behavior and human playtest readiness are not claimed.


## Matched threat pools and persistent Doom (2026-12-09 PT)

[KR #7030](https://github.com/silasfelinus/kind_robots/pull/7030), merged `64b2352d38814f2cf59500c24259aa52ce908596`, exact green head `68d980e472d58e1d2b95f90d85e0e62196f71332`, [evidence run 48459323775](https://github.com/silasfelinus/kind_robots/actions/runs/48459323775). All nine evidence jobs succeeded: 27 aggregate cells, 108,000 matches, edition 8 balanced Normal CPU, seed 1, matched controls. Raw counts in SIM-EVIDENCE-2026-12-09-THREATS.jsonl. Cumulative recorded games 552,000 (not independent unique seeds).

| Four-seat variant | Contested claims | Final Doom zero / 10k | Mean contribution | Mean target | Occupied lane-rounds | Destroyed lane-rounds | Marks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 37.96% | 9937 | 36.20 | 8.01 | 23 | 0 | 5/8 |
| fixed-two-threats | 39.00% | 9956 | 39.78 | 8.01 | 2612 | 0 | 5/8 |
| focused-persistent-doom | 39.44% | 8722 | 47.15 | 8.32 | 68011 | 246 | 5/8 |
| focused-threat-pool | 39.44% | 9825 | 47.16 | 8.01 | 67945 | 240 | 5/8 |
| four-locations | 52.55% | 9662 | 36.15 | 8.04 | 2 | 0 | 5/8 |
| no-unused-token-credit | 37.96% | 9937 | 36.20 | 8.01 | 23 | 0 | 5/8 |
| one-threat-per-seat | 39.03% | 9836 | 47.38 | 8.01 | 50068 | 148 | 5/8 |
| persistent-doom | 37.96% | 9639 | 36.20 | 8.04 | 24 | 0 | 5/8 |
| two-locations | 20.79% | 9961 | 34.84 | 8.00 | 2265 | 0 | 3/8 |

Zero villain-first results in all nine four-seat and all nine three-seat cells. Two seats: two-locations 62/1000, focused-persistent-doom 4/1000, focused-threat-pool 1/1000; other variants zero. Concentrating the pool increases occupied/destroyed lane-rounds and raises mean contribution from 36.20 to 47.16, widening the finale imbalance. Persistent Doom alone changes zero-pressure endings from 9937 to 9639; combined with focus, 8722. It does not solve the contribution surplus. No-unused-token-credit exactly reproduces baseline aggregate metrics; does not establish full Credits removal. Two competitive selections reduce contested claims to 20.79% and marks to three; four selections increase contests to 52.55% and retain five marks, but do not fix finale. Retain live three selections, shared neglect and bounded default Doom. No new competitive spaces or experimental mechanics adopted. Next compare finale contribution accounting (e.g. capped or decaying accumulated contribution) separately from pressure. Remaining structural experiments: full Credits removal, actual six/eight-location boards, five-role slots. Final tuning t-024. Do not infer fun or human balance from CPU-only samples.


## Bounded finale contribution (2026-12-09 PT)

[KR #7041](https://github.com/silasfelinus/kind_robots/pull/7041), merged `0267e2947fa14bfc42b4d298d4514e0c870d14db`, exact green head `78f8fd7106673a3dd28fcd857b47a6518c4e3a16`, [evidence run 48487288622](https://github.com/silasfelinus/kind_robots/actions/runs/48487288622). All eight evidence jobs succeeded: 24 cells, 96,000 matched games, edition 8, balanced Normal CPU, seed 1. Raw results in SIM-EVIDENCE-2026-12-09-FINALE.jsonl. Cumulative recorded games 648,000 including repeated controls. Lifetime contribution remains unchanged in matched games; only effective finale scoring and resulting bonuses differ.

| Variant | 2-seat villain wins / 1000 | 3-seat / 1000 | 4-seat / 10000 | 4-seat mean effective credit | Mean target | Marks |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 0 | 0 | 0 | 36.20 | 8.01 | 5/8 |
| finale-cap-four | 130 | 432 | 3178 | 16.86 | 16.01 | 5/8 |
| finale-cap-six | 459 | 957 | 9842 | 16.86 | 24.01 | 5/8 |
| finale-diminishing-four | 2 | 199 | 1036 | 18.97 | 16.01 | 5/8 |
| finale-diminishing-six | 131 | 977 | 9488 | 18.97 | 24.01 | 5/8 |
| finale-recent | 56 | 201 | 899 | 14.19 | 8.01 | 6/8 |
| finale-recent-four | 269 | 520 | 6325 | 14.19 | 16.01 | 5/8 |
| finale-target-six | 0 | 30 | 336 | 36.20 | 24.01 | 5/8 |

Recent contribution at the original target is the strongest provisional candidate: 5.6%, 20.1%, 8.99% villain-first at 2/3/4 seats, six of eight four-seat marks. Diminishing returns at target four gives 0.2%, 19.9%, 10.36%; capped contribution at target four gives 13%, 43.2%, 31.78%. High target with cap or diminishing credit overshoots dramatically at 3/4 seats; reject those. Recent target four also overshoots at 4 seats. Compare recent accounting on independent seeds and mixed difficulty before adopting; present explicit cooperative credit and decay in the interface if adopted, version historical journals to preserve original rules. No live default changes in this PR. The benchmark count is not equivalent to human balance. Remaining board-size, complete Credits removal and role-slot comparisons remain documented; do not add new competitive spaces to live gameplay merely to test them.


## Independent-seed and mixed-difficulty finale validation (2026-12-10 UTC)

[KR #7054](https://github.com/silasfelinus/kind_robots/pull/7054), merged `9ff8c1f64ad3b09f1b0b9f60116589f903d120d6`, green head `4e51e6f4f07a154de1b14647e945f2fce3063c09`, [evidence 48498515812](https://github.com/silasfelinus/kind_robots/actions/runs/48498515812). All 24 aggregate cells, 96,000 matches, seed 10001, edition 8 balanced revision. Raw counts in SIM-EVIDENCE-2026-12-10-MIXED.jsonl. Cumulative 744,000 recorded games including matched repeated controls. Actual easy/normal/hard at the same table, with rotated difficulty assignment.

| Variant | Policy | Villain-first 2 seats | 3 seats | 4 seats | 4-seat marks |
| --- | --- | ---: | ---: | ---: | ---: |
| baseline | hard | 0.00% | 0.00% | 0.00% | 5/8 |
| finale-recent | hard | 4.40% | 23.80% | 17.12% | 5/8 |
| baseline | mixed | 0.10% | 0.00% | 0.00% | 4/8 |
| finale-diminishing-four | mixed | 1.40% | 18.40% | 26.33% | 4/8 |
| finale-recent | mixed | 9.30% | 14.00% | 11.65% | 5/8 |
| baseline | normal | 0.00% | 0.00% | 0.00% | 5/8 |
| finale-diminishing-four | normal | 0.00% | 21.60% | 10.56% | 5/8 |
| finale-recent | normal | 5.70% | 17.90% | 9.16% | 6/8 |

Recent accounting repeats 6/8 Normal marks and produces nonzero Grand Villain victories at every tested player count and difficulty mix. Mixed four-seat baseline player win rates per appearance: Easy 2.59%, Normal 34.22%, Hard 38.19%; recent: 3.61%, 34.61%, 36.78%. Difficulty order is consistent at all seat counts in these samples; Hard/Normal gap at four seats is modest. Easy is extremely weak, not a calibrated human difficulty result. Diminishing-four mixed produces 26.33% villain-first, only four marks; prefer recent at original target for prospective next edition. The result supports a versioned adoption experiment, not silent reinterpretation of saved games. Remaining six/eight-lane, full Credits removal, five personal role slots and other unsupported structural comparisons must be either implemented or explicitly dispositioned in the finite design report. No live scoring change yet.


## Finite playtest rules decision (2026-12-10 UTC)

Owner directs finish rather than further open-ended experimentation. The provisional Standard choice is recent finale contribution at the original target, implemented for newly created edition-nine journals in [KR #7062](https://github.com/silasfelinus/kind_robots/pull/7062) (pending verification at authoring). Editions 1–8 and Legacy v1 retain original scoring. Public scheme panel shows current total/target, decay, and credits for clearing/Foil rather than Hijack. Lifetime contribution is preserved separately. No eight-mark variant was found; this is a playtest baseline, not a claim of statistical or human balance. The best measured Normal variant passes six marks on both independent seeds; mixed and Hard pass five. Final adversarial QA t-024 owns actual versioned build acceptance and residual balance defects.

| Structural question | Finite decision | Evidence limitation |
| --- | --- | --- |
| Six/seven/eight competitive spaces | Keep seven; eighth scheme space is informational only. Do not introduce Media Spotlight/HQ/duplicate Patrol solely for experiment. | Seven-space capacity/neglect and bid-count experiments measured; actual six/eight-space alternatives not implemented or measured. |
| Credits on/off | Retain Credits, gear liquidation and activation. Do not remove currency used by established powers/psychic/encounter economy. | No-unused-token-credit measured and reproduces baseline; complete currency removal not measured. |
| Three vs five personal relationship slots | Keep three in Standard; retain separately implemented Legacy team mechanics. | Actual five-person Standard cast not measured; no claim of equivalence. |
| Exact-three/four mandatory selections | Keep up to three; allow abstention and deliberate concentration. | Two/three/four maximums measured; exact mandatory counts not separately measured. |
| Threat pools/persistence | Keep shared neglect, mixed capacity and bounded default Doom. | All tested alternative pools and persistence failed to solve finale surplus; no general optimality claim. |
| Finale scoring | Adopt recent at original target only for new Standard/async saves after green checks. | 96,000 initial plus 96,000 independent matched observations; no full pass and no human fun inference. |

These omitted structural alternatives are not future required work for this playtest release. They are untested alternatives deliberately not adopted under the finite scope, not completed experiments. The documented residual style/attribute/form and difficulty concerns remain a playtest baseline, with actual defects handled in t-024. Do not treat this report as permission for public launch, production deployment, or invented human-playtest evidence. Close the simulation/report task only after the versioned implementation and this report have merged with exact-head green checks.
