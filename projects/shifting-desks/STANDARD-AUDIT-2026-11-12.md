# Shifting Desks — main-game standard audit (2026-11-12, kind_robots 7ad1136)

## A) Audit
| Item | Status | Evidence | Gap |
|---|---|---|---|
| Title screen | Partial | Front desk, `pages/play/shifting-desks.vue:~150-205`: "Return to your desk" (Continue), "New game", Personnel Archive, Daily Memo, art-style picker | No Settings. Achievements sit inside the Archive only |
| Settings | Missing | Only the art style (`shifting-desks-art-style-v3`, `utils/shiftingDesks/artStyles.ts:47`), plus the CSS reduced-motion query (`:1925`) | Everything in item 2 |
| Save/load | Met (no account) | `stores/shiftingDesksStore.ts:34-39,72-108`: run / outcomes / endings / rewards / envelope keys, saved on every action. `upgradeRun` migrates v1 → v4+ (`utils/shiftingDesks/rules.ts:1838`). `RewardArchive` v1 | No account save |
| Achievements | Partial | 3 live (`stores/shiftingDesksStore.ts:192-217`). 10 local MILESTONES (`utils/shiftingDesks/rewards.ts:48-134`) | 9+ more |
| Scrapbook | Met (mostly) | `shifting-desks-personnel-archive.vue` tabs: milestones / endings (locked "Classified ending", X/11 count, `:370-415`) / Distinctions / runs (receipts, up to 30) | No "characters met" or art-unlocked tab |
| Endings + plates | **Met** | 11 endings (`utils/shiftingDesks/endings.json`: 9 board, 1 elimination, 1 secret). All 11 plates return 200 image/webp live at `/images/shifting-desks/endings/<id>.webp` | none |
| Characters | Partial | 5 job titles with 6 skills, a perk and a portrait (`rules.ts:577`) | No name or look |
| Replay hooks | Met | Daily Memo seed, 5 jobs, 6 societies, 8 mutations, endings collection, milestones, successors | none |

## B) Characters
The job title already works as a class pick with stats. To close the gap, add an employee name (and optional pronouns) shown on the personnel file, receipts and Board ending text, plus a badge-photo variant per job. This fits the bureaucratic-satire genre well.

## C) Proposed achievements (keep the existing 3)
Most of these come from the existing milestones (`shifting-desks-<milestoneId>`), awarded in `recordEnding` (`stores/shiftingDesksStore.ts:147`) by diffing `rewardArchive.milestones` before and after `recordReward`:
- shifting-desks-survived-review / -sub-level-zero / -faced-the-board (existing)
- shifting-desks-first-ending: "A Permanent Position", first ending
- shifting-desks-five-departments: "Entirely Reviewed", all 5 departments in one run
- shifting-desks-employee-of-the-month: "Let the Board make you an example"
- shifting-desks-mutation-used: "Medical Leave Denied". Also award directly in `useInstant('mutation')`
- shifting-desks-society-agent: "Discreet Membership". Also award directly in `useInstant('favor')`
- shifting-desks-successor: "Team Restructuring", used a Successor
- shifting-desks-forms-25: "A Paper Trail", 25 files in one run
- shifting-desks-three-endings: "Repeat Offender", 3 endings found
- shifting-desks-exceptional-empathy: "A Treatable Condition", Empathy 10+
- shifting-desks-posthumous-affairs: secret ending (`wearing-a-dead-mans-badge`), awarded in `recordEnding` by ending id
- shifting-desks-the-kind-rewrite: the kind ending, same point
- shifting-desks-all-endings: "Full Personnel File", 11/11 in `endingsFound`
- shifting-desks-daily-memo: finish a Daily run, in `recordEnding` when `run.daily`
- shifting-desks-every-job: a receipt for all 5 job titles in `rewardArchive.runs`

## D) Three ~1-day PRs
1. **Achievements to 18.** Seed the records via `/api/achievements/batch`, add the milestone diff and award calls in `stores/shiftingDesksStore.ts`, and mount the strip on the front desk.
2. **Settings panel.** New `components/shifting-desks/shifting-desks-settings.vue`, or reuse `components/playbook-kit/playbook-kit-settings.vue`. Controls: text size, transition/envelope speed, reduced motion, high contrast, art style (move the picker in), and reset progress with confirmation (clears the 6 keys). Open it from the front desk and the in-play header.
3. **Employee name.** Add a name field on the hire screen (`pages/play/shifting-desks.vue:217-322`), store it on `RunState` (bump the version and handle it in `upgradeRun`), and show it on the personnel file, receipts and ending text.

## E) Reusable
The Personnel Archive is the most complete scrapbook of the four: locked slots, X/N count, run receipts, and an achievement cabinet that reads `achievementsForGame()`. It's a good template for a generic scrapbook.

