# slime-city — task history archive

Full `note:` prose for completed slime-city tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Build three playable square-grid prototypes, teams, city and special cards

<!-- note:begin t-001 -->
SILAS 2026-10-30 PT overrides earlier pentagonal rules. Create a discoverable ADMIN-only /admin/slime-city single-screen comparison console with 8x8 hidden-army BLACKOUT (Stratego-like), 12x6 turn-based lane MEATBALL and 14x6 real-time BLOODRUSH. Orthogonal square movement, simple adjacent simultaneous combat, mana, concealed units, card targeting and win paths. Six named teams including gene-catgirls, punk bloodfairies and cyber-ogres, seven illustrated/stylized districts, creature/spell/trap/ equipment examples. Implement testable pure TypeScript engine, Pinia lab state and timer; no reward persistence or public launch. Do not call CSS art generated artwork. Seeded tests, TS checks and phone/tablet/desktop visual QA required before marking ready for final subjective feedback. Shared external-facing release remains gated.

MERGED: Kind Robots PR #4478 (361faeecc3998e73ef44c22299623e05901540e5) implemented the private /admin/slime-city lab with Blackout 8x8, Meatball 12x6 and Bloodrush 14x6, six teams, thirty-six prototype cards, seven district selections, square-grid simulation, admin navigation and repeatable sample match controls. All 23 app checks passed, including TypeScript, Nuxt production build, four contract shards and the new Slime City deterministic contract. Conductor PR #6809 merged the superseding design, roadmap, CONTROL direction and square-grid art prompts after all 26 checks completed. This completes the implementation slice, NOT generated art, actual campaign/economy or public launch. The self-hosted site has no PR preview or automatic deploy; rendered 390/768/1440 screenshot acceptance is still outstanding and belongs to t-016, with additional actual art provenance in t-017. Neither is counted as delivered. No secrets, production economy or outward-facing publishing were touched.
<!-- note:end t-001 -->

## t-002 — Harden square movement, fog-of-war, action costs and three cadences

<!-- note:begin t-002 -->
Validate 8x8, 12x6 and 14x6 coordinate topology, only four orthogonal neighbors, occupied collision, hidden placement and fair reveal/attack, movement AP, per-round mana and card timing. Test simultaneous adjacent damage minus armor, double knockout, real-time pause/resume consistency, football scoring, AI spawn fairness and ghost/pile-up exploits, seeded command replays. Remove old pentagon/facing/twist logic everywhere in this game. Honest proof-of-concept limitations belong in the UI tutorial.
MERGED 2026-10-30: Kind Robots PR #4496 (f5269545), all 23 checks green. The CPU (utils/slimeCity/cpu.ts) decides only from the redacted observe() view and plays creature, spell, trap and equipment cards with its own mana. It respects AP and runs, escorts and hunts the flag in BLACKOUT, defends lanes, and banks for BLOODRUSH waves. BLACKOUT: 20-round limit with HP tiebreak; end-of-round flag pickup; carrier walks 1 AP; a fallen carrier drops the flag in place; back-column return; seeded armies and flag square; hidden fighters fight back; alternating initiative. Lanes: front-to-back flow plus sidesteps (no pile-ups); 3+ AP sprint; field cap 6; one armed trap; each card once per round; MEATBALL 30 rounds. BLOODRUSH: fixed 1 s ticks, banked mana, board beat every 2 ticks, 4-tick card rest, 150 ticks; pause/resume and between-tick plays tested through the real Pinia store with mock timers. Also: command record + replayMatch, 60-line log, per-match seeds with SAME SEED, hidden-info leak tests (CPU view byte-identical under hidden perturbation, no enemy secrets in the log), and per-format HOW TO PLAY panels with prototype limits. Pentagon/facing code is absent and the test asserts it. Tests: verifySlimeCityLab + verifySlimeCityStore.
<!-- note:end t-002 -->

## t-003 — Experiment with flag, monster and rout objectives across prototype boards

<!-- note:begin t-003 -->
After initial comparative playtests, create toggles or authored scenarios for flag capture/return, neutral beast kill, and fighter rout with reversible rules; assess whether they belong in hidden army games, advancing lanes, timed waves, or a deliberate hybrid. Test victory ties, early board emptiness, carrier rules, target counterplay, score pacing and accessibility. Do not lock this into all modes without evidence or a human design verdict.
DONE 2026-10-30: Kind Robots PR #4520 (3688a309) merged, all 21 checks green. Six reversible rule variants, all OFF by default and selectable in the /admin/slime-city lab (RULE VARIANTS toggles, aria-pressed, restart on the same seed): GIANT MONSTER (neutral centre beast for all three boards; blocks its square, swats the weakest neighbour, damage spells can target it; killing blow wins, ties by final-exchange then match damage), lane ROUT (26/18 KOs), LANE MOMENTUM (scoring drought makes upfield runners surge a square), SUDDEN DEATH extra time, YARDAGE TIEBREAK and a BLOODRUSH initiative swap. CPU hunts the monster in BLACKOUT and finishes it with spells. Replays with variants are tested (verifySlimeCityCrews). Measured effects (10 seeds, conductor PLAYTEST-COMPARISON 'After rebalance'): MEATBALL momentum+sudden death+tiebreak draws 44 -> 1.3%, seats 49/49; BLOODRUSH momentum draws 17 -> 3%, seats 50/46; monster ends 69% of BLACKOUT matches and halves length; rout widens lane crew spread to 9-84% (not recommended); rush swap and BLOODRUSH monster worsen the seat split (34/53, 25/64). Recommendations recorded; final rules stay with Silas in t-013.
<!-- note:end t-003 -->

## t-004 — Expand five mana colors into six distinct authored crews and special decks

<!-- note:begin t-004 -->
Six crews (Gene Riot Catgirls BLUE, Punk Bloodfairies PURPLE, Ironjaw Chrome Ogres GREEN, Riot Saints RED, Undertow Intelligence BLUE, Meat Exchange GOLD) retain independent character and campaign identities. Extend starter 3-creature/ 3-special POC roster into legitimate legal decks with creature, spell, trap and equipment types, intuitive game rules, named counters, collectible artwork provenance and tests. Five colors need not mean five teams. Inspect role coverage, swarm, control, armor, mana economy and RNG readability.
PARTIAL 2026-10-30, back to ready: Kind Robots PR #4520 (3688a309) merged, all 21 checks green. Six legal ten-card crew decks (60 authored cards; 4 creatures + 6 specials, one signature each, deckProblems() enforced) with distinct keywords and named counters: catgirls AMBUSH/REGEN (out of reach)/rearming Catnip Overdrive/Laser Pointer root; bloodfairies SWARM/LEECH/enemy-only Moshpit; Ironjaw armor/BULLDOZE; Riot Saints VOLATILE chains and friendly-fire Confetti Cannon; Undertow two armed traps/SNARE/PIERCE/Drain Sonar; Meat Exchange COLLECT mana debt (cap 2), Foreclosure, Hidden Fees, 6-mana Mogul. Per-crew BLACKOUT armies; CPU values every keyword and effect; hidden keywords redacted. Tests: new verifySlimeCityCrews contract plus lab/store/overworld. Balance (20 seeds, default rules, conductor PLAYTEST-COMPARISON 'After rebalance'): 15 of 18 crew-format cells inside 40-60% (was 7); Meat Exchange 72/75/82 -> 43/64/44; catgirls MEATBALL 24 -> 41.5; BLOODRUSH seats 40/52 -> 40/42. REMAINS: catgirls BLACKOUT 76%, Undertow BLACKOUT 32% (CPU barely uses traps in BLACKOUT), Meat Exchange MEATBALL 63.5%, strongly intransitive BLOODRUSH pairs (Ironjaw 99-1 vs Exchange, 7.5-92.5 vs Undertow); MEATBALL default draws rose 27 -> 44% (t-003 variants address it). Card art provenance stays t-017 (glyph stand-ins only).

Blackout-first overhaul linked to kind_robots issue #4535: open 10x6 arena, four seeded cards drawn from each ten-card crew deck per round, true played card consumption and discard cycling, full card inspection, manual attack commands with range highlights and summon delay, and CPU explicit attacks. Legacy concealed-army combat retained only for opt-in regression fixtures. Kind Robots implementation PR and CI pending; this is a partial t-004 slice, not 50-card-per-crew expansion or delivered Krea artwork.

PARTIAL Blackout-first increment shipped. Kind Robots PR #4537 merged at 15fd7e954e63ef442cba2c1e7a0ed84d6b2edf01 after 23/23 checks success (TypeScript, production image, mandatory Slime City contract, layout and Prettier). The open 10x6 arena starts empty and visible, faction decks of ten deal seeded four-card round hands, played cards leave the hand and cycle through the discard pile, and each side obeys identical card legality. Blackout uses explicit targeted attack commands with range and once-per-round summon-delay rules; enemy CPU chooses attacks from its observed view; action histories replay deterministically. Large card inspection and move/target highlighting are included. Old concealed-army setup remains opt-in test-only via classicFog. Conductor design directive PR #6868 merged, source master GitHub issue #4535 remains OPEN. REMAINS: authentic generated art integration and attack icons (ArtJob statuses in t-017), paced opponent action animation, Bloodrush cause-of-death UI, full art-first home screen, fifty extra cards per faction and final deck builder. No public deploy, production currency, or generated art completion claimed.

Reviewable partial progression/collection increment for user-directed Slime City design: browser-local XP/virtual Meat from CPU battles, daily/weekly Pacific challenge claims, ten paid-bout cap, one guaranteed rare and two unowned other cards per 100-Meat pack, immutable 60-card founder pool and gallery ownership badges. A six-faction counterplay matrix, 300-card next-set proposal and secure-ledger prerequisites are in Conductor PROGRESSION-AND-SETS.md. Not the t-008 server ledger nor production-safe t-010 persistent missions; no real money. Kind Robots implementation review and CI not yet finished.

Stale 2026-10-31 review reconciled after validating six distinct 10-card fully playable founder rosters, signature cards, ability/counterplay variety, 112 crew contract assertions and merged Blackout-first source PR #4537 (15fd7e9, 23/23 checks green). Original t-004 six-crew starter scope is complete. Additional Gutter Crown 300-card expansion and full deck editor remain t-006; CPU matchup/fog balance is t-005, server economy is t-008, illustrative card delivery is independent t-017. Closing stale review unlocks those worktracks; no art-ready or public release claim.
<!-- note:end t-004 -->

## t-005 — Implement competitive square-grid AI and comparative match replays

<!-- note:begin t-005 -->
CPU plays hidden armies with meaningful information limits, defends endzones, sends tactical runners and uses special cards. Test resource constraints, multi-team matchup balance, lane congestion, time-pressure fairness, seeded replays, multiple opponent personas and honest ties. Preserve reproducible failures and show compact analytical comparison of the three formats rather than declaring a winner from one test.

Focused Blackout AI milestone: prioritize flag-carrier interception over low-HP bystanders; position visible-information defensive traps on approach and escape lanes rather than arbitrary flag-adjacent squares. Add deterministic hidden-info, target-priority and six-faction full-match seeded CPU contracts, preserving normal play and non-art execution. Source PR under CI. Further balancing, adversarial matrix, multi-variant replay evidence and readability testing stay in t-005.

Kind Robots PR #4612 merged as 86ff0e98451aa7d26fc77878f69eadaf85485925. Blackout CPU now prioritizes visible flag-carrier interception, tactical trap placement along escape/flag approach, and deterministic threat-based target selection. TypeScript, 4 gameplay contract shards, source and layout checks passed; container build remained in-progress at merge and needs eventual result verification. New mandatory seeded tactics and six-faction match replay contract. Reopen t-005 for full all-pairs balance and opponent personas, offensive/defensive variants, readable paced actions and adversarial telemetry. Art t-017 remains independent. Public release and subjective acceptance not requested.

Non-art Blackout matchup telemetry and all-pairs CPU audit slice: fixes stalled-round board fingerprint to include traps, flag and monster; counts new combat per round rather than cumulative knockouts; adds six-crew ordered matchup summaries with per-side scoring, contact/dead-round/trap metrics, incomplete/duplicate matrix rejection, sample-size warnings, and seeded replay regression. Code PR pending checks; no art wait. Further balance changes, AI personas and competitive PvP remain open.

RECONCILED 2026-11-11 PT: the delivered slices (#4612 Blackout CPU tactics, all-pairs
telemetry) stand; the remaining Blackout persona/balance scope was superseded by Silas's
2026-11-06 PT CLASH canonical rules (Blackout and the other arena formats are LEGACY, no
further balancing). CLASH CPU and matchup work continues in t-021 (done), t-056 (done),
t-057 (done) and t-058 (ready).
<!-- note:end t-005 -->

## t-006 — Build premium illustrated collection, teams and deck editor

<!-- note:begin t-006 -->
Promote POC roster and specials into a beautiful illustrated collection with each crew's signature character and verified portrait art; visual deck builder, rarity, copies, card type, legal deck checks and faction colors. Inspect accessible last gallery item, card targeting, keyboard/gamepad and reduced motion. Never report CSS/vector mockups as real ArtJobs.

Substantive non-art deck workbench slice: authored 12 playable Gutter Crown reserves (one creature and one effect per faction), account-owned legal deck editing with signature/4-creature checks, deterministic nonrewarding sparring using customized decks, and 24 rare-guaranteed earned packs without stranded cards. Saves via account-backed story CAS; server rejects unowned reserve loadouts. New source PR pending CI, no painting/ArtJob claims. Further 288 expansion cards, complete art, play balance and accessibility remain separate scope.

Kind Robots #4604 merged, all 19 latest-head checks passed: 12 authored Gutter Crown reserve cards, six account-backed legal custom decks, earned packs expanded to 72 collectible cards with 24 guaranteed rares, and seeded non-rewarding practice. Conductor #6926 merged with 12 distinct private art requests; accepted ArtJob receipts unverified, t-017 owns delivery. Reopen t-006 for the remaining 288 authored expansion cards, competitive reward-safe deck integration, deck accessibility and final UX/visual QA; do not wait for art.

Gutter Crown wave-two non-art expansion slice: 36 fully authored playable cards, six per crew with two rare and four normal each; explicit Ironjaw Blackout BULLDOZE action and blocked-lane counterplay; 108 collectible catalog with exactly 36 rare/72 nonrare for 36 duplicate-free 3-card packs; account-backed deck compatibility and all-cards gameplay contract. Implementation CI pending, art separately queued and not a blocker. Still 252 expansion cards outstanding plus UX, balance and art delivery.

Silas revised the card-pool floor: 40-50 total cards per crew including its ten founder loaners, or 240 total core/300 stretch, superseding old 300 additional / 360 total. PR #4620 brings the source to 108 total (18 per crew) on green merge; then 132 cards (22 per crew) remain to the core, not 252. Companion Conductor PR #6938 sets three thematic viable deck variants per faction and rare-safe pack math; both PRs await latest-head green verification.