## Shared notes
- Live `/api/achievements` on 2026-11-12: emperor 3, shifting-desks 3, zuzu-gamebook 3, slime-city 0.
- None of the four audited games has audio, so the "music/sound volume" setting has nothing to control until sound exists.
- None of them mounts `components/achievements/game-achievement-strip.vue`; only `pages/play/arcade/index.vue` and `components/navigation/workspace-sheet.vue` use it.
- The only account-backed save among the four is Slime City's `SlimeCityAccount`.
- Shared components:
  - **Settings + scrapbook kit:** `stores/playbookKitStore.ts` and `utils/playbookKit/settings.ts` (textSize, font, contrast, motion, textSpeed, sound, trailer, plus resetSettings, one versioned localStorage record per game), and `components/playbook-kit/playbook-kit-{settings,scrapbook,endings,shell}.vue`. Used today by monstrique, game-of-captains and every-villain-tactics.
  - **Title console:** `components/monstrexx/monstrexx-front.vue` (New / Continue / settings / scrapbook panels; the standard's reference). It could be generalized into a `game-title-console` that takes a game slug and its art.
  - **Save:** Emperor's `saves.ts` for slots and rewind; Slime City's `SlimeCityAccount` + story GET/POST to generalize into a `GameSave` model for account-backed saves.
  - **Achievements:** `game-achievement-strip.vue` plus `achievementsForGame()`. Each game needs an `ACHIEVEMENT_SECTIONS` entry.

## Re-run 2026-12-05 PT (kind_robots a2f21a36 + local branch wt/downward)

Against `docs/agents/main-game-standard.md` items 1-12 as they read today.

| # | Item | Status | Evidence | Owner / next action |
|---|---|---|---|---|
| 1 | Title screen | Met | Front desk in `pages/play/shifting-desks.vue`: Return to your desk (Continue), New game, Personnel Archive (scrapbook), Achievements folder, Settings, Daily Memo | none |
| 2 | Settings | Partial | `components/shifting-desks/shifting-desks-settings.vue` from the front desk and in play: text size, flip speed, contrast, reduced motion, art style, confirmed reset (kind_robots #5095). Volume sliders exist but there is no audio to control | t-049 (sound, item 11) |
| 3 | Save/load | Met locally; account save open | Autosave on every action, save v6 with v1-v5 migration, permanent reward archive, portable backup/restore (#5115), blocked-storage resilience (#5219). Not in `utils/gameSaves/registry.ts` | t-060 (playtest_iteration) |
| 4 | Achievements 12+ | Met | 25 catalog achievements (17 from t-050 plus eight per-ending badges from t-041 on wt/downward); awarded in `stores/shiftingDesksStore.ts`, shown by the workspace sheet's game strip and the Archive's Cabinet of Distinctions; every badge has generated art (ArtImages 247438-247440, 270376-270389, 286293-286300) | none once wt/downward merges and the catalog seed runs |
| 5 | Scrapbook | Met | Personnel Archive: milestones, endings (locked, X/11), Art Files gallery with locked entries (#5227), former-employee dossiers (#5111), run receipts with print | none |
| 6 | Endings + plates | Met | 11 endings, each with its own plate at `/images/shifting-desks/endings/<id>.webp` (200), all reached by the 2000-seed release QA | none |
| 7 | Characters | Met | Five job titles with stats and perks; per-hire name, pronouns and four badge-photo variants carried into the Board dossier, receipts and print (#5095) | none |
| 8 | Replay hooks | Met | Daily Memo seed, jobs, six societies, eight mutations, endings and art collections, milestones, Successors | none |
| 9 | Single-screen console | Met after fix | Deployed browser run 2026-12-05 found the ending screen clipping its epilogue at every width; fixed on wt/downward (t-046) | rerun the dispatch browser contract after deploy (handoff note) |
| 10 | Generated art and icons | Met | Classic round 20 KEEPs, ending plates, badges above. UI glyphs are the site-wide kind-icon set | none |
| 11 | Sound and music | **Missing** | No audio anywhere in `components/shifting-desks`, `stores/shiftingDesksStore.ts` or the page | t-049: score, cues and live volume/mute |
| 12 | Gameplay + adversarial QA | Met | 3000-run contract, 2000-seed/10-strategy release QA with 600 reward replays, 750-run adversarial, balance, clue chains: all pass on wt/downward | none |

2026-12-05 PT item 11 follow-up: **Met** (and item 2's volume sliders now control audio). Original WebAudio score (six loops, crossfaded) and 24 gameplay/UI cues in `utils/shiftingDesks/sound.ts` via the shared arcade kit; persisted mute plus live music/effects volume in `shifting-desks-settings.vue`; gesture unlock, hidden-tab pause, reduced-motion softening; `verifyShiftingDesksSound.test.ts`. kind_robots 28161d5a on wt/sound. t-049 done.