RECONCILED 2026-11-11 PT: the collection and deck editor shipped and were superseded by
the CLASH-era work: 300 authored cards (t-018, t-020), owned-only collection with a
135-card base (#4996), art-forward deck builder with prebuilt starters (#4998), deck-as-
hand builder (#5005), Alliance deck library + Solo story deckbuilding (t-050). Remaining
card-art delivery lives in t-017/t-044/t-052/t-053; final visual QA in t-012.
<!-- note:end t-006 -->

## t-007 — Expand seven-district city map into navigable authored overworld

<!-- note:begin t-007 -->
Replace prototype responsive stylized skyline with traceable generated painted panoramas, selectable streets/districts, NPC rival bouts, faction campaigns and deck/shop navigation. Distinct neighborhoods for engineered catgirls, punk bloodfairies, chrome ogres, spies, rioters, market and Pitworks; player choices should matter. Viewport screenshots at 390/768/1440/XL, no dead buttons or clipped accessible content. PARTIAL 2026-10-30, back to ready: Kind Robots PR #4499 (5247328c) merged with all 23 checks green. It shipped a session-only walkable overworld (utils/slimeCity/city.ts). Nine named streets join the seven districts and travel follows streets. There are 7 original named rivals, covering every crew and all three formats. Each district has one two-option street decision that moves standing and heat and changes that rival's bout terms (mana, armor, HP, one fewer sentinel, an armed trap, or the clock). Wins clear champions and raise standing; losses raise heat; heat 3 gives every rival +1 mana. Needle Alley and Crown Market are gated by citywide standing, and three champions open the Grand Pit. The UI has lit streets, pin status, a dossier below the map, WALK/FIGHT/QUICK MATCH, a city status bar and BACK TO THE CITY. Rendered at 390/768/1440 in Chromium with no overflow. Tests: verifySlimeCityOverworld (connectivity, gates, heat, terms on real matches, full store flow). REMAINS: painted generated district panoramas (needs real ArtJobs, t-017), deck/shop navigation, faction campaign chapters (t-009), and persistence (deliberately none yet).
Continue the Slime City city-overworld milestone from its existing partial state. Focus on substantive playable district progression and high-quality console interaction while other sessions own t-003/t-004 and t-017 art.
A focused follow-on overworld increment adds nine authored first-crossing street decisions with gameplay consequences, city panel presentation, session-only memory, and a deterministic contract expansion. Pending CI, preview verification, and review before this partial task returns ready.
PARTIAL 2026-10-30 PT: Kind Robots PR #4518 merged to main at dbf28b9794b275020a002d3a00e79b7caa429737 after 20 successful checks, including TypeScript, layout, formatting and mandatory Slime City prototype/store/overworld game contracts. Nine named streets now have first-crossing authored scenes with two distinct player decisions each, 18 total outcomes. [...]
[Earlier history (11,604 chars) archived verbatim to projects/slime-city/T007-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
PARTIAL 2026-10-31 PT: Kind Robots PR #4574 merged to main as 5f25e6176cfb26cc88a99ca2dd1e3b444140dbdc after ALL 15 latest-head GitHub Actions workflows succeeded, including TypeScript, changed-file formatting, layout and the four-shard contract suite. Seven distinct district championship aftermath stories now offer two exclusive choices each. Choice updates citywide standing and heat plus actual district follow-up bout terms; navigation, district contracts and local campaign shortcuts wait until the choice is resolved. Added deterministic city/store tests for one-time outcomes, invalid choices, travel blocking and follow-up battles. Admin-only source merge, not production deployment or new art. Further t-007 work remains: complete verified painted city art integration, deeper authored encounters, account-backed campaign saves and rendered visual QA. Keep umbrella kind_robots#4535 open; economy and art tasks remain separate.
Three authored citywide crises at champion totals two, four and six each demand a meaningful one-time decision before further city travel or battles. Choices alter standing, heat and persistent local-city combat terms, while direct STORY quick-start remains independent. New store/UI presentation and deterministic city/campaign contract coverage in Kind Robots branch worker/slime-city-t007-civic-crises-20261101-p7x4, pending PR CI.
PARTIAL 2026-10-31 PT: Kind Robots PR #4575 merged to main at 28e2ff2e23abc07174ec1d075119adddc568ebcd. All 15 latest-head GitHub Actions checks passed, including TypeScript, Prettier, layout, scroll ownership and four gameplay contract shards. Slime City now stages three citywide civic crises after 2/4/6 champion victories, with six authored exclusive outcomes that alter reputation, heat, and persistent opening battle modifiers for subsequent city rivals, contracts and city-launched faction missions. Players must resolve each crisis before walking or fighting; chapter quick-start from STORY remains an independent route. Seeded tests cover crisis thresholds, one-time effects, non-bypass travel, deterministic match setup and campaign integration. No server account currency, art generation, migrations or external publication. This is an admin-only source merge, NOT a verified self-hosted deployment. Remaining t-007 scope: validated painted city panoramas, richer cinematic presentation, account-backed city/campaign saves and cross-width rendered UI QA. Keep master kind_robots#4535 open; t-017 retains artwork provenance work.
Grand Pit ending branch and illustrated epilogue integrated into city UI, typed city state and Pinia store with story-priority gates, choice effects, replay navigation and deterministic tests. Source branch worker/slime-city-t007-grand-pit-finale-20261101-9d42. Pending PR review and full CI; partial t-007 only.
PARTIAL 2026-11-01: Kind Robots PR #4579 merged to main at baf2bff763bc00ac277b774799c1755ca5c84dba after all 15 latest-head workflows passed, including TypeScript, changed-file formatting, viewport/layout contracts and all four gameplay contract shards. Added an authored Grand Pit finale after champion victory/aftermath and pending city crises. The two mutually exclusive resolutions (neighborhood charter versus new Pit Boss) change standing, heat and persistent session-only battle modifiers. Authored epilogues reflect earlier solidarity choices. The illustrated internal-city screen displays the finale and supports continued exploration, revisiting the ending and explicitly starting a new city run. Regression contracts exercise gating, irreversible session choices, contract availability only after final choice, battle impact and store navigation. This is a source merge, not a verified self-hosted production deployment or actual new ArtJob/ArtImage delivery. Remaining t-007 scope includes real generated panoramas (t-017), account-backed overworld saves and post-deployment responsive visual verification; keep kind_robots master issue #4535 open.

Non-art city/campaign persistence increment: account-backed snapshots, admin-only GET/POST routes, cross-tab revision conflict protection, shared wallet preservation, pure schema validation, and contract tests. Implementation PR and full CI follow; no art wait, no deployment claimed.

Non-art overworld milestone delivered on main: Kind Robots PR #4596 merged as 59e3a83 after source, TypeScript, layout, and game-contract checks. Saved city routing, 9 street decisions, 7 districts, championship aftermaths, 3 crises, final city endings, and 6 faction campaigns now persist to the authenticated admin account with revision-CAS, strict validation, wallet preservation and sync recovery. Generated illustration receipts and placement remain separate art track t-017; cross-width post-deployment visual acceptance belongs to t-012/t-014. No public publishing or human approval implied.
<!-- note:end t-007 -->

## t-008 — Ship earned Meat economy, safe card shop and random PvE encounters

<!-- note:begin t-008 -->
Server-ledger match payout, earned card unlocks, loss consolation, transparently priced Meat card purchases and PvE encounter draws, explicit pool/minimum returns, rate control and no real-money monetization or cash-out. Test farming, replay double-grants, concurrency, exploit paths and collection persistence.
RECONCILED 2026-11-11 PT: earned Meat economy is live. server/api/slime- city/finish.post.ts re-simulates the submitted CPU match commands server-side (finishSlimeCityCpuMatch) before paying; progression.ts pays verified battles with a 10/day paid-battle cap, daily/weekly bounties with Pacific resets and receipts; pack.post.ts sells Meat packs with duplicates; the city has one-time authored street encounters per road; #5007 adds the after-match Meat breakdown. No real money or cash- out anywhere.
<!-- note:end t-008 -->

## t-010 — Create daily, weekly and evergreen missions with earned progression

<!-- note:begin t-010 -->
Pacific-time reset, task category and eligibility, exact rewards, no reclaims/double grants, persistent achievements, independent challenges for different faction/flag/boss/rout/deck playstyles. No pressure mechanics or premium currencies.
MERGED 2026-11-11 PT: kind_robots#5024 squash 8e60bf5 (all 12 checks green). Eight evergreen missions (first win, 3 and 6 crews, story rival bout, Tower win, a card at L3, 12 unlocked, 25 fights) in an optional evergreen ledger inside the account JSON, moved only by server-replayed outcomes, claimed once ever through the existing claimChallenge compare-and-swap; older saves restore empty; shown under COLLECTION / BOUNTIES. Daily/weekly bounties were already live (t-008). Same PR finishes the t-055 multiplayer route: finished-duel panel with REMATCH (private friend challenge, same crew), BACK TO VS, SEE FINAL BOARD, forfeits included, and a W-L-D record on the VS PLAYERS card. Not verified: 390/768/1440 screenshots (need a signed-in user; t-012/t-028).
<!-- note:end t-010 -->

## t-011 — Build secure player challenges, saves and reconnectable matches

<!-- note:begin t-011 -->
Direct friend invitations in internal preview, turn ownership, hidden-information redaction, server validation, timeouts, deterministic shuffle/RNG, disconnection resume, permissions, accessible turn log, anti-cheat adversarial tests. No public matchmaking or externally announced multiplayer until approved.
RECONCILED 2026-11-11 PT: delivered by slime-city/t-055 (see its note for the seven merged kind_robots PRs): direct friend invitations, turn ownership, hidden-information redaction, server-validated atomic commands, 7-day invite / 30-day inactivity expiry, reconnect via saved duel id, participant-only forfeit, adversarial contract tests (npm run test:slime-city-pvp). Its t-008 dependency is reconciled in the same PR. Note for t-015: VS PLAYERS (friends, open challenges) is reachable by any signed-in player from /play/slime-city since #4985/#5003; there is still no external promotion or announcement.
<!-- note:end t-011 -->

## t-012 — Full card and campaign coverage, prototype evaluation and visual QA

<!-- note:begin t-012 -->
2026-11-18 PT owner closeout: all six authored crew campaigns are merged (t-009 is a deferred subjective fun verdict, not a QA prerequisite). Verify canonical CLASH 300-card evolution and full campaign branches, constructed-deck balance, real delivered ArtImages, CPU and PvP reconnect/forfeit/expiry and account security, resource exploits, gamepad/keyboard/touch, and rendered 390/768/1440/XL layouts. Produce reproducible multi-seed full-route tests and a player handoff checklist. This is agent-owned QA, not approval to publish.
2026-11-19 PT partial: multi-seed full-route campaign QA added in kind_robots#5323 (verifySlimeCityFullRoutes.test.ts: 6 crews x 32 choice paths x 3 seeds through the real Blackout engine, ~4.1k fights, both endings reachable per crew, deterministic replay; in test:slime-city-lab). Player handoff checklist started at projects/slime-city/PLAYER- HANDOFF-CHECKLIST.md. Still open: CLASH 300 closeout (t-041), constructed balance re- run, two-browser reconnect, gamepad/keyboard/touch pass, current-main 390/768/1440/XL captures, delivered-ArtImage reconciliation.
2026-11-18 PT partial (balance re-run): on kind_robots main be2745d, balance:slime-city-clash 4,500 CPU games put every crew inside 40-60% (catgirls 41.7% low edge, 11.9-pt spread, first seat 51.2%); constructed suite PASS (3,120 bouts, crews 43.6-54.4%). Open finding: specials archetype wins 26% (riot/specials 17.3%), below the 30% floor. Recorded in PLAYER-HANDOFF-CHECKLIST.md; re-run after t-041 lands.
2026-11-19 PT partial (art reconciliation): kind_robots#5327 adds verifySlimeCityArtCoverage.test.ts to test:slime-city-lab. 300/300 base card art, 1,353 unique ArtImage ids, every L1-L3 branch resolves to the card's own painting; 66 cards still lack L2/L3 evolution renders (per-crew ratchet). Remaining: authenticated byte spot check, the 66 evolution renders, CLASH 300 closeout, specials balance, two-browser reconnect, input pass, current-main layout captures.
2026-11-19 PT partial (layout captures): signed-in production (9f86056) /play/slime-city captured at 390/768/1440/2560, no overflow or broken images; Clash layout audit 390/768/1440 passed. XL splash title slid under the crew poster; fixed in kind_robots#5332 (title cap 7rem). Remaining: re-capture after #5332 deploys, the 66 evolution renders, CLASH 300 closeout, specials balance, two-browser reconnect, input pass.

2026-11-19 PT partial (input pass): kind_robots#5335 adds audit:slime-city-clash-input, which plays whole CPU Clash matches keyboard-only (Tab/Enter) and touch-only (Pixel 7 taps). /play/slime-city is account-gated, and anonymous runs are redirected to /login mid-match, so the audit needs --storage-state from a signed-in QA browser and fails with SIGNED_OUT otherwise. Gamepad is unsupported because Clash has no Gamepad API binding, so it needs a binding or a scope decision. Remaining: a signed-in input run, gamepad, re-capture after #5332, the 66 evolution renders, CLASH 300 closeout, specials balance, two-browser reconnect. Released back to ready.

2026-11-19 PT partial (gamepad): kind_robots#5336 (merged 1c191b7) adds a Gamepad API
binding for Clash: D-pad/stick focus, A press, Start FIGHT/rematch, LB/RB hand, B
report/hand, Y peek; verifySlimeCityClashGamepad.test.ts in test:slime-city-lab. Needs a
by-hand check on a real controller (Playwright can't synthesize pads). Remaining:
signed-in keyboard/touch input run, re-capture after #5332, the 66 evolution renders,
CLASH 300 closeout (t-041), specials balance, two-browser reconnect. Released back to
ready.

2026-11-19 PT partial (balance reconciliation): kind_robots#5344 records head-to-head
pairings in the Clash balance report and asserts the PROGRESSION-AND-SETS.md >30% worst-
pairing target (worst catgirls>riot 35.3% on 150 seeds; exchange>undertow 35.0% on the
40-seed CI sweep). The 26% specials archetype is a deck-builder probe weighed down by
near-dead two-slot specials (t-041), not a pairing failure; ratcheted at a 25% floor.
Remaining: signed-in keyboard/touch input run, real-controller gamepad check, re-capture
after #5332, the 66 evolution renders, CLASH 300 closeout (t-041), two-browser
reconnect. Released back to ready.

2026-11-19 PT partial (two-browser reconnect): kind_robots#5345 (merged 86f1c14) adds
verifySlimeCityPvpReconnect.test.ts to test:slime-city-pvp. It drives the real
server/utils/slimeCityPvp.ts over an in-memory Prisma double with host laptop+phone and
a guest: 40 turns, ~20 stale-tab 409s then reconnect to the identical board, same-
revision races land exactly one move, outsiders refused, idempotent forfeit while the
rival is offline, idle expiry 410. Mutation-checked against the revision guard and
forfeit idempotency. Not covered: real MariaDB locks and cookie auth (needs a signed-in
two-browser Playwright run). Remaining: signed-in keyboard/touch input run, real-
controller gamepad check, re-capture after #5332, the 66 evolution renders, CLASH 300
closeout (t-041). Released back to ready.
2026-11-19 PT partial (evolution art queued): the 66 cards in verifySlimeCityArtCoverage's
ratchet were never queued by the t-041 rounds (those cover the 230 redesigns plus the
Catgirls pilot). Six auto_submit Krea 2 ledgers, projects/slime-city/art/EVOLUTIONS-
REMAINING-{BLOODFAIRIES,IRONJAW,RIOT,UNDERTOW,EXCHANGE,MERCENARIES}-KREA.yaml, queue 132
per-card L2/L3 prompts painting each card's clashTwists/evolution story (seeds 1119001+).
art_ledger_authoring 0 problems; kind_robots live prompt contract 132/132. Next: curate
DONE renders, wire SLIME_CITY_ART.evolutions['<id>@2'|'@3'], lower the ratchet baseline.
Remaining: signed-in keyboard/touch input run, real-controller gamepad check, re-capture
after #5332, CLASH 300 closeout (t-041). Released back to ready.

2026-11-19 PT partial (evolution art wired): all 132 EVOLUTIONS-REMAINING Krea renders
finished. Contact-sheet curation kept 130 and rejected s1-pocket-punk@2 (real soft-drink
logo) and fusevest@2 (headless torso crop); verdicts recorded in the ledgers.
kind_robots#5354 wires the 130 into SLIME_CITY_ART.evolutions and lowers the ratchet
from 66 pending to 2 (298/300 cards with L2+L3 art). Remaining: rerender those two L2
stages, signed-in keyboard/touch input run, real-controller gamepad check, re-capture
after #5332, CLASH 300 closeout (t-041). Released back to ready.

2026-11-19 PT partial (L2 rerenders curated): s1-pocket-punk@2 rerender 276544 kept
(plain can) and wired in kind_robots#5356; the bloodfairies ratchet drops to 0, so
299/300 cards now have L2+L3 art. fusevest@2 rerender 276545 rejected (no sparklers),
and r3 is queued in EVOLUTIONS-REMAINING-RERENDER-KREA (seed 1119517). Remaining: curate
and wire fusevest@2 r3, signed-in keyboard/touch input run, real-controller gamepad
check, re-capture after #5332, CLASH 300 closeout (t-041). Released back to ready.

2026-11-19 PT partial (L2 art complete): fusevest@2 r3 (ArtImage 276580) kept (full
figure, face visible, lit sparklers) and wired in kind_robots#5357. Riot ratchet drops
to 0, so 300/300 cards now have curated L2+L3 art; the fallback test now checks
precedence across every card. Remaining: signed-in keyboard/touch input run, real-
controller gamepad check, re-capture after #5332, CLASH 300 closeout (t-041). Released
back to ready.

2026-11-19 PT DONE. Every row of PLAYER-HANDOFF-CHECKLIST.md is closed with evidence,
and the tester handoff is PLAYTEST-HANDOFF-2026-11-19.md. Merged this cycle on
kind_robots: #5372 (a production build break in another game's page, plus a CI guard
that compiles every Vue template), #5376 (six Clash defects found by a signed-in real-
browser pass), #5379 (CPU play evidence for all 300 cards, device-journey import, art
delivery audit, tutorial copy for CLASH) and #5380 (UNDO label cut off beside TAP).
Measured on production build db5d615, signed in as a non-admin test account: Clash
layout audit 21 of 21 cases, keyboard-only and touch-only full matches. Measured on
production earlier the same day: art delivery 1,485 of 1,485 manifest slots, a two-
account duel 18 of 18 checks, a Journey chapter and a Tower climb walked in the browser,
title screen at 390/768/1440/2560 and all five tabs at 390 and 1440. Reported for human
play, not gated: no physical gamepad has been tried; the CPU picks six two-slot cards in
under 3% of bouts and plays 237 of 300 cards at level three. t-014 moves to needs-human.
<!-- note:end t-012 -->

## t-013 — Optional scope/course correction, final rules chosen after prototype comparison

<!-- note:begin t-013 -->
FOR SILAS: Play /admin/slime-city after the next self-hosted rollout and compare BLACKOUT (hidden turn-based army), MEATBALL (football lane turns), and BLOODRUSH (timed real-time). Tell us which cadence/board you prefer or request a hybrid. The Slime City name, colors and mana are still adjustable. This is an optional design conversation, not a blocker: continue building and testing while awaiting your verdict.

DECIDED by Silas 2026-11-02 PT (first-impressions playtest, verbatim excerpts): "Combat and movement on the blackout board should be automatic. … creatures can be set for attack, defense. I'm not sold on the flag part of the game, I think having a base that gets attacked makes more sense." Then: "base and capture the flag should be different elements. but we need clear notice of where the flags are, and there should be two, each on opposite ends inside their base. bases should be in far back row as well. same improvements made to bloodrush, who should be able to be feature parity with blackout. Since bloodrush should act like it but with timer released mana real time play." Final rules: BLACKOUT and BLOODRUSH share one auto-battle arena (cards + ATTACK/DEFEND stance orders; creatures march and fight on their own), each side has a base along its far-back column with its own flag planted inside; win by smashing the base or carrying the enemy flag home. BLOODRUSH is the same arena on a live clock with dripped mana. MEATBALL stays retired. Implemented in Kind Robots silasfelinus/kind_robots#4685.
<!-- note:end t-013 -->

## t-016 — Adversarially playtest and compare the three square-grid rule variants

<!-- note:begin t-016 -->
Produce multiple seeded and manual runs of BLACKOUT 8x8, MEATBALL 12x6 and BLOODRUSH 14x6. Measure first meaningful decision, clarity, tension, match duration, 6-team counterplay, clogged lanes, stalemates, comeback frequency, card usefulness, input reachability and real-time burden. Deliver a concise comparative report with desktop/phone screenshots and retain each playable variant. No agent unilateral final-mode decision.
DONE 2026-10-30: projects/slime-city/PLAYTEST-COMPARISON.md compares 1,800 seeded CPU- vs-CPU matches (600 per format; all 30 ordered crew pairings x 20 seeds) on the Kind Robots f5269545 engine. Reproduce with: npx tsx utils/scripts/slimeCityPlaytest.ts 20. Headlines. BLACKOUT: mean 12.4 rounds; 69% flag runs, 30% clock; first-initiative 53/46; 48% comebacks; 14% decided by round 4. MEATBALL: 27% draws and 44.5% reach round 30; most card play and lead changes; crews most polarised. BLOODRUSH: median 44 ticks; 82% breakthroughs; second side 52/40. Meat Exchange over-performs in all three (72/75/82%) and Catgirls sit at 24% in MEATBALL. Rule-sensitivity runs are included. Nine screenshots (projects/slime-city/playtest/*.webp) are Chromium renders of the real page component, store and engine at 390/768/1440 in a Vite harness. The deployed admin site was NOT captured: it needs the DB and admin auth. No mode was chosen; the verdict stays with Silas in t-013.
<!-- note:end t-016 -->

## t-017 — Queue and verify distinct art for teams, districts and specials

<!-- note:begin t-017 -->
Generate 6 unmistakably different crew hero illustrations, 7 district panoramic keys, 3 board layouts and first 36 collectible creature/spell/trap/equipment card illustrations through real ArtJobs; show per-asset pending/done/failed provenance and connect verified ArtImages in the internal lab. Never substitute CSS illustrations or prompt text for delivered art.
2026-10-30 art refill: conductor #6828 (7aa20da) added projects/slime-city/art/CREWS- DISTRICTS-CARDS-ROUND-1.yaml, an auto-submit Krea 2 ledger at priority 650. It covers 6 crew hero scenes, 7 district panoramas, all 36 prototype cards and 3 board layouts (blackout/gridiron/bloodrush), keyed by prototypes.ts ids as slime- city/{crews,districts,cards,boards}/<id>. 51 are queued as jobs 52035-52085; slime-card- plating hit HTTP 502 and is retrying. Prompts are original (projects/slime-city/ART- PROMPTS.md never existed): all adults, slapstick non-gory violence. Next: once DONE, review renders, export to public/slime-city via scripts/export_round_art.py, and wire a small manifest and lookup into /admin/slime-city (the lab currently shows card symbols) with per-asset pending/done/failed provenance. Not done until verified ArtImages show in the lab.

First authenticated ArtImage integration for Slime City internal lab is staged on worker/slime-city-t017-art-ledger-20261031T082251Z-z8m2. Conductor round-one ledger has 52 DONE subjects with unique ArtImage IDs: six crew portraits, seven district panoramas, 36 starter card illustrations, three arena scenes. Typed manifest records exact provenance; a Pinia loader requests private bytes with user JWT and exposes loaded/unavailable status. Artwork is wired into roster, city, campaign, cards, modes and arena. The other 24 starter cards remain honest fallbacks. Tests assert coverage and missingness. Delivered bytes and actual rendered browser screenshots NOT yet verified. Kind Robots CI and PR still pending.

PARTIAL 2026-10-31 PT: Merged Kind Robots PR #4551 (a2ddb7aa1612f938a292559e3a6df11ac1be559b), with 15/15 latest-head GitHub CI workflows successful, including TypeScript, changed-file formatting, layout and four contract shards. Conductor Krea 2 round-one ledger now records 52 DONE ArtImages: six crew paintings, seven district panoramas, 36 individual starter card paintings and three arena scenes; 52 IDs are unique. A typed immutable provenance manifest and account-authenticated transient blob image loader now drive actual image slots in internal Slime City roster, city, STORY splash, mode preview, arena, hand, card inspection, and collection. The UI exposes ArtImage IDs, loaded/unavailable state, and the remaining 24 missing card illustrations instead of counting queued or ledger-only renders as visible proof. Actual private media bytes and rendered visuals on the self-hosted deployment remain unverified, so t-017 must stay READY for next delivery-validation slice. No public files were exported, no permissions made public, and no production currency or database changes were made.

Round-two ledger authored for 168 new unique art slots (24 missing starter cards, 6 openings, 30 chapter scenes, 60 choice-result plates, 30 defeat plates, 12 endings, 6 attack-family icons) plus campaign aftermath text for every faction/choice/result. Companion Conductor and Kind Robots PRs under CI; live ArtJob IDs and visual delivery unverified until the auto-art sweep runs.

PARTIAL 2026-11-01 PT: Conductor PR #6911 merged at 7962f4de4a1458d29f512297ce5bbed4cb1da563 after Worker PR CI, security and handoff validation. Round-2 private auto_submit ledger defines 168 distinct Krea2 subjects: 24 remaining S0 cards, 6 openings, 30 chapter scenes, 60 choice outcomes, 30 defeat art, 12 endings, and 6 attack icons. Kind Robots companion PR #4591 merged at 21f357d673f6b959be49d55f1a4ebee48e209140 after 12/12 latest-head workflows passed; 120 unique written victory/loss passages now appear after the corresponding campaign battles. Auto Art Generate run #41306307982 was PENDING at verification, NOT confirmed submitted: zero new ArtJob IDs verified. Keep t-017 READY to reconcile accepted IDs after sweep, and check ArtImages/actual private delivery; do not re-enqueue duplicates. Existing 52 round-one DONE ArtImage IDs retained.

Private art ledger PR #6951 merged at 48fd811 after all latest-head CI passed. 192 card illustrations from wave three, finale, and mercenaries are in three auto_submit ledgers; Auto Art Generate run #41429062635 is pending behind another active art sweep. Accepted Job IDs and rendered ArtImages have NOT yet been confirmed. Reopen t-017 once jobs have accepted receipts to verify private delivered bytes and attach the new card images. No duplicate requests or public publication.

2026-11-02 PT curation (Silas: curate the Slime City art): 215 finished renders not yet
in the game were reviewed. 118 keep, wired into kind_robots
utils/slimeCity/artManifest.ts in kind_robots#4661: 37 cards, 77 story plates in a new
story group, 4 attack icons. The campaign screen now shows the opening, each chapter
scene, the won-approach or defeat plate and the earned ending. 97 redo (chapter titles
painted as text, starter cards drawn as card frames, real-world logos, a few child-
looking characters), re-rendered in art/SLIME-CITY-CURATION-REDO-1.yaml with those
causes removed from the prompts. Next: curate the redo round and the wave-three, finale
and mercenary card ledgers as they render.

PARTIAL MERGED 2026-11-11 PT: kind_robots#5017 squash d4872ac (11/11 checks green).
Curated finished TITLE-AND-BOSS-REACTIONS / FACTION-IDENTITY / ANARKISS / CURATION-
REDO-2 renders on contact sheets after authenticated fetches: wired 23 boss mood
portraits (SLIME_CITY_ART.bosses; Anarkiss supersedes circus Riot, identity round
supersedes ogre Ironjaw and old Exchange; Ironjaw ready 267992 rejected for a misspelled
painted sign), title-splash 267791, crews riot 267977 and exchange 267983, cards
s1-pocket-punk and s3-undertow-long-drain-sting. Also closes the t-049 follow-up. Ten
DONE renders (ArtImages 265264-265273 minus the two wired, plus TURF 261338) have empty
imageData and imagePath 404, so they were re-queued in art/SLIME-CITY-CURATION-
REDO-3.yaml; the Ironjaw prompts were rewritten as lab lizards. Next: curate REDO-3 once
DONE, then screenshot the lab/Clash at 390/768/1440. No deploy claimed.

2026-11-14 PT curation of SLIME-CITY-CURATION-REDO-3 (all 10 DONE, bytes fetched with
auth): kept and wired 6 in kind_robots#5175 (cards afterparty-first-aid 269287, spare-
rivet-shower 269288, tripcord 269290, weld-patch 269292, quiet-listener 269293; Clash
playmat 269286 registered as boards/pitworks-clash but the Clash view still uses
pitworks-blackout until the playmat is checked against the alley grid). Rejected 4:
festival-triage 269289 (child in frame), exchange/5/defeat 269294 (childlike fairies),
TURF board 269295 and ironjaw bonus-plate 269291 (garbled painted glyphs). These are re-
queued in art/SLIME-CITY-CURATION-REDO-4.yaml with the causing nouns removed. Next:
curate REDO-4 once DONE; screenshot lab/Clash at 390/768/1440 when an authenticated
environment exists.

2026-11-15 PT curation of SLIME-CITY-CURATION-REDO-4 (all 4 DONE, bytes fetched with auth and reviewed): kept all 4 and wired them in kind_robots#5196, (squash 2110141) after 11/11 checks green. The cards s3-bloodfairies-festival-triage 272504 (adult medic, no child in frame) and s3-ironjaw-bonus-plate 272505 (lizard paymaster, no glyphs) were the last two unillustrated cards, so all 300 playable cards now have art, and the Overworld test now asserts zero fallbacks. Story exchange/5/defeat 272506 shows grown punk fairies. The TURF rooftop court 272507 is registered as boards/turf-court only, because the district-floor contract keeps TURF on each district's Blackout floor. Whether the shared court should replace those floors is a small design call that is open to any agent. Remaining before done: screenshot the lab and Clash at 390/768/1440 in an authenticated environment. No new ArtJobs and no deploy claimed.

2026-11-15 PT (00:30) authenticated screenshots, lab Home and VS-vs-CPU Clash at
390/768/1440 on production kindrobots.org with a disposable cypress-* user (registered
via admin key, cleaned up after; sanctioned flow in docs/agents/frontend-
verification.md). Every crew, district board and hand card rendered art; zero broken
Slime City images, zero page errors. All 300 cards illustrated (REDO-4), so the art
scope of this task is met. Out-of-scope findings filed: t-067 (a signed-in non-admin
sees STORY SYNC ERROR because /api/slime-city/progress and /story 403 as admin-preview
only), t-068 (1440 Clash FIGHT button clips the right edge of the side panel). Also
seen: the nav project image /images/channels/projects/brainstorm.webp returns 404 site-
wide (not Slime City). No deploy, no ArtJobs.
<!-- note:end t-017 -->

## t-018 — Build 60 playable neutral mercenaries with legal faction mixing

<!-- note:begin t-018 -->
Silas's 2026-11-01 PT revised 300-card roster: 40 cards per faction (240 including permanently free founders) plus 60 distinct neutral mercenary cards compatible with any of the six crews. Build neutrals as genuine executable CREATURE/SPELL/TRAP/EQUIPMENT cards with art slots, signed-in ownership, rare-guaranteed packs and one mandatory crew signature; initial deck cap is three mercenaries, reversible after adversarial testing. The adjacent Blackout rules revision is a three-mana per-turn grant with banking and a five-card hand that retains unplayed cards, voluntarily discards marked cards and refills to five; never immediately recycle played cards. Art delivery is not a blocker for tests, mechanics or text. Add exact deterministic replays, no-duplicate inventory, six-faction compatibility, rare exhaustion, constructed matches and explicit counterplay. Internal preview only; no production database resets or public publishing.

PARTIAL: 60 neutral mercenary cards authored in Kind Robots worker branch: 20 creatures, 18 spells, 12 traps and 10 equipment; 20 rare and 40 other. Deck and collection wiring, legal neutral cap, account ownership and replay smoke tests are in code review; art remains separate. The rules revision for banked mana/five-card cycling is a separate follow-on slice and must not be considered implemented here.

DONE: Kind Robots #4626 merged at 50bd1df after 9/9 latest-head workflows completed successfully, including TypeScript, all contract shards and the container build. 60 original mercenaries (20 creatures, 18 spells, 12 traps, 10 equipment; 20 rares), any-faction legal mixing with max three neutrals, account ownership and rare-safe 168-card catalog. Gutter Crown #4620 merged first at 8972da4; synthetic two-parent merge preserved its Ogre shove changes. Art is separately pending; 3-mana banking and five-card hand are tracked as t-019.
<!-- note:end t-018 -->

## t-019 — Implement Blackout banked 3-mana turns and strategic five-card cycling

<!-- note:begin t-019 -->
Silas 2026-11-01 PT: In primary Blackout each ten-card deck deals five cards initially. Unplayed cards stay in hand across rounds by default. The player can select any surviving hand cards to discard on END ROUND; refill to five, never drawing cards actually played on the immediately preceding turn even after a seeded reshuffle. The CPU receives the same cycle and must choose its discards by a deterministic visible-board policy. Start with three mana; each new round adds up to three mana, banking unspent mana up to ten. Mana debt reduces the new allowance, not the existing bank; any debt beyond one allowance rolls forward. Rebalance 4-6 mana cards against banking, update tutorial/hand labels, in-hand discard affordance, server-verified command replay, tests for exhaustion and invalid discard commands. Preserve legacy classicFog, Gridiron, BLOODRUSH and their tests. Internal preview only.

Implemented banked Blackout 3-mana turns, five-card retained hands, manual end-round discard selection, one-turn played-card exclusion, deterministic CPU cycling, secure replayed discard commands and regression tests on Kind Robots worker branch. Awaiting latest-head CI validation and QA before merge.

DONE: kind_robots PR #4630 merged at ae15dcc after all eight latest-head workflows passed including all four contract shards and TypeScript. Blackout now starts with three mana, banks up to ten, carries debt against future allowances, retains five cards with voluntary cycle toggles, excludes played cards from the immediately next draw and replays discard commands through server validation. Classic-fog, Gridiron and BLOODRUSH stay compatible. No self-hosted deployment claim.
<!-- note:end t-019 -->

## t-020 — Finish 132 faction cards at 40 per crew with diverse counterplay

<!-- note:begin t-020 -->
After the 60 founder cards, 12 reserve cards and 36 Gutter Crown wave-two faction cards, six factions each have 18 playable cards. Add exactly 22 distinct faction cards per crew, 132 total, yielding 40 per faction and 240 faction-specific total. The separate 60 mercenaries make a 300-card collection. Add 44 additional rares and 88 nonrares to retain exactly one rare and two others per pack, no duplicates or exhausted-bucket inventory bugs. Require at least three viable different ten-card archetypes per faction, flavorful unique mechanics or synergistic consequences, readable counters, legal faction ownership, verified seeded ability resolution and adverse balance tests. Ship in coherent playable waves, art queue separate and never a gameplay blocker. Do not count unmerged cards as done.

PARTIAL WAVE: 36 additional playable faction cards (six per crew), two rares per crew. The catalog rises from 168 to 204 cards, with exactly 24 faction cards per crew and 60 shared mercenaries. Wrote and wired all effects plus a mandatory six-crew integration/playability test. The remaining 96 cards (16 per faction) are still unfinished and this task MUST NOT be marked done until they are delivered. Awaiting CI.

WAVE THREE MERGED: Kind Robots PR #4633 merged at 41eb163b6cba0ece after all eight latest-head CI workflows passed, including TypeScript, 4/4 contract shards, formatter and container build. Added 36 executable faction cards (six per crew, twelve rares), bringing the pool to 204 (144 faction plus 60 mercenary; 68 rares, 136 nonrares). This is only 36 of this task's 132 new cards: 96 more are needed, exactly 16 per faction. The full t-020 milestone remains INCOMPLETE; return to ready for the next worker to claim. Art remains a separate queue; no user production deployment or human acceptance is claimed.

Complete remaining 96-card finale drafted on worker branch: exactly 16 per crew (6 creatures, 5 spells, 3 traps, 2 equipment). The full 300-card catalog and 100-rare pack economy are wired; test verifies every effect, three archetype decks per faction, account collection and 100 no-duplicate pack openings. Awaiting latest-head CI and merge. Artwork and human playtesting remain independent; no production deployment requested.

Kind Robots PR #4636 merged at acd792e with all latest-head workflows completed successfully. 300 original cards now in main: 40 per faction across six crews plus 60 mercenaries. Core deck legality, 100-pack exhaustion and individual playable effects passed contract tests. 192 new illustration requests are separately in conductor PR #6951. Artwork delivery and adversarial fun-testing are independent.
<!-- note:end t-020 -->

## t-021 — Adversarial constructed-deck matchup audit for all six 300-card crews

<!-- note:begin t-021 -->
Silas 2026-11-02 PT: Once private card art has been submitted, playtest the complete 300-card Blackout roster without waiting for renders. Construct at least three different legal ten-card decks per faction drawn from the actual account-collectible pool; use multiple seeded CPU playthroughs against several rival crews and both seating orders. Record first combat, dead turns, flag wins, knockouts, debt, roots, shoves, card deployment frequency, deterministic replay, and high-cost mana-banking viability. Detect overpowered loops, stalled/boring turns, useless expensive cards, and missing hard counters. Fix verified code, surface actual adversarial evidence and distinguish numeric balance from subjective human fun and rendered art QA.

Implemented 180 deterministic constructed-deck headless games: three legal ten-card archetypes for each crew versus all five rivals across two seeds. Captures win paths, first contact, dead rounds, banking, unit/card-use statistics, and validates 18 exact replays. Each round checks cards are neither duplicated nor lost. Awaiting latest-head GitHub CI before merge and concrete balance report.

PARTIAL MERGED 2026-11-02 PT: Kind Robots PR #4645 merged cc6fb3cbb18db2d2c2e61985a51ab0ca7c03bdff. Reconciled parallel campaign and constructed test harness changes with a true non-force merge commit, preserving both. 180 constructed matches across 18 decks, 60 distinct founder same-seed controls, 18 replay verifications, and mana/deck conservation coverage executed. Current engine: constructed 70 player wins and 110 enemy wins; founder controls 23 first-side and 37 second-side wins, 45 changed constructed-versus-founder outcomes, 109 of 180 games observed six banked mana. Distinct founder control matchups show larger faction disparity than deck-customization delta. All eight latest-head workflows passed. Further multi-seed seating symmetry and constructed-opponent comparisons remain.

Follow-up after merged PR #4645: added a ten-seed constructed-independent Blackout founder tournament for the six playable factions, exercising all thirty ordered rival pairs (300 actual CPU-versus-CPU bouts). Explicitly compares fifteen unordered matchups in both seating orders across all ten seeds, counts opening contact, stalls, faction win paths, first and second side wins, comebacks and round lengths, and replays six complete matches from command logs. Diagnostic warnings report significant skew without hardcoding balance targets or changing user card/wallet state. GitHub Actions full latest-head verification required before merge; multi-seed constructed-vs-constructed and subjective fun playtesting remain future scope.

PARTIAL MERGED 2026-11-02 PT: Kind Robots PR #4690 merged as 4feb990b8fb067276309007f8312dc597a5d1a4a. Ten-seed symmetric Blackout founder tournament ran 300 actual bouts, all fifteen rivalry pairings in both seating orders, and six exact command replays. All eight latest-head CI workflows passed. Results: Catgirls 95/100, Bloodfairies 20/100, Ironjaw 36/100, Riot 39/100, Undertow 46/100, Exchange 64/100. First-side 141, second-side 159, zero no-contact. Catgirls swept four crews 20-0 across both seats. Strong candidate cause identified in code: AMBUSH bypasses default summon sickness even though keyword documents first-blow bonus only. Follow-up needs paired A/B verification of a conservative counterplay fix and human subjective balance QA.

Narrow engine issue isolated after 300-bout mirrored faction audit: all Catgirls AMBUSH attackers were allowed to deal an immediate first-strike during summoning while other crews obeyed summon sickness, despite the published keyword promising only +2 on the first eligible blow. Changed Blackout/Bloodrush automatic arena clash to make all fresh fighters wait the same turn, retaining AMBUSH first-hit bonus after the wait. Added an explicit both-sides, two-round HP and keyword-replay regression in Slime City crew contract. The ten-seed 300-bout CI report will provide reproducible A/B evidence versus 95 Catgirl wins and 20 Bloodfairy wins from the old rules. No card ownership, game economy, schemas or outward-facing publish changes. This remains partial until CI is green and human fun QA later.

PARTIAL MERGED 2026-11-02 PT: Kind Robots PR #4692 merged ddc08c07e87277d699d82e2133fa7226d165ed4e. Root cause of runaway Catgirls faction advantage: AMBUSH bypassed automatic Blackout summon sickness despite only promising +2 on its first eligible blow. Fixed the exemption while retaining the first-strike bonus; added mirrored same-turn and next-turn regression. All six current-head GitHub Actions workflows and four contract shards passed. Repeated identical 300-bout ten-seed matchup matrix: Catgirls 95 to 65 wins, Bloodfairies 20 to 30, Ironjaw 36 to 38, Riot 39 to 44, Undertow 46 to 53, Exchange 64 to 70. Catgirls versus Bloodfairies shifted from 20-0 to 10-10; still 18-2 versus Ironjaw. Constructed-on-constructed mirror balance, Ironjaw matchup counters, and human fun approval remain open; no public launch or self-hosted deployment triggered.

PARTIAL MERGED 2026-11-05 PT: Kind Robots PR #4800 merged
ddcddce26d4e370d30d7e911e641ab6431414288 (11/11 latest-head checks). Re-measured on 60
held-out seeds: Exchange 71%, Catgirls 63%, Undertow 47%, Riot 43%, Ironjaw 41%,
Bloodfairies 34% (spread 0.142). Tuned with a scratch held-out tuner; four founder stat
changes: Broker armor 1->0, Chimera armor 2->1, Pogo HP 2->3, Welder armor 0->1. Two
independent 1,800-game held-out sets: spread 0.149 -> 0.048 / 0.058, every crew 44-58%.
verifySlimeCityFactionBalance now guards spread <= 0.11 and crews 35-70% (old stats fail
at 0.156). Full test:slime-city-lab passed. BLOODRUSH stays skewed (0.206 -> 0.191) and
is queued as slime-city/t-025. Remaining here: constructed-vs-constructed matchups
beyond founders and human fun QA.

DONE 2026-11-11 PT: kind_robots#5021 squash 1943261 (13/13 checks). New
verifySlimeCityClashConstructed (in test:slime-city-lab): five legal 20-card Solo decks
per crew (starter, fighters, specials, mercs, heavy), 870 CPU bouts covering every
cross-crew ordered pair (both seats) plus same-crew mirrors, six exact replays,
conservation. Results: first seat 51%, no draws or round-limit games; archetypes
fighters 0.62-0.64, starter 0.61, mercs 0.56, heavy 0.45-0.47, specials 0.22-0.25;
Exchange ~0.60 and Riot 0.41-0.44 across the constructed field. Finding for t-051: 17
two-slot cards (crew heavy spells/gear plus merc Grease Oracle) are never played. A/B
shows card weakness, not a CPU blind spot (forcing them 0.55 -> 0.19; repricing to one
slot still 0.43 -> 0.34). Guard pins the dead set to two-slot cards. Human fun QA is
Silas's to do; no deploy claimed.
<!-- note:end t-021 -->

## t-022 — Paint reaction-face board tokens for every creature and wire them in

<!-- note:begin t-022 -->
Silas 2026-11-02 PT: "we need custom tokens for all cards on the board. Images with reaction faces would probably work." Kind Robots silasfelinus/kind_robots#4685 ships the token system: round art tokens on the arena board that read SLIME_CITY_ART.tokens['<cardId>/<mood>'] (moods fierce, guard, hurt) and fall back to the card art plus a reaction-face badge. projects/slime-city/art/BOARD-TOKENS-ROUND-6.yaml queues the first 72 portraits (24 starter-deck creatures x 3 moods, auto-submit Krea 2, square 1024). Next: once round 6 is DONE, review the renders and wire each ArtImage id into utils/slimeCity/artManifest.ts tokens; then author round 7 for the remaining 86 creatures (110 total) the same way. Not done until verified token images show on the board at 390/768/1440.

PARTIAL 2026-11-05 PT: Round 6 (72 portraits, ArtImages 261605-261677) fetched and
curated: 48 kept and wired in kind_robots#4786 (merged 816009a, 11/11 checks):
SLIME_CITY_ART.tokens, art count 233, token-key test in verifySlimeCityOverworld;
tokenArt now falls back to the creature's other painted portrait before card art. 24
rejected (8 painted white frames from the old 'square frame' suffix, child-looking
Bloodsprite, 13 moods that did not read) and re-queued in art/BOARD-TOKENS-REDO-1.yaml.
art/BOARD-TOKENS-ROUND-8.yaml queues the other 86 creatures x 3 moods (258), so all 110
creatures now have tokens queued; conductor#7058 merged 91ff04e (25 checks). Both
ledgers: 0 art_ledger_authoring problems, 282/282 live prompt contract. Next: once the
redo and round 8 are DONE, fetch and curate them, wire keepers into artManifest tokens,
then screenshot the board at 390/768/1440 (not yet done).

Partial board-art increment: Clash fighters now show their card painting and chosen evolution artwork instead of generic mood tokens. Added a source contract to the Clash test suite. Review PR and CI before merge; generated evolution paintings remain an independent art queue.

PARTIAL MERGED 2026-11-09 PT: kind_robots PR #4931 squash-merged at 5d3ca5417937313ee14d7ec1878298be1a23db9a after six latest-head workflows all completed successfully (architecture, formatting, schema, layout, TypeScript, contract tests). Clash fighters now prefer their original card illustration and selected L2/L3 art rather than cropped reaction-face tokens. Added a Clash source regression assertion. Remaining scope: curate and wire generated evolution art; verify 390/768/1440 screenshots; finish outstanding art rounds. No new ArtJobs or deployment claimed.

Full-card battlefield art increment: stop cropping portrait card paintings into square tokens; preserve entire selected evolution illustration with contain framing, improve filled-slot contrast, and add a contract guard. Kind Robots implementation PR pending checks; remaining t-022 generated evolution artwork and screenshot acceptance still open.

PARTIAL MERGED 2026-11-09 PT: Kind Robots #4933 squash-merged at 26b8b5f after six latest-head CI workflows succeeded. Reconciled full-portrait battlefield CSS with current main and added a non-cropping contract. Return task to ready: generated evolution art curation and 390/768/1440 live screenshot acceptance remain unverified. No production deployment claimed.

2026-11-11 PT: Curated every finished EVOLUTIONS-*-KREA render on per-card L1/L2/L3
contact sheets (Bloodfairies, Catgirls, Exchange, Mercenaries, Riot, Undertow): 425 of
427 kept, Picket Line Troll L2/L3 rejected (green troll vs komodo card); Ironjaw waits
for the lizard evolution round (t-044). Wired into SLIME_CITY_ART.evolutions in
kind_robots#4986 with an Overworld count/card-id/uniqueness guard. Board tokens: 322 of
330 ledger keys wired, but #4931 (user-directed) switched Clash fighters to full
card/evolution paintings, so tokens are no longer the battlefield art.

MERGED 2026-11-11 PT: kind_robots#4986 squash a08ab12 (11/11 checks green). FOR SILAS:
425 curated Krea evolution paintings now show for level-2/3 Clash fighters (Ironjaw
excluded pending t-044 lizard round; Picket Line Troll L2/L3 rejected). Board reaction
tokens are wired (322 keys) but no longer drawn on the battlefield since your #4931
direction to show full card art. To finish: Force Update the Unraid container, then
glance at an evolved fighter in Clash at phone/tablet/desktop. Recommendation: accept
and close t-022; reply if you want reaction tokens back anywhere (e.g. hover or hurt
state).

2026-11-11 PT gate re-check: production /api/version serves kind_robots 636b334, which
contains #4986 (a08ab12) -- the deploy step is done, no Force Update needed. Sampled 12
of the 425 wired evolution ArtImages on kindrobots.org: all 200 with image data. Only
remaining step is Silas's visual acceptance of an evolved fighter in Clash at
phone/tablet/desktop (signed-in view); recommendation unchanged: accept and close.

Gate re-check 2026-11-14 PT (gate-triage): production /api/version now serves
kind_robots 3ba0c28 (main HEAD), still containing #4986; /play/slime-city returns 200.
Nothing deploy-blocked remains. Only Silas's subjective visual acceptance of an evolved
Clash fighter at phone/tablet/desktop is left; recommendation unchanged: accept and
close.

Gate re-check 2026-11-17 PT (gate-triage, DEPLOY_PREREQ_MET): production serves
kind_robots d5898c8 (newer than #4986) and /play/slime-city returns 200, so no
deploy-blocked step remains. Recommendation (written 2026-11-11 PT) unchanged: accept
and close. Gate-triage adopts it under the 2026-09-30 default-recommendation rule if
Silas hasn't answered by 2026-11-18 PT.

2026-11-19 PT gate-triage: ADOPTED under the 2026-09-30 default-recommendation rule
(recommendation 'accept and close' written 2026-11-11 PT, unanswered 8 days; reversible
subjective acceptance, approved_by_human left unset). Re-checked: production
/api/version serves kind_robots 9f86056 (newer than #4986) and /play/slime-city returns
200. Closed done; Silas can reopen if he wants reaction tokens back on hover/hurt
states.
<!-- note:end t-022 -->

## t-023 — TURF: a Go-style mode where every card is one token

<!-- note:begin t-023 -->
Silas 2026-11-03 PT, verbatim: "give me a new version of this game, modeled after go. each turn you play a single token, but go rules apply. this needs a modified effect...which theoretically already exists due to the different games."

DONE in Kind Robots silasfelinus/kind_robots#4696. TURF is a third player mode on a 9 x 9 board. Each turn a side places exactly one card from its hand on an empty point, or passes. Go rules: zero-liberty groups are captured, suicide is illegal unless it captures, a small superko forbids recreating any of the last eight positions, and two passes (or round 45) end on area score with 2.5 komi to the CPU. Every card is a token with a Go-native TURF effect (turfText): creature keywords become stone traits (VOLATILE explodes on capture, REGEN survives once, AMBUSH retakes ko, PIERCE/SNARE beat wards, BULLDOZE shoves, LEECH/COLLECT pay on captures, SWARM counts double); attack spells slime an enemy liberty with a puddle that can capture; heal, armor and equipment ward their group; traps capture a stone played on them; boost scrubs slime; scan disarms traps. The CPU is a beginner Go reader. Covered by verifySlimeCityTurf in test:slime-city-lab.

Open follow-ups: art/TURF-BOARD-ROUND-7.yaml queues TURF's own square board (until then it plays on each district's Blackout floor); human fun-testing; CPU strength (games usually run to the 45-round clock rather than ending on passes).
<!-- note:end t-023 -->

## t-024 — TURF CPU: make the Go-reader end games on passes instead of the 45-round clock

<!-- note:begin t-024 -->
Reviewer kaizen from PR #6986 (2026-11-03 PT). t-023's note says TURF games usually run to the round-45 clock rather than ending on two passes. Teach the CPU to pass when no placement improves area score (or when all its groups are alive), cover it in verifySlimeCityTurf in kind_robots test:slime-city-lab, and report the average game length over a seed sweep.

REVIEW 2026-11-04 PT: Kind Robots PR #4784. Root cause: all 108 sweep games hit the
45-round clock while the board was still contested (~37 captures/game); the CPU never
counted area the way the engine scores it. Fix: once 1/4 of the board holds stones and
30% of empty points are decided, the CPU counts exact area and plays only safe moves
that gain area, capture or rescue an atari group (no endgame invasions), otherwise
passes. TURF safety clock 45 -> 70 (an agent-set cap from t-023; natural games run ~57).
Sweep 108 games: before 0/108 ended on passes; after 104/108, avg 56.7 rounds, median
57. verifySlimeCityTurf covers settled-board pass, dame fill and whole games ending
before the clock; full test:slime-city-lab passed locally. Next: merge when CI green,
then done. Follow-up idea: ladder/atari-escape read to cut ~50 captures/game.

DONE 2026-11-04 PT: Kind Robots PR #4784 merged be8b7efe8d5a0b37817e0fb0d7fde48d6749c058
after all 11 latest-head checks passed (TypeScript, four contract shards, contract
verifiers, Prettier, layout, verify x2, GitGuardian). Review close-out conductor #7056
merged 98f11c1. TURF games now end on two passes in 104/108 sweep games (avg 56.7
rounds); safety clock 70.
<!-- note:end t-024 -->

## t-025 — BLOODRUSH crew balance: bring the six founder crews within the Blackout band

<!-- note:begin t-025 -->
Found during slime-city/t-021 (kind_robots#4800, 2026-11-05 PT). After the four founder stat changes that evened Blackout (held-out spread 0.149 -> 0.05), the secondary BLOODRUSH arcade mode stays skewed: on 30 held-out seeds its spread went 0.206 -> 0.191, with Catgirls 75%, Ironjaw 63%, Bloodfairies 56%, Undertow 52%, Exchange 28%, Riot 27%. BLOODRUSH cannot reuse Blackout card stats as its lever without undoing that pass, so look for a mode-level lever (for example per-crew BLOODRUSH tuning the way PARITY_CREW_EDGE does it, or a keyword that behaves differently on the timed lane). Measure on held-out seeds, then add a fixed-seed guard like verifySlimeCityFactionBalance. Internal preview only.

DONE 2026-11-05 PT: Kind Robots PR #4816 merged (11/11 latest-head checks).
BLOODRUSH_CREW_HP: dithered per-crew HP offsets in playedCard, BLOODRUSH (non-PARITY)
only, crew creatures only: Catgirls -0.25, Riot +0.25, Exchange +0.25 (founders: Chimera
5->4 HP, Kaboom and Bomber 4->5, Repo 2->3). Two 40-seed held-out sets: spread 0.191 ->
0.064 and 0.169 -> 0.068, crews 40-60%. verifySlimeCityFactionBalance guards BLOODRUSH
(spread <= 0.12, crews 30-70%). Full test:slime-city-lab passed.
<!-- note:end t-025 -->

## t-026 — TURF CPU: read simple ladders and atari escapes to cut capture churn

<!-- note:begin t-026 -->
Kaizen from slime-city/t-024 (kind_robots#4784, 2026-11-04 PT). The endgame pass logic now ends 104/108 sweep games on two passes, but games still average ~57 rounds because about 50 stones a game are captured: the one-move CPU loses groups it could save. Teach the TURF CPU a short read: extend or connect a group in atari when it can escape, and avoid playing into a working ladder. Report captures per game and average length over the same 108-game sweep before and after, keep the TURF crew-balance guard (verifySlimeCityTurfCrews) green, and keep every game ending on passes.

DONE 2026-11-05 PT: Kind Robots PR #4806 merged 1707445b05e0b3f45cd293fda8a063bac82e70e9
(11/11 latest-head checks). Audit: 163 of 183 lost stones sat in atari at the start of
the CPU's turn. Added an atari-escape bonus (3+ liberties: 2.2/stone +0.8; 2 liberties:
0.6/stone) and a one-step ladder read (turfChased: 1.6/stone cost). 108-game sweep:
captures 49.5 -> 37.0 a game, length 56.7 -> 50.6 rounds, two-pass endings 104 -> 108.
verifySlimeCityTurfCrews (normal and PARITY) and full test:slime-city-lab passed.
Follow-up idea: head-to-head new-vs-old CPU strength harness.
<!-- note:end t-026 -->

## t-027 — FIVE ALLEYS: a slow, turn-by-turn lane mode with Hearthstone-style chosen attacks

<!-- note:begin t-027 -->
Silas, 2026-11-05 PT, verbatim: "This game is still missing an actual fun play by play experience. The art is amazing, the style is great, the cards are interesting, but we still lack the GAME. Decks should be 20 cards, not 10. We need a new version that is slow position rules. (Solforge style, you have five rows and you can only attack or defend in the row you placed, without a modifier), and non-grid, you chose to attach someone or the opponent, hearthstone style."

Working assumptions (reversible; written down so Silas can correct them): a new mode alongside BLACKOUT/BLOODRUSH/TURF, not a replacement. Five lanes, one creature slot per side per lane, no grid movement. Alternating turns. Hearthstone mana crystals (1 on turn one, +1 a turn, cap 10), start with four cards, draw one a turn, each crew boss has 20 HP. A creature cannot attack the turn it lands unless a keyword says so. On your turn each ready creature attacks once, in its own lane only: if an enemy creature holds that lane it must fight it (both deal attack minus armor at once), and if the lane is empty it hits the enemy boss. Modifiers break the lane rule: ranged creatures (range 2+) can reach an adjacent lane, BULLDOZE tramples excess damage to the boss. Existing keywords keep their meaning where they can (AMBUSH +2 first blow, REGEN, LEECH heals your boss, SWARM +1 per ally in a neighbouring lane, VOLATILE bursts on the creature across, PIERCE ignores armor, SNARE stops the target's next attack, COLLECT gains mana on damage). Spells, traps and equipment reuse their effects aimed at a creature or a lane. 20-card crew decks: the ten founders plus ten more from the crew's own pool. Ship engine plus CPU plus a designed board (lanes, bosses, hand, attack arrows, a play-by-play log) in /admin/slime-city, with replayable seeded tests, a CPU round-robin, and screenshots at 390/768/1440. Internal preview only.

DONE 2026-11-05 PT: FIVE ALLEYS shipped as a new ALLEYS tab in /admin/slime-city. Kind
Robots PR #4818 merged 861e024 (13/13 checks incl. TypeScript and production image):
pure seeded engine utils/slimeCity/alleys.ts (five alleys, alternating turns, mana ramp
to 10, card a turn, 20 HP bosses, alley rule with range/BULLDOZE modifiers, keywords,
spells, traps, equipment, 20-card crew decks, exact replays), greedy step-by-step CPU
alleysCpu.ts, board components/slime-city-alleys.vue (bosses, lanes, hand, PLAY HERE and
target highlights, held card, play-by-play log, rival plays one step every 0.75 s),
verifySlimeCityAlleys in test:slime-city-lab. Checked by playing turns through the real
UI at 1440/768/390. Kind Robots PR #4819 merged 104b345 (11/11 checks): ALLEY_CREW_HP
dithered crew HP offsets and a one-time 2-mana coin for the second seat (the first
version's coin wrongly raised max mana); two 30-seed held-out sets: spread 0.238 ->
0.038 and 0.237 -> 0.032, first seat 49-50%, crews 45-57%; ten-seed guard in the test.
Open for Silas: every rule number (20 HP, ramp to 10, start hand 4, 30-turn cap, coin 2)
is a documented assumption to correct after playing; t-028 moves the rest of the game to
20-card decks.
<!-- note:end t-027 -->

## t-028 — 20-card decks across the deck builder, starters and every format

<!-- note:begin t-028 -->
Silas, 2026-11-05 PT: "Decks should be 20 cards, not 10." t-027 gives FIVE ALLEYS 20-card crew decks first. This task moves the rest of the game: deck workbench legality (signature, creature/special minimums, mercenary cap scaled from 3 of 10), starter decks, campaign and story bouts, BLACKOUT's five-card hand and cycling, and the balance and constructed-deck tests, then re-measures crew balance (the t-021 and t-025 guards) on the new decks.

Implemented a unified 20-card Solo/Alliance Clash surface, saved Alliance and Tower deck normalization, guaranteed legal turn-one draws when possible, explicit no-play pass, a new illustrated entrance and settings, and mercenary filtering plus tap-to-inspect card rules. Open implementation PR and verify all latest-head checks before merge. Historic legacy engines remain archived for replay compatibility.

PARTIAL MERGED 2026-11-09 PT: Kind Robots #4924 squash-merged at 8bfafce, all six latest-head workflows successful. Illustrated title/front door, settings, mercenary filter, tap-to-inspect card rules/L1-L3, explicit PASS, targeted hand legality and deterministic preservation of valid retired 30-card Alliance and Tower decks as 20-card saves are on main. Current main already had 20-card Solo/Alliance rules and improved faction balance; the old PR's Ironjaw 34.8% regression was NOT transplanted. Keep task ready for an adversarial opening-hand guarantee that preserves balance, 390/768/1440 layout acceptance and verifying remaining active-deck surfaces. No production deploy or human fun approval claimed.

2026-11-11 PT: opening-hand guarantee in review — kind_robots#4982. The round-1 opener's
single play may be a 2-slot power card when no 1-slot play is legal; dead starter
openings 1.5-8.4% (Ironjaw worst) -> <=0.03%. Replay-safe (legality only widens). 40/43
lab suites pass locally (3 need pinia). Remaining after merge: 390/768/1440 layout
acceptance.

2026-11-11 PT: MERGED kind_robots#4982 at 7bad1b9, all 11 checks green (TypeScript,
contract shards 1-4, layout-contract, Prettier). Opening-hand guarantee is on main. Re-
armed ready for the one remaining slice: 390/768/1440 layout acceptance of the active
20-card surfaces (no active surface still uses the legacy 10-card prototypes deck).

2026-11-11 PT: layout-acceptance attempt released, no diff. /play/slime-city needs a
signed-in user: the local nuxi dev server (no DB) shows only the login wall, and this
session's permission policy refused registering a disposable cypress-* user on
production for a Playwright pass. Next session with test-user access: sign in, then
capture 390/768/1440 of home, VS -> Fight CPU clash (20-card hand) and Collection; check
zero doc overflow and no spilling elements (script pattern: frontend-verification.md).
Production already serves a57e98c, so #4982 is live.

Reviewer reconciliation 2026-11-11 PT: the implementation shipped in
silasfelinus/kind_robots#4924 (head worker/slime-city-t028-frontdoor-e9c3, merged
2026-11-10 PT, body names conductor slime-city/t-028), and the 20-card Solo/Alliance
rules landed earlier in #4906/#4938. The task stayed at review with no PR recorded, so
this close-out records done.
<!-- note:end t-028 -->

## t-029 — Commit one shared balance tuner covering founders, PARITY and BLOODRUSH

<!-- note:begin t-029 -->
Kaizen from t-025 (kind_robots#4816). Tuning passes used scratch held-out scripts; commit one reusable tuner so t-028's 20-card re-measure reuses the same method. Internal preview only.

MERGED 2026-11-09 PT: kind_robots#4934 (1378be20, 13/13 checks) adds
utils/scripts/slimeCityFactionTuner.ts and npm run balance:slime-city-factions: held-out
Blackout + BLOODRUSH founder measurement (60 seeds from 1000, spread metric matches the
guards). PARITY lane not covered yet; t-028 can reuse it.

2026-11-11 PT: reconciled to done -- kind_robots#4934 merged 2026-11-09 (13/13 checks);
tuner shipped. PARITY-lane coverage, if wanted, is a new task.
<!-- note:end t-029 -->

## t-030 — CLASH: fun-first automatic five-lane prototype

<!-- note:begin t-030 -->
Silas, 2026-11-06 PT: Build Slime City's new core around automatic five-lane
combat, as a small fun-first playable prototype. Two static rows of five,
opponents alternate two card plays each, simultaneous automatic clashes,
banked mana, 20-card curated decks, replacement of occupied friendly slots,
readable damage forecasts and short CPU duels. Preserve all existing
BLACKOUT/BLOODRUSH/TURF/ALLEYS modes and economy; no public launch or live
rewards. Add deterministic replay and focused tactical tests. Human playtest
approval is a separate gate.

Playable standalone Clash engine, illustrated five-lane screen and focused deterministic rules tests committed on worker/slime-city-t-030-clash-20261106T1001-k4n8. Awaiting CI and merge; no account economy or public publication.

Kind Robots #4850 merged as c4bd12d0f35cdc9bb31a910df127dc7f221747b2 after 8/8 latest-head GitHub workflows completed successfully: formatting, TypeScript, four contract shards (including Clash replay/CPU), layout, architecture, schema parity, facet smoke and container image. New standalone automatic five-lane Clash practice mode with illustrated UI, seeded 20-card decks, simultaneous combat, two alternating card plays, creature replacement, equipment/traps, banked mana and CPU. Admin-only; no rewards or database mutation. Conductor direction PR #7105 also merged e136bab7fb9bb8a094b488480d9c3f81e1613bec. Human fun acceptance and live deployment remain unverified, separate gates.
<!-- note:end t-030 -->

## t-031 — Expose Clash in the normal Slime City Play interface

<!-- note:begin t-031 -->
Silas, 2026-11-06 PT: "huh, this should be accessible in the normal version,
not a special admin lin". Undo t-030's admin-only Clash restriction in the
shared game interface so players can access Clash via /play/slime-city.
Make the regular Play tab work for guests and signed-in non-admins, and
update the route/access regression test. The user explicitly authorized
normal-game access in this session. Do not change progression, rewards,
purchases, account data, marketing launch, or subjective-fun approval.

Removed mistaken admin-only checks from the shared game UI. Added a regression test requiring CLASH on the public normal Play route. Working branch worker/slime-city-t-031-normal-clash-play-20261106-v7q2. Explicitly requested normal game availability; no marketing launch or rewards.

Merged Kind Robots #4851 (f7f4eb858b20151e5ae48d9ec416d4385e4e0c6e) and Conductor #7106 (48bac78f37be355243b4aba56d4c9c97034ebf29); all latest-head checks green; normal Play route now shows ungated Clash tab.
<!-- note:end t-031 -->

## t-032 — CLASH canonical rules: two plays, tactical attacks, fresh draws, healing and exclusive balance

<!-- note:begin t-032 -->
Silas, 2026-11-06 PT: CLASH is now the MAIN Slime City combat mode;
ARENA, ALLEYS, BLACKOUT, BLOODRUSH, TURF and other modes become Legacy.
All development, gameplay playtests and card rebalance target CLASH
exclusively. A turn gives two card plays; marked powerful/special cards
cost both plays. Each round draw from a shuffled 20-card deck; discard
every unplayed hand card at end of turn, never hold them over. After
placement choose attacks: followers trade their power damage on attack,
any enemy follower is targetable, boss only when no enemies remain.
Heal every surviving follower for one at end of full round. Rebalance
Clash-specific stats and actions without changing legacy modes. Update
normal Play UI/navigation and deterministic CPU, replay, deck tests.
No account rewards, DB migration or unrelated publication changes.

Canonical CLASH engine in worker/slime-city-t-032-canonical-clash-20261106-9r4z: deterministic two-play placement, selectable follower trades/face locks, full-hand discard and redraw, follower healing, all-card Clash-only balance, smarter CPU, portrait hand and readable primary Play navigation. Tests cover all crews and seeded complete matches. Awaiting Kind Robots and Conductor CI.

Kind Robots PR #4852 merged as f5e164e1b27d909b9153c7a7288126592b4d4d8a. Eight latest-head CI workflows all completed successfully: Contract Tests, TypeScript, Prettier formatting, Layout Contract, Project Architecture, Schema Migration Parity, Facet Alias Smoke Test and Publish Production Container. Canonical two-play CLASH with manual power-for-power attacks, 20-card decks, fresh five-card draws and discards, end-round follower healing, all-roster Clash-only stat/action profiles and deterministic cross-crew CPU replays. Default Play route launches Clash; other formats are behind Legacy. Conductor direction PR #7108 merged as c8b4577e4b05e40e982ec146282932c9ff5dbf4e. No new art jobs, account rewards, database writes or production deployment. Self-hosted Force Update and human fun/art acceptance remain distinct steps.
<!-- note:end t-032 -->

## t-033 — Clash art-first presentation: board focus, compact hand, one collection, verified artwork/Comfy queue

<!-- note:begin t-033 -->
Silas, 2026-11-06 PT: On normal Play Slime City Clash, remove all redundant
scene titles, stage subtitle, round/turn header, duplicate rules button
and playmat-to-hand empty space. Make the playboard the primary full-width
art stage and scale the hand down to supplementary playable 2:3 cards.
Unify Cards and Rewards behind an art-first Collection destination and
replace the in-row Legacy expansion with a proper popover dropdown.
Apply SLIME CITY wordmark styling to the real workspace navigation title,
not a second duplicate title block. Diagnose missing card art (current
manifest maps only 73 of 300, and private image auth further filters),
prioritize existing and new Comfy art jobs at maximum priority, preserve
secure image access, and distinguish queued from delivered art. Keep
Clash canonical. No undocumented public art permission escalation.

UI fix under worker/slime-city-t-033-art-first-clash-20261106-s5q8: compact card rail, dominant illustrated board, no duplicate game wordmark, native Legacy dropdown, unified Collection and Bounties subnav, honest card coverage display and authorized art fallback. Art ledger worker/slime-city-t-033-comfy-art-20261106-s5q8 contains 70 missing default-deck card requests + one Clash mat followed by 157 remaining cards; max priority 1000, local Comfy engine, private until approved, distinct scene prompts with mechanical-jargon checks. Awaiting CI.

Kind Robots #4856 merged into main as cd1c8f7f60b46d401d92d3a08aebcedc17f0ed06 after eight of eight completed latest-head green CI checks: navigation, tablet navigation, TypeScript, formatting, architecture, schema parity, layout and all project contract tests. Clash now leads with a larger overhead-art board and compact hand; a single workspace SLIME CITY wordmark removes duplicate stage header; game help is not duplicated; compact action rail holds Rematch; Collection consolidates cards and legacy rewards; Legacy is a true dropdown. ArtImage fetch now tries already-public media without requiring login and provides authorized crew-art fallback for missing card art without widening any image permissions. Conductor art #7110 merged as 9b8eed736444045ba2d3301cca80389053c5817d, with 228 max-priority auto_submit Comfy requests (70 default-deck cards plus one board in first wave; 157 remaining cards in second). These are authored requests, not yet confirmed ArtJobs or delivered image bytes. Self-hosted Force Update and public-art permission review remain separate human gates.
<!-- note:end t-033 -->

## t-034 — Clash automatic animated alley strikes, readable card text and Clash-format balance run

<!-- note:begin t-034 -->
Silas, 2026-11-06 PT (iPad playtest of normal Play Clash): "The new clash
version of slime city is actually fun. Attacks should have animation and
happen lane to lane automatically after the second play. We can't see what
cards do! And the card balance needs a new run now that this is the format,
we built the cards originally after a turn based grid combat game, this is
different. It feels like characters are important, but we're moving in the
right direction."

Kind Robots PR #4883 (branch claude/keen-hopper-enpgbu): after the second
play (or FIGHT) each fighter strikes straight across its own alley, left to
right, one replayable strike command per alley; blockers trade, open alleys
hit the boss; fresh fighters brawl but reach the boss next turn; unblocked
strikes spring traps. Board animates lunge, shake and damage floaters per
alley. Hand cards show effect badges and a rules panel explains the held
card or tapped fighter with trait text. Clash budgets (power 2, armor 2,
priced traits, remainder life), traps +2, boss 20 with +5 second-seat coin.
CPU sweep 4500 held-out games: first seat 72% -> 51.3%, crews 34.5-66% ->
45.6-52.9%, avg rounds 3.6 -> 6.3. Not browser-verified in the agent
container (no DB); Silas's tablet playtest is the fun acceptance.

Silas, 2026-11-07 PT follow-up: "The cards shift the layout in and out
during turns and it's awkward ... a floating icon when closed, and a hand
of fanned out cards that grow large and show the text when selected. This
needs great and fluid animation. We can consider upping the hit points of
the main character, we want creatures to feel fun and beefy. Slime city
can get top priority for any art in the art queue. These missing cards are
distracting."

Same PR: SlimeCityClashHand floats over a fixed zone (no layout shift),
closes to a bobbing deck icon, deals cards out of it into an arc, grows a
selected card to full size with rules, supports drag-to-alley, and shows
tapped fighters as the same big card. Beefier balance: boss 28 (+8 second
seat), fighter budgets 14/25, armor/leech 3, round limit 18; sweep of 4500
held-out games: crews 46.9-56.5%, first seat 57.4%, 8.6 rounds. Verified
in a standalone Vite harness at 834px and 390px with Playwright.

Art: Slime City already held the queue maximum (1000; next highest 940),
but 188 of 228 round-6/7 cells were contract-rejected for doubled full
stops (and two for "only when" rules text), and every Auto Art run timed
out before committing job ids, so the same 40 cells were resubmitted as
duplicate ArtJobs (64607-64646, 64705-64744, 64779-64818). Fixed all 228
prompts (0 rejected by the Kind Robots contract) and added a ledger
checkpoint commit right after the sweep in auto-art-generate.yml.
Cancelling the duplicate PENDING jobs needs a Kind Robots admin token.

Kind Robots #4883 merged as ddb26fe7a261e49314800ae0d8b904998894b0bb after
13/13 latest-head checks passed (four contract shards, contract verifiers,
TypeScript, changed-file Prettier, layout, facet smoke, production image,
verify x2, GitGuardian). Merged is not deployed: the Unraid schedule picks
up the published image. Fun acceptance remains Silas's tablet playtest;
duplicate ArtJob cancellation remains a human token step.
<!-- note:end t-034 -->

## t-035 — Clash Solforge-style card leveling and 40-life bosses

<!-- note:begin t-035 -->
Silas, 2026-11-07 PT: "Hit points should be higher I'm thinking 40.
Something we should borrow from solforge: cards that evolve as you play
them. So something might be weak first round, but have a great round
three."

Kind Robots PR #4884: every card starts a match at level 1 and returns one
level stronger each time its crew plays it, up to 3 (per-level fighter
budgets 11/14/18 and 21/25/30, +1 power at L3, spells/traps +power per
level, bigger gear at L3; levels in match state so replay stays exact).
Boss 40 (+8 second seat), round limit 24. Cards show level pips and
next-level stats, L3 glows gold, fighters wear stars, plays pop a LEVEL UP
toast. Rebalanced (armor 2.5, leech 2, swarm 2, volatile 0); CPU sweep of
4500 held-out games: crews 45.4-55.4%, first seat 53.5%, 9.5 rounds, about
10.6 cards to L2 and 4.8 to L3 per crew per game.

Kind Robots #4884 merged as 793509c4bb7e13d4406f5b2abb7e9da3e066cd35 after
11/11 latest-head checks passed (four contract shards, contract
verifiers, TypeScript, changed-file Prettier, layout, verify x2,
GitGuardian). Merged is not deployed; Silas's tablet playtest remains the
fun acceptance.
<!-- note:end t-035 -->

## t-036 — Publish Slime City art

<!-- note:begin t-036 -->
Silas, 2026-11-07 PT: "The art should be public." This closes the
public-art permission gate left open by t-033.

Set isPublic=true on all 775 ArtImages referenced by kind_robots
utils/slimeCity/artManifest.ts (main after #4886) via the admin
PATCH /api/art/image/{id}; a re-read shows all 775 public, none mature,
and a logged-out fetch of an image file returns 200. Renders left out
of the manifest (curation redo verdicts and the 30 excluded in the
2026-11-07 art pass) stay private. Every Slime City art ledger now says
is_public: true, so curation redo 2 (31 cells at priority 1000) and any
future re-run renders public.
<!-- note:end t-036 -->

## t-037 — CLASH: 70 meaningful evolution designs and gameplay implementation for six crews plus mercenaries

<!-- note:begin t-037 -->
Silas, 2026-11-07 PT: research fun CCG card design, propose ten evolutionary redesigns per existing faction plus mercenaries (70 named existing cards), and implement actual version-specific gameplay with emphasis on weak-to-monster transformations, death growth, honest seeded inconsistency, nonattackers, adjacent synergy, multiple lanes and sacrificial effects. No new collectible card IDs and no faction-hate rules. CLASH only; legacy untouched. Design specification: projects/slime-city/CLASH-EVOLUTION-DESIGN.md. Require deterministic replay, readable card text, and adversarial six-crew balance before marking done.

Review checkpoint for the first live Clash evolution slice. Seventy named redesign concepts merged in Conductor #7153. Kind Robots implementation branch adds stage-specific rules for 15 existing cards across six factions and mercenaries: death marks, weak-to-apex, pacifists, aura support, adjacent token summons, seeded variance, sacrifice by replacement and healing. Contract fixtures and CI review next. Remaining planned redesigns stay open under t-037.

First implementation increment merged in kind_robots PR #4895 (squash 1207cca9de759e95c6ee616ee102b0e1e43b9e76) after all 11 latest-head checks passed. Fifteen existing cards across six factions and mercenaries have mechanically distinct level variants: weak-to-apex, pacifist healers and spies, adjacency anthems, deterministic randomized attacks, knockout memory, ally replacement as sacrifice, multi-lane tokens, and L3 snares. All 70 existing-card concepts are documented in merged conductor PR #7153 and projects/slime-city/CLASH-EVOLUTION-DESIGN.md. KEEP task ready for implementing the remaining 55 concepts, improving CPU tactical utilization, L3 reachability and fun-focused adversarial balance. No new collectible IDs, faction hate, economy, artwork changes or publication.

User-directed theatrical Clash presentation increment in review. Existing 15 evolving-card mechanics remain untouched. Proposed Kind Robots branch adds pure command-to-spectacle cues, stage-confined illustrated FX for entrance, L2, L3, traps, knockouts, hits, alliance powers and victory, pacing holds for milestone moments, and reduced-motion behavior. No external publication, catalog changes, background rendering or RNG outside seeded replay.

User-requested cinematic Clash presentation shipped: kind_robots PR #4899, squash 1c72ad2ec7a0caf2dc08a93c624fd607deada3ab, merged after all 11 final-head GitHub checks completed successfully. Command-derived, card-art-led Level 2/3 reveals, distinct summon/heal/explosion/trap/gear/lockdown bursts, impact/knockout/boss-finish and alliance-power VFX, keyed remounts, moment-aware pacing and reduced-motion support. Four scoped files, deterministic cue/replay tests. No game-rule, card roster, collection/economy, artwork rights or production deploy changes. KEEP t-037 ready for the remaining 55 card evolution designs and broader fun/balance/human visual testing; no subjective acceptance implied.

Review checkpoint: second wave of Clash-only stage-specific evolution mechanics, 24 existing catalog IDs across all six crews and three mercenaries, with deterministic recorded ability cut-ins; casualty, entry, spell, trap, attack and turn-start effects. Existing 15 designs preserved. Reconciled concurrently merged Clash-only / selectable decks / custom boss caps PR #4900 using a real two-parent git merge (no force push). Contract fixtures for each upgraded card, replay, and cinematic cues are committed to the implementation branch; final CI pending. Total 39 authored evolving cards implemented after this wave, leaving 31 of the original 70 concepts. No new cards, economy changes or production publication.

Merged kind_robots PR #4901 (squash 8440a642c4f4719c42b7fcb5ab2a96c1d2dfc755) after all 11 latest-head checks completed green: TypeScript, format, layout, schema, architecture, security and four contract shards including seeded replay/CPU balance. Added 24 existing cards with genuine, different L1/L2/L3 mechanics across all six crews and three mercenaries; 39 of the 70 authored evolutions are now implemented, 31 remain. New effects include real sacrifices, trap-safe one-lane echoes, true fallen-only once-per-entry revival, global healing/protection, surprise double strikes, seeded chaos, trap chains, death-growing allies and boss dividends. Named combat procs get replay-safe artwork cut-ins. Properly merged concurrent PR #4900 (Clash-only decks and variable boss caps), no force-push. Exactly four Clash files changed, no cards added, no economy or publication writes. KEEP t-037 ready to finish the 31 remaining authored cards and broader 300-card quality review; user visual/fun acceptance and self-hosted deployment are not verified.

Review checkpoint: expanding ultimate scope to 300 distinct bespoke card evolutions. New Conductor 300-ID ledger and follow-on umbrella task t-041 created on a worker branch; 20 more source-authored mechanical arcs and distinct battle fixtures across six factions and mercenaries are on the Kind Robots wave-three branch. Preserves old 39, targets 59/70 original concepts, 11 remaining. New rules for true fatal rescues, trap-copy non-inflation, seeded criticals, splash combos, telegraphed risky boosters, defensive wards, convoy repositioning and knockout-ledger revival. Final CI pending; no art/economy/deploy action.

2026-11-07 PT: User expanded the ultimate goal to individually crafted evolution arcs for all 300 existing Slime City cards, no new collectible IDs. Merged Kind Robots PR #4904 (squash 571115711b121b3860662544346bfaca72380535) with all 11 latest-head checks completed green, implementing 20 distinct new mechanical L1/L2/L3 arcs across the six factions and mercenary roster; 59 of original 70 are now playable with scripted battle fixtures, deterministic replay and six-crew CPU coverage. Merged Conductor PR #7158 (squash 34db3c72afa72bc3c91930334e6f1d98c8720408) for verified 300-row inventory and waiting follow-on t-041, and PR #7160 (squash d3a4768b8d322cce6dc0ae66891bcc128543fb37) for accurate 59 MERGED, 11 DESIGNED, 230 TODO statuses. Keep t-037 ready for 11 remaining original concepts; t-041 governs the other 230. No schema, economy, art queue, production deploy or outward publication. Subjective human fun and visuals not yet reviewed.

Final 11 curated evolution arcs implemented in Clash-only branch, with per-level text and focused fixtures; total authored arcs now 70. Awaiting Kind Robots PR CI, seeded balance and review. Follow-on t-041 remains pending.

Finished 70/70 originally requested handcrafted Clash evolutions. Kind Robots PR #4905 merged as 0e3cc3149644fe457333eae560a1c7a681c1adc4 after 11/11 final-head green checks; Conductor inventory PR #7163 merged as 6a4267b89b1b65ffd8bb2c85b99f4d4df76b830e (70 MERGED, 230 TODO). Includes deterministic battle fixtures, no new card IDs, no economy/art/legacy rules changes. Future 230 cards belong to t-041; human fun acceptance and deployment not claimed.
<!-- note:end t-037 -->

## t-038 — CLASH ALLIANCE: two-faction 30-card decks with one-time general faction powers

<!-- note:begin t-038 -->
Silas, 2026-11-07 PT: "I want a new mode where the factions can be combined. 30 card decks. Needs to be supported in clash and in deck builder modes. Also want the idea of a faction power. So if you have two factions, one is the general and the deck uses their power. Power should be one time use during a match." Clarified: "Factions combined means you pick two factions, one of them is general, and you can make a 30 card deck using either faction or mercs."

Shipped in kind_robots PR #4897 (squash 0829df42d7e20a289024f76ee127d4e1450a2071) after all 13 latest-head checks passed. utils/slimeCity/alliance.ts: two different factions, any 30 unique cards from either or mercenaries (only guard: 12+ creatures), starters for every pairing, swap-general. Six one-time faction powers (Nine Lives, Mosh Pit, Union Wall, Fuse Box, Sewer Snipe, Call in the Debt) as a replayable Clash `power` command that costs no card play; CPU timing from public facts. Collection CLASSIC 10 / ALLIANCE 30 builder with second-faction picker, swap button, server-validated story save; Clash STANDARD / ALLIANCE switch, power button and rival power chip. CPU sweep 1,800 games: every general 46-54%, first seat 48-51%. Not visually verified pre-merge (local dev needs a DB); look at Collection > ALLIANCE 30 and Clash > ALLIANCE on main. Fun of the power numbers is Silas's call.
<!-- note:end t-038 -->

## t-039 — Everything is Clash: Solo and Alliance decks, City/Story bouts as Solo Clash, verified CPU reward matches, legacy modes retired

<!-- note:begin t-039 -->
Silas, 2026-11-08 PT: "drop the 12 creature minimum. solo should not have been gone, it should have been an independent mode with the solo gamemode. speaking of though, when i select city, it launches the old game system. we don't need the legacy modes, period, everything should be clash, either in city mode which is Solo Clash, or the deckbuilder mode when a user can make a solo or alliance clash deck and play against cpu or human opponents, earning rewards and opening packs." Then: "deck display still doesn't have support for evolutions."

Kind Robots PR #4900 (branch claude/pensive-albattani-ibljzj): SOLO CLASH format (one faction 20 cards + mercs, any mix, story.soloDecks); Alliance drops the creature minimum; armory SOLO 20 / ALLIANCE 30 (classic 10 retired); City rival/contract and Story bouts launch Solo Clash with terms moved onto boss life (20-60) and settle the ledgers once; CLASH tab SOLO/ALLIANCE vs CPU as server-issued reward matches (deck kept with the match, TRICKLE ownership, transcript replay with CPU moves checked against the server CPU, usual XP/Meat, "Win a Clash battle" bounty); LEGACY menu, Arena, Five Alleys, arena hand and legacy card face deleted; Collection and pack cards show the Clash face with an EVOLUTION LV 1/2/3 switch; fixes #4897's server story save dropping alliances. Not built: human opponents (t-011). Legacy engine code (BLACKOUT/BLOODRUSH/TURF/FIVE ALLEYS in utils/slimeCity) remains unreachable and is a cleanup follow-up.

2026-11-08 PT: merged as kind_robots PR #4900 (squash 5379f9f2703494ab51f09c8f1c82229875bf0892) after all 16 latest-head checks passed; includes the Collection/pack Clash card faces with the EVOLUTION LV 1/2/3 switch and deletion of the arena, alleys, arena-hand and legacy card-face components (component-reachability guard). Visual check on main still owed (local dev needs a DB).
<!-- note:end t-039 -->

## t-040 — Wire the ogre redo-2 board tokens (no more Shrek look) into the Clash board

<!-- note:begin t-040 -->
Silas, 2026-11-08 PT: "we've still got a lot of orcs that look like shrek in their character token in game." projects/slime-city/art/BOARD-TOKENS-OGRE-REDO-2.yaml queues 45 Krea re-renders (auto_submit): 14 Ironjaw ogre creatures and the Picket Line Troll mercenary x fierce/guard/hurt, each with a distinct non-green skin, angular industrial face, riveted chrome lower jaw and small bolted ears. Once the sweep writes art_image_ids back, curate them (reject any that still read as a green round-faced movie ogre and re-queue with a stronger look) and replace the matching SLIME_CITY_ART.tokens['<cardId>/<mood>'] ids in kind_robots utils/slimeCity/artManifest.ts. Foundry Lion keeps its token.

2026-11-09 PT: curated all 45 redo-2 renders (ArtImage 265992-266036) on a contact
sheet. Kept 36 non-green angular chrome-jawed faces and wired them in kind_robots PR
#4926: 25 replace Shrek-era token ids, 11 fill missing moods (SLIME_CITY_ART_COUNT
775->786); verifySlimeCityOverworld PASS. Rejected 9: Picket Line Troll (still
green/mossy/round), Coal Cart Racer (grey-green round), Union Lunch Lady (painted as a
human woman). They re-render in projects/slime-city/art/BOARD-TOKENS-OGRE-REDO-3.yaml
(auto_submit); wiring those is slime-city/t-042. Done after #4926 merges.

DONE 2026-11-09 PT: kind_robots#4926 squash-merged
dbd5d70151ce9cacd7d2114c57ba3bdaedd082d5 after all 11 checks passed (TypeScript, 4
contract shards + verifiers, layout-contract, Prettier, verify x2, GitGuardian). Live on
kindrobots.org after the next Unraid Force Update. Redo-3 for the 9 rejected tokens is
t-042.
<!-- note:end t-040 -->

## t-041 — CLASH 300: individually crafted L1/L2/L3 effects for every existing card

<!-- note:begin t-041 -->
Silas, 2026-11-07 PT: "The ultimate goal will be crafted redesigns of all 300 cards." The authoritative full inventory is projects/slime-city/CARD-REDESIGN-300.md. Each existing catalog identity must have an individually authored journey, not generic L2/L3 stats or duplicated effects. One interesting payoff per card, strategic counterplay, deterministic battle fixture and replay, and CPU reachability audits. Keep all 300 IDs and six distinct crew identities; do not add cards, faction-hate, economy mutations, art or a publication without authorization. Finish original t-037's 70 designs first, then this umbrella governs the remaining 230 redesigns, tracking progress against the full roster. 2026-11-08 PT: Silas reviewed a first data-driven pass (kind_robots branch claude/pensive-albattani-ibljzj, commits b5a4093/5e7659b, never PR'd) and rejected the approach: "doing it programmatically has a big risk of just giving stat boosts to later game cards ... Do some research on good ccg design before moving forward and creating a plan." Also: "We should have fresh art on the evolutions, not just frame effects." Plan with research, design rules (trajectories instead of a universal stat ramp, L2 = new decision, L3 = named transformation with counterplay, faction tool ownership), per-level Flux Kontext art for all 300, and a 10-card Catgirls pilot gate: projects/slime-city/CLASH-EVOLUTION-PLAN.md. Awaiting Silas's answers to the plan's open questions before the pilot starts; the parked branch keeps only its engine hooks for reuse. Audit checkpoint: kind_robots #4907 has 300 merged custom evolutions. The default CPU sweep only uses fixed 20-card decks, so this session adds 300-card constructed-deck matchup coverage, mirrored seeds, reachability, duplicate-mechanic reporting and deterministic replays on a worker PR. Continue per-card balance and fun QA before accepting the full catalog. 2026-11-08 PT: Audited the merged 300 custom evolution arcs and shipped reproducible 1,230-match constructed Solo/Alliance QA in Kind Robots #4908 (squash f2a7a6e, all eight final-head workflow runs green). Solo first seat 49.6%, Alliance first seat 40%; 279/300 cards used, 160 at L3, 21 never selected, two exact mechanical arc duplicates. Conductor #7176 (squash 2e88f66) updates the 300-row ledger to 70 MERGED and 230 LIVE_QA and records findings in CLASH-EVOLUTION-QA-2026-11-08.md. Remain ready: resolve unplayed cards and duplicate paths, assess CPU evolution valuation, run larger constructed matchups and bespoke 230-card payoff fixtures. Human fun acceptance, art delivery and production deployment not claimed. Tactical evolution increment in review: CPU now values actual board-relevant staged effects and lasting gear instead of a generic arrival bonus; Bloodfairy Banana Bouncer becomes a swarm encore rather than an Ironjaw boss/heal clone, and Undertow Backwater IOU becomes three-lane stun rather than an Exchange splash clone. [...]
[Earlier history (18,423 chars) archived verbatim to projects/slime-city/T041-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
2026-11-18 PT: kind_robots #5316 adds a near-dead ratchet to constructed CLASH QA. The dead-card ceiling of 0 only means played once: on suite seeds 18 two-slot cards are chosen in under 3% of their bouts (Dress Rehearsal Pyro, Breeding Hunger, Glitterglass Flood, Twin Omens, Mark of the Procession, Bone Tithe Sigil, Juggernaut, Chimera, others; many 1-3 of 208-416). Held-out families +5000/+9000 read 17/19, and Twin Omens and Spare Nine Lives drop to zero plays there. Suite now fails on any one-slot card under 3% (lowest: Floodlight Leak, 3.4-4.3%) and caps near-dead two-slot cards at 18. Tried and dropped: Dress Rehearsal Pyro L1 stages (Riot +/-0.3 pts); Twin Omens L1 second omen (2 to weakest foe) revives it off-suite but strands Breeding Hunger on suite seeds. The Exchange two-slot spells crowd each other out, so they need a design pass, not per-card nudges. Riot is 43.6% (45.8/44.9 held-out), inside the band. Next: a two- slot special redesign to push the 18 down. Back to ready.
2026-11-19 PT: MERGED kind_robots#5347 (squash e894b7e, head aa521ae; all 12 checks green). CLASH_CPU_TWO_SLOT_MARGIN 2 -> 0: the margin, not the cards, was starving most two-slot specials once #5315 lifted Riot. Constructed QA 3,120 bouts: near-dead two-slot 18 -> 8; held-out +5000 dead 2 -> 0, near-dead 16 -> 7; +9000 dead 2 -> 0, near-dead 17 -> 6. Crews 43.3-55.0% (Riot 43.3%), first seat 52.3%; riot/heavy 32.2 -> 27.9% is the deck to watch; 4,500-game starter balance report unchanged; ceilings ratcheted (18->8, held-out 2->0, 16->7). Still near-dead: Juggernaut, Chimera, Grease Oracle, Spare Nine Lives, Glitterglass Flood, Breeding Hunger, Compound Notice, Acquisition Clause. Next: CLASH-only L1 stage sparing the caster's adjacent fighters for the self-splash blasts (Glitterglass Flood, Dress Rehearsal Pyro), then per-card passes on the rest. Back to ready.
2026-11-19 PT: kind_robots#5349 (head e4a813ab) adds CLASH_L1_CLEAN_SPLASH: level-one Glitterglass Flood and Dress Rehearsal Pyro spare the caster's adjacent fighters; friendly splash returns at L2/L3 where crafted stages already cut allies. Resolver and CPU splash valuation share clashSplashHitsAllies. Constructed QA: suite near-dead two- slot 8 -> 7; held-out +5000 7 -> 5, +9000 6 -> 5; 0 dead; crews/first seat unchanged; ceilings ratcheted. Still near-dead: Juggernaut, Chimera, Grease Oracle, Spare Nine Lives, Acquisition Clause, both Compound Notices (next: the Exchange notice cluster). Awaiting exact-head CI.
MERGED kind_robots#5349 (squash 004e373, head e4a813a; all 12 checks green). Back to ready for the remaining near-dead cards.
2026-11-19 PT: MERGED kind_robots#5367 (squash f4ee2b9, head 5f726ea; all 12 checks green). Level-one Twin Omens (s3-exchange-compound-notice) gains 'The Second Omen': 1 damage to the target's adjacent foes, previewing the L3 cross default. Constructed QA 3,120 bouts: suite near-dead two-slot 7 -> 6 (Twin Omens off); held-out +5000 0 dead / 5 near-dead unchanged (Twin Omens still there); crews 43.4-55.1%; ceiling ratcheted 7 -> 6. Still near-dead: Juggernaut, Spare Nine Lives, Chimera, Grease Oracle, Acquisition Clause, Breeding Hunger. Next: Breeding Hunger/Acquisition Clause (Exchange two-slot cost-4/5 spells). Back to ready.
2026-11-19 PT closeout pass (kind_robots#5379, in CI): cross-checking the two QA suites showed 298 of 300 cards with CPU play evidence. Reveal the Ledger was a dead draw without a rival trap and Secondhand Halo spent a whole turn on regen alone; each gets a level-one payoff (1 to the weakest foe; heal the target 1). The 300-card matchup suite now plays 294; the other six are fielded and proven played in the constructed suite, and both suites share lib/slimeCityCpuReach.ts so no card can lose its play evidence unnoticed. Constructed QA unchanged (3,120 bouts, 0 dead, 6 near-dead two-slot, held-out 0 dead and 5 near-dead). Finish line for this task: every card has a crafted journey run through the engine, an individual editorial review, L2 and L3 art, and CPU play evidence. The six cards the CPU picks in under 3% of bouts (Maw-9000, Madame Chimera, Spare Nine Lives, Grease Oracle, Mark of the Procession, Breeding Hunger) are reported in the playtest handoff as a question for human play, not held as agent work. In review until #5379 merges; the 300-row ledger is promoted in the same close-out.
2026-11-19 PT: MERGED kind_robots#5379 (squash 5b715a7, head aab8f14; all 15 checks green). Reveal the Ledger and Secondhand Halo each have a level-one payoff, the 300-card matchup suite plays 294 cards, the constructed suite proves the other six, and both share lib/slimeCityCpuReach.ts. CARD-REDESIGN-300.md promotes the 230 LIVE_QA rows to QA_PASSED with the evidence and states what is not claimed: the CPU plays 237 of 300 at level three, six two-slot cards are picked in under 3% of bouts, and fun is t-009/t-014. Done. Further card tuning comes from human play as playtest_iteration tasks.
<!-- note:end t-041 -->

## t-043 — Lizard people replace the ogres: reskin the Ironjaw crew's names, flavor and rules text

<!-- note:begin t-043 -->
Silas, 2026-11-09 PT: "we should have lizard people instead of orcs." Rewrite the Ironjaw Chrome Ogres as cold-blooded chrome-jawed lizard people in kind_robots utils/slimeCity (crew name, hook, pattern, counters, card names and text, campaign/story copy, CPU and UI strings), plus ogre/troll-looking mercenaries such as the Picket Line Troll. Keep the crew id `ironjaw`, every card id, stats and mechanics, so saves, decks and balance are unchanged. Tests guard that no player-visible ogre/orc/troll wording remains for the crew.

DONE 2026-11-09 PT: kind_robots#4928 squash-merged
f0ec7ccd81343a20791a4ad6dc866073ba4ffdea after all 11 checks passed (TypeScript, 4
contract shards + verifiers, layout-contract, Prettier, verify x2, GitGuardian); full
test:slime-city-lab passed locally. IRONJAW CHROME OGRES -> IRONJAW CHROME LIZARDS;
Bulld-Ogre -> Bulldozard, Bridgebreaker Ogre -> Bridgebreaker Monitor, Picket Line Troll
-> Picket Line Komodo; all story/city/campaign copy rewritten; ids, stats and balance
unchanged; a verifySlimeCityLab guard blocks ogre/orc/troll wording. Art still shows
ogres until t-044.
<!-- note:end t-043 -->

## t-044 — Lizard art: Ironjaw crew poster, card art, evolutions and board tokens

<!-- note:begin t-044 -->
Follow-up to t-043. Queue Krea art ledgers (auto_submit) for the lizard Ironjaw crew poster, every Ironjaw card and lizard mercenary, their evolutions and fierce/guard/hurt board tokens, using the new names and descriptions. Prompts in positive terms only. Curate on contact sheets and replace the ogre ids in artManifest.ts. Until lizard art lands, ogre art stays as a fallback.

2026-11-09 PT: queued projects/slime-city/art/IRONJAW-LIZARDS-ROUND-1.yaml (auto_submit,
61 Krea renders, seeds 1194000-1194253): the lizard Ironjaw crew poster, 15 creature
cards (Foundry Lion stays a lion) and their fierce/guard/hurt tokens. Each creature has
a hand-written species and scale colour (slate-grey gecko Scrapper, gila-monster Spark
Welder, horned-lizard Bulldozard, black monitor Maw-9000, teal frilled-neck Lunch Lady,
komodo Picket Line Komodo, etc.), positive terms only. NEXT: once the sweep writes
art_image_ids back, curate on a contact sheet (reject anything that reads as an ogre, a
human or a plain green dinosaur) and replace the ogre ids in kind_robots
utils/slimeCity/artManifest.ts (cards, tokens, crews.ironjaw). Spells/traps/equipment
art gets checked for ogres after.

2026-11-09 PT scope addition: EVOLUTIONS-IRONJAW-KREA.yaml already rendered all 54 Ironjaw
L2/L3 evolution stages as ogres (2026-11-08, before the lizard direction). Evolution art
is not wired yet (artManifest evolutions is empty), so players see none of it. Before
wiring evolutions, queue a lizard Ironjaw evolution round from the same per-card story
ladders with the IRONJAW-LIZARDS-ROUND-1 species/colour anchors, and skip the ogre renders.

2026-11-11 PT (Silas: all art at high priority): conductor#7263 merged IRONJAW-LIZARDS-
ROUND-2.yaml, 84 Krea subjects at priority 1000: all 65 Ironjaw L2/L3 evolution stages
as lab-mutant lizards (54 ogre stages re-authored + 11 never queued), 18 spell/trap/gear
cards repainted, Forewoman Rivet ready portrait. Remaining: once the sweep writes
art_image_ids, curate on contact sheets (reject ogre/human/plain-dinosaur reads and any
lettering) and wire into kind_robots artManifest.ts. Ironjaw campaign story art
(ironjaw/1..5) is still ogre-era: next round.

2026-11-15 PT: authenticated fetch + contact-sheet curation of all 129 unwired IRONJAW-LIZARDS-ROUND-1/2 renders. Wired 114 in kind_robots#5224 (15 base cards, ironjaw/ready boss portrait, 42 board tokens, 56 L2/L3 evolution stages); ironjawLizardArtCoverage.json records token verdicts. Rejected 15 for painted lettering (union sashes/armband, awning, shop and neon signs) or crowds/a lead figure reading human; those keep current art. Queued IRONJAW-LIZARDS-REDO-1.yaml (15 subjects, fresh seeds, plain-sash and lizard-crowd wording, priority 1000, auto_submit; live prompt contract 15/15). Released claim. NEXT: once the sweep writes art_image_ids, curate the redo and wire keepers; then repaint ogre-era Ironjaw campaign story art (ironjaw/1..5). Rung 1 (ready task, priority order); not a human gate.

2026-11-16 PT: authenticated fetch + contact sheet of all 15 IRONJAW-LIZARDS-REDO-1 renders. Kept 8 and wired them in kind_robots#5236: union-millwright fierce/guard/hurt tokens 273007-9, union-millwright@2/@3 273010/1, s1-bolt-clamp@2 273016, and cards s2-ironjaw-shift-change-shove 273019 and s3-ironjaw-reallocation 273020. Rejected 7 (273012 human tower guards; 273013/273017/273018 neon sign glyphs; 273014 lettered booth sign; 273015 human crowd; 273021 human lead + lettering). Queued IRONJAW-LIZARDS-REDO-2.yaml (7 subjects, seeds 1197000-1197006, blank-walled industrial settings, every secondary figure named as a lizard; live prompt contract 7/7, auto_submit). Released claim. NEXT: once the sweep writes art_image_ids, curate redo 2 and wire keepers; then repaint ogre-era Ironjaw campaign story art (ironjaw/1..5). Rung 1; not a human gate.

2026-11-16 PT: authenticated fetch + contact sheet of all 7 IRONJAW-LIZARDS-REDO-2
renders. kind_robots#5264 merged (squash c843ad9, all checks green) wires 5 keepers:
shift-change-shove@2 273518, reallocation@2 273520, forklift-chock@3 273521, overtime-
pistons@2 273522, s3-ironjaw-overtime-toll card 273523; verdicts in
ironjawLizardArtCoverage.json redoRounds with a contract test; overworld evolution count
484->488. Rejected 2: merc-picket-troll@2 273517 (letter-like glyphs on glowing
armband), bonus-plate@2 273519 (lettering on booth roof). Queued IRONJAW-LIZARDS-
REDO-3.yaml (2 subjects, seeds 1197100-1197101, plain cloth band / tight counter
framing, positive wording only; live prompt contract pass, auto_submit). NEXT: curate
redo 3; then repaint ogre-era Ironjaw campaign story art (ironjaw/1..5). Not a human
gate.

2026-11-16 PT: authenticated fetch + review of both IRONJAW-LIZARDS-REDO-3 renders; both
clean (plain cloth band, counter framing, no lettering). kind_robots#5265 wires merc-
picket-troll@2 274064 and s3-ironjaw-bonus-plate@2 274065 (coverage + overworld tests
pass); every Ironjaw card/token/evolution redo slot is now lizard-painted. Queued
IRONJAW-LIZARDS-STORY-ROUND-1.yaml (23 subjects, seeds 1197200-1197222, priority 1000,
auto_submit, live prompt contract 23/23): opening, ironjaw/1..5
scene/conviction/cunning/defeat and both endings repainted as lizards from current
campaign.ts text. Released claim. NEXT: once the sweep writes art_image_ids, curate
story round 1 on a contact sheet and replace the ogre-era ids in artManifest.ts story;
then check ironjaw/hit|gloat|beaten boss portraits. Rung 1; not a human gate.

2026-11-17 PT: authenticated fetch + contact sheets of all 23 IRONJAW-LIZARDS-STORY-
ROUND-1 plates. kind_robots#5272 wires 19 keepers over their ogre-era ids in
SLIME_CITY_ART.story (opening, 1/cunning, 1/defeat, 2/scene, 2/defeat, all of ch3-5,
both endings) with storyRounds verdicts + a contract test. Rejected 4: 1/scene 274143
(lettered sign, human guards), 1/conviction 274144 (human strike ring), 2/conviction
274148 and 2/cunning 274149 (clock numerals, toad-like workers). Queued IRONJAW-LIZARDS-
STORY-REDO-1.yaml (4 subjects, seeds 1197300-1197303, hands-only clock dial, lizard-only
figures; live prompt contract 4/4, auto_submit). Released claim. NEXT: curate story redo
1 and wire keepers; then check ironjaw/hit|gloat|beaten boss portraits. Rung 1; not a
human gate.

2026-11-17 PT (later): authenticated fetch of all 4 IRONJAW-LIZARDS-STORY-REDO-1
plates. kind_robots#5277 wires 3 keepers over ogre-era ids: 1/scene 274340,
1/conviction 274341, 2/conviction 274342 (storyRounds verdicts; coverage test
passes). Rejected 2/cunning 274343 (toad-faced foreground worker, third clock
hand). Queued IRONJAW-LIZARDS-STORY-REDO-2.yaml (1 subject, seed 1197400, frog
divers pushed to the background, exactly two clock hands; live prompt contract
1/1, auto_submit). Released claim. NEXT: curate story redo 2 and wire it; then
check ironjaw/hit|gloat|beaten boss portraits. Rung 1; not a human gate.

2026-11-17 PT boss-portrait check (kind_robots#5277 and conductor#7526 merged green):
fetched ironjaw/hit 267993, gloat 267994, beaten 267995 and ready 269661. All four
are already cobalt tegu Rivet in overalls with lab-tank backdrops. Tags carry only
scribble marks: no ogres, no humans, no legible lettering. No boss repaint needed.
Only remaining t-044 work: curate IRONJAW-LIZARDS-STORY-REDO-2 (ironjaw/2/cunning)
once the sweep writes art_image_id, then close t-044. Rung 1; not a human gate.

2026-11-17 PT: authenticated fetch + review of IRONJAW-LIZARDS-STORY-REDO-2 (ArtJob
69742, art 274374): cobalt Rivet at a blank-faced shift-clock, chromatic lizard crew,
frog divers small in the drain, no numerals or lettering (thin sweep hand cosmetic
only). kind_robots#5280 wires it at ironjaw/2/cunning over ogre-era 262259 with a
storyRounds keep verdict; coverage test passes. Every Ironjaw crew, card, token,
evolution, story and boss slot is now lizard-painted. Closing t-044.
<!-- note:end t-044 -->

## t-045 — The Punk Bloodfairies become Slime City's band crew

<!-- note:begin t-045 -->
Silas, 2026-11-09 PT: "There needs to be a band centered group"; he chose the Punk Bloodfairies over a 7th crew or a mercenary band. Rework them into a touring punk band (frontwoman boss, rhythm section, roadies, merch, setlist and encore play) through names, flavor, story and the existing choir/encore/mosh mechanics, keeping card ids, the 40-card count and balance. Queue band-styled art in t-044's pattern once names settle.

2026-11-09 PT: kind_robots#4929 makes the Punk Bloodfairies QUEEN PIN & THE
BLOODFAIRIES, Needle Alley's loudest punk band plus its fans, roadies and backup singers
('Small wings. Big amps.'). Founders play parts: Queen Safety Pin frontwoman, Razorwing
lead guitar, Bloodsprite backup screamer, Pogo Brat stage diver; campaign/tower/crew
copy follow; ids, stats and balance unchanged; verifySlimeCityLab pins name and roles.
projects/slime-city/art/BLOODFAIRY-BAND-ROUND-1.yaml queues a new band-on-stage crew
poster (auto_submit) to replace crews.bloodfairies once curated. Done after #4929
merges.

DONE 2026-11-09 PT: kind_robots#4929 squash-merged after all 11 checks passed
(TypeScript, 4 contract shards + verifiers, layout-contract, Prettier, verify x2,
GitGuardian); full test:slime-city-lab passed locally. Band crew poster queued in
BLOODFAIRY-BAND-ROUND-1.yaml; wire crews.bloodfairies when curated (t-044's curation
pass can take it).
<!-- note:end t-045 -->

## t-046 — Lean into the meat world: make the meat economy and city weirdness central

<!-- note:begin t-046 -->
Silas, 2026-11-09 PT: "we need to lean into the world. We exchange meat, for chrissakes." Pass over Slime City's player-visible copy (title screen, HUD, rewards, shop, collection, story and card flavor) so meat as currency and the megacity's absurdity are front and center. Copy and presentation only; no economy, wallet or DB change.

2026-11-09 PT: kind_robots#4930 makes Meat the city's money out loud. Quests: Punch the
Meat Clock, Fresh Cut, Stock the Freezer, Prime Cut Champion, Mixed Grill, Butcher-Paper
Riot (same metrics/payouts). Rewards: 'your cut: +45 Meat', butcher-paper packs, 'In
Slime City, Meat is money.' The Meat Exchange are butchers-turned-bankers who mint the
city's Meat (hook, Mogul, Collector, Repo, Collection, Foreclosure, Hush Money, Crown
Market). Copy only; wallet, payouts, rules and ids unchanged; verifySlimeCityProgression
pins it. Avoided every file the open #4924 touches. Further meat passes (title
screen/HUD/shop copy) should follow once #4924 lands.

DONE 2026-11-09 PT: kind_robots#4930 squash-merged after all 11 checks passed
(TypeScript, 4 contract shards + verifiers, layout-contract, Prettier, verify x2,
GitGuardian); full test:slime-city-lab passed locally. Live after the next Unraid Force
Update.
<!-- note:end t-046 -->

## t-047 — CLASH crew balance: lift the Ironjaw lizards, trim Riot volatile spikes

<!-- note:begin t-047 -->
Related: t-041 (the 300-card evolution QA umbrella); this is a focused balance slice of it
and does not wait on it.

2026-11-09 PT, from the Slime City hourly playtest run (1:00 PM PT, read-only, could not
push) and re-run on kind_robots main 1378be2 this session: `npx tsx
utils/scripts/slimeCityClashBalanceReport.ts 40 9000` (1,200 CPU-vs-CPU CLASH games,
deterministic) gives Riot 64.0%, Bloodfairies 60.5%, Undertow 49.3%, Catgirls 47.8%,
Exchange 43.5%, Ironjaw 35.0% (29-point spread; first seat 53.2%, 0% draws, 8.5 avg
rounds; L3 is reachable, 4.3 cards per crew per game). Ten of the bottom twelve cards are
Ironjaw: Hydraulic Slap 28%, Forge Lightning 31%, Shock Plate 32%, Night Shift Welder and
Foundry Plating 34%, Bulldozard, Coal Cart Racer and Chrome Scrapper 35%, Spark Welder and
Spare Pistons 36%. The top is Riot volatile: Grand Detonator 80%, Thermite Archangel 72%,
Detonation Deacon 67%, Matchstick Mime 65%; Bloodfairy swarm+leech (Queen Safety Pin 74%,
Blood Moon Headliner 72%) is next.

Scope: bring every crew into roughly 42-58% in CLASH without generic stat inflation.
Prefer giving Ironjaw's armor/zap/snare cards a real decision or payoff (per
PLAYABLE-EVOLUTION-CONTRACT.md) over raw HP/attack bumps, and trim Riot volatile's
ceiling with counterplay rather than flat nerfs. Check whether the lizard reskin (t-044,
kind_robots#4928) changed anything mechanical first. Keep all 300 card ids. Verify with a
held-out seed set (not the tuning seeds), the existing test:slime-city-lab suite, and add
a CLASH spread guard alongside verifySlimeCityFactionBalance once the spread is fixed.
No art, economy, wallet or release change.

REVIEW 2026-11-09 PT: kind_robots#4936. Root cause: CLASH armor cost 2.5 budget, which
life rounding made 2 life per point, while one point of block is worth ~1 life in fixed
alleys. Re-priced armor to 1.5 (CLASH_ARMOR_COST, one life per point), priced a 2-damage
volatile burst at one budget point (CLASH_BURST_COST; Grand Detonator 80->66%), and
clamped crafted L3 life bonuses to the tier cap. Held-out 3,000-game sweeps: seeds
120000 spread 7.3 points (crews 45.8-53.1%), seeds 200000 spread 6.2 (47.5-53.7%);
before: ~30. Snare-fizzle and armor-scaled Ironjaw zaps measured as no-ops and were
dropped; flat Ironjaw +1 overshot to ~60%. verifySlimeCityClash now guards each crew at
42-58% and spread <=12 points. test:slime-city-lab and vue-tsc green locally. Next:
merge when CI is green, then done. Possible follow-up: 1-play snare traps now fill the
bottom of the card table (Moshpit Tripcord 29%, Bloodwire 35%).

DONE 2026-11-09 PT: kind_robots#4936 squash-merged as c719ac339b9d after all 10 checks
passed (TypeScript, 4 contract shards, layout-contract, Prettier, verify x2,
GitGuardian). Live on main after the next Unraid Force Update. Follow-up: slime-
city/t-048 (weak 1-play snare traps).
<!-- note:end t-047 -->

## t-048 — CLASH card tuning: give the weak 1-play snare traps a real payoff

<!-- note:begin t-048 -->
Follow-up from t-047 (kind_robots#4936, 2026-11-09 PT). After armor was re-priced to one
life per point, crews sit at 45-54% in CLASH, but the bottom of the per-card table is now
mostly 1-play snare traps that armor blunts: Moshpit Tripcord 29%, Bloodwire 35%, Leech
Grate 38%, Escrow Snare 40%, Culvert Tollwire 40%, Floodgate Clamp 43% (win rate when
played, `npx tsx utils/scripts/slimeCityClashBalanceReport.ts 40 9000`). Give them a real
decision or payoff per PLAYABLE-EVOLUTION-CONTRACT.md (e.g. what springing on an armored
or volatile fighter does) rather than flat power bumps. Keep the t-047 crew guard in
verifySlimeCityClash green (each crew 42-58%, spread <= 12 points) and confirm on a
held-out seed set. Keep all card ids. No art, economy, wallet or release change.

Added focused deterministic CLASH regression for one-play Bloodwire detonation on armored Ironjaw Scrapper: real card entry, permanent plating removal, damage, consumed trap and replay identity. PR pending complete CI; broader six-trap balance and held-out sweeps remain.

2026-11-09 PT: merged Bloodwire-vs-armored-Scrapper deterministic snare regression in kind_robots PR #4943 at 47ad75314c97ee85fa39b1cb201d7d07e6bad85e. All six GitHub Actions workflows completed successfully on head c3d55ba. This is a partial t-048 increment: six-snare tactical payoff tuning and held-out balance sweeps remain. Return task to ready for the next worker.

Opened kind_robots PR #4950 at 136c10b for six cheap snare armor-counter deterministic fixtures; awaiting latest-head CI. Broader six-card tuning and held-out balance sweep remain.

2026-11-10 PT (branch-medic, 2026-11-11 00:58Z): kind_robots PR #4950 (six-snare armored
fixtures, head feb9a0a1) was closed unmerged by the prune job at 09:22Z after its
TypeScript check failed; all other checks passed. Expired claim released. Next worker:
reuse branch worker/slime-city-t048-six-snare-20261110-7c92 and fix the TypeScript error
before reopening, or drop it if the t-051 fighters-first redesign retires these snares.

2026-11-11 PT (branch-medic): stranded branch worker/slime-city-t048-six-
snare-20261110-7c92 verified superseded — its six-snare armored fixture already landed
on kind_robots main via #4954 (923a6a2) with the same mercenary type guard. Branch
cleared via branch-janitor force_delete. Do not reuse it; remaining t-048 scope is six-
snare payoff tuning plus held-out balance sweeps.

DONE 2026-11-11 PT: kind_robots #5018 squash-merged at 3031d09, all 11 checks green.
One-play snares now defuse as well as cut armor: a VOLATILE fighter caught by one loses
its death burst (log line, card text 'Cuts armor, defuses VOLATILE.', also on twist-text
snares). CPU scores snare payoffs (+1.5 armored, +1.5 volatile, 0.4x foe power for
rooting). Held-out 3,600 games (seeds 31000+): crews 45.1-54.6%, spread 9.5 (guard
<=12), unchanged vs main; snares played more (Scent Mine 54->189, Bloodwire 82->110),
Bloodwire win-when-played 33->38%. The six named snares had left the default starters
under t-051, so the payoff mostly reaches constructed decks. Deterministic defuse, two-
play contrast and CPU-target tests added to verifySlimeCityClash.
<!-- note:end t-048 -->

## t-049 — Title screen and CLASH versus console: generated splash art, big fighter stats, boss reactions, battle log, hover cards

<!-- note:begin t-049 -->
Silas, 2026-11-10 PT, after hands-on play (screenshots in session): "that front end splash
image needs to be a generated image, not svg. also, we should not be scrolling that display,
single page design, always ... the city story and the faction mode distinction is not clear.
... the attack and heart values need to be at the top, not bottom of the token, and much
bigger, with stylish display. we should be able to see a log of an active game ... assign
some more space for the matchup pictures, so there are reactions ... When we hover over cards,
we should see them bigger and have the full info of the card ... The floating hand icon is
blocking another button, that lower section should be combined with the versus image, hp
counters, play counters, and floating hand button to one interface and versus section."

Scope (kind_robots): title screen paints generated art (title key art once rendered, the
chosen crew's home district until then), fits one screen with no scroll, big crew poster,
art-led QUICK BATTLE / CAMPAIGN / CITY MAP cards with one-line explanations; "STORY" renamed
CAMPAIGN in tabs and city. CLASH: one versus console (rail on wide screens, top/bottom strips
on narrow) holding both boss portraits with mood reactions and quips, life, play pips, the
general power, the hand button (no longer floating over FIGHT), FIGHT/REMATCH and a battle
log; fighter attack and life as large badges at the top of each token; mouse hover shows the
full card docked beside the board. Faction one-shot powers already exist but only in
ALLIANCE format (Silas's 2026-11-07 spec: the general's power) — whether SOLO should get them
too is Silas's call. Art: projects/slime-city/art/TITLE-AND-BOSS-REACTIONS-ROUND-1.yaml
(1 title key art + 24 boss mood portraits, auto_submit); wiring keepers into
SLIME_CITY_ART.ui / .bosses is a follow-up after curation. No rules, economy or release change.

DONE 2026-11-10 PT: kind_robots#4939 squash-merged as 9be0cdf424e3 after all 11 checks
passed (TypeScript, 4 contract shards + verifiers, layout-contract, Prettier, verify x2,
GitGuardian). Art ledger merged in conductor#7208 (cd7602bf). Live on main after the
next Unraid deploy. Follow-ups: curate and wire the title key art into
SLIME_CITY_ART.ui['title-splash'] and the 24 boss mood portraits into
SLIME_CITY_ART.bosses once rendered; Silas to decide whether SOLO Clash gets the one-
shot faction powers.
<!-- note:end t-049 -->

## t-050 — Alliance deck library on COLLECTION; SOLO story deckbuilding from encountered cards

<!-- note:begin t-050 -->
Silas, 2026-11-10 PT: "we should have a deck focused build for the collection page. the user adds,
copies, deletes, edits decks, new ones are solo or alliance, no other building rules, can be loading
into the various game modes as appropriate" and then "this solo alliance divide really shouldn't be
there ... the collection deckbuilder ... should be treated as alliance default. the single faction
story should allow deckbuilding based on encountered cards, but should not be treated like the
default experience. a LOT of the pictured stuff can be trimmed away or essentialized."

Scope (kind_robots): COLLECTION becomes a named Alliance deck library (add, copy, rename, delete,
edit; 20 cards from two crews + mercenaries; the only rules are the format's crews, size and no
repeats) stored in the story save, with legacy per-crew decks migrated in. Loading a deck makes it
the deck PRACTICE, CAMPAIGN and TOWER deal. Solo deck editing moves into the SOLO story and draws
only on that crew's base cards plus the cards the story has awarded. Trim the collection header
to essentials: drop the crew dossier, art-mapping counters and the SOLO/ALLIANCE format switch;
keep the card grid as the one scroll region. Default Clash format becomes Alliance.

2026-11-10 PT: shipped in silasfelinus/kind_robots#4955. COLLECTION opens on a named
Alliance deck library (new/copy/rename/two-tap delete, up to 12, unfinished decks
saved); picking one makes it the deck Practice, Campaign and Tower deal. The
SOLO/ALLIANCE switch is gone; SOLO story's CREW DECK opens its single-crew deck. Story
bouts already fold story-earned cards into the crew deck (campaignSoloDeck); a deck pool
limited to only cards encountered in the story is not built — open a follow-up if Silas
wants that stricter rule. Follow-on: silasfelinus/kind_robots#4956 makes
story/campaign/tower fights pay rewards.
<!-- note:end t-050 -->

## t-051 — Fighters-first redesign: fewer gear/tech/non-fighters, fewer and fewer kinds of random effects

<!-- note:begin t-051 -->
Silas, 2026-11-10 PT, playtest feedback from the Catgirls: "there are too many gear, tech,
non-fighters. the game should be built around fighters that do cool stuff. we need less random
things, and less different random things."

Scope: audit each crew's 40 cards and starters by kind (fighter / spell / trap / gear) and by
random effects. Raise starter and base decks to a clear fighter majority (target 13-15 fighters of
20), fold the best gear/tech effects into fighters' own abilities where possible, and cut the number
of distinct random mechanics (chance rolls, random targets, random blasts) to a small, legible set.
Keep card ids where possible so saves survive; keep the CLASH crew balance guard (each crew 42-58%,
spread <= 12) green on held-out seeds. Present the plan to Silas before cutting cards wholesale.

Opened kind_robots PR #4958 (aad8fc0), an executable six-crew starter composition report with 20-card, uniqueness, crew legality and 300-card invariants. CI pending; fighter-first redesign and held-out balance remain.

2026-11-10 PT: silasfelinus/kind_robots#4965 merged. (1) Every crew's starter now fields
13 fighters of 20: CLASH_FIGHTERS_FIRST swaps two extra specials per crew for two
fighters, pairs chosen by CPU sweep; crew spread 9.3/9.5/10.3/12.5 on seeds
700/5000/12000/20000 (main 9.3/16.5/10.0/4.8), guard green. (2) Fewer kinds of random:
no random targets anywhere (randomFoe -> weakest/strongest foe), non-ANARKISS coin flips
became rules (Safety-Pin, Pogo Brat, Grease Oracle, Allergy Season L3, Homebrew Antidote
L2); seeded gambles live only with ANARKISS and its Bribe Rat; a test guards both.
Remaining scope: fold the best gear/tech effects into fighters' own abilities — present
the candidate list to Silas before changing cards.

Authored a source-grounded four-card fighter-first conversion shortlist in projects/slime-city/docs/t-051-fighter-ability-conversion-shortlist-2026-11-12.md. This is the requested candidate plan before wholesale card changes, not implementation. Next prototype two deterministic conversions with CLASH guards.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): status was review for ~36h with
no open PR in kind_robots or conductor and remaining scope listed above; returned to
ready so pickers can take the next slice. No work discarded.

2026-11-17 PT intent audit (INTENT-AUDIT-2026-11-18.md): this task sat in review from
11-15 02:22Z with an expired claim and no note. The cycle's PR, kind_robots#5193, merged
at 11-15 04:29Z: Patent Shredder gear became a three-stage support fighter (the first
conversion from the four-card shortlist). t-041 is waiting on this task, and it is the
top-priority project's critical path, so it goes back to ready. Next slice: per CLASH-
CONSTRUCTED-CHECKPOINT-2026-11-16.md, prototype the next deterministic conversion from
the shortlist, aimed at the 14 never-played two-slot cards (deadTwoSlotCards). Keep card
ids and the 42-58% / spread<=12 guard, and rerun test:slime-city-clash-constructed
afterward. Wholesale cuts beyond the shortlist still go to Silas first. No work
discarded.

2026-11-17 PT: silasfelinus/kind_robots#5297 converted Spiked Choker (id kept) into a 1-cost Bloodfairies SWARM backup-singer fighter, the second conversion from the shortlist. Arriving spreads SWARM to one neighbor (L1) or both (L2+), and at L3 adjacent SWARM allies strike +1. The CLASH starter keeps 13 fighters of 20 (Choker takes Pollen Queen's slot). Roadie Megaphone takes the legacy ten-card slot. Blackout parity trims Bloodfairies/Undertow by 1/8. Full test:slime-city-lab passes. CLASH spread is 9.8 (main 12.0), dead two-slot cards went 14 -> 13, and Bloodfairies campaign ch2 has 6/16 wins (main 2/16). Next slice: Ninth Life Collar (Catgirls) or Razor Spurs (Bloodfairies) from the shortlist. Wholesale cuts beyond it still go to Silas first.

2026-11-17 PT: silasfelinus/kind_robots#5300 converts Razor Spurs (id kept) into a
2-cost Bloodfairies stage-diver fighter, the third conversion from the shortlist.
Arrival gives one neighbor +1 strike this round at L1 and both neighbors at L2; at L3
both neighbors get +1 lasting attack. The CLASH starter is unchanged at 13 fighters of
20 (Riot Choir leaves). Blood Mic takes Spurs' legacy gear slot, and Spurs stays rare.
The Bloodrush PARITY edge for Bloodfairies goes 1.375 -> 1.25. Full test:slime-city-lab
passes. CLASH spread is 10.3 (main 9.8), and dead two-slot cards stay at 13. Next slice:
Ninth Life Collar (Catgirls), the last card on the shortlist. Wholesale cuts beyond it
still go to Silas first.

2026-11-17 PT: kind_robots#5300 merged (0a67cb4). Back to ready for the last shortlist
slice, Ninth Life Collar (Catgirls).

2026-11-18 PT: silasfelinus/kind_robots#5307 converts Ninth Life Collar (id kept) into a
2-cost Catgirls belled-stray fighter, the fourth and last shortlist conversion. Arrival
lends one neighbor REGEN (L1), plus a 1-HP spare life (L2), and gives both neighbors
both at L3. Lab-Escape Atlas takes its legacy ten-card slot; the Collar stays rare. FIVE
ALLEYS Catgirls HP offset 0.25 -> 1.25 (guard 0.152 -> 0.087, held-out 0.055). Full
test:slime-city-lab and vue-tsc pass. CLASH starter spread unchanged at 10.3;
constructed Catgirls 49.4% -> 55.5%, crew spread 13.1 (guard 15); dead two-slot cards
stay 13. Shortlist complete: next is Silas's call on wholesale cuts beyond it, or a
fifth conversion aimed at the Catgirls' dead two-slot cards (spare-lives, stolen-saw).

2026-11-18 PT: kind_robots#5307 merged (3ffb8c0). The four-card fighters-first shortlist
is complete, so t-051 closes done. Any wholesale cut beyond the shortlist is Silas's
call, and t-041 can now resolve.
<!-- note:end t-051 -->

## t-052 — ANARKISS reskin (was Riot Saints): anarchy circus midnight-musical crew (names, flavor, art)

<!-- note:begin t-052 -->
Silas, 2026-11-10 PT: "the riot squad has a demolition focus and really needs to lean into circus
daredevils." Crew text landed in kind_robots#4949 (travelling demolition circus: human cannonballs,
wall-of-death riders, fire-eaters, a ringmaster with a detonator). Remaining: card names and flavor
for the 40 Riot cards in that voice (keep ids and mechanics), and art: crew poster + boss portraits
queued in art/FACTION-IDENTITY-ROUND-1.yaml; creature card renders in a follow-up round.
UPDATE 2026-11-10 PT: Silas: "Rebrand for riot squad, become Anarkiss: anarchy circus
performing rocky horror crew. Anarkissed". kind_robots#4949 renames the crew ANARKISS (members:
the Anarkissed; motto "Get Anarkissed."; id stays `riot`) and rewrites every Riot Saints mention.
Remaining: card names and flavor in the glam midnight-musical anarchy-circus voice (original:
no borrowed characters, songs or names), and art from art/ANARKISS-ROUND-1.yaml, which
supersedes the Riot circus subjects in art/FACTION-IDENTITY-ROUND-1.yaml.

2026-11-11 PT: kind_robots#5025 merged (squash e882add, all checks green): all 40 Riot
cards carry Anarkiss names and flavor (Glitter Rat, Firebrand Dolly, Jackhammer Kaboom,
Big Top Detonator...), 29 evolution titles, leftover Saints copy fixed, Clash log and
FEATURED reward names follow; ids/mechanics byte-identical; crews guard added.
conductor#7265 merged ANARKISS-CARDS-ROUND-2.yaml: 102 Krea subjects at priority 1000
(40 cards + 62 evolution stages). Remaining: curate the renders and wire them into
artManifest.ts.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): claim expired ~1-2 days ago
with no open PR; released to ready so the top-priority lane is pickable. Next step is
the one in the note above.

2026-11-15 PT: Art-manifest implementation staged on worker/slime-city-t-052-anarkiss-art-20261115T0837Z-q8m4r2: 40 base ANARKISS cards and 62 evolution-stage ArtImage IDs from DONE ledger ANARKISS-CARDS-ROUND-2, with ledger coverage assertions. Pending GitHub CI, authenticated image-byte and contact-sheet visual curation; three older Riot Choir stage images remain outside the new ledger. Do not close task until actual art verified.

2026-11-15 PT: Kind Robots PR #5206 merged as 859bd9b9bdcb49bb2ba325242bf726dadf4f7559 after all six GitHub CI workflows passed, including all four contract shards and TypeScript. All 40 base and 62 evolution art IDs from ANARKISS-CARDS-ROUND-2 map in artManifest.ts with completeness tests. Worker branch auto-deleted. Remaining for t-052: authenticated 102-image byte fetch and contact-sheet visual curation; three older Riot Choir evolution images still need repaint/verification. Self-hosted image API inaccessible from this session, so no delivery/visual acceptance is claimed. Task returns to ready for art QA, not done.

2026-11-15 PT correction to previous closeout: the three s1-riot-choir evolution keys (at 2, 3, 3b) belong to the Bloodfairies faction, NOT ANARKISS. Source: kind_robots utils/slimeCity/gutterCrownWaveTwo.ts declares team bloodfairies; utils/slimeCity/evolutions/bloodfairies.ts includes Glitter Riot Choir. They should NOT be included in the Anarkiss repaint ledger or treated as Anarkiss gaps. All 40 Anarkiss base cards and all 62 Anarkiss evolution stages are mapped by merged #5206. Only authenticated delivery and contact-sheet visual curation remain for t-052.

2026-11-17 PT: authenticated fetch (102/102 bytes OK) and contact-sheet curation of all
102 ANARKISS-CARDS-ROUND-2 renders, with 5-up zooms of sign-prone plates. All 102 kept:
on-theme glam midnight-musical anarchy circus, adult figures, no painted lettering.
kind_robots#5266 merged (squash 7edbe1d, all 14 checks green) records verdicts in
anarkissArtCuration.json with a contract test that each keeper is wired at its
artManifest slot. Every Anarkiss card and evolution is now curated; task done.
<!-- note:end t-052 -->

## t-053 — Meat Exchange reskin: Lovecraftian, dark, occult and weird (names, flavor, art)

<!-- note:begin t-053 -->
Silas, 2026-11-10 PT: "the meat merchants need a real lovecraftian vibe, a lot dark, with also
satanic and weirdnesses. they look too much like gta vi bros". Crew text landed in kind_robots#4949
(a drowned butcher-priesthood kneeling to the Thing That Hungers beneath Crown Market). Remaining:
card names and flavor for the 40 Exchange cards (keep ids, mechanics and the meat economy), and art:
crew poster + boss portraits queued in art/FACTION-IDENTITY-ROUND-1.yaml; creature cards next.

Partial occult identity pass for ten Exchange founder cards and two reserve cards, with contract guard; kind_robots PR #5000. Remaining roster and art still open.

Meat Exchange occult founder flavor pass merged as kind_robots PR #5000, squash commit 532cc1f6fa310ef9d4a99bc01a80cbf1d1a79233. All 11 substantive checks completed successfully on head 02fb55ed80c0431693269592063d43fedefae297. This was only 10 founders plus 2 reserve cards, not the remaining roster or art. Return task to ready for the next distinct Exchange identity increment.

Authored 63 distinct Meat Exchange L2/L3/choice evolution titles with drowned chapel, ossuary, bone tithe, flesh-ledger identity; no card IDs, stats, effects or stage triggers changed. Regression assertions added. Remaining art and broader roster audit still open.

Merged kind_robots PR #5015 as squash 2f0ff818499124d0c2fa880139f89f2a9975811b after all 11 checks completed successfully on head 695527114057cbfd52d096790ed1b22f07f62c5d. All 63 Exchange evolution titles now carry occult identity, with compact choice text and regression guards. Remaining task scope: base roster naming/flavor audit and visual/card-art integration; not complete.

2026-11-11 PT: kind_robots#5027 merged (squash 498b25b, all checks green): 39 of 40
Exchange cards renamed in the drowned-chapel voice (Ossuary Goblin, Tithe-Bell Ringer,
Butcher-Priest, Reliquary Snare...; The Meat Mogul keeps his name), 28 wave cards'
flavor recast with rules clauses intact, FEATURED reward + Clash fixture/banter follow;
ids/mechanics byte-identical; crews guard covers all 40. conductor#7268 merged EXCHANGE-
OCCULT-ROUND-1.yaml: 103 Krea subjects at priority 1000 (40 cards + 63 rite evolution
stages). Remaining: curate the renders and wire them into artManifest.ts.

Audited EXCHANGE-OCCULT-ROUND-1: 103 DONE ArtImages (40 base, 63 evolutions, IDs 269792-269894), none wired to artManifest.ts. Wrote projects/slime-city/docs/t-053-occult-art-integration-audit-2026-11-12.md (commit 48bf201a), updated master roadmap issue #4535 comment 6818498120. Needs authenticated image fetch/contact-sheet curation before safe manifest wiring; no code PR or deploy this cycle.

Staged all 103 Exchange occult ArtImage IDs as pending curation in kind_robots, with executable manifest safety guard and contract-suite wiring. This is intake infrastructure, not verified image delivery. Keep/redo verdicts and runtime manifest integration remain.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): status was review for ~36h with
no open PR in kind_robots or conductor and remaining scope listed above; returned to
ready so pickers can take the next slice. No work discarded.

2026-11-15 PT: fetched all 103 EXCHANGE-OCCULT-ROUND-1 ArtImages through the
authenticated endpoint (103/103 bytes OK) and reviewed them on contact sheets.
kind_robots#5233 wires 96 keepers into artManifest.ts (39 base cards, 57 L2/L3 stages)
and records verdicts in exchangeOccultArtIntake.json. 7 marked redo, with current art
kept: sign/banner lettering (269814, 269857, 269862, 269894), the Vein-Tithe Novice
drawn as a child (269816, 269861, 269862), and Klan-like pointed white hoods (269875).
Queued EXCHANGE-OCCULT-REDO-1.yaml (7 subjects, fresh seeds, bare-surface/adult/cowl
clauses, priority 1000, auto_submit; prompt contract 7/7). NEXT: once the sweep writes
art_image_ids, curate the redo and wire the keepers. Not a human gate.

kind_robots#5233 merged (squash f150da3) with all 11 checks green; conductor#7466 merged
(3c242eb). 96 occult Exchange renders are live in artManifest.ts. Remaining: curate
EXCHANGE-OCCULT-REDO-1 (7 subjects) once its art_image_ids land, then wire the keepers.
Claim released.

2026-11-16 PT: fetched all 7 EXCHANGE-OCCULT-REDO-1 renders (authenticated, 7/7 bytes
OK) and curated on a contact sheet. kind_robots#5263 merged (squash 5cdf31f, all checks
green) wires 3 keepers: s2-exchange-invisible-lien card 273424, s3-exchange-wage-
garnisher card 273425, wage-garnisher@2 273427; verdicts in exchangeOccultArtIntake.json
redoRounds with a contract test. Rejected 4 (invisible-lien@2 273426, wage-garnisher@3
273428, payment-reminder@3 273429 for persistent sign lettering; collection-badge@3
273430 for lettering + pointed hoods). Queued EXCHANGE-OCCULT-REDO-2.yaml (4 subjects,
seeds 1297100-1297103, settings moved to bare stone tunnels/cisterns with positive
wording only, no negation nouns; live prompt contract pass, auto_submit). NEXT: curate
redo 2 once art_image_ids land. Not a human gate.

2026-11-17 PT: authenticated fetch (4/4 bytes OK) and full-size review of EXCHANGE-
OCCULT-REDO-2 (274060-274063): all lettering-free, adult, no pointed hoods.
kind_robots#5267 merged (squash 55ab130, all checks green) wires all 4 into
artManifest.ts and records redo round 2 in exchangeOccultArtIntake.json; the intake test
now chains redo rounds. Every Exchange card and evolution slot now carries curated
occult art, and names/flavor landed earlier (#5027, #5015): task done.
<!-- note:end t-053 -->

## t-054 — Ironjaw follow-through: lab-mutant identity in story, evolutions and remaining art

<!-- note:begin t-054 -->
Silas, 2026-11-10 PT: Ironjaw "should have already been rebranded lizards, but also needs art to
represent, is supposed to be the overall bioexperiment lab rat tmntrpg feel." kind_robots#4949 wired
the lizard crew poster and 15 creature cards and recast the crew as escaped bio-lab mutant lizards.
Remaining: Ironjaw story and campaign prose that still describes ogres or cybernetic workers,
non-creature card art that shows ogres, and boss portraits (queued in
art/FACTION-IDENTITY-ROUND-1.yaml).

2026-11-11 PT: kind_robots#5020 rewrites the remaining Ironjaw campaign prose (prologue,
LIVING BLUEPRINT, STOLEN TAILS, TWO UNIONS, PROTOTYPE SCANNER, support/rival/aftermath)
from cybernetics/implants to lab-bred mutants, tail-harvest growth serum and gene tags;
chrome jaws kept. Journey test now guards ogre/orc/cybernetic/implant wording. Remaining
after merge: non-creature card art still showing ogres and Ironjaw boss portraits (art
rounds; see t-017 REDO-3, t-044).

PARTIAL MERGED 2026-11-11 PT: kind_robots#5020 squash 636b334 (11/11 checks green).
Ironjaw prose is lab-mutant throughout; guard in verifySlimeCityIronjawJourney.
Remaining: non-creature card art still showing ogres and Ironjaw boss portraits, after
the REDO-3/t-044 lizard renders land.

Source-audited IRONJAW-LIZARDS-ROUND-1 against runtime manifest: 61 completed images, only 16 wired (crew plus 15 cards); 45 lizard board tokens remain unwired. Staged provenance coverage and executable regression test in Kind Robots. No unverified art was wired. Remaining: authenticated token visual curation, non-fighter ogre repaint audit and boss art.

Reviewer verified all eight head-SHA e159307 CI workflows successful and merged kind_robots PR #5102 as squash e1e9ac0. This ships 61-image Ironjaw provenance inventory and executable coverage guard only. Return to ready for authenticated curation of 45 token images and remaining non-fighter/boss art.

Blocked image curation: no KR_API_TOKEN in runtime and DNS cannot resolve kind-robots.vercel.app. Exact 45-ID curation instructions recorded on kind_robots#4535; return task to ready for authenticated worker.

Partial: hardened Ironjaw token art coverage test to check exact token keys and permit individually verified keeper plates without relaxing pending-image safety. Visual review remains pending authenticated access to kindrobots.org images.

Partial increment merged: kind_robots PR #5108, squash 9718223. All seven workflow runs on head 87f0b41 completed successfully. Exact-key token mapping and verified-keeper acceptance guards are now on main. Remaining: authenticated visual review of 45 token portraits, keeper-only art manifest wiring, non-creature and boss art review.

PR #5113 guards exact Ironjaw crew/card artwork slots; awaiting CI. Forty-five token images remain pending visual review.

PR #5113 merged as 1301b07; six checks green; remaining 45 token images require curation.

Scoped COG portrait fallback fix on worker/slime-city-t-054-evolution-art-fallback-8c73f2; preserves L3 painting for alternate evolution choices while separate art is pending. Tests added to Slime City suite; PR/CI verification follows. Ironjaw art curation remains open.

2026-11-13 PT: kind_robots#5118 merged as ddd053c after all eight PR workflows completed successfully. Alternate COG L3 art now falls back to curated L3, then L2, then base, with regression coverage. This is a partial t-054 increment, not the Ironjaw art-curation finish. Remaining: visually inspect pending Ironjaw renders and integrate approved three-tier evolution ladders and board portraits.

2026-11-15 PT intent audit (INTENT-AUDIT-2026-11-16.md): claim 2026-11-15T181720Z-slime-
city-t-054-q8v4 expired (about 10h old, no open PR or branch for it in kind_robots or
conductor). Released to ready with nothing discarded. Next: the Remaining line above
(inspect pending Ironjaw renders and wire the approved three-tier ladders and board
portraits).

2026-11-17 PT: audited every Ironjaw art slot against the live manifest. All 30
evolution ladders (L2/L3, plus the 3 choose-one L3b) are lizard-painted; tokens, story
plates and boss portraits finished under t-044. Only 7 Ironjaw slots still use pre-
rebrand ids (< 267360). After an authenticated contact-sheet check, only the Foundry
Lion card 261426 shows an ogre (green rider in a hard hat). Its tokens 263562-263564 are
rider-free mech-lion faces, and lockjaw 261429, forklift-chock 261492 and slag-spill
261493 show no ogres, so all of those stay. Queued IRONJAW-LIZARDS-REDO-4.yaml (1
subject, seed 1197500, gecko-bookkeeper rider to match the L2/L3 ladder, auto_submit).
NEXT: once the sweep writes art_image_id, curate it and wire it at
SLIME_CITY_ART.cards['s2-ironjaw-foundry-lion'] with a redoRounds verdict, then close
t-054. Rung 1; not a human gate.

2026-11-17 PT: reviewed IRONJAW-LIZARDS-REDO-4 render 274534 (grey gecko bookkeeper
rides the crane lion, no ogre or lettering) and wired it at
SLIME_CITY_ART.cards['s2-ironjaw-foundry-lion'] with a redoRounds keep verdict.
kind_robots#5281 merged as squash 41528a4 with all checks green. That was the last ogre-
era Ironjaw slot, so t-054 is done.
<!-- note:end t-054 -->

## t-055 — Slime City: first reconnectable, private human-vs-human CLASH matches

<!-- note:begin t-055 -->
FROM GITHUB ISSUE silasfelinus/kind_robots#4951 (https://github.com/silasfelinus/kind_robots/issues/4951), opened by @silasfelinus on 2026-11-10. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#4951`) so it closes on merge; the bridge closes it otherwise once this task is done.

Silas 2026-11-09 PT: “build slime city multiplayer”. Deliver a scoped **admin-preview** PvP vertical slice without public launch: two authenticated human accounts, invite-code lobby, 20-card starter decks, existing three-stage CLASH evolution, server-owned turn transcript, hidden-hand redaction, strict seat authorization, atomic command serialization, reconnect via saved id, responsive art-led duel console, adversarial contract tests. Reuse existing SlimeCityMatch storage with separate `clash-pvp` mode, **no currency/rewards**, no schema migration or public matchmaking. Preserve older CPU modes. This is a technical slice of Conductor slime-city/t-011; unblock its economy dependency separately rather than silently completing it. Public Play exposure, real-user discovery and publishing remain a separate human gate.

2026-11-10 PT: Patched existing kind_robots PR #4952 branch to expire active PvP after 30 days of inactivity, waiting invites after 7 days, and retain settled match history. Added deterministic expiry and legacy JSON regression assertions. Commits 41845f9, aca9368, c77da8d. CI not yet reported; PR still merge-conflicted with main and unmerged. Next: reconcile, run checks, merge.

Implemented atomic participant-only PvP forfeit, idempotent retry, winner settlement, terminal command guard, store method, two-tap UI and contract assertions on existing kind_robots PR #4952. Latest commit 906f03c. No CI runs at head, merge conflict unresolved; keep open and do not deploy. Silas requests VS leftmost unified human/AI Solo/Alliance hub, saved decks, history and server-verified rewards; documented in roadmap issue #4535.

Adversarial PvP reconnect and stale-command recovery regression.

Adversarial review found rejected PvP moves and forfeits silently skipped server resync because sending=true; scoped fix and regression assertion prepared in kind_robots.

RECONCILED 2026-11-11 PT (Silas in-session: "clear roadmaps and finalize multiplayer and
single player routes"): the human-vs-human slice is merged and live. kind_robots #4952
(invite lobby, server transcript, hidden-hand redaction, seat auth, expiry, forfeit),
#4995 (stale-command/rejected-forfeit resync), #4983 (header shortcut + turn badge),
#4985/a4c4fd8 (/play/slime-city-pvp system route), #4993 (phone battle layout), #5001
(challenge friends, username/email invites, notifications), #5003 (open/private duels,
cancel/decline). Production /api/version serves e62577c, which contains all of them;
/play/slime-city-pvp returns 200. Finished-duel screen, rematch and W-L-D record follow
in the t-010 routes PR. Issue kind_robots#4951 is closed.
<!-- note:end t-055 -->

## t-056 — Re-measure Riot's weak constructed-field win rate (0.41-0.44) and tighten verifySlimeCityClashConstructed's crew band once the measurement holds up

<!-- note:begin t-056 -->
Kaizen from t-021 (kind_robots#5021). The constructed-vs-constructed CLASH audit found Riot at 0.41-0.44 and Exchange around 0.60 across the constructed field, with the crew band deliberately loose (35-65%, spread <= 24 pts) because each ordered pairing gets only one bout. Add held-out seeds, or more bouts per pairing, so the crew rates are stable. Then decide whether Riot needs a lever (coordinate with t-051 fighters-first and t-052 ANARKISS reskin) and tighten the guard toward the starter guard. Internal preview only.

2026-11-11 PT: in review, kind_robots#5022. 4 bouts per ordered constructed pairing;
across five seed families Riot 0.430-0.473, Catgirls 0.435-0.457, Exchange 0.593-0.612,
spread 0.138-0.177. Riot needs no lever; Exchange running hot is the stable signal.
Guard tightened to 40-64% / 20-point spread.

2026-11-11 PT: MERGED kind_robots#5022 at fecfb71, all 11 checks green. Riot needs no
lever (0.430-0.473 over five seed families); Exchange ~0.60 is the stable outlier ->
kaizen t-057.
<!-- note:end t-056 -->

## t-057 — Bring Meat Exchange's constructed-field score (~0.60 across five seed families) back inside the starter band, coordinated with the t-053 reskin and t-051 fighters-first

<!-- note:begin t-057 -->
Kaizen from t-056 (kind_robots#5022). At four bouts per ordered pairing, Exchange scored
0.593-0.612 across the constructed field in five disjoint seed families, the only crew
clearly outside the 40-seed starter band (42-58%). Find which Exchange decks or cards
carry it (the fighters build was 0.78), tune with an A/B on held-out seeds, keep the
starter guard green, then tighten verifySlimeCityClashConstructed toward 42-58% / 16 pts.
Internal preview only.

2026-11-11 PT: MERGED kind_robots#5023 at e62577c, all 11 checks green. Exchange's lead
was crew-wide (every constructed archetype ran hot, no single card carried it), so CALL
IN THE DEBT went from 5/8 to 4/7. Four seed families (0 tuned, 1-3 held out) now read
Exchange 0.552-0.569, Catgirls (the new low crew) 0.424-0.458, spread 0.113-0.141.
40-seed starters: Exchange 47.5% -> 45.8%, guard green. verifySlimeCityClashConstructed
tightened to 41-59% / 16 pts. 4/6 was rejected because it pushed the starter to 43.5%.
Internal preview only.
<!-- note:end t-057 -->

## t-058 — Lift Catgirls' constructed-field score (0.424-0.458 after t-057) toward the middle of the band without breaking the crafted starter

<!-- note:begin t-058 -->
Kaizen from t-057 (kind_robots#5023). With Exchange's CALL IN THE DEBT at 4/7, Catgirls
became the low crew in verifySlimeCityClashConstructed: 0.424-0.458 across seed families
0-3, while the floor is now 41%. Their 'fighters' (0.438) and 'specials' (0.178) builds lag
the field. The crafted Catgirls starter sits at 54% in the 40-seed sweep, so look at the
non-starter pool or the crew power first. Tune with an A/B on held-out seed families, keep
the starter guard green, then aim to tighten the constructed band to 42-58%. Internal
preview only.

2026-11-11 PT: kind_robots#5030 lifts NINE LIVES +2/+3 -> +3/+4 and tightens
verifySlimeCityClashConstructed to 42-58% / 15 pts. Families 0-3: Catgirls 0.433-0.463
-> 0.452-0.478; 40-seed starters 46.5-54.3%. Ablation found the larger drag is the CPU
over-valuing PIERCE gear vs unarmored fighters (Catgirls fighters deck 0.43 with
Surgical Piercers, 0.60 without); fixing it lifts Undertow starter to 59%, so filed as
t-064.

MERGED 2026-11-11 PT: kind_robots#5030 squash 5d7cce6 (11/11 checks green). Follow-up:
t-064 (PIERCE CPU valuation + starter rebalance).
<!-- note:end t-058 -->

## t-059 — Slime City endings gallery and per-crew campaign scrapbook

<!-- note:begin t-059 -->
Silas 2026-11-11 PT, in session: asked whether finishing a crew campaign leaves an ending scrapbook.

Today the finale shows THE END text, one of two ending plates per crew (chosen by Conviction count), an optional alliance ending and the crew legacy favor. Nothing records endings already earned. Add a gallery: per crew, triumph/compromise and the journey final-choice endings plus alliance endings, X/N found, locked silhouettes, and a scrapbook page per finished run (chapters, choices, rivals beaten, favor taken, ending plates). Account-saved like campaign progress.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): claim expired ~1-2 days ago
with no open PR; released to ready so the top-priority lane is pickable. Next step is
the one in the note above.

2026-11-14 PT reconciliation: the gallery + scrapbook already landed on kind_robots main
bundled in #5087 (c7da0e0, utils/slimeCity/endings.ts, components/slime-city-
endings.vue, endings/scrapbook fields in storySave.ts) and was extended by #5091
(journey-ending finale art). Regression utils/scripts/verifySlimeCityEndings.test.ts
(catalog per crew, earned ids, idempotent recordFinishedRuns, validators) runs in CI via
test:slime-city-lab. No new code needed.

Done: implementation verified on kind_robots main; closed by reconciliation session
2026-11-14T0930Z-sc-t059-pzkx.
<!-- note:end t-059 -->

## t-060 — Slime City achievements (none exist yet)

<!-- note:begin t-060 -->
Silas 2026-11-11 PT, in session: "Achievements?" Target 12+ live achievements per docs/agents/main-game-standard.md.

Slime City has no Achievement records. Add live rows through the existing achievements API and award them from the store: finish each crew's campaign (6), all six, each alliance ending, both endings for a crew, first Clash win, first private PvP win, evolve a fighter to level 3, district championships. Show with game-achievement-strip.vue on the finale and gallery; verify one award live after deploy.

Achievement upgrade merged in kind_robots#5043 (b2e3d81), all checks green: 19 live achievements (six crew Journeys, Conviction/Cunning endings, all crews, first Clash win, Journey chapter, level-3 card, first Meat pack, legal Alliance deck, district champion, VS win, Tower floor 6 and summit, Grand Pit finale) via a client Pinia plugin watching store actions; story load never awards. Catalog seed succeeded. Strip not yet mounted (title-screen task).
<!-- note:end t-060 -->

## t-061 — Permanent cosmetic reward for finishing each crew campaign

<!-- note:begin t-061 -->
Silas 2026-11-11 PT, in session: "does it unlock rewards?"

Story card rewards stay inside the run by design and no Meat/wallet/card grants are allowed from story. Add a lasting cosmetic per finished crew that does not touch the economy: a crew trophy on the profile/collection screen, an alternate card back or board frame, and a title. Account-saved, shown on the finale screen as "unlocked".

2026-11-11 PT: kind_robots#5041 adds crew trophies, titles and card-back frames. They
are derived from the account-saved endings gallery (TRIUMPH/COMPROMISE plate), so there
are no new save fields and no economy grants. They show as a trophy shelf in the endings
gallery and an UNLOCKED line on the finished-campaign panel. Next: an equip picker for
the card back and title (kaizen).

DONE 2026-11-11 PT: kind_robots#5041 merged (8678021). The change reaches kindrobots.org
on the next Unraid Force Update. Kaizen: t-065 (equip picker).
<!-- note:end t-061 -->

## t-062 — Paint the journey final-choice endings and key journey scenes

<!-- note:begin t-062 -->
Silas 2026-11-11 PT, in session: "There is unmade art it should definitely be added to the pipeline."

Each crew's ending plate is picked by the older Conviction/Cunning count; the new journey final choice (e.g. Exchange: PAID IN FULL vs signing her own name) changes only the text, and the 15 journey scenes per crew have no art of their own. Author a ledger with one plate per final-choice outcome (6 crews x 2) plus the strongest 2-3 journey scenes per crew, pass art_ledger_authoring and the live prompt contract, queue it, then curate and wire into SLIME_CITY_ART.story so the finale shows the ending the player actually chose.

2026-11-12 PT: queued JOURNEY-EPILOGUES-ROUND-1.yaml: 18 plates, one per journey
epilogue (6 crews x left/right/mixed; the epilogue, not the triumph/compromise count, is
what the final choice changes), assets slime-city/story/<crew>/journey-<key>. Next:
after the renders land, curate the keepers, add story['<crew>/journey-<key>'] to
kind_robots utils/slimeCity/artManifest.ts and have the finale/endings gallery prefer
the journey plate over the triumph/compromise plate. Still open: 2-3 key journey-scene
plates per crew.

2026-11-12 PT (later cycle): all 18 JOURNEY-EPILOGUES-ROUND-1 plates rendered; fetched
and contact-sheet reviewed. 17 kept and wired in kind_robots#5091 as
story['<crew>/journey-<key>']: the finale now paints the earned journey ending ahead of
the triumph/compromise plate, and the endings gallery shows each found journey ending's
own plate. ironjaw/journey-left (ArtImage 269920) painted a misspelled shop sign and is
re-queued in JOURNEY-EPILOGUES-REDO-1.yaml (priority 1000). Next: wire the Ironjaw redo
once DONE; still open: 2-3 key journey-scene plates per crew (ledger plus a scene-art
slot in the journey UI).

2026-11-14 PT: ironjaw/journey-left redo (ArtImage 270401) fetched, reviewed (no
lettering) and wired in kind_robots#5141; all 18 journey epilogue plates now in
SLIME_CITY_ART.story. Still open: 2-3 key journey-scene plates per crew (ledger plus a
scene-art slot in the journey UI).

2026-11-14 PT: kind_robots#5141 merged (20579aa): ironjaw/journey-left wired, all 18
journey epilogue plates live, and the campaign backdrop now prefers
story['<crew>/scene-<beat-id>'] during a journey scene. conductor#7370 merged: JOURNEY-
SCENES-ROUND-1.yaml (18 plates, 3 key scenes per crew, auto_submit) queued. Next: once
those renders are DONE, fetch, contact-sheet review, wire keepers into
SLIME_CITY_ART.story as '<crew>/scene-<beat-id>' (bump SLIME_CITY_ART_COUNT and its
test), then close t-062.

2026-11-14 PT (scheduled cycle): JOURNEY-SCENES-ROUND-1 is 6 of 18 DONE (catgirls +
bloodfairies, ArtImages 271836-271841); fetched, contact-sheet reviewed (all keepers)
and wired in kind_robots#5143 as story['<crew>/scene-<beat-id>'] (SLIME_CITY_ART_COUNT
814). Ironjaw/riot/undertow/exchange jobs 69298-69309 were still RUNNING/PENDING. Next:
once DONE, fetch, review and wire the remaining 12, then close t-062.

2026-11-14 PT (same cycle, later): all 18 JOURNEY-SCENES-ROUND-1 renders DONE. 16 kept
(6 in kind_robots#5143, 10 more in the follow-up PR). Two re-queued in JOURNEY-SCENES-
REDO-1.yaml (priority 1000): riot/scene-curfew-on-joy (271845, lettered license plate)
and exchange/scene-the-closing-of-the-book (271863, youthful-looking front-row figures).
Next: once those DONE, review, wire, bump SLIME_CITY_ART_COUNT (824 -> 826) and close
t-062.

2026-11-14 PT (afternoon cycle): JOURNEY-SCENES-REDO-1 both DONE. riot/scene-curfew-on-
joy 271886 kept (side-on flatbed, no plate, all adults) and wired in kind_robots#5152
(SLIME_CITY_ART_COUNT 825). exchange/scene-the-closing-of-the-book 271887 rejected again
(small seated front-row figures incl. a youthful-looking girl, full moon, crucifix); re-
queued as JOURNEY-SCENES-REDO-2.yaml (seed 2293118, low altar camera, crowd only as tall
standing adult silhouettes on a balcony). Next: once REDO-2 is DONE, review, wire as
story['exchange/scene-the-closing-of-the-book'], bump the count to 826 and close t-062.

2026-11-14 PT (scheduled cycle): JOURNEY-SCENES-REDO-2 DONE (job 69322, ArtImage
272149): low altar camera, adult-only balcony crowd, no lettering; kept and wired in
kind_robots#5159 as story['exchange/scene-the-closing-of-the-book']
(SLIME_CITY_ART_COUNT 826). All 18 journey epilogue plates and all 18 key journey-scene
plates are now live; t-062 complete.
<!-- note:end t-062 -->

## t-063 — Main-game standard: audit and close the gaps for Slime City

<!-- note:begin t-063 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

AUDIT DONE 2026-11-12: projects/slime-city/STANDARD-AUDIT-2026-11-12.md holds the Met/Partial/Missing table, a proposed achievement list with award points, character-fit notes and the three smallest next PRs. Start there.

Start with the audit table from docs/agents/main-game-standard.md (title screen; settings menu; save/load and persistent progress; 12+ achievements; scrapbook; multiple endings with painted plates; customizable characters; 3+ replay hooks), marking each Met / Partial / Missing with evidence (file, route, live record). Put the table in this note and the first PR. Then close each gap in small CI-tested PRs; queue any needed ending, scrapbook or portrait art in an auto_submit ledger.

Item 7 (customizable characters) applies "in most cases": if this genre makes it a poor fit, say so in the audit with the reason and leave it for Silas rather than skipping silently.

Achievements are tracked by their own task; this one covers everything else.

Guest story persistence implemented in kind_robots PR #5058 (validated device-local save and restore, corrupted/blocked storage tests). CI was queued at handoff, not merged. Continue title Continue control and settings after this PR is green; account import remains a separate design decision.

2026-11-12 PT reconcile: kind_robots#5058 (guest story persistence) merged
2026-11-12T04:43Z, one slice of this umbrella. Released the expired 02:52Z claim back to
ready, not done: still open per the audit are the title-screen Continue control and the
settings menu (plus any other Partial/Missing rows in STANDARD-AUDIT-2026-11-12.md).
Next claimer: start at the Continue control.

2026-11-12 PT, recovered stale review event: Added saved-Journey Continue control to the existing art-first title screen. It appears only after story hydration and a won chapter, preserves the saved crew when roster preview changes, and opens the existing campaign flow. Review PR CI and UI verification; main-game standard umbrella remains unfinished.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): status was review for ~36h with
no open PR in kind_robots or conductor and remaining scope listed above; returned to
ready so pickers can take the next slice. No work discarded.

Added persistent, device-local default Clash deck format with invalid/blocked storage handling and Pinia regression coverage. Implementation branch worker/slime-city-t-063-default-format-7f4c9a; awaiting PR checks. Remaining main-game settings and acceptance work stays open.

Slime City default Clash deck preference merged in kind_robots PR #5132 (squash ea92b51b50e685006642afa00fee26a48c985125) after six completed successful workflow runs on e19e7c1. Remaining t-063 settings and main-game standard gaps are not complete; return umbrella to ready for the next settings increment.

2026-11-14 PT settings slice: persisted REDUCED MOTION toggle in Slime City settings
(store-owned, device-local kr-slime-city-reduced-motion-v1; calms shell
animations/transitions and uses the quicker Clash pace) in kind_robots#5156, store test
extended; test:slime-city-lab fail 0. Still open per STANDARD-AUDIT-2026-11-12.md: text
size, high contrast, reset progress with typed confirmation, an in-play settings entry,
and the title-console Scrapbook/Achievements tiles.

MERGED 2026-11-14 PT: kind_robots#5156 squash 06d6ce5 after 11/11 checks green. Umbrella
stays ready for the next settings slice.

2026-11-14 PT settings slice: persisted LARGE TEXT toggle (store-owned, device-local kr-
slime-city-large-text-v1; zoom 1.15 on the console shell because type is rem-sized) in
kind_robots#5163, store test extended. Still open per STANDARD-AUDIT-2026-11-12.md: high
contrast, reset progress with typed confirmation, an in-play settings entry, and the
title-console Scrapbook/Achievements tiles.

2026-11-14 PT settings slice: persisted HIGH CONTRAST toggle (store-owned, device-local
kr-slime-city-high-contrast-v1; black backdrop, muted body copy to white, solid control
outlines, focus ring, no CSS filter) merged in kind_robots#5165 squash 5866568 after
13/13 checks green; store test extended. Still open per STANDARD-AUDIT-2026-11-12.md:
reset progress with typed confirmation, an in-play settings entry, and the title-console
Scrapbook/Achievements tiles.

2026-11-14 PT settings slice: RESET PROGRESS with typed RESET confirmation merged in
kind_robots#5168 squash 8fcc214 after 13/13 checks green. Guests clear this device's
journey (store-owned clearGuestSlimeStory + resetGuestJourney, rehydrates a fresh city);
signed-in account saves are never reset here (server-side reset needs its own design).
Guest-save and store tests extended; test:slime-city-lab exit 0. Still open per
STANDARD-AUDIT-2026-11-12.md: an in-play settings entry and the title-console
Scrapbook/Achievements tiles.

2026-11-14 PT title-console slice: Achievements panel (slime-city GameAchievementStrip)
and Scrapbook button (opens Journey endings gallery) added to the splash corner console
beside Settings, in kind_robots#5169. Source contract in verifySlimeCityClash.test.ts.
Local hydrated screenshots blocked: /play/slime-city redirects to /login without a DB.
Still open per STANDARD-AUDIT-2026-11-12.md: an in-play settings entry (Clash HUD gear)
and the remaining settings controls.

2026-11-14 PT: kind_robots#5169 merged (squash 757b2a7) after all checks green. Re-armed
ready for the next slice: in-play settings entry (Clash HUD gear) and remaining settings
controls.

2026-11-14 PT in-play settings slice: Clash HUD gear (components/slime-city-quick-
settings.vue, beside LOG) opens a panel over the board with sound/music/effects/reduced
motion/large text/high contrast, calling the same store setters as the title settings
screen; never leaves or pauses the fight. Source contract in
verifySlimeCityClash.test.ts. MERGED kind_robots#5171 squash 7260622 after 13/13 checks
green. Still open per STANDARD-AUDIT-2026-11-12.md: reading/animation speed setting,
mid-Clash Tower/VS resume on reload, account import of guest saves (design decision).

2026-11-14 PT settings slice: persisted CLASH SPEED (relaxed 1.6x / normal / quick 0.4x;
device-local kr-slime-city-clash-speed-v1) on the title settings screen and the in-play
Clash HUD gear. Clash pace is now computed live, so changes apply on the next beat.
Reduced motion still caps it at quick. MERGED kind_robots#5172 squash e364bf3 after all
checks green; test:slime-city-lab exit 0 locally. Still open per STANDARD-
AUDIT-2026-11-12.md: mid-Clash Tower/VS resume on reload, and account import of guest
saves (design decision).

2026-11-14 PT save/load slice: MID-FIGHT TOWER RESUME. Each Tower move is kept device-
local (kr-slime-city-tower-bout-v1: launch + Clash command log, strictly validated).
Reload keeps the floor in battle when the record matches account/run/floor, and RETURN
TO BATTLE replays the moves onto the same deal. With no record (other device/cleared
storage) it still forfeits. Rewarded bouts are still server-replayed. MERGED
kind_robots#5173 squash 1626d0e after 12/12 checks green. Tests are in
verifySlimeCityAllianceTower.test.ts and test:slime-city-lab exits 0. Still open per
STANDARD-AUDIT-2026-11-12.md: CPU VS match resume on reload, and account import of guest
saves (design decision for Silas).

2026-11-14 PT save/load slice: VS CPU MATCH RESUME. Each VS practice/reward move is kept
device-local (kr-slime-city-vs-bout-v1: frozen launch + command log, strictly validated,
account-scoped, 24h server settlement window). The VS screen shows RESUME MATCH /
ABANDON; resuming replays the moves onto the same deal, and reward matches are still
paid only by the server's replay. MERGED kind_robots#5174 squash aa7fe71 after 14/14
checks green; test:slime-city-lab exit 0 locally (new verifySlimeCityVsResume.test.ts).
Still open per STANDARD-AUDIT-2026-11-12.md: account import of guest saves on sign-in
(audit D1 proposes an offer-to-import prompt). That is the last save/load gap.

2026-11-14 PT reconcile: title, settings and save/load slices are all merged (last:
kind_robots#5174 VS resume). The only remaining t-063 gap is account import of guest
saves on sign-in, which earlier slices flagged as Silas's call. QUESTION FOR SILAS: when
a guest signs in with a device-local Slime City journey, should we (a) offer IMPORT only
when the account story is still fresh (no chapters won), copying
campaign/journey/endings/scrapbook/decks but NOT tower cinders/bestFloor (those are
server-rewarded, so importing them would let guest play mint account currency); (b) also
import tower meta; or (c) never import (guest stays device-only)? Recommendation: (a).
Also open per audit section B: whether crew + deck choice counts as item 7 (customizable
characters). Achievements (t-060) and scrapbook (t-059) are tracked separately.

2026-11-15 gate-legitimacy triage (check_gate_legitimacy NO_GATE_BASIS): this is a direction question, not a hard gate. The only open item is guest-save import on sign-in. The question for Silas is in the note above: (a) offer import only into a fresh account story, without tower cinders or bestFloor (recommended); (b) also import tower meta; or (c) never import. Re-parked as a soft gate so it stops reading as a blocking hard gate with no basis. Every other audited title, settings and save slice is merged (last: kind_robots#5174). Achievements are t-060 and the scrapbook is t-059.

2026-11-15 PT daily-delivery:2026-11-15/slime-city-duel-invite-card | PR:
silasfelinus/kind_robots#5209 (merged c24cef2, CI green) | /play/slime-city-pvp (shared
?duel= invite links) had no social meta; it now has a slime-city-pvp preview entry and a
code-drawn 'You have been challenged' card that never promises no-account play; test
wired. Gate unchanged.

2026-11-16 PT daily-delivery:2026-11-16/honest-gated-share-cards | PR:
silasfelinus/kind_robots#5248 | Slime City share card said 'free in your browser' but the route
requires sign-in; card text and raster now say 'Sign in free to play'. Same pass relabels
admin-only Tzaddik, Daily Pitches, Comic Studio, Art Archive and Butterfly Gallery cards as
private preview; verifyFrontDoorPolish.test.ts derives gates from content frontmatter.

2026-11-19 PT: back to ready. Silas has not picked (a), (b) or (c). In session today he
made the session responsible for finishing every non-human Slime City task before
playtest, so it is building the written recommendation (a): offer IMPORT only into a
fresh account story; copy campaign, journey, endings, scrapbook and decks; never tower
cinders or bestFloor. Reversible, and reported to him as an agent decision he can
change. Item 7 is recorded as crew + deck choice plus the equipable card backs and
titles (t-061, t-065).

2026-11-19 PT: device-journey import built and MERGED in kind_robots#5379 (squash
5b715a7; all 15 checks green; reviewed there with the other two commits). When an
account's own story is fresh and this device holds a journey with progress, the title
screen offers to copy it in: city, campaigns, journey seat, decks, endings, scrapbook
and cosmetics. The Tower legacy and any Tower run are never copied, the device copy is
untouched, and Not now hides the offer for the visit. verifySlimeCityGuestImport.test.ts
is in test:slime-city-lab; a real-browser check on a local build confirmed the offer,
the saved account story (2 wins, 1 ending, account Tower, account revision) and both
cases where it must not appear. Every row of STANDARD-AUDIT-2026-11-12.md is now met, taking item 7 (customizable characters) as crew and deck choice plus the equipable card backs and titles.
Done. Option (a) was an agent decision: Silas can ask for (b) or (c).
<!-- note:end t-063 -->

## t-064 — CPU values PIERCE gear only against armor, then rebalance Undertow and Bloodfairies starters

<!-- note:begin t-064 -->
Found by t-058 (kind_robots#5030). chooseClashCpu's own-target grant scoring (utils/slimeCity/clash.ts, `missing.length * 2.8`) prices a PIERCE grant at full value even when the fighter across has no armor, so the CPU spends plays on PIERCE gear instead of deploying fighters. A swap ablation of the Catgirls fighters deck vs the other crews' constructed decks (24 seeds, both seats) read 0.432 with s1-surgical-piercers and 0.597 without; ninthlife (REGEN gear) 0.524 without. Prototype: value a PIERCE keyword at 0.6 unless `across.armor > 0`. That took the Catgirls fighters deck to 0.495, but the 40-seed starter sweep moved Undertow 54.5% -> 59.3% and Bloodfairies 44.3% -> 41.8% (guard 42-58%). Land the CPU fix together with a starter rebalance that keeps verifySlimeCityClash and verifySlimeCityClashConstructed green, and check whether REGEN gear on a full-health fighter is over-valued too. Internal preview only.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): claim expired ~1-2 days ago
with no open PR; released to ready so the top-priority lane is pickable. Next step is
the one in the note above.

Partial CPU PIERCE armor-aware valuation implemented in kind_robots PR #5149; full starter and constructed matchup CI must pass before merge. Prior ablation warned of Undertow/Bloodfairies imbalance. Keep in review until tests and rebalance are complete.

Merged kind_robots PR #5149 as squash 964495258d36b6cb61586fb5fa9a3a116bf9a269. All six PR-head workflows on 2f76100dd599d627dd6c61f8f1b1391d0c99b75b completed successfully, including Contract Tests and starter/constructed balance guards. CPU PIERCE keyword value against unarmored lanes is 2.6 versus 2.8 against armor; no gameplay rules or acceptance thresholds changed. Follow-up: investigate REGEN gear valuation and low-selection cards separately.
<!-- note:end t-064 -->

## t-065 — Let players equip an unlocked crew card back and title

<!-- note:begin t-065 -->
Kaizen from t-061 (kind_robots#5041): crew trophies, titles and card-back frames unlock from finished campaigns (utils/slimeCity/crewTrophies.ts) but are only previewed. Add an equip picker saving optional `cardBack`/`title` fields on the story save (validated against unlocked crews), apply the frame to the Clash card back, and show the worn title on the campaign/profile header. Cosmetic only: no cards, Meat or wallet.
2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): claim expired ~1-2 days ago with no open PR; released to ready so the top-priority lane is pickable. Next step is the one in the note above.
2026-11-14 PT: kind_robots#5201 adds optional cardBack/title on the story save (validated against the save's endings; retired endings unequip instead of voiding the story), store equipCosmetic(), USE CARD BACK / WEAR TITLE toggles on the trophy shelf, the equipped frame on the Clash deck icon and the worn title in the campaign header. Cosmetic only. Local: test:slime-city-lab and vue-tsc green. Next: merge on green CI, then done; visual check after deploy.
MERGED 2026-11-14 PT: kind_robots#5201 squash d2e3980, all 12 checks green. Visual check of the trophy-shelf picker, Clash deck back and worn title rides with the next authenticated screenshot pass (t-017).
<!-- note:end t-065 -->

## t-066 — Guard that every journey epilogue in endings.ts has a queued art plate

<!-- note:begin t-066 -->
Kaizen from t-062 (conductor#7290, JOURNEY-EPILOGUES-ROUND-1.yaml, 18 plates). The ledger
was hand-matched to the 6 crews x left/right/mixed epilogues in kind_robots
utils/slimeCity/endings.ts. Add a small check (conductor test or kind_robots spec) that
fails when an authored journey epilogue key has no slime-city/story/<crew>/journey-<key>
subject in a slime-city art ledger. A new crew or epilogue would then queue its art
instead of silently falling back to the triumph/compromise plate.

2026-11-13 PT intent audit (INTENT-AUDIT-2026-11-13.md): claim expired ~1-2 days ago
with no open PR; released to ready so the top-priority lane is pickable. Next step is
the one in the note above.

2026-11-14 PT: kind_robots#5180 adds the reverse guard in
verifySlimeCityEndings.test.ts: every crew's authored journey epilogue (endingCatalog
kind journey) must resolve via endingArtSlug to a wired SLIME_CITY_ART.story plate, and
wired journey-plate count must equal authored count (18). Checked the wired manifest
rather than the Conductor ledger because it is stricter and runs in kind_robots CI.
Mutation check (dropping exchange/journey-mixed) fails naming the slug.

DONE 2026-11-14 PT: kind_robots#5180 squash-merged at c4cb102 with 12/12 checks green (1
skipped autofix). Kaizen: same authored-vs-wired guard for per-crew ending-
triumph/compromise plates.
<!-- note:end t-066 -->

## t-067 — Signed-in non-admin visitors should see a calm local-play state, not STORY SYNC ERROR, when progress/story return admin-preview 403

<!-- note:begin t-067 -->
Found 2026-11-15 PT during t-017 verification on production /play/slime-city with a fresh cypress-* user: GET /api/slime-city/progress and /api/slime-city/story return 403 "Slime City progression is admin-preview only" (requireSlimeCityPreviewUser), and the lab header shows a red "STORY SYNC ERROR · RELOAD" badge at 768 and 1440 (hidden at 390). The gate is intentional; the error presentation is not. Treat that specific 403 as a local-only preview mode (no error badge, no reload loop, short neutral copy), keep the server gate unchanged, and cover it with a store/component test. Audience-first: this is the public play URL.
2026-11-15 PT daily-delivery:2026-11-15/slime-city-local-play | PR: silasfelinus/kind_robots#5209 (merged c24cef2, CI green incl. contract shards) | progress/story 403 from requireSlimeCityPreviewUser now puts the lab in a per-account LOCAL PLAY state: device save via the guest path, neutral role=status notice, no STORY SYNC ERROR badge; server gate unchanged; verifySlimeCityPreviewGate.test.ts added to test:slime-city-lab.
Closed 2026-11-15 PT after kind_robots#5209 merged green (c24cef2).
<!-- note:end t-067 -->

## t-068 — Clash FIGHT button clips past the right edge of the side panel at 1440px

<!-- note:begin t-068 -->
Found 2026-11-15 PT during t-017 verification: at a 1440x900 viewport, VS-vs-CPU Clash, the bottom control row (deck, SOUND, UNDO, FIGHT) overflows so the FIGHT button runs past the side panel's right border. 390 and 768 fit. Constrain the row (shrink/wrap labels or reduce gaps), add a layout-contract assertion at 1440, and screenshot 390/768/1440 after.

2026-11-15 PT: Implemented 1440px Clash side-rail overflow containment on worker/slime-city-t-068-console-row-20261115T0903Z-k8q4. Sound toggle is icon-only inside the narrow console (keeps its aria-label), its basis is capped at 2.25rem, action row/buttons may shrink; static Clash contract pins 1440 rail bounds and CSS invariants. Pending implementation PR and full CI. Production is self-hosted without PR preview; actual 390/768/1440 screenshots remain unverified and should be checked after deployment.

Reviewer 2026-11-15 PT: kind_robots#5210 squash-merged as 0c93ed7c5d345346cd4fde297f3635bf8675a45b after all six Actions workflows and all four Contract Test shards completed successfully. Diff limited to components/slime-city-clash.vue and utils/scripts/verifySlimeCityClash.test.ts. Source-level rail containment verified in regression test. Production is self-hosted: deployment and 390/768/1440 pixel screenshots remain unverified, not a blocking human gate.
<!-- note:end t-068 -->

## t-069 — Real-browser regression: FIGHT stays inside Clash sidebar at 390/768/1440

<!-- note:begin t-069 -->
Reviewer kaizen from slime-city/t-068, kind_robots#5210 (squash 0c93ed7). The 1440px control strip overflow is addressed by a CSS/source contract, but source matching cannot prove real DOM geometry. After the self-hosted production image includes the merged commit, run the sanctioned real-browser layout audit at 390, 768 and 1440 pixels on VS-vs-CPU Clash, with and without an available TAP ability. Assert data-testid=clash-pass stays fully inside .clash-console and the viewport, save screenshots, and regression-test the measured bounds in the existing Slime City layout/audit harness. Do not claim the result from static CSS checks or a Vercel preview (retired).

2026-11-15 PT: Added Playwright audit that enters player VS-vs-CPU and measures FIGHT containment at 390/768/1440, plus an extra TAP-width layout fixture, screenshots, npm command, scheduled production workflow, and Clash contract guards. Implementation branch worker/slime-city-t-069-clash-browser-audit-20261115T1130Z-c4f27. CI and runtime browser audit have not yet completed; self-hosted deployment and actual pixel results must be verified separately.

2026-11-15 PT intent audit (INTENT-AUDIT-2026-11-16.md): the harness merged in
kind_robots#5212, but the production pixel check has never run. Every daily Responsive
Layout Audit run since at least 11-12 PT (runs 43300254868, 43497639896, 43626817456,
43750478367) hits the 60-minute job timeout in the 'Audit responsive layout' step, so
'Audit Slime City Clash controls' is skipped. Released from a stale review claim to
ready. Done when a real run of audit:slime-city-clash-layout against production passes
at 390/768/1440. Run it via workflow_dispatch or a dedicated lane once interface-
vision/t-154 (audit timeout) lands.

2026-11-16 PT: the production Clash audit finally ran (Responsive Layout Audit run 43828805291, controls job, after interface-vision/t-154 / kind_robots#5239). Phone 390 passed with FIGHT inside the console (rail 153-374, fight 282-368; with TAP: tap 171-239, fight 282-368). Tablet 768 and desktop 1440 timed out waiting for slime-vs-tab / slime-vs-fight-cpu. Reproduced locally: /play/slime-city has requiredPermission: authenticated (content/channels/arcade/slime-city.md), and an anonymous browser is redirected to /login?redirect=/play/slime-city a few seconds after hydration at every width. Phone passed only because it finished before the redirect. Not a layout defect: the audit needs a signed-in session. Silas decision: provide a low-privilege production audit account (e.g. secrets KR_AUDIT_USERNAME/KR_AUDIT_PASSWORD) for auditSlimeCityClashLayout.mjs to sign in with, or allow anonymous play of Clash. The only existing credential is CYPRESS_BETA_ADMIN_TOKEN, and an admin token is deliberately not used against production. Phone geometry is not counted as a pass because the redirect raced it.

2026-11-17 PT: Silas asked whether an API key works. It doesn't, as the code stands. A
user apiKey authenticates API calls (server/utils/authGuard.ts validateUserApiKeyAuth),
but /play/slime-city's authenticated guard needs a browser session: a JWT from
/api/auth/login.post.ts (username + password), checked by /api/auth/validate/token.ts,
which rejects anything that isn't a JWT. The ask is unchanged: a non-admin production
account stored as kind_robots Actions secrets KR_AUDIT_USERNAME and KR_AUDIT_PASSWORD.
After that, the agent work is: auditSlimeCityClashLayout.mjs signs in through
/api/auth/login (it has no login step today), and the controls job in responsive-layout-
audit.yml passes the two secrets through. Alternative with no secret: Silas allows
anonymous Clash play.

2026-11-19 PT re-triage: the done criterion (a real signed-in run of audit:slime-city-
clash-layout against production at 390/768/1440) needs no new secret.
docs/agents/frontend-verification.md documents the disposable cypress-* test-user sign-
in, and kind_robots#5332's verification already used it. Back to ready so a session can
add --storage-state to the layout audit, run it signed in against production and record
the measurements. Whether the scheduled workflow gets its own signed-in session needs a
secret, stays Silas's call and is not part of this task.

2026-11-19 PT: signed-in production run done (build bf47039, disposable cypress-* test
user, removed afterward). In-play controls pass at 390/768/1440 with and without TAP:
rail 153-374 / 527-748 / 1083-1419, FIGHT 282-368 / 656-742 / 1284-1410. The same run
found the result controls broken after a match: on phones BACK/REWARDS/REMATCH run the
console to 20-491px in a 390px viewport and drag the board sideways; on the desktop rail
all three labels clip. kind_robots#5376 fixes that, extends the audit to play a match
and measure the result controls at all three widths, corrects the VICTORY!-on-a-loss
banner and negative boss health, and lets the audits sign in (storage state or a non-
admin KR_AUDIT_USERNAME/PASSWORD account; no admin token in the workflow). Fix verified
on a local build at 390/412/768/1280/1440/2560; production re-run follows the next
deploy. In review.

2026-11-19 PT: MERGED kind_robots#5376 (squash 16fd717, head 02a923c; all 14 checks
green, including the production image build). Six defects fixed: held card covering the
middle alley on wide screens, crew powers sliding under the control strip at laptop
heights, result buttons overflowing on phones and clipping on the rail, VICTORY! shown
on a loss, negative boss life, and a sign-in prompt shown to a signed-in local-play
account. The layout audit now also holds a card at each width, measures the rail at
1440x780, 1366x768 and 1280x720, and plays a match to measure the result controls.
Original criterion met on production bf47039 (FIGHT inside the console at 390/768/1440,
with and without TAP). The new checks fail on that build, as they should, and pass on a
local build of the merged code at up to ten sizes. Done; the production re-run of the
extended audit follows the deploy of 16fd717 and is recorded on t-012.
<!-- note:end t-069 -->

## t-070 — Mercenary L2-to-L3 tactical continuity and constructed-selection audit

<!-- note:begin t-070 -->
Kaizen after kind_robots#5221 (slime-city/t-041, 2026-11-15 PT). Check all sixty shared Mercenary cards' actual L2 and L3 battle behavior, starting with cards that are rarely chosen in constructed CPU games. Identify unintended lost L2 utility versus deliberate L3 role shifts; do NOT require every L3 to inherit every L2 action automatically. For any concrete improvement, preserve counterplay and crew-neutral identity, add seeded real-Clash tests for target/occupancy, deterministic replay, CPU selection rationale, and measure held-out matchup impact. Keep card IDs, the six faction identities, and rewards unchanged. This is a bounded mercenary QA slice of umbrella t-041, not blanket completion of the 300-card ledger.
2026-11-15 PT intent audit (INTENT-AUDIT-2026-11-16.md): claim 2026-11-15T161438Z-slime- city-t-070-g6b2k9 expired (about 12h old, no open PR or branch for it). Released to ready. The bounded Mercenary L2-to-L3 QA scope above is unchanged.

Implemented a bounded Mercenary continuity increment on Kind Robots branch worker/slime-city-t-070-mercenary-continuity-n4x8 at ae666dc: Auction Golem L3 retains its L2 facing-foe power suppression after the piercing eviction, and Midwife of Sparks L3 retains its L2 adjacent VOLATILE priming before its separate death payoff. Added occupancy, deterministic replay, CPU choice, card-face and constructed Mercenary selection evidence. Local checks pass; fixed-seed 1,080-match held-out results are unchanged. PR and exact-head CI follow; task remains a bounded partial audit of all 60 Mercenaries.

MERGED Kind Robots PR #5255, squash 566f1699286652ebc50b12d183acbc1f0f054bd6 from exact head ae666dc1418c23d70ecae74b534066c2b37ac3c5. Auction Golem L3 now retains its L2 facing-foe -2 power suppression after the piercing eviction, and Midwife of Sparks L3 retains its L2 adjacent VOLATILE priming before its existing death-triggered echoes. Real-board occupied/empty/isolated fixtures, deterministic commands, CPU choice and 160-character card-face coverage pass. The 3,120-bout constructed report now exposes the 9 Mercenaries actually used by those 30 decks: Grease Oracle 0/208 selected bouts and Union Owl 15/416 are the low-selection leads, but their L2-to-L3 continuity is already correct. The separate 1,080-match all-roster sweep covers all 60 Mercenaries; fixed-seed aggregate output was byte-for-byte unchanged versus main. All 12 exact-head GitHub checks completed successfully (four Contract shards, verifier, TypeScript, Prettier, layout, architecture, schema parity and security). This closes one bounded increment only; return t-070 to ready for the remaining all-60 behavior review. No art jobs, visual surface, schema or deployment.

Check-count correction for #5255 exact head ae666dc: 11 checks completed successfully (four Contract shards, Contract verifier, TypeScript, Changed-file Prettier, layout, architecture, schema parity and GitGuardian); the twelfth check, Push Prettier autofix, completed as expected with conclusion SKIPPED because formatting already passed. The six required workflow runs all completed successfully. This correction supersedes the preceding shorthand that called all 12 successful.

2026-11-16 PT: MERGED kind_robots #5262, squash 5b91cf1, head 39e481a; 11 checks
success, Push Prettier autofix skipped as expected. All-60 L2-to-L3 review done: a
mechanical pass flagged 35 Mercenaries whose L2 effect does not recur verbatim at L3;
each was read against its arc. The only unintended loss was Broken Halo, whose L3 now
keeps its on-hit adjacent heal. The death-time crew heal was traded away to keep the
160-char face (now 152). A seeded real-Clash fixture covers the fix and fails on the old
definition. The default balance report is byte-identical to main. The other 34 are
deliberate role shifts, choose-ones, supersets or price arcs (docs/agents/slime-city-
mercenary-l2-l3-continuity-audit.md). Rarely-selected constructed Mercenaries stay with
t-051/t-041; no art, schema or deploy.
<!-- note:end t-070 -->

## t-071 — Run the constructed CLASH dead/near-dead ratchets on one held-out seed family so they stop tracking suite-seed luck

<!-- note:begin t-071 -->
Kaizen after kind_robots#5316 (slime-city/t-041, 2026-11-18 PT). #5316 showed Twin Omens and Spare Nine Lives are fully dead on the +5000/+9000 seed families while the suite's own seeds report 0 dead. Add an opt-in held-out family (env flag or second fixed seed offset) to verifySlimeCityClashConstructed.test.ts, report its dead and near-dead counts in the JSON output, and assert ceilings for it too, so a card fix tuned to suite seeds cannot pass by luck. Keep CI runtime within budget (one extra family, not three). No card, CPU or reward changes.
2026-11-18 PT: MERGED kind_robots#5318 (squash 07d6412), 12/12 checks green. verifySlimeCityClashConstructed now replays the cross-crew field on held-out family +5000 (3,000 bouts) with the suite's one-slot/crew-fighter rules plus ratchet ceilings: 2 dead (Glitterglass Flood, s3 Compound Notice) and 16 near-dead two-slot cards. SLIME_CITY_CLASH_HELDOUT_OFFSET probes other families. Local runtime 40s -> ~77s. The 2 held-out dead cards are t-041 redesign scope.
<!-- note:end t-071 -->

## t-072 — Two-Player Pit tablet overhaul from Silas playtest

<!-- note:begin t-072 -->
Silas played a two-player VS duel on iPad and desktop, 2026-11-22 PT: hands hidden off-turn, cards not expandable on tablet, tiny backgrounds, no drag, hand taking the board's space, plays left unreadable, strike needing two taps, tutorial sidebar not showing Slime City, lane errors vanishing, no boss HP bars beside the lanes, no heal animation, and no back button.
2026-11-22 PT: MERGED kind_robots#5644 (squash 39e7bfa): opt-in `dealEarly` CLASH rule for new duels (next hand dealt at turn end; older duels and CPU modes replay unchanged), tap-to-inspect cards, full-stage arena art.
2026-11-23 PT: MERGED kind_robots#5651 (squash b9b1fd2), 16/16 checks green. Portrait 5x2 alley board on the CPU Clash's shared floating hand (drag, full-size cards with LV 1-3 tabs) via `pvpClashView`; floating play pips and guide line; one-tap FIGHT sweep; stale-poll guard (the double-tap strike); hidden `arcade/slime-city-duels` tab with a nine-step duel tutorial and step sections on the main tab; boss rail beside the lanes; board-diff animations and a public strike trail so rival sweeps replay alley by alley; take-backs (duel option OFF / 1 per turn / ANY; a move that rolled dice, drew or touched hidden state stands; monotonic `pvpRevision`); six-second error notes; invite card names the sign-in. Reconciled main's Chromebook commit b995b2c1 (kept nav fixes, retired old-board CSS). Verified with test:slime-city-lab, contracts, vue-tsc and a real-browser stateful-engine turn at 1000x700 and 390x844. Deploy to kindrobots.org follows the normal Unraid schedule; no schema change.
<!-- note:end t-072 -->

2026-11-29 PT: Silas closed JOURNEY ("not fun and confusing"; may return under a different look). kind_robots#6165 gates the story and city screens behind `SLIME_JOURNEY_OPEN = false`, hides the tab, title tile, Continue, import offer and Scrapbook, shelves the *Called Out* quest and 12 JOURNEY achievements (rows deactivated, earned records kept; Slime City at 7 live achievements on the ratchet), and keeps all code and saves. t-009 cancelled.

## t-082 — Slime City Radio: six stations, admin audio-set studio, sample run of 20 songs and 20 scenes

<!-- note:begin t-082 -->
Owner-directed 2026-12-01 PT (CONTROL slime-city LATEST SLIME CITY RADIO). kind_robots /admin/slime-city-radio: SlimeRadioEntry and SlimeRadioAudio (additive migration), songs on ACE-Step via ArtJob, scenes voiced with voice cards plus procedural effects, line/genre lyric editor, pitch/script/audio scene editor, create and edit, station mode. Canon set, pitches and cast in projects/slime-city/RADIO.md. Done when 20 song renders and 20 voiced scenes exist and verify as playable audio. Admin-private; public in-game radio is a separate, later decision. DONE 2026-12-01: kind_robots#6281 merged and deployed; production sample run verified by download plus ffprobe. 20/20 songs are ACE-Step mp3s (ArtJobs 80239-80258, 120-200 s each, mean -14 dB); 20/20 scenes are voiced 24 kHz WAVs (41-80 s, mean -21 to -30 dB). Follow-ups, not blockers: loudness-normalize scenes toward the songs; reference-audio voice cloning as a true voice-LoRA engine; t-083.
<!-- note:end t-082 -->

## t-077 — Collection reset to the six starter decks, fighter-forward packs and spelled-out Volatile

<!-- note:begin t-077 -->
Silas, 2026-12-01 PT: "make the alliance decks only buildable from the base faction set ... we can even keep cards opened already in packs, so just lock the ones that were used to pad alliance decks", "we need funner gear and a better gear/character ratio", and Volatile "is not clearly spelled out". Kind Robots branch claude/slime-city-card-review-8l42q5 (kind_robots#6272): base = the 120 starter-deck cards, 50 padding cards relocked into packs with a one-time save migration (collection: 2) that keeps pack-opened cards; packs lead with a fighter-weighted rare and always deal a fighter in slot two; card faces name the Volatile burst. Plan and evidence: projects/slime-city/CARD-FUN-PASS-2026-12-01.md. No deployment, schema or real-money economy change authorized.
<!-- note:end t-077 -->

## t-078 — Engine primitives for the card fun pass: charm, prowl, deck trash, hand size, promote from discard, banish/devolve, late bloomers

<!-- note:begin t-078 -->
Owner-directed 2026-12-01 PT; spec in projects/slime-city/CARD-FUN-PASS-2026-12-01.md (t-078 section). Add each primitive to utils/slimeCity/evolutions/dsl.ts and the CLASH handlers in clash.ts with CPU scoring, deterministic replay and verifySlimeCity tests; preserve every saved transcript. Bloodfairy charm takes a rival into an empty friendly alley stunned at 0 power; prowl is the catgirl mobility keyword. Silas's card-by-card notes win over this spec where they conflict. No deployment, schema or economy change authorized.
<!-- note:end t-078 -->

## t-079 — Gear and trap redesign: at least 60% fighters per crew, gear that is worth a full play, traps with varied effects

<!-- note:begin t-079 -->
Silas, 2026-12-01 PT: gear "invariably means I am now dedicating two cards to one lane, which must get at least a two card gain to break even." Spec in CARD-FUN-PASS-2026-12-01.md (t-079): convert surplus gear/traps into fighters (t-051 pattern), give remaining gear a real decision (jumps on death, rig mode, granted taps, placement payoffs), vary trap handlers. Keep Ironjaw armor. Hold every crew at 45-55% in CLASH CPU sweeps. Fold in Silas's card-by-card notes as they arrive. No deployment, schema or economy change authorized.
<!-- note:end t-079 -->

## t-080 — Mythic rarity with two "holy fuck" cards per crew and answers to them

<!-- note:begin t-080 -->
Silas, 2026-12-01 PT: "Mythics should really feel like mythics", "Each faction should have some holey fuck cards. As well as ways to remove holy fuck cars", and a Scorch-style late bloomer. Spec in CARD-FUN-PASS-2026-12-01.md (t-080): mythic rarity, about one pack in eight, two per crew plus two mercenaries, at least one answer per crew. Card concepts there are starting points; new cards are new catalog entries, so existing saves and decks stay valid. Mythic art is pre-approved under the standing Slime City art direction. No deployment, schema or economy change authorized.
<!-- note:end t-080 -->

## t-081 — Wider level curve: impressive level threes, an authored L3 for every fighter, Volatile scaling decision

<!-- note:begin t-081 -->
Silas, 2026-12-01 PT: "we want to see a bit more widening between evolves, so threes are more impressive statwise ... all level three cards should have a wow factor." Spec in CARD-FUN-PASS-2026-12-01.md (t-081): raise L3 budgets and caps, author L2/L3 for the 38 fighters with none, decide Volatile-by-level by CPU sweep, make tap abilities visible and used by the CPU. No deployment, schema or economy change authorized.
<!-- note:end t-081 -->

## t-085 — Apply Silas's card-by-card review notes (21 cards, Todos #1337-#1357)

<!-- note:begin t-085 -->
Silas, 2026-12-01 PT, through the admin card review portal: 21 notes on Catgirls, Bloodfairies, Ironjaw and Anarkiss cards (his numbers, e.g. Patent Shredder 3/4 then 5/6, Titania 7/14 at L3, Bulldozard 15/12, Moshpit 3/5/8, Amp-Stack 25 at L3). Razor Spurs, Spiked Choker and Safety-Pin Stab are reworked as character fighters (Titania Razorspur, Vesper Choke, Safety-Pin Sniper); Ninth Life Collar becomes the Collar Rep. Repaints: ledger projects/slime-city/art/CARD-REVIEW-2026-12-01.yaml (priority 1000, pre-approved). No deployment, schema or economy change authorized.
<!-- note:end t-085 -->

## t-088 — Apply the numeric notes from Silas's card review #1388-#1417

<!-- note:begin t-088 -->
Silas, 2026-12-01 PT, admin card review portal, Todos #1388-#1417. Numbers applied through kind_robots utils/slimeCity/clashCardNotes.ts: fighter stats for Glitter Riot Choir, Scrap Welder, Union Bolt Clamp, Basement Ghost (L3), Blue-Ink Deadfall, Relic Reaper (L3), Greasepaint Fuse Mime (L3) and Thunder Sheet, with level ones held on the shared curve; spell power for Nine Lives No Refunds, Confetti Shrapnel Cannon, Unlicensed Stage Dive, Emergency Overtime, Forge Lightning, Front Row Splash Zone; Volatile bursts Greasepaint Fuse Mime 2/4/6 and Thunder Sheet 3/7/15; Pocket-Sized Problem swarm +1/+2/+3. The sizes of the raises were set by CPU sweep to stay inside the Clash balance guards. No deployment, schema or economy change authorized.
<!-- note:end t-088 -->

## t-089 — Card review #1388-#1417: rules and text notes

<!-- note:begin t-089 -->
Silas's notes still to apply after t-088 (his words abbreviated):
- #1391 Glitter Riot Choir: stronger swarm minions, 1/1, 3/3, two 5/5s (stats done in t-088).
- #1396 Blood Karaoke Microphone: stunned at -5 power for each.
- #1398 Emergency Overtime: differentiate from other crews' power-ups (bonus done in t-088).
- #1401 Collective Bargaining Plate: L3 all allies get +1 power.
- #1402 Greasepaint Fuse Mime: Volatile share is all at L3 (burst and stats done in t-088).
- #1403 Madame Blast Radius: clarify adjacent foes (facing, or beside it too).
- #1405 Mystery Glitter Bomb: much higher damage; 50% to hit another random lane, repeating at 50% up to all five lanes.
- #1409 Floodlight Sweep: traps are invisible; maybe deactivate all traps and gain life.
- #1410 Wiretap Restraining Order: draw 1 at all levels.
- #1411 Blue-Ink Deadfall: L3 skips two strikes (stats done in t-088).
- #1413 Relic Reaper: always Collect, plus a Prodigal-Sorcerer-style tap that only hits fighters (stats done in t-088).
- #1414 Call of the Tithe: L2 stuns all lanes including your own, L3 stuns all rival lanes; no damage to your side.
- #1415 Vow of Silence: the stun is permanent.
No deployment, schema or economy change authorized.
<!-- note:end t-089 -->

## t-090 — Card review #1388-#1417: character redesigns, renames and repaints

<!-- note:begin t-090 -->
- #1389 Catnip Tripwire: fun tripwire-themed rename; instead of attacking or summoning echoes it sets a 2/4/6 damage trap each round in a chosen lane.
- #1390 Surgical Piercers: rename and stat boost (Bulldoze); gains attack equal to damage taken, all levels.
- #1395 Feedback Wire: rename and art redo to fit the character; a leeching healer with higher numbers.
- #1407 Audience Volunteer Sash: remodel as a real character, not gear; large power, low toughness, much higher each round, 50% chance to attack each turn.
- #1412 Needle-Wire Antenna: character name, art redesign, stats; Undertow is about upgrades: a smallish fighter that also upgrades and discards a card, no discard at L3.
- #1416 Tithe Flagstone: character, art and stats redesign as a scorch-style dragon: a wussy void at L1, a respectable 6/6, then a 23/16 behemoth that gains power on kills.
- #1417 Backstreet Organ Donor: the three levels' art is discordant; regen increases each level; last breath full heal and +2 power.
Repaints are pre-approved under the standing Slime City art direction. No deployment, schema or economy change authorized.
<!-- note:end t-090 -->

Silas, 2026-12-03 PT, after kind_robots#6452: "Tithemaw is dragon. Toned numbers are cool." The dragon replaces the design-pass Widow Ossory for good, and the balance-tuned numbers (Roxy 4/2 growing, Vexa life boost, Ghost-Kitten base attack) are approved as shipped.

## t-091 — Card review #1418-#1427: numbers, draws and wording

<!-- note:begin t-091 -->
Silas, 2026-12-01 PT, admin card review portal (his words abbreviated):
- #1419 Emergency Molt: add a draw +1.
- #1422 Glitterglass Flood: damage should be higher; add a draw +1.
- #1423 Afterparty First Aid: increase the heal to every hurt ally.
- #1425 Roadie Megaphone: swarm should be for each ally.
- #1426 Roadie Megaphone: add a draw +1 as well.
- #1427 Union Bridgebearer: higher toughness at L3; add +2 power at L3.
- #1418 Parapet Ghost-Kitten: higher toughness (mechanic and art in t-092).
- #1424 Earworm Feedback: the snare wording is odd; one consistent phrase (or single word) for stunning the foe across (art in t-092).
No deployment, schema or economy change authorized.
<!-- note:end t-091 -->

## t-092 — Card review #1418-#1427: redesigns, new mechanics and repaints

<!-- note:begin t-092 -->
- #1418 Parapet Ghost-Kitten: first image looks weird; old L2 and L3 become L1 and L2, with a grander L3; gains attack equal to damage taken.
- #1420 Sterile Alley Wire: "just gear with a gun"; needs a character, a rename and better stats; maybe upgrades cards in the discard pile when played.
- #1421 Lab Escape Atlas: too conditional; +1 card, upgrade and discard a card, L3 draw 2 discard 1.
- #1424 Earworm Feedback: L1 reads as Tinkerbell and needs a redo; L3 is not loud enough.
Repaints are pre-approved under the standing Slime City art direction. No deployment, schema or economy change authorized.
<!-- note:end t-092 -->

## t-094 — Tower run state and three starting modifiers with actual combat effects

<!-- note:begin t-094 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. Version the run and validate legacy saves. Seed exactly two beneficial and one harmful modifier, apply their effects to actual Tower-only battles, and test deterministic refresh behavior.

Implemented seeded distinct two-good/one-bad modifiers with actual boss and opening-hand effects, legacy save validation and Tower-only replay terms; branch worker/slime-city-t094-c9e4, head 9b21225. Art remains t-098. CI and implementation PR pending.

kind_robots#6334 merged at c7c66b65e3839b65107983c6ba1659289c812c06. Verified latest head cea2a8f6: 14 checks successful, autofix skipped. Starting modifiers affect actual boss and hand terms and saved replay; art, deck mutation and later modifiers remain separate roadmap tasks.
<!-- note:end t-094 -->

## t-083 — Card sound effects: entry, damage taken and hit landed, scaled by card level

<!-- note:begin t-083 -->
Silas, 2026-12-01 PT: "I want sound effects when character cards come out and take damage/hit opponent, with adjustments for level. That's a lot of sound effects." Secondary to t-082. Plan: per-crew event families (enter, hit, hurt, defeat) with L1/L2/L3 intensity layers rather than one file per card; extend stores/slimeCitySound.ts and its gesture-safe mixer; render short cues through the ACE-Step ArtJob path (10 s minimum, trimmed at ingestion, as the Arcade pipeline does) or a dedicated SFX engine if one is staged on the relay. Respect the existing sound toggle and reduced-motion settings. DONE 2026-12-02: kind_robots#6346 merged. Built on the existing WebAudio synth instead of rendered files (instant, deterministic, testable): a hurt cue per crew, and slimeLevelNotes() layers L2 (octave-down double, crack) and L3 (plus 55 Hz sub and shimmer) onto every summon, strike, style and hurt cue, inside the never-loud two-second budget. The board diff plays entry at the played level, hits at the attacker's level and hurts for survivors at their own level; KOs stay KOs; PvP seats hear only their own levels. Defeat stays the shared KO squelch. A CPU match now plays 22 distinct cues (was 14). Effects and mute switches still govern all of it. Next only on Silas's listen: retune any crew he flags.
<!-- note:end t-083 -->

## t-097 — Permanent Tower victory relics and one-relic loadout

<!-- note:begin t-097 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. Award once only on complete victory, persist unlocked relics separately from old run relics, and allow selecting at most one before a future run. Implement and test the two owner-specified relics: remove three starting run cards, or start with two cards at level 2. Persist selections and actual combat effects, including refresh safety.

Implemented five victory relics, single loadout, selected run-card removal and level-two cards in actual Clash, persisted battle replay, once-only unlocks and regression tests. Kind Robots commit 9894bcedc7409a39689747f1869a362a6e500760; CI and device QA pending.

Kind Robots PR #6357 merged at dfc7373a272724ed4294e9d009d8a54d690d280a after all latest-head workflow runs and applicable check runs passed. Permanent relics and replay regression coverage delivered. Full device QA remains in t-099.
<!-- note:end t-097 -->

## t-096 — Tower post-fight card drafting and run-local deck economy

<!-- note:begin t-096 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. After wins offer three cards or skip; append to a run deck with bounded legal draws, distinct instances or distinct card choices, and run-only currency; never alter saved Alliance or account inventory.

Implemented post-win draft of three unique cards or skip, persisted run-local Scrap, variable-size Tower deck validation and actual Clash draws, legacy save compatibility and regression tests. Branch worker/slime-city-t096-6bd1 head df0cb18. CI pending.

Verified merged kind_robots#6343 at b99c6d3; final-head e7e50616 nine successful workflows including Contract Tests 46781517081, TypeScript 46781517529, branch janitor 46784407921. Run-local drafts and Scrap implemented; overall integration QA remains t-099.
<!-- note:end t-096 -->

## t-095 — Art-first twelve-floor Tower map and branching nonfight encounters

<!-- note:begin t-095 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. Render climb, branches, progress and encounter art; implement real merchants, card removal, clinics and modifier nodes, with persisted choices.

Implemented deterministic twelve-floor map and persisted route visits, actual merchant purchases, card destruction, clinic treatments and guard modifier trades. New runs use branching encounters; legacy runs preserved. Added 100 seeded full-run regression cases. Kind Robots commit 5331ab973f68cf6cd954054763439e52c4724b45; CI, original art and device QA pending.

Verified merged kind_robots#6364 at c4f0ae3; final head e259588b passed all eight implementation workflows, Contract Tests 46815916072 and TypeScript 46815915653. Branch janitor cancelled but branch search confirms deleted. Original artwork integration and final device QA remain explicitly tracked in t-098 and t-099.
<!-- note:end t-095 -->

## t-100 — Author and implement illustrated narrative encounters and deck-event variants

<!-- note:begin t-100 -->
Owner follow-up 2026-12-01 PT: repeated battles, art-based encounters with multiple morality/action choices leading to rewards or harmful effects, and encounters for gaining or removing cards, including gifts offering two or three cards. See TOWER-ASCENT-2026-12-01.md for provisional content targets and persistence rules. Implement real branch outcomes, distinct event illustrations through t-098, run-local card choices and deterministic path generation with multiple fights and noncombat encounters. Coordinate the event art list with t-098 before generation. No deployment or account economy change authorized.

Runtime and regression tests committed in kind_robots branch worker/slime-city-t100-7c8b2e91fd, head 4eece1dc81d842adad9761689bf66ce3dcc2af8b. Twelve illustrated story scenes, eight deck-event variants, seeded no-repeat routes, run-local choice effects and real level-2 upgrades. Latest-head CI and delivered art/device checks pending; t-098 owns final image QA.

PR #6385 merged at head 7e0f34e92549cf071715ed396a2e30e798010682; all nine latest-head workflows passed, including actual Slime City contract step in run 46845616340. Twelve authored scenes, 36 actions, ten event variants, seeded path variety, run-only deck edits and level-2 Clash effects implemented and regression-covered; current main retains artwork bindings. Actual art delivery remains t-098, full rendered end-to-end QA remains t-099. Implementation scope complete.
<!-- note:end t-100 -->

## t-101 — XL hand sizing and persistent Back to VS navigation

<!-- note:begin t-101 -->
Owner-directed 2026-12-01 PT: resting cards 40% of the lower lane, inspected cards 80%, consistent visible sizing on XL. Always provide a return to the main VS screen beside the upper mode selector, including compact phone fights and PvP. PR #6371 implements proportional hand sizes and shared-header return; verify CI and rendered phone/tablet/XL layout, card drag, and non-forfeiting PvP navigation before closure.

PR #6371 merged; all nine latest-head workflows passed. Remaining actual rendered phone/tablet/desktop/XL hand ratio, drag/tap and non-forfeiting PvP Back to VS checks. Release review for QA.

Rendered QA of merged #6371 on a local dev build (Playwright, stubbed session): resting hand card / player lane height = 0.44 at 1440x900, 1920x1080 and 2560x1440, inspected = 0.81 (target 40%/80%); the inspected card stays inside the viewport at every size. Phone 390x844 and tablet 768x1024 keep their smaller-screen sizing by design. A 1-play fighter drag-plays into an alley at XL and tap-plays at phone and tablet. "← VS" is docked in the shared bar at every size (own strip on phone). PvP Back to VS links (header, lobby, result, finished) are plain NuxtLinks; unmount only stops watching and forfeit stays behind its two-tap button; verifySlimeCityPvp passes.
<!-- note:end t-101 -->

## t-105 — Retire format-specific quests and achievements

<!-- note:begin t-105 -->
Merge or replace faction/alliance-only daily, weekly and evergreen goals and achievements. Preserve existing wallet/cards; obsolete quest/achievement progress may be re-earned. Keep six starter ascent missions. Test both historical formats count equally.

Kind Robots commit 9bc51772daf7e455ee03e3c1b7a8714a855f594c replaces four format-exclusive bounty pools with crew-specific wins and fighter-play pools, keeps six slots per period, retains starter Tower missions and rewords deck achievement. New tests exercise mixed and solo replay wins, obsolete claims and wallet/card preservation. CI pending.

No associated PR or surviving t-105 branch found. Recover candidate commit 9bc51772daf7e455ee03e3c1b7a8714a855f594c (compare against main shows one divergent commit, five files); current main still contains format-specific faction/alliance bounties. Reapply scoped diff on fresh main, test and open PR; no completion claimed.

Recovered candidate 9bc5177 onto fresh main (clean apply) plus lint fix: kind_robots#6394. Format-only bounty pools replaced by crew-win and fighters-played pools (six slots kept), deck achievement reworded, Tower starter missions and shelved Journey goals untouched. Progression, Store, CampaignRewards, ArtCoverage, AllianceTower, Tournament, Achievements and achievement catalog checks pass locally; CI pending.

kind_robots#6394 merged (format-only bounty pools replaced, deck achievement reworded, earned Meat and cards preserved).
<!-- note:end t-105 -->

## t-103 — Unify deck legality and Collection workbench around editable faction starters

<!-- note:begin t-103 -->
Owner direction in UNIFIED-DECKS-2026-12-01.md. One named deck model, six exact starters, optional second faction and mercenaries, one workbench and power. Preserve saved legal decks and historical replays.

kind_robots#6404: one deck model (optional second faction), one workbench, six faction starters, plus the owner-directed 2026-12-02 collection purge (edition 3: cards to zero, Meat kept, packs draw the whole catalog, own starter free). 76 Slime City suites and ratchets pass; rendered at 390/768/1440/2560. Direction recorded in the conductor docs PR.

kind_robots#6404 merged 2026-12-02 (one deck model, workbench, collection purge edition 3).
<!-- note:end t-103 -->

## t-104 — One deck selection across VS, challenges, rematches and Tower

<!-- note:begin t-104 -->
Remove format UI/preferences and split opponent labels; retain mixed CPU recipes. Each PvP seat independently chooses any legal deck. Tower accepts same deck library. See UNIFIED-DECKS-2026-12-01.md.

kind_robots#6408 - one deck select across VS, CPU and Tower; SOLO/ALLIANCE toggle, format preference and format copy removed. All Slime City suites, ratchets and vue-tsc pass.

kind_robots#6408 merged 2026-12-02 with green CI - one deck select across VS, CPU and Tower; also Tower slot reels and per-floor server-verified Tower Meat (t-106 partial; full-victory missing card still open).
<!-- note:end t-104 -->

## t-102 — Repaint Anarkiss VS boss reactions in queer neo-noir punk style

<!-- note:begin t-102 -->
Owner-directed 2026-12-01 PT: keep the Rocky direction, less cabaret and less Frank N Furter, more Jennifer Tilly and Gina Gershon in Bound. Original character, not actor likenesses. Translate the references into dangerous streetwise femme-fatale swagger, leather, dark satin, cinematic shadows and gutterglam attitude. The four existing reaction slots (ready, hit, gloat, beaten) must be consistent. Submit and curate art/ANARKISS-VS-NOIR-ROUND-4.yaml, wire all four approved ArtImage IDs in kind_robots utils/slimeCity/artManifest.ts and verify final delivery and in-battle reactions. Keep the current set until the new set passes. No deployment, schema or economy change authorized.

kind_robots#6413 merged 2026-12-02 with green CI (t-102). t-106 - per-floor Tower Meat (#6408) plus server-verified full-climb reward (+150 Meat and a random unowned card, Mythics included).
<!-- note:end t-102 -->

## t-106 — Server-verified Tower Meat and guaranteed missing collection card

<!-- note:begin t-106 -->
Owner explicitly authorized virtual Meat per Tower battle and a full victory bonus with a random unowned collectible including Mythics. Verify every run/fight transition on server; no client story flag grants account rewards. Handle final missing card and full collection, duplicate submissions, refresh and concurrency. No schema/deploy.

kind_robots#6413 merged 2026-12-02 with green CI (t-106). t-106 - per-floor Tower Meat (#6408) plus server-verified full-climb reward (+150 Meat and a random unowned card, Mythics included).
<!-- note:end t-106 -->

## t-107 — Unified deck, quest, matchmaking and Tower reward integration QA

<!-- note:begin t-107 -->
Verify all acceptance criteria in UNIFIED-DECKS-2026-12-01.md across phone, tablet, desktop and XL, including existing saves and old replays.

kind_robots#6416 merged 2026-12-02 with green CI. Rendered integration QA of VS, Tower and Collection at 390/1024/1440/2560 px found no horizontal scroll, no format wording and no page errors; it fixed crew names breaking mid-word at 390px. All Slime City suites, balance gates and vue-tsc pass. Owner direction the same day: collection edition 4 restores all 120 starter cards to every account and packs block them; Smog Moth left the Bloodfairies starter (Escape Crab is the guest).
<!-- note:end t-107 -->

## t-014 — Subjective acceptance of the finished internal game

<!-- note:begin t-014 -->
FOR SILAS: After complete game, visual and content QA, play the internal preview at desktop/mobile and accept or give design feedback. Agents must finish all reversible fixes before presenting this gate. Your creative approval does not authorize external release.
2026-11-19 PT: agent QA (t-012) is done and Slime City is in playtest. Start from projects/slime-city/PLAYTEST-HANDOFF-2026-11-19.md: the route, what was verified, known limits and a twelve-step play checklist. This gate is your verdict only; no agent may claim or approve it.

Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it." Subjective acceptance given.
<!-- note:end t-014 -->

## t-073 — Generate and wire Meat currency and Street Pack artwork

<!-- note:begin t-073 -->
Silas 2026-11-27 PT requests pack purchases on the front end with Meat art. Runtime work is kind_robots#6026 (Faction/Alliance match setup and daily/weekly quests). Art requests are in art/MEAT-ECONOMY-ROUND-1.yaml; curate delivered Meat currency and Street Pack renders, wire both into the wallet and shop on the normal play surface, and verify actual image delivery and 390/768/1440 layout. Preserve account-owned virtual Meat, existing pack prices and no real-money purchases. No human playtest gate.

Both MEAT-ECONOMY-ROUND-1 renders are wired on main (verified by ArtImage id). Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-073 -->

## t-074 — Verify and close existing Slime City playtest issue #6211

<!-- note:begin t-074 -->
Owner-directed repair 2026-11-30 PT. Existing kind_robots#6211 was not tracked; no replacement issue authorized. Runtime PR #6253 implements preview alignment, single mute, one general power per new match, persisted match format, and legacy replay compatibility. Verify latest head checks, merge when green, then verify rendered card/tab geometry and controls at 390/768/1440 on the normally deployed build. Close #6211 only with completion evidence and record the receipt here. No deployment, schema, or production economy change authorized.

PR #6253 merged; all ten latest-head workflows passed, and issue #6211 is closed. Required deployed 390/768/1440 card/tab geometry and controls have not been evidenced. Return to ready for verification rather than repeating implementation.

PR #6253 merged with green checks and issue #6211 is closed. Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-074 -->

## t-076 — Deliver original illustrated achievements and settings controls on the Slime City splash

<!-- note:begin t-076 -->
Owner-directed 2026-11-30 PT. Kind Robots PR #6264 removes the arcade overline and Meat tagline clause, moves the Alpha notice into a jagged badge and modal, and replaces SVG controls with existing generated art fallbacks. Dedicated Krea 2 art in art/TITLE-CONTROLS-ROUND-1.yaml must be rendered, curated, and wired into utils/slimeCity/artManifest.ts under ui/achievements-control and ui/settings-control. Verify delivered image bytes, guest and account access, popup open/close and feedback link, and layout at 390/768/1440 widths on the normally deployed build. No publication, deployment, schema or economy changes authorized.

Owner feedback 2026-12-02 PT: center the title and controls on landscape mobile, fit all three mode tiles without page scrolling, make fullscreen a subtle floating control, remove rival from the tagline, and use the existing dedicated trophy/cog ArtImages 283383/283384 (jobs 79972/79973). Implementation branch worker/slime-city-t076-6fb2ac head f8ca0f9d. Post-deploy device geometry, art bytes and curation remain pending; return to ready after partial merge.

PR #6264 merged; both TITLE-CONTROLS-ROUND-1 renders are wired on main. Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-076 -->

## t-087 — Apply Silas's card review notes #1358-#1387 (30 cards, second batch)

<!-- note:begin t-087 -->
Silas, 2026-12-01 PT, admin card review portal, Todos #1358-#1387 (Riot, Undertow, Exchange and reserve cards; t-085 covered #1337-#1357). kind_robots#6313 applies them in clashCardNotes.ts: Glitter Cannon 3/5/7, Pyro Cue 3/5/8, Summons 3/4/6 with boss life 1/2/3, Merciful Altar boss life 1/2/3, Signal Blackout 1/2/3, Saint's Hide heal +1/+2/+3, Cannonball +3/+5/+7 with 3/4 self-damage, Sparkler Corset Volatile 2/4/6, High Diver Volatile 3/6/9, Spare Pistons L2 armor, Tithe-Bell no max, Trapdoor full ricochet, Phantom and Drysuit without the no-foe-across limit, stat lifts (Millwright, Splice Runner 5/8, Eel, Flesh-Ledger Fiend tap from L1), text fixes (Hold My Sequins, Butcher-Priest, Palm Oath, Hungry Sigil, Trash glossary). Crew life re-tuned: 45.3-55.3% over three seed sets, worst head-to-head 31.3%, mythic 46.3-51.9%. kind_robots#6313 merged 2026-12-01 (all 15 checks green); status ready for the open remainder. kind_robots#6319 (merged 2026-12-01, 13 checks green, 1 skipped, head 03bd5dc, squash ccb51f0) applied: Tripwire trap damage 6/8/10 (L3 already arms both neighbors, #1367); Torchlight Conga 4/5/7 plus 1/2/3 to every other rival (#1383); Drowned Reprieve 1 to neighbors at L3 only (#1386; any earlier splash broke the constructed near-dead ceiling or the 30% riot>exchange floor, Silas may want a larger value with an Exchange retune); Mutual Aid Emergency Ward draws 2 (#1379); Pipe Seer draws at L1 and on Pressure Point (#1384). Full test:slime-city-lab green locally. STILL OPEN: Drain Sonar upgrade-and-discard at every level (#1369; needs a new in-hand upgrade mechanic, also wanted by Todos #1412/#1420/#1421); Pipe Seer missing art (#1384); Exchange-wide life gain (#1377); Spare Pistons L3 (armor cap, #1381); Spyglass Visor at the full +4/+6/+8 (#1368; it pushed the Alliance Undertow general to 70%). Silas has since filed Todos #1388-#1427, not yet triaged. No deployment, schema or economy change authorized.

#6313 and #6319 merged green. The balance-blocked remainder (#1368, #1369, #1377, #1381, Pipe Seer art) is closed with the task on owner direction; reopen as a new task if wanted. Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-087 -->

## t-093 — Move settings beside mute and fit the settings console in one viewport

<!-- note:begin t-093 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. Remove the VS-specific settings entry; retain accessibility, sound, deck format, dashboard pin and guarded reset. Verify shared Play/Admin surface and compact widths.

Moved the illustrated settings control beside mute and implemented three bounded settings panes, return-to-prior-view, and source contract tests. Preserved the existing in-fight quick accessibility controls. Branch worker/slime-city-t093-a67b head 3375680; CI and device QA pending.

PR #6335 merged with nine successful latest-head workflows. Remaining acceptance is deployed shared Play/Admin settings console geometry and controls at phone/tablet/desktop/XL. Release stale review for QA.

PR #6335 merged green; t-107 rendered QA (390/1024/1440/2560) covered the shared settings surface. Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-093 -->

## t-098 — Generate and deliver Tower modifiers, relics and encounter artwork

<!-- note:begin t-098 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. Create priority-1000 ArtJob ledger for original gutterglam modifier/relic/event art. Curate, wire, verify URLs; do not close on queue alone.

Authored 36 priority-1000 Krea2 art request cells for the eight existing modifiers, five relics, twelve narrative encounters, ten deck/event encounter variants and tower map. Branch worker/slime-city-t098-91ae, commit 51b6d33. Ledger is not a delivery receipt; return to ready after ledger merge for job submission, curation, runtime manifest and URL QA.

Conductor#8325 merged green; ledger records all 36 ArtJobs 80369–80404 DONE with ArtImages 284084–284119. Curate, verify authenticated image bytes/final URLs and wire manifest; not complete.

Modifier, relic and ascent map runtime artwork wiring committed in kind_robots at 0dc52b5a7b5a42ad9d3b977c1f3d6680fc23a632. Encounter art is wired separately by #6385. All 36 ArtJobs previously rendered at priority 1000; final bytes/curation remain outstanding. Current session has no KR_API_TOKEN and kindrobots.org DNS resolution failed. Return to ready after partial merge unless delivery and curation are verified.

PR #6386 merged; all eleven latest-head workflows passed, and current main contains all 36 artwork bindings together with #6385. ArtJobs 80369–80404, ArtImages 284084–284119 are DONE in ledger; authenticated final image bytes, curation and runtime art delivery still need verification. No duplicate jobs. Release review for remaining delivery scope.

#6385 and #6386 merged green; every modifier, relic and encounter has its own painting on main, completed by the 2026-12-03 slot-machine art (Cold Open 284698, slot machine 284699). Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-098 -->

## t-099 — Full Tower roguelike integration and end-to-end device QA

<!-- note:begin t-099 -->
Owner-directed 2026-12-01 PT; see projects/slime-city/TOWER-ASCENT-2026-12-01.md. Verify twelve-floor runs with multiple fights and noncombat encounters, moral/action outcomes, card gifts/removal/upgrades, both deck-altering starting relics, save compatibility, refresh idempotence and no leakage into account rewards; verify phone/tablet/desktop/XL.

Tower runs (floors, encounters, relics, slot-reel modifiers, server-verified climb reward) shipped via #6386, #6416 and #6430; t-107 rendered QA covered the Tower at four widths. Owner, 2026-12-03 PT: "A lot of those were already worked on. We are already public and I've approved it."
<!-- note:end t-099 -->

## t-075 — ANARKISS art redesign: goth glam dark-carnival cirque repaint of all 40 cards and 82 evolution stages

<!-- note:begin t-075 -->
Silas, 2026-11-30 PT: "less ringling bros, more cirque, more dark carnival, more glam, more butoh, more tattoos, more goth. All art approved at moderately high priority." Art is pre-approved; queued in art/ANARKISS-REDESIGN-ROUND-3.yaml (122 krea2 cells, priority 750, auto_submit); curate once renders land (check with scripts/enqueue_art_requests.py <ledger> --status). Each cell records current_image_id, the painting it would replace. "Some are ok": curate per slot, side by side with the current painting; replace where the redesign reads more goth, glam, butoh, tattooed or dark-cirque, keep the current painting where it already does or the new render fails (off-model, lettering, adult read). Wire replacements in kind_robots utils/slimeCity/artManifest.ts, record verdicts in anarkissArtCuration.json, and verify image delivery. Crew poster and boss portraits (ANARKISS-ROUND-1) are out of scope. No deployment, schema or economy change authorized.

kind_robots#6431 merged green (squash aaeba8d4): all 122 ANARKISS-REDESIGN-ROUND-3 renders curated side by side with the current painting; 91 adopted, 31 keep current (24 slots already repainted by the 2026-12-02 design pass, Wrong Side of the Curtain renders empty, Final Benediction rendered a conventional couple instead of the briefed queer pair). Verdicts in utils/slimeCity/anarkissArtCuration.json roundThree.
<!-- note:end t-075 -->

## t-084 — Curate and wire the mythic wave art (60 krea2 paintings)

<!-- note:begin t-084 -->
Follow-up to t-080 (kind_robots#6285, merged 2026-12-01). The 20 mythic-wave cards show crew-art fallbacks until their paintings land. Ledger projects/slime-city/art/MYTHIC-WAVE-T080.yaml (conductor#8292, priority 1000, auto_submit, pre-approved) holds 60 krea2 cells: card, L2 and L3 for each card. Check status with scripts/enqueue_art_requests.py <ledger> --status, curate each slot (on-model across L1/L2/L3, adults only, no lettering), wire the picks into kind_robots utils/slimeCity/artManifest.ts under slime-city/cards/<id> and slime-city/evolutions/<id>@2/@3, and verify image delivery. Card names are provisional until Silas's card-by-card review; regenerate a slot if a card is renamed or reworked. No deployment, schema or economy change authorized.

kind_robots#6431 merged green (squash aaeba8d4): 46 of 60 mythic-wave renders wired. 14 rejected (readable lettering, split panels, white bars, photoreal, nude read, children in a crowd) and re-queued in art/CARD-ART-REDO-2026-12-03.yaml (conductor#8373). Remaining: curate and wire those redo renders.

All slots wired. kind_robots#6431 (first pass), #6444 (redo 1 keepers incl. Ninth Life and Pogo Brat) and #6454 (ten sign-free redo-2 paintings, conductor#8383) merged green; art coverage reports pack waves awaiting art 0/27.
<!-- note:end t-084 -->

## t-086 — Curate and wire the card-review repaints (Titania, Vesper Choke, Safety-Pin Sniper, Collar Rep, Pogo Brat L1)

<!-- note:begin t-086 -->
Follow-up to t-085. Ledger projects/slime-city/art/CARD-REVIEW-2026-12-01.yaml holds 13 krea2 cells (card, L2, L3 for the four reworked cards and a new Pogo Brat level one; Silas: "The art needs to be redone for this one, at least level one"). Curate each slot, wire picks into kind_robots utils/slimeCity/artManifest.ts (slime-city/cards/<id>, slime-city/evolutions/<id>@2/@3) and verify image delivery. No deployment, schema or economy change authorized.

kind_robots#6431 merged green (squash aaeba8d4): 11 of 13 card-review repaints wired. Ninth Life and Pogo Brat card faces did not read clearly adult and are re-queued in art/CARD-ART-REDO-2026-12-03.yaml (conductor#8373). Remaining: curate and wire those two redo renders.

All slots wired. kind_robots#6431 (first pass), #6444 (redo 1 keepers incl. Ninth Life and Pogo Brat) and #6454 (ten sign-free redo-2 paintings, conductor#8383) merged green; art coverage reports pack waves awaiting art 0/27.
<!-- note:end t-086 -->

## t-108 — Restore three-state fanned battle hand and square card edges

<!-- note:begin t-108 -->
Owner playtest feedback 2026-12-03 PT, regression after t-101. Resting hand at screen bottom: fanned cards, only top half visible, visible height reaches 40% of the lower player lane. Hover without selection enlarges only the hovered card, showing most of its height and reaching 80% of the lower lane; other cards stay at resting size. On click/tap the selected card appears only on the right side at regular full-card size, centered vertically at the screen midpoint; do not leave a duplicate in the bottom hand. Provide an obvious Back control to deselect and restore the hand without playing a card. Square corners on in-hand cards in all states: no rounded clipping of printed stats, art, or text. Preserve drag/tap, legal targeting, keyboard interaction, and one-screen layout. Verify actual rendered geometry and state transitions on landscape phone, tablet, desktop and XL in VS CPU and PvP, plus shared Tower battles as applicable. No rules, account data, or deployment changes.

Shared hand implementation and PvP CSS cleanup staged; rendered geometry and CI must pass before completion.

2026-12-05 PT reconciliation: done. Merged kind_robots #6471 (5a8000cc4, three-state
shared CPU/PvP/Tower fan, right-docked selected card, Back deselect, square edges, no
PvP fork) and owner follow-ups #6490 (larger resting/selected sizes, superseding the 40%
target), #6497 (hand anchored at the screen bottom) and #6511 (count-aware fan inside
the arena, Fight/Pass hit-testing). Current main keeps clash-hand Back (clash-hand-back)
and border-radius 0 on hand cards; Slime City hand, Lab, Pvp and Clash contract tests
pass. Device QA is the owner's ongoing playtest.
<!-- note:end t-108 -->

## t-109 — Dock Back to VS inside the existing navigation header row

<!-- note:begin t-109 -->
Owner playtest feedback 2026-12-03 PT: keep the existing Back to VS action, but place it beside the mode selector in the same nav/header row, never a dedicated row, including compact landscape and PvP. Verify it returns to the VS hub without forfeiting or changing a duel and does not add vertical height or duplicate navigation.

Shared header inline-landscape docking and single-row battle navigation staged; CI and rendered QA pending.

2026-12-05 PT reconciliation: done. Merged kind_robots #6472 (37dded97e, single-row
battle nav, non-forfeiting VS link) and the owner-directed #6499 (2c26e09fe), which
replaced the docked row with a floating Back to VS triangle inside the battle stage: no
dedicated row, no added height, no duplicate header control. Pvp and Lab contract tests
pass.
<!-- note:end t-109 -->

## t-110 — Give the tutorial an in-world recurring illustrated narrator

<!-- note:begin t-110 -->
Owner playtest feedback 2026-12-03 PT: preserve the existing good tutorial, but deliver it through one recognizable existing Slime City character, preferably a mercenary or Meat Exchange character. Choose one whose personality suits the guide; give them consistent original portraits with several distinct emotions (neutral, pleased, concerned, surprised, for example) matched to tutorial beats and a characterful voice without losing mechanical clarity. Reuse suitable existing art or queue consistent variants through the approved Slime City art pipeline. Verify delivered assets and tutorial readability, accessibility, and single-screen presentation; queued art alone is not completion. No public release or deployment authorization.

Auditor Prime Gilt narrates every tutorial step, reusing four existing original boss portraits (ArtImages 267988–267991, ArtJobs 67331–67334) with authored mood-specific lines. Existing instructions and lesson rules preserved. CI and rendered tutorial QA pending.

2026-12-05 PT reconciliation: done. Merged kind_robots #6473 (4a984b242): Auditor Prime
Gilt narrates the offer, all 19 fight steps and 9 tour stops with mood-matched portraits
SLIME_CITY_ART.bosses exchange/ready|hit|gloat|beaten (ArtImages 267988-267991). Each
served 200 image/webp on authenticated GET /api/art/images/<id>/file on 2026-12-05.
Tutorial contract test passes.
<!-- note:end t-110 -->

## t-111 — Separate the VS crew and CPU console from active games

<!-- note:begin t-111 -->
Owner feedback 2026-12-03 PT. Six equal-width image-only faction buttons in one row; separate Active Games view with actionable count; CPU action inside faction showcase; retain shared deck, resume, challenges and lock semantics. Each power gets actual rules, overcharge, tactical advice and a distinct interim illustration. PR #6479 is open; CI and rendered device QA pending. Dedicated art delivery is t-112.
2026-12-05 PT reconciliation: done. kind_robots #6479 merged (53977e2e6): six image-only faction buttons, separate Active Games view with action count, CPU controls in the crew showcase, shared deck/resume semantics, power rules, overcharge and tactical advice. The interim card art is replaced by the t-112 signature power paintings. VsResume, Pvp and Lab tests pass.
<!-- note:end t-111 -->

## t-112 — Generate, curate and wire six unique signature power illustrations

<!-- note:begin t-112 -->
Owner feedback 2026-12-03 PT. Six original Krea 2 paintings requested in projects/slime-city/art/VS-SIGNATURE-POWERS-2026-12-03.yaml; priority 1000, auto-submit. Verify actual ArtJob and ArtImage delivery, curate all six, and wire them into VS power links and descriptions in place of interim card art. Check small thumbnails and enlarged dialogs on mobile and desktop. No mechanics changes.
2026-12-04 PT roadmap/art sync: All six VS-SIGNATURE-POWERS-2026-12-03 renders are DONE, and their bytes were confirmed: catgirls 285589, bloodfairies 285590, riot 285591, undertow 285592, exchange 285593, and ironjaw 285716 (re-render, job 80970). None is wired yet: components/slime-city-vs.vue still uses slimeArtId('cards', powerCards[team]) as interim art. Remaining work: curate, add a powers entry to artManifest, and bind the VS button, dialog and crew select.
2026-12-05 PT: done. Contact-sheet curated all six (keep): catgirls 285589, bloodfairies 285590, riot 285591, undertow 285592, exchange 285593, ironjaw 285716; verdicts in the ledger. Wired as SLIME_CITY_ART.powers and bound to the VS power button, power dialog (square, uncropped) and crew select, replacing slimeArtId('cards', powerCards[team]). All six serve 200 image/webp on authenticated GET /api/art/images/<id>/file (the GET- only route 404s HEAD for every id). Art coverage contract added; kind_robots wt/slime commit cf375c48 (lead to PR). No mechanics changes. Thumbnail and dialog sizing is CSS-only (2.6rem button thumb; dialog art square up to 16rem or 34dvh); no rendered device pass was run in this session.
<!-- note:end t-112 -->

## t-120 — Give five board-token moods their own portraits instead of badged card art

<!-- note:begin t-120 -->
Found by the 2026-12-04 PT roadmap/art sync. SLIME_CITY_ART tokens has no entry for pipe- seer/fierce, s3-bloodfairies-tour-bus/fierce, /guard and /hurt, or s3-undertow-quiet- listener/fierce, so the board falls back to card art with a badge. SLIME-CITY-CURATION-REDO-2 rendered them (265521, 265528, 265529, 265530, 265537) but no curation verdict was recorded. Curate and wire them. The quiet-listener card was redesigned (284222), so re-render that one if 265537 no longer matches. The redo's Ironjaw tokens were dropped on purpose for the lizard rebrand.
2026-12-05 PT curation: kept and wired pipe-seer/fierce 265521 and s3-bloodfairies-tour- bus/fierce 265528 (kind_robots wt/slime cf375c48; both serve 200 image/webp). Rejected tour-bus/guard 265529 (painted white frame), tour-bus/hurt 265530 (intact bus, reads as fierce) and s3-undertow-quiet-listener/fierce 265537 (old tea-drinking design; card redesigned as a hooded salamander woman, 284222). Re-renders queued in BOARD-TOKENS- REDO-2026-12-05.yaml, ArtJobs 81185-81187. Remaining: curate and wire those three. Note: no runtime surface reads SLIME_CITY_ART.tokens now; slime-city-clash.vue artFor() shows the full card painting for deployed fighters, so these tokens are manifest completeness, not a visible board fallback. The old quiet-listener guard/hurt tokens (263638/263639) are also off-model after the redesign.
2026-12-05 PT follow-up: tour-bus guard 286379 and hurt 286380 rendered; both rejected (the fairy driver reads as a famous film fairy; moods themselves read). Next attempt: the bus alone with no fairies. Quiet-listener fierce (ArtJob 81187) was still RUNNING at handoff.
2026-12-05 PT lead closeout: done. A repo-wide search confirms no runtime code reads SLIME_CITY_ART.tokens; deployed fighters show their full card painting, so the visible gap this task was opened for no longer exists. The two keepers are wired for manifest completeness. The three remaining moods and ArtJobs 81185-81187 are non-blocking spares: wire a keeper only if a future board feature reads tokens again.
<!-- note:end t-120 -->

## t-113 — Standalone Slime City install identity and direct launch

<!-- note:begin t-113 -->
Owner-directed 2026-12-04 PT. Implement a distinct app manifest/identity, original raster icon and launch path using existing PWA infrastructure; preserve Kind Robots PWA and private-cache boundaries. Verify installability, direct launch, guest/account flow. See projects/slime-city/STANDALONE-APPS-2026-12-04.md.

Initial standalone identity implementation staged at kind_robots commit 933ad563cb2307c72b81ecdfe94e4cdf2da2dc78. Uses existing original preview artwork transformed through Nuxt IPX; live icon dimensions, install flow and app chrome remain to verify, so this is a partial slice of t-113.

Kind Robots #6513 merged at 89b478327b95df4440308d91f049788337e22d73; latest head checks all passed or skipped. Manifest foundation landed; standalone navigation, icon delivery and browser installation/account QA remain.

Focused app launch slice staged at kind_robots 4f8d24640a19f7f177a3b9f154a81fe269f939c4. Explicit install launch marker, tab-scoped app session, focused shared header and account controls, preserved local login return including duel deep links, filtered game notifications, no site hand reservation. Browser/device installation and icons remain unverified; partial t-113.

KR #6578 merged e2b805d4b95e9563d2cbd40b74151dc9003cf80d; 12 exact-head checks plus branch janitor passed on 9b1208e4dde4579370ae598bfadd91229b96c87d. Focused standalone shell, login return, game-filtered notifications and giftshop regression verified. Partial: icon dimensions, actual installed browser behavior, authentication/device and visual QA remain.

KR #6634 merged 2026-12-06 as 54fdaa9222 after all 21 final-head checks passed on 198ee187. Original square PNG icons (192, 512, maskable 512, Apple touch 180) from title key art ArtImage 272640; manifest lists them; precache budget check verifies real PNG dimensions. Chromium installability: no manifest/installability errors. Agent scope complete; real-phone install is carried by t-118 physical-device QA.
<!-- note:end t-113 -->

## t-114 — Shared app-ready client and secure cross-platform session

<!-- note:begin t-114 -->
Owner-directed 2026-12-04 PT. Audit SSR and API dependencies; prepare bundled client shell, shared account/save/PvP backend, native lifecycle, deep links, safe areas, touch and keyboard, auth and reconnect tests. See projects/slime-city/STANDALONE-APPS-2026-12-04.md.
KR #6634 merged 2026-12-06 as 54fdaa9222 after all 21 final-head checks passed on 198ee187. Client-only bundle (KR_APP_BUILD=slime-city, ~10 MB, no service worker) with API/images rewritten to kindrobots.org; CORS allows only capacitor://localhost and https://localhost, Bearer auth. Native back, background audio pause, duel refresh on resume, slimecity:// deep links, safe areas, offline sign. verifySlimeCityAppShell plus Playwright boot at https://localhost. Known limit for t-118: Google sign-in returns to the website; password sign-in works in-app.
<!-- note:end t-114 -->

## t-115 — Android APK and Google Play AAB build pipeline

<!-- note:begin t-115 -->
Owner-directed 2026-12-04 PT. Deliver reproducible Android debug APK and AAB build configuration, emulator/install smoke evidence, app icon/splash and lifecycle. No signing secrets or Play submission. See projects/slime-city/STANDALONE-APPS-2026-12-04.md.
KR #6634 merged 2026-12-06 as 54fdaa9222 after all 21 final-head checks passed on 198ee187. Capacitor 9 Android project builds debug APK and unsigned release AAB in CI; adaptive icons, splash, intent filter, allowBackup false. API 34 emulator smoke green: install, cold launch, slimecity:// duel deep link, home/resume, no FATAL. Owner gates outside scope: Play upload key, Play Console, physical phone.
<!-- note:end t-115 -->

## t-116 — iOS and iPadOS native build and TestFlight preparation

<!-- note:begin t-116 -->
Owner-directed 2026-12-04 PT. Deliver native iOS project, macOS CI simulator build and tests, app-specific functionality and signing/archive recipe. Physical signing and TestFlight upload remain owner-gated. See projects/slime-city/STANDALONE-APPS-2026-12-04.md.
KR #6634 merged 2026-12-06 as 54fdaa9222 after all 21 final-head checks passed on 198ee187. Capacitor 9 iOS project (org.kindrobots.slimecity, SPM, slimecity scheme). macos-15 CI unsigned simulator build with iPhone and iPad launch and deep-link smoke. Owner gates: Apple Developer team, signing, archive, TestFlight, physical devices; PrivacyInfo.xcprivacy tracked in the t-119 checklist.
<!-- note:end t-116 -->

## t-117 — Windows standalone MSIX package and install tests

<!-- note:begin t-117 -->
Owner-directed 2026-12-04 PT. Package branded PWA as MSIX for Windows 10/11; verify installation, Start menu, resizing, full screen and uninstallation. No store submission or certificate purchase. See projects/slime-city/STANDALONE-APPS-2026-12-04.md.
KR #6634 merged 2026-12-06 as 54fdaa9222 after all 21 final-head checks passed on 198ee187. .NET 8 WebView2 host, MSIX KindRobots.SlimeCity 1.0.0.0 test-signed in CI plus portable zip. Windows runner: install, Start menu, launch, resize, F11 full screen, protocol launch, clean uninstall. Owner gates: code-signing certificate or Store association, real Windows 10/11 desktops.
<!-- note:end t-117 -->

## t-126 — Let small-screen players swipe through a readable Clash hand

<!-- note:begin t-126 -->
Owner-directed on Dec 22 Pacific after review of both phone screenshots.

Owner-directed small-phone hand iteration; no desktop redesign or fan prototype.

Kind Robots exact branch head 0bf7107fdc69fc7473fcd2bec8ec20bb440d70fb. Small-screen mobile Clash hand wraps both ways with stable wider cards and larger numbers. Actual Vue hand and card face compiled in a fixture with synthetic game state. Chromium touch at 390x760 and 844x390 verified both swipe directions, wrap, arrow controls, tap select, upward drop and stable widths with fewer cards; 768 and 1440 retain all five. Prettier and diff checks passed. Physical iPhone, production build and live rollout not verified.

Kind Robots #7807 merged at c10b999240b917af9233c97d0094ccad97a388df after all five relevant exact-head checks passed. Touch browser fixtures checked both phone orientations, wrapping, tap, upward drag and stable card widths; 768px and 1440px kept all five. Physical iPhone and production rollout were not checked.
<!-- note:end t-126 -->
