# weird-humboldt — task history archive

Full `note:` prose for completed weird-humboldt tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Build v1 encounter contract, seeded deck schema and 18 complete text cards

<!-- note:begin t-002 -->
Implement Conductor-only JSON Schema/validator with 2d6 options, success/fail prose, provenance tiers, flags and dependencies, archetype-specific reactivity, plus PRELUDE-STATE-CONTRACT.md opening/current lens and Clarity fields. and a text-only hand-playtest. Include voluntary opening_state, changeable current_state, Clarity and per-state authored alternative narration/choices, as specified in PRELUDE-STATE-CONTRACT.md. Keep one immutable canonical reality per seed and sober routes to key evidence. Use 18 different encounter seeds spanning six chapters, human-edit for comedic timing, retain fixed authored cast per card. No Kind Robots runtime changes or art generation in this task.
PR 6479 merged (d806353): card.schema.json, validator + seeded playtest, 18 text cards (3/chapter, 7 four-state), HAND-PLAYTEST.md, 5 tests. Provisional drafts; human comedic- timing edit still welcome.
<!-- note:end t-002 -->

## t-003 — Author and test all 120 complete encounter records, callbacks and chapter anchors

<!-- note:begin t-003 -->
Convert all 120 seeds to scene + >=2 choices + check/visible stakes + authored success/failure/complication text + persistent consequences. Include 6 chapter anchors, 10+ endings, 8 playable archetype reactions, no-dead-end proof and writing review for humor, cultural care and variety. Ensure choices also create human-scale civic future flags, recurring commitments and different ecological and economic costs per ECOTONE-CORE.md. No art jobs.
2026-10-22 PT: 18 more cards authored (78 -> 96 of 120), PR #6512 merged. 24 seeds remain (WH-0xx incl. 121); next batch 3-4 per chapter.
2026-10-22 PT: 18 more cards authored (96 -> 114 of 120); validator/tests now expect 114 (19 per chapter). 7 seeds remain: WH-020, WH-038, WH-059, WH-080, WH-100, WH-120, WH-121. WH-120 (county vote finale) needs ending-grammar design; then final count 121.
2026-10-23 PT: WH-121 The Latitude Argument authored (114 -> 120 incl. earlier batch; deck now 120). Only WH-120 (county vote finale, needs ending-grammar design) remains.
2026-10-23 PT: card authoring COMPLETE (121 cards, WH-120 merged #6527, validator + no- dead-end proof #6533). Remaining scope only: 6 guaranteed chapter anchor scenes (non- card; see JOURNEY-LOOP-CONTRACT.md; Wiyot/Tuluwat anchor excluded per EXCLUDED- CONTENT-2026-10-22.md), 10+ ending records per ECOTONE-ENDING-GRAMMAR.md, 8 archetype reactions, writing review.
2026-10-24 PT: 12 ending records (8 companion cores + 4 county futures) merged via #6557 with validate_endings + tests. Remaining scope: 8 archetype reactions, writing review (confirm anchors status in anchors/anchors.yaml).

Six guaranteed chapter anchors authored (WH-A1..A6, projects/weird-humboldt/anchors/anchors.yaml): ch1 local mystery, ch2-4 the three stay/follow crossroads (each with a no-roll stay and follow route setting crossroadsN_stayed/followed), ch5 companion payoff (honour/complicate/betray), ch6 county convergence. validate_anchors() in validate_weird_humboldt_cards.py enforces one per chapter, no flag gating, a no-roll option, authored failures, four lead reactions and callbacks set by effects, and rejects Wiyot/Tuluwat terms; 3 new tests. Remaining scope: 10+ ending records per ECOTONE-ENDING-GRAMMAR.md, 8 archetype reactions, writing review. No art, no Kind Robots runtime.

2026-10-24 PT: 12 ending records (8 companion cores + 4 county futures) merged in #6557
with validate_endings() and tests. Remaining scope: 8 archetype reactions and the
writing review.

2026-10-24 PT: 8 archetype records (reactions to all six anchors) merged via #6575 with validate_archetypes + tests. Remaining scope: writing review only.
2026-10-24 PT: agent writing review in WRITING-REVIEW-2026-10-24.md (structure, variety, repetition and exclusion scans clean). One open owner question: WH-121 (Mad River / Wiyot-language naming) vs EXCLUDED-CONTENT-2026-10-22.md; t-004 human creative review still applies.

2026-10-24 PT: Wiyot naming stripped from WH-121 (#6591). All scope delivered; whether
to remove WH-121 outright is Silas's call (WRITING-REVIEW-2026-10-24.md).
<!-- note:end t-003 -->

## t-004 — Creative review: optional mystery, stage rhythm, comedy-horror register and cast

<!-- note:begin t-004 -->
FOR SILAS: Review projects/weird-humboldt/DESIGN-BRIEF.md, PITCHES.md and SAMPLE-CARDS.md. Choose or revise the suggested optional mystery, six chapters, eight archetypes, Ecotone alternate futures, hidden mystery mechanism and PG-13 comic-horror tone. This is an explicit creative acceptance checkpoint requested before committing to art. TO APPROVE: respond with direction in chat or set approved_by_human: true and status: done. Art direction, generation and selection (t-006) remain blocked until this gate; text-only writing and research may continue.

APPROVED by Silas in session 2026-11-11 PT: "All of those are accepted, everything stays in, confirmed." Accepts the optional secret-origin mystery with mandatory future-shaping stakes, the six-chapter stage rhythm, the eight archetypes and four festival companions (Mara, Kit, Juniper, Cedar), the Ecotone alternate futures and 32-ending gallery, the hidden mystery mechanism, the PG-13 comedy-horror register, and the three adult Other Roads detours (cocaine, meth, MDMA) as built. The art gate itself was already opened 2026-10-19 (t-006); this closes the remaining creative checkpoint with no requested revisions.
<!-- note:end t-004 -->

## t-005 — Prototype deterministic reducer and isolated saveable text-only journey

<!-- note:begin t-005 -->
Once the story/encounter contract exists, prototype 2d6 rules, eligibility, unique seeded side-card draws between guaranteed companion beats, opening-mapped first guide, active companion, follow_history, meeting_order, flags, fair failures, evidence ledger and save versioning in tests without publishing a Play page. Reuse shared stateless card primitives but do not inherit Shifting Lands/Desks stores.
2026-11-03 PT reconciliation: delivered by later work, not by a dedicated t-005 PR. kind_robots utils/ecotone/engine.ts (deterministic seeded reducer, ECOTONE_SAVE_VERSION 4, follow/meeting history, flags, saves) with ~1900-line verifyEcotone.test.ts plus Ensemble/Hangouts/Continuity/Editorial/JuniperAgency suites cover the t-005 scope (t-029, t-048, t-050). Closed as stale-ready; no new code.
<!-- note:end t-005 -->

## t-006 — Develop art direction and queue project icon, card, hero and encounter art

<!-- note:begin t-006 -->
Silas opened the art gate in session on 2026-10-19 PT ("submit the art prompts"), so this no longer waits on t-004. Round 1 is art/ROUND-1.yaml: 24 house-lane (Arthemy) cells, ArtJobs 40841-40864 originally submitted, covering project icon/card/hero, Play title art, Mara/Kit/Juniper/Cedar (two seeds each), the six chapter regions, the prologue meadow, WH-006, WH-021, WH-061 and a card back. Next: --status, review keepers, export them to kind_robots public/ecotone/ (the /play/ecotone board overlays them on its drawn scenes) and projects/images/weird-humboldt-*.webp. Ending-signature art stays behind Keep/Modify/Reject prompt review. DONE 2026-10-19 PT: all 30 cells rendered (6 were rerolls, ArtJobs 40865-40870). 19 reviewed keepers (art/ROUND-1.yaml `keepers:`) are live in kind_robots#3870 under public/ecotone/, and project icon/card/hero are in projects/images/. The ch6 dragon is a provisional keeper.
<!-- note:end t-006 -->

## t-008 — Prove festival lenses and sober story parity

<!-- note:begin t-008 -->
Validate the user-directed festival state model, four authored views of the same encounter seed (not 480 separate cards), and lens-specific choices/checks; support current-state changes and recoverable Clarity, save/reload determinism and a fully meaningful sober route to every required clue and ending. Incorporate an independently motivated nymph guide across all four branches. Text-only, no art or deployment.

Added five adversarial player-style policies over matched seeded journeys, a parity/replay and consequence-diversity contract, and an evidence-based editorial review. Implementation branch worker/weird-humboldt-t008-playstyles-7f62c; pending Kind Robots CI.

Scoped adversarial playstyle slice merged as Kind Robots PR #4045, squash SHA 6d59826cbabae0fe564b20368af92781b20ab47f. All 13 latest-head CI workflows completed successfully, including Ecotone gameplay, TypeScript, formatting, and four contract shards. Simulated 1,260 journeys across five contrasting player styles and 252 matched groups; every group showed divergent decisions, saved consequences, and ending IDs. Human fun assessment is not claimed. The original t-008 umbrella still needs evidence for full clarity recovery, lens parity across authored scenes, and independently motivated Juniper guide development. Other non-sensitive playstyle follow-up: investigate caretaker, solo and coalition policies producing 21 distinct endings each versus investigator 44 and thrill 39.

Scoped adversarial playstyle addition merged as kind_robots PR #4045 (6d59826cbabae0fe564b20368af92781b20ab47f). All 13 CI workflows completed successfully on the final head, including gameplay, formatting, TypeScript and four contract shards. The deterministic 1260-campaign matrix and editorial review are shipped, but t-008 still requires the fuller authored lens and Clarity recovery acceptance; leave remaining task READY. New owner request for a distinct prioritized editorial triage follows separately.

Continued editorial investigation after merged PR #4045. Authored a ranked evidence-backed creative/gameplay triage in the Conductor project and queued four distinct reversible development tasks (t-057 through t-060), while reusing existing t-013, t-021, t-045 and art owners for overlapping scopes. Conductor PR branch worker/weird-humboldt-t008-triage-e7c19. t-008 still has separate broader festival-lens acceptance work after merge.

Owner-requested adversarial playstyle triage completed and merged in Conductor PR #6518, SHA f0b6b6a951acda66b93a17788cd415b9851c463d, after all six current-head PR workflows succeeded. The eight-item ranked triage is projects/weird-humboldt/PLAYSTYLE-TRIAGE-2026-10-22.md; four non-overlapping implementation tasks t-057 through t-060 are READY. Separate original t-008 authored lens/Clarity parity requirements remain; return it to READY rather than falsely marking the whole task done.

User explicitly superseded seven-visible-lenses design. Implemented a smaller scene-specific offer selector for GR-2, KN-2 and QW-2, changed optional moments to appear only at two believable follow-on scenes, and eliminated the global seven-drug UI. Retains seven internal perspectives, existing save/ending identifiers, authored checks/art and old simulation fixtures. Added bounded-choice regression contract and narrative offer policy document. Kind Robots branch worker/weird-humboldt-t008-contextual-offers-84c6b pending PR/CI.

User correction implemented and merged as Kind Robots PR #4063, squash SHA 8aa2afe0aa3e1d48c6653432dfa60df4449b1968. All 15 final-head workflows completed successfully, including Ecotone Gameplay, TypeScript, formatting, layout and the full contract suite. The seven chemical perspectives are internal content IDs only; the visible opening decisions now offer sober abstention plus one or two organic scene-specific offers. Follow-on chemistry UI exists only at two grounded beats and never displays the global seven-item picker. New UI regression tests guard this constraint. No production deployment, release or art job changes. Return the umbrella to READY for remaining Clarity recovery, authored lens parity, and Juniper agency scope; do not reinstate seven simultaneous visible opening choices.

Sober-route parity slice merged as kind_robots PR

Closed 2026-10-25 after verification on kind_robots main (0ac54c6):
verifyEcotoneClarityRecovery, verifyEcotoneSoberParity (7 endings, 172 cards),
verifyEcotoneSceneOffers and verifyEcotoneJuniperAgency all pass; with playstyle matrix
(#4045), contextual offers (#4063) and sober parity (#4184) every t-008 acceptance item
has a passing contract. Human fun assessment not claimed.
<!-- note:end t-008 -->

## t-009 — Write four companion intros with Hmong Kit and grounded Mara stories

<!-- note:begin t-009 -->
Text-only four-way first-encounter authoring based on COMPANIONS-AND-PROLOGUE.md, with Juniper and Kit confirmed, and Mara (sober tattoo artist) and Cedar (younger rural logger/grower-family child with practical skills and a conspiracy-radio habit) as working names. Four distinct adult motivations, 2-4 consequential choices each, optional companionship, sober evidence parity and re-encounter scenes. Draft four personal optimism arcs per COMPANION-OPTIMAL-PATHS.md, with Cedar's parents still together through his optimal storyline. For Mara, keep the fictional independent tattoo studio and its ethics, without any tribe-specific ancestry, grant scheme or coded designs. Cedar's earlier hippie/grower/dispensary backstory is withdrawn; he is a younger working rural local from Hispanic logger father and growing-community activist mother, fictionalized as a volunteer in Luna's ground support. Include historic green/yellow ribbon complexity, worker safety concerns and Julia Butterfly Hill/Luna (1997-99) as fixed documented history; an *invented* modern CB signal handles the paranormal plot. Kit is now HMONG AMERICAN with contemporary local Hmong community context. The previous Chinese-American genealogy and expulsion ancestors are cancelled. Keep the real 1885 Eureka Chinese expulsion and 1950s Chinese American return in their OWN sourced encounter (HAPI, Cal Poly Humboldt archives, Historical Society). Develop Kit's individual family/arts story without stereotypes or inventing Hmong ancestral ties to Chinese history. Cedar's father is HISPANIC; specific background and his side of timber/grower lineage TBD. Do not turn ethnic identity or historic victims into occult plots. No art or publishing.
Merged #6640: four companion intros + Mara correction (d4c787f89).
<!-- note:end t-009 -->

## t-010 — Validate companion and perception continuity across all routes

<!-- note:begin t-010 -->
Text-only check of 8 archetypes x four voluntary initial states, including declining all first companions, later reunions, and narrative skills Rizz/Burly/Wits/Local Lore/Psyche. Preserve independently motivated adult NPCs, one objective canonical anomaly, changing current_state and recoverable Clarity. Every required clue and hopeful ending remains available sober; no drug-required victory or cultural identity bonuses. Validate companion optimal path accessibility across all opening states and all eight archetypes, plus declined-then-reconnected invitations, per COMPANION-OPTIMAL-PATHS.md. Cedar's parents_together must be invariant in every future. Coordinate with t-008; do not duplicate its seeded lens tests.
2026-10-25 PT: verifyEcotoneCompanionContinuity.test.ts (441 campaigns: 7 shipped archetypes x 7 opening states x 3 events x decline/follow/accept) merged in kind_robots#4196, CI green. Every companion reachable from every opening state; declined invitations reconnect; no card separates Cedar's parents. Gap: design lists 8 archetypes, engine ships 7 (organizer unbuilt).
<!-- note:end t-010 -->

## t-011 — Design Ecotone civic-fate core, competing factions and future consequences

<!-- note:begin t-011 -->
Text-only design follow-up based on Silas's 2026-10-19 direction. Prototype the one-weekend convergence and decision/flag contract in ECOTONE-CORE.md; distinguish actual Humboldt governance and proposals from fictional predictions. Develop morally complex fictional corporate, grassroots, ecological and workers' factions; avoid tribe-specific fictional representation or consultation dependencies. Four opening states, all archetypes, 120 encounter seed IDs and characters remain. No art.

Authored six-chapter civic promise/flag contract and a fully branched chapter-three prototype in ECOTONE-CORE.md, including faction dissent, failure repairs and deterministic replay handoff. Implementation PR pending checks; design only.

MERGED silasfelinus/conductor#6659 at 87078ad: ECOTONE-CORE.md now contains the six-chapter civic promise matrix, four internally dissenting fictional factions, authored four-choice Eureka hearing, fail-forward repairs, dawn convergence and reducer/replay acceptance criteria. The PR's exact head feedb951 passed Worker PR CI (all 8 jobs, including full Python suite), Security Audit, and handoff checks. Shared cross-task finding: Ecotone master issue comment 6407801993. This closes text-only design t-011, not runtime integration, image coverage, ending reachability, or final game approval.
<!-- note:end t-011 -->

## t-012 — Design 56 modular outcome signatures and ten county motifs

<!-- note:begin t-012 -->
Expand ECOTONE-ENDINGS.md into validated authored 1-/10-/30-year variants: ecology, housing, livelihoods, local agency and reality stability with character-specific payoff. Ten older future scenarios are noncollectible backdrops. Define 56 distinct lead/opening/hope-or-dark IDs and outcome callbacks per ECOTONE-32-ENDINGS.md, not an ideological virtue meter. Integrate companion optimal arcs and earned callbacks per COMPANION-OPTIMAL-PATHS.md. Integrate with t-003 complete cards and t-008 perspective tests. No image pipeline or publication.
<!-- note:end t-012 -->

## t-013 — Test future-state branching, sober parity and no forced ideal outcome

<!-- note:begin t-013 -->
Text-only deterministic tests proving that all initial perception states and archetypes can shape a meaningful county fate without solving the secret transmitter mystery; no ethnicity- or substance-gated endings. Excluded cultural material must not return as story flags, scorecards or mechanics. Require no unreachable endings, no single faction always winning, and callback consequences from personal cards across the region. Also test that all four personal optimal outcomes are reachable by story play without a fixed opening perception, and that Cedar's parents remain together in all endings. No art or Play deployment.
12 text-only tests in tests/test_weird_humboldt_future_branching.py: sober parity, no identity gates, hopeful outcomes reachable, no dominant vote flag, Cedar parents intact.
<!-- note:end t-013 -->

## t-014 — Specify Ecotone single-surface board and responsive tab layout

<!-- note:begin t-014 -->
Apply VIEWPORT-ACHIEVEMENTS-CONTRACT.md, matching the modern Shifting Lands journey board and Shifting Desks layout primitives. Write text-only responsive layout plan, screen structure, tab/overlay definitions, inner scroll ownership, and testable viewport rules for 375x667, 390x844, 768x1024, 820x1180, 1024x768, 1440x900 and wide-short screens. Never allow document/body/game-page scrolling. Keep interactive choices and main illustrated card visible, no clipped controls, compact toolbar, no second huge masthead. No Kind Robots deploy or new artwork on this design task.
2026-11-15 PT intent audit (INTENT-AUDIT-2026-11-16.md): in review since 2026-10-22 with an expired claim (2026-10-22T025013Z-t014-layout), no completion record and no PR found. Released to ready. The spec scope in the title is unchanged.
2026-11-16 PT reconcile: the deliverable already exists. projects/weird- humboldt/ECOTONE-LAYOUT-SPEC.md (headed t-014, landed via Conductor #7208 under a mislabeled slime-city commit) covers the surface model with html/body never scrolling, screen structure, tab/dialog definitions, inner scroll ownership, a layout table for 320x568 through 1920x1080 incl. 375x667, 390x844, 768x1024, 820x1180, 1024x768, 1280x720 wide-short and 1440x900, and testable viewport rules V1-V10. Text-only; no deploy or art. t-015/t-016 implementation unblock on this dependency.
<!-- note:end t-014 -->

## t-015 — Build persistent 56-signature gallery and Kind Robots achievements

<!-- note:begin t-015 -->
Implement in Kind Robots when engine/endings contract is ready. Show Endings X/56 in compact game toolbar and a single-screen accessible tab/dialog, fourteen slots per lead and two per opening, 28 hopeful and 28 dark; unlocked 1/10/30-year epilogues and secret-safe silhouettes, with stable ECOTONE-ENDING-GRAMMAR.md IDs. Persist a separate versioned unlock ledger across refresh/new run, with deduplication and no spoiler leaks. Integrate three game achievements into the shared achievements catalog, not a bespoke rewards backend. Do not invent unlocks or art IDs. Keep gallery text/image fallbacks working and obey existing publishing/art gates.
2026-11-18 PT reconciliation: delivered under the current 84-ending canon, not the superseded 56. The Endings gallery shows X/84 with locked, spoiler-safe slots (aria- labels name no locked ending). The ledger kr.ecotone.endings.v1 persists across refresh and new runs, is deduplicated, and is sanitized against forged IDs. Each card opens a dossier (t-074). Achievements come from the shared catalog, not a bespoke backend: 18 weird-humboldt achievements (t-073, verifyEcotoneAchievements), awarded only from played steps. Browser proof: t-016 audit (kind_robots#5320).
<!-- note:end t-015 -->

## t-016 — Verify viewport-first layout and achievements through mounted browser tests

<!-- note:begin t-016 -->
Extend Kind Robots Cypress/browser verification to use real engine-reached saves covering all 56 endings and all seven opening lenses and every lead x opening pairing with both fates, across phone 320/375/390, tablet 768/820, short-landscape 1024/1280 and desktop 1440/1920 sizes. No document-level vertical/horizontal scroll on any main tab, choice/outcome or endings gallery screen; long text may scroll solely inside controlled bounded panels. Verify 56/56 unlock count and conditional callbacks, locked spoilers, persistent across new runs/localStorage reload, duplicate award prevention, keyboard/touch/focus, reduced motion, art failure fallback. Do not treat static CSS inspection or one screenshot as proof. Release still needs t-007 human gate.
2026-11-18 PT: utils/scripts/auditEcotoneViewports.browser.mjs (npm run audit:ecotone- viewports) drives the real /play/ecotone in Chromium at 320/375/390, 768/820, 1024x600, 1280x720, 1440 and 1920. Saves are engine-played (ecotoneBrowserFixtures.ts: all 84 endings earned by seeded play, a mid-run save, a finished run, 30 scrapbook pages). Checks: no document scroll on every tab, the welcome-back title, the beat screen, the end screen and the dossier; 84/84 unlock count; locked slots never name their ending; ledger persists across reload; keyboard focus ring on the tab bar; reduced motion plus blocked art leave no broken images. Result against a local production build: 266/266 checks passed. Award dedupe stays in verifyEcotoneAchievements. Release still sits behind t-007.
2026-11-19 PT: kind_robots#5320 merged (607724d). CI now runs all 27 Ecotone suites and checks the audit fixtures stay engine-reachable. The mounted audit is a local/deploy tool (npm run audit:ecotone-viewports); after the next Force Update, run it against https://kindrobots.org for live evidence.
<!-- note:end t-016 -->

## t-017 — Author four optimistic companion routes and personal epilogues

<!-- note:begin t-017 -->
Draft and validate four distinctive earned companion paths: Juniper/shared canopy, Kit/living return, Mara/lines that last, Cedar/two ribbons one home. Use guaranteeable intro, contradiction, commitment, repair and payoff anchors across regional chapters, with 2-4 real choices and outcomes. Opening perception and declining the first invite must never lock the optimal path; every route is available sober. Cedar's grower-family/logging-family parents are still together from the start and stay together regardless of player decisions; happiness is not a reunification trophy. Keep county future families separate from companion-optimal flags and avoid simplistic pro-tech/pro-hippie moral scores. Keep Mara's route grounded in her independent studio, choices and relationships, with no nation-specific backstory or imagery. Text only, no art or deployment.

Four companion routes authored as 20 chapter anchors and 60 choices with recoverable checked failures, late-follow catch-up, earned payoff flags and hopeful/scarred epilogues. Draft in COMPANION-CHAPTER-ANCHORS.md; structural tests in tests/test_ecotone_companion_chapter_anchors.py. Text only: reducer integration, seeded runtime reachability and artwork remain.

MERGED conductor#6673 (7c692939): four authored companion routes, 20 guaranteed chapter anchors, 60 choices, 8 personal epilogues, late-follow recovery and structural tests. All exact-head checks green; Python suite 3046 passed, 53 skipped. Text-only milestone complete. Reducer integration, seeded journey verification and rendered art remain agent work under separate Ecotone roadmap tasks; no human gate yet.
<!-- note:end t-017 -->

## t-018 — Verify optimal companion paths, parental continuity and hopeful tone

<!-- note:begin t-018 -->
Exercise four companion optimum paths across all seven festival starting states and eight archetypes in seeded full runs, including declining the initial introduction and later meeting. Proof must use naturally resolved decisions, real flags and authored failure/repair routes; no RNG-only anchor lockouts. Assert Cedar's parents are together in every canonical county ending and personal epilogue, never dependent on a check or intoxication. Every run's choices affect the future, including meaningful hopeful repair amid horror or dystopia. The 56 canonical Endings gallery slots are distinct from ten background county motifs and four companion journal threads. No art or public release.
2026-11-05 PT (game sprint): Adversarial playtest found that declining the guide an opening introduces locked that guide's ending for the run (0 of 840 declined runs could rejoin them), breaking COMPANION-OPTIMAL-PATHS rule 4. Fix: one declined-guide reunion after the last regular crossroads (save-safe digression slot, no route index change), reunion prose for all four companions, and the crossroads footer no longer claims three answers when only two are offered. verifyEcotoneOptimalPaths now plays only contextualOpeningChoices: hope per companion x lens on every seed offering the lens, careless vs careful play, declined-guide rejoin, reunion save/load, positive Cedar parents-together check. All 21 Ecotone tests, KrChoiceHand, playbook, vue-tsc and prettier pass. kind_robots PR opened by the coordinator from the scratchpad patch (base 02a1a83). Open findings: worst-value play still reaches hope 55-83% (balance belongs to t-007); other Ecotone batteries still drive the full lens catalog. Next: t-066 opening/route-preview text polish.
2026-11-04 PT: merged as kind_robots #4774 (squash 76ac875). Declined guides can now be rejoined (0/840 -> 840/840 reunions), and the board-faithful 14,336-run optimal-path battery pins hope reachability per companion x lens, parental continuity and finite meters. Balance bite stays with t-007; viewport checks with t-016.
<!-- note:end t-018 -->

## t-019 — Validate 56 fates through seven opening lenses and companion crossroads

<!-- note:begin t-019 -->
Define 56 stable lead.opening.fate IDs, 28 hopeful/28 dark. The original 4 states map to Mara/Kit/Juniper/Cedar; three new lenses each receive an authored first guide introduction without forcing one of the four. there is NO independent initial companion picker. Three guaranteed later first meetings of remaining main characters arrive in seeded variable order; at each, choose stay or leave previous guide to FOLLOW the newcomer. This yields 28 final companion x opening combinations with meaningful both hopeful and dark resolutions and saved route order. No substance-as-morality mechanics, no extra 10 collectible county motifs. Cedar's four optimistic storylines explicitly build ethical high-tech infrastructure with local ownership, jobs and forest care. See ECOTONE-32-ENDINGS.md. Design only, no art.

Draft PR 3889 needs integration and CI fixes; file writes blocked.

Partial implementation exists as draft kind_robots PR #3889. Before new work, inspect that PR and finish formatting, gameplay reachability, TypeScript and finale integration. No merge or public release yet.

Merged kind_robots PR #3889 after 15/15 CI workflows passed, including gameplay, TypeScript, formatting and full contract tests. Added nine quest cards, four follower-specific scenes, three staged substance-lens scenes, 36 authored ending signatures, multi-era bookends and earned callbacks. Quest prerequisites now flow through the single canonical Playbook deck. Original t-019 objective remains open: three additional adult opening lenses still need authored, playable introductions and reachability tests across all 56 core companion outcomes. No new art generation or public launch approval was granted.

Reviewer verification 2026-10-29: kind_robots main already ships seven opening lenses on
GR-2/KN-2/QW-2 (openingLensChoices.ts) and verifyEcotone.test.ts passes: auditEndingIds
deepEquals all 84 ENDING_IDS (4 companions + alone + ecotopia x 7 lenses x hope/dark)
with fully played deterministic witnesses; every lead has reachable hope and dark; save
round-trips. The 56 core companion x lens x fate fates are covered.
<!-- note:end t-019 -->

## t-020 — Author 8 core futures and 56 short ending signature paragraphs

<!-- note:begin t-020 -->
Author eight complete companion x fate core epilogue spines, each with a 1/10/30-year coda (24 core beats), plus 56 distinctly meaningful opening/final-companion/fate paragraph signatures and reviewed image prompt BRIEFS (24 new variants). Avoid copy/paste adjective swaps. Show companion motivations, habitat and jobs, background motifs and specific choices. Seven Cedar good paths center distinct ethical technoutopias; seven dark ones portray distinct extractive-tech failures. His parents remain together. No image generation or release until creative approval. Signature paragraphs must honor actual route histories; authors design unique images/prompts only for meaningful beats.
Audit 2026-11-03: 8 core spines (1/10/30-year) in endings/endings.yaml and 56 signatures (24 new cocaine/meth/mdma) in endings/signatures.yaml already authored and validated; added distinctness regression test (unique titles/art/alt text, max pairwise Jaccard <0.5). No art or release; awaits Silas creative review (t-004).
2026-11-18 PT reconciliation: authored and validated 2026-11-03. Its stated wait, creative review t-004, is done. The 56-signature target was superseded by the shipped 84-ending canon (6 leads x 7 lenses x hope/dark, utils/ecotone/content.ts ENDING_IDS). Every ending has a dossier title, signature and epilogue (verifyEcotoneEndingDossier). Closed for the playtest handoff; no art or publication implied.
<!-- note:end t-020 -->

## t-021 — Test all 56 earned signature endings and causal callbacks

<!-- note:begin t-021 -->
Seeded real choices/checks must reach both fates for each of seven openings x four final companions, via real stay/follow decisions after the correct initial companion and mandatory encounters with other main characters in varied order. Reproduce side draws, stat changes, save/reload and failure-repair paths. Assert exactly 56 IDs, 28 hope/28 dark, fourteen per lead and eight per opening. Prove reload/new-run unlock dedupe, locked-spoiler safety, epilogue recall, parents-together invariant, sober positive routes and shared global 56/56 achievement. Verify 2x2 payoff combinations from saved choice flags and no invented callbacks. Coordinate t-016 one-screen browser QA, and preserve art/publication gates.
2026-11-18 PT reconciliation: verifyEcotone.test.ts asserts all 84 endings have real fully played deterministic witnesses (8,400 seeded campaigns plus Wild Way runs). It also checks 42 hope/42 dark, 14 per lead, every lens can begin each route, save round- trip per seed, met-before-follow integrity, and callbacks only with their flag and scene (max 2). Parents-together invariant: verifyEcotoneCompanionContinuity/CompanionTime. Sober positive routes: verifyEcotoneSoberParity. Dedupe and achievements: verifyEcotoneAchievements. kind_robots#5320 makes CI run all 27 Ecotone suites; 19 previously ran in no workflow.
<!-- note:end t-021 -->

## t-022 — Build seeded random side-stories between stay/follow companion crossroads

<!-- note:begin t-022 -->
Prelude opens with mapped first companion, NOT a leader picker. Draw roughly 2-4 eligible individually authored Humboldt encounter cards between major character meetings, with real randomized choices, stats, clues and dice consequences. Encounter each of the three other main characters at guaranteed story crossroads in reproducibly shuffled order. Each gives an in-character stay/follow choice; prior companion leaves to continue their own work. Persist immutable opening_state, mutable current_state/clarity, active_lead, meeting_order, follow_history, seen card IDs, personal and civic flags. Earlier follower order changes later dialogue and epilogues; late follower swaps must offer deepening/catch-up opportunities. Same seed, saved choices and rolls reproduce the same run. Prove a full route to every final follower from all four opening lenses; human art/publishing gate still applies.
2026-11-04 PT cleanup pass: released an expired claim (no activity since the claim, no open PR found for it); back to ready.
2026-11-07 PT reconciliation: already implemented on kind_robots main before this cycle. utils/ecotone/engine.ts RunState carries openingState, meetingOrder, followHistory, newcomerOrder and restoreRun; seeded side encounters, stay/follow crossroads and guaranteed meeting order are exercised by verifyEcotoneCompanionContinuity (441 campaigns) and verifyEcotoneOptimalPaths (14336 board-faithful runs, 28 companion/lens pairs earn hope on all lenses). All 22 verifyEcotone*.test.ts scripts re-run on kind_robots main d9b2efa: exit 0. No new code needed; art/publish gate (t-004/t-007) unchanged.
<!-- note:end t-022 -->

## t-023 — Author four ideological Ecotone tensions without moralizing openings

<!-- note:begin t-023 -->
Text-first roadmap work per OPTIONAL-DETOURS.md. For each of the three voluntary adult opening lenses, author a full route to the county-fate convergence with its own first-companion introduction and seeded Stay/Follow junctions. Each of the 3 x 4 lead combinations can reach either fate, contributing 24 real new signature endings. Optional early story conclusions are allowed only by the actual player's choices, not assigned to a chemical. MDMA may be heartfelt, cocaine or meth paths can support ethical and hopeful futures. No demonization of meth users, class stereotypes, forced dosing, consumption guides, clinical claims or moral scores. Preserve 120 main cards; no art or public release.
2026-11-07 PT correction (t-071): the note above is misplaced text describing the three- lens opening journeys, which belong to t-024 (done). t-023's own scope is the four ideological Ecotone tensions without moralizing openings; this note is retained append- only and is not t-023's spec.
<!-- note:end t-023 -->

## t-024 — Author full cocaine, meth and MDMA opening-lens journeys

<!-- note:begin t-024 -->
2026-11-07 PT reconciliation: already implemented on kind_robots main before this cycle. utils/ecotone/content.ts carries cocaine/meth/mdma lenses; story.ts and the chapter/anchor scenes author lens lines and choices for them; projects/weird- humboldt/endings/signatures.yaml holds all 56 lead.lens.fate signatures incl. 24 for the three new lenses. Re-run on kind_robots main: verifyEcotoneOptimalPaths exit 0 (14336 runs; 28 companion/lens pairs earn hope on all 8 seeds), verifyEcotoneCompanionContinuity exit 0 (441 campaigns), verifyEcotone exit 0 (8400 campaigns; 84/84 ending slots observed). No new code needed; reachability QA continues in t-025; art/publish gate (t-004/t-007) unchanged.
<!-- note:end t-024 -->

## t-025 — Test new opening-lens reachability, callbacks and one-screen UI

<!-- note:begin t-025 -->
For each cocaine/meth/mdma opening, verify all four final companions and both hope/dark resolution paths using actual authored seeded choices and rolls. No drug is forced into an early terminal state. A mid-run chemical choice changes current_state but not immutable opening_state or signature ID. Across all 56 prove saved-route callback integrity, 2x2 pair-case reachability, no fabricated follow history, no false awards, correct 56/56 collection ledger and absence of spoilers. All epilogue panels remain one-screen on phone, tablet and desktop with only bounded inner scroll. Maintain art and publication human gates. Use IDEOLOGICAL-ECOTONES.md to write and check value conflicts: Autonomy/Solidarity, Continuity/Reinvention, Ecology/Engineering, Agency/Fate. Each companion crosses at least two tensions with room for opposing views; do not assign identity, ancestry, substance or chosen companion a mandatory political ideology. The four voluntary opening-state lenses foreground distinct questions, never force a stance or good/dark outcome. All all 56 lead x opening x final paths need a credible two-sided stakes scene and an earned hybrid choice or meaningful counterargument.
2026-11-18 PT reconciliation: verified against the shipped game. All seven lenses can open every route, and lens choice never forces a terminal state or ending (verifyEcotone, verifyEcotoneSceneOffers, SoberParity). The mid-run chemistry moment changes currentState, never openingState or the ending ID (verifyEcotoneClarityRecovery). Callbacks need their saved flag and scene; there are no fabricated follow histories, and every ID in the 84/84 ledger is witnessed (verifyEcotone). Value tensions are two-sided, with no mandatory ideology (verifyEcotonePlaystyles: 252/252 sampled groups differ in decisions, state and endings). One-screen epilogue/dossier panels at phone, tablet and desktop: t-016 audit, 266/266. Depended on t-027 only for optional new candidates, which now wait on Silas's curation; any kept card enters through the CI suites.
<!-- note:end t-025 -->

## t-026 — Specify modular finale assembly and 56 ending signatures

<!-- note:begin t-026 -->
Apply ECOTONE-ENDING-GRAMMAR.md. Keep 8 fully written final companion x hope/dark 1/10/30-year core spines, 56 distinct opening x final companion x fate signature paragraphs with art concept prompts, and a small verified selection of optional causal callbacks. The older 32 IDs remain stable; 24 new lens variants are added. Scope value-to-debt, conditional truth provenance and one-screen montage. Do not impose 56 triple epilogues or generate images without the human art gate.

Completed a 120-card Ecotone authored quest / finale iteration with companion- and substance-specific sidequests, 56 companion signatures, 1/10/30-year future bookends and causal callbacks. Repairing confirmed PR #3903 gameplay reachability and formatting regressions before merging; Silas authorized publishing iterative content on 2026-10-20 PT while keeping editorial review open.

Implemented and merged kind_robots PR #3903 (e5bc799792eff4511d32d6eed941c7d1ffdd61e5). Authored first manuscript of 120 canonical encounter seeds, distinct narrative lenses, companion signatures, 1/10/30-year modular futures, and earned callbacks. All 13 final GitHub checks passed. Further second-draft editorial uniqueness and migration checks are explicitly separate follow-up work. Silas approved iterative content release.
<!-- note:end t-026 -->

## t-027 — Generate and curate high-value middle encounters and art briefs

<!-- note:begin t-027 -->
Let an LLM generate diverse unexpected ethical/moral counterexamples, short encounter candidates and conclusion image prompt briefs outside gameplay. Convert to inspectable stable records with prerequisites, two to four consequences, verified choice provenance and Keep/Modify/Reject curation. Auto-dedupe, check political or chemical stereotypes and factual/historical boundaries. Select cards and image prompts by narrative leverage against editorial and computational debt, rather than quantity. Never publish generated prose or enqueue image generation without creative approval.
2026-11-09 PT: authored 8 offline candidates (projects/weird-humboldt/candidates/MIDDLE- CANDIDATES-2026-11-09.yaml, all curation pending, no art enqueued, nothing published) plus scripts/validate_weird_humboldt_candidates.py (dedupe, 2-4 consequences, exclusion/unsafe-content scan, provenance). Next: Silas Keep/Modify/Reject; then convert kept ones to cards.
2026-11-18 PT: Generation and validation are finished; what remains is Silas's curation call, which the task reserves to him. FOR SILAS: 8 optional middle-encounter candidates sit in projects/weird-humboldt/candidates/MIDDLE-CANDIDATES-2026-11-09.yaml (MC-001 'The Hearing Where Both Experts Were Right' through MC-008 'A Dam Nobody Wanted to Name'). Each is a short value-conflict scene with 2-4 consequences, already deduped and stereotype-scanned. Mark each Keep, Modify or Reject in its curation.decision. They are additions, not gaps: the shipped game already has ~180 authored cards and all 84 endings reachable, so playtest does not wait on this. RECOMMENDATION: let playtesters play first, then keep only the candidates that fill a pacing hole testers report. Kept ones become playtest_iteration tasks (convert to cards, run the CI suites). Unanswered by 2026-11-25 PT: adopt 'reject all for now, revisit after playtest feedback' under the default-recommendation rule.
2026-11-19 PT DECIDED by Silas in session: 'we are expecting all roadmaps before human testing are okayed. do it.' The written recommendation is adopted: none of the 8 candidates enters the build roadmap before human testing. MIDDLE- CANDIDATES-2026-11-09.yaml stays as source material; any candidate that playtest feedback calls for comes back as a playtest_iteration task.
2026-11-19 PT REVISED by Silas in session: 'Go ahead and build the 8 candidate encounters.' All eight are kept and built as playtest_iteration task t-077; curation decisions are recorded as keep (reviewer: Silas) in MIDDLE-CANDIDATES-2026-11-09.yaml.
<!-- note:end t-027 -->

## t-028 — Validate 2x2 ending callbacks and eight-core composition

<!-- note:begin t-028 -->
For selected genuinely interacting pairs of binary choices, prove all four actual earned flag combinations yield the matching line, prompt selection and alt text; no impossible or contradictory combinations. Each of 56 main ending IDs resolves exactly one eight-core future with its earned signature and at most two source-backed callbacks, with no extra unlocks for alternate images/paragraphs. Validate saved provenance, dynamic-length and one-screen visual layout, no ideology or substance morality gates, Cedar family invariant and 56/56 gallery completion. No art or public release approval.
2026-11-18 PT reconciliation: 2x2 earned-flag pairs are proven per region. verifyEcotoneCausalForest (seam/slug paired negotiations), CausalKinetic (sunk/upright x photo, all four outcomes from new games) and CausalQuiet (tracks/photo, all four earned results) cover them, each with saved-ID stability and forged-choice rejection. Every one of the 84 IDs resolves one future plus signature, with at most two source-backed callbacks (verifyEcotone audit). No ideology or substance gate: verifyEcotonePlaystyles and SoberParity. Cedar invariant: CompanionContinuity. One-screen layout: t-016 audit.
<!-- note:end t-028 -->

## t-029 — Ship the Ecotone Play front page and playable prologue slice

<!-- note:begin t-029 -->
Silas, 2026-10-19 PT: "get a front end, pointed to Play". kind_robots /play/ecotone in the Play (arcade) channel, labelled Work in progress: one-screen board with code-drawn redwood/fog scenes (painted art from t-006 overlays as it lands), the four voluntary festival lenses mapping to Mara/Kit/Juniper/Cedar, seeded 2d6 checks on the three sample cards (WH-006, WH-021, WH-061), five skills, Clarity, journal, the six-chapter county map and a locked Endings 0/56 gallery that grants nothing until real finales exist. Text from SAMPLE-CARDS.md and COMPANIONS-AND-PROLOGUE.md. Ensure frontend character copy says Hmong American for Kit and Hispanic father for Cedar; never repeat Kit's withdrawn 1885 ancestry or show retired 40848/40849 portraits. The full engine (t-005/t-022) and 120 cards (t-003) replace this slice later. DONE 2026-10-19 PT: kind_robots#3870 squash-merged (a7d7620), all 24 checks green, with art round 1 and the Kit/Cedar heritage updates. Playwright at 390x844, 768x1024 and 1440x900 showed 0 document overflow in every state, and the run survives a reload.
<!-- note:end t-029 -->

## t-030 — Derive validator PER_CHAPTER card counts from ENCOUNTER-SEEDS.md instead of hand-maintained constants

<!-- note:begin t-030 -->
Kaizen from WH-120 review (#6527): validate_weird_humboldt_cards.py and tests/test_weird_humboldt_cards.py hard-code deck sizes, so each new card needs three coordinated edits. Derive counts from the seeds file.

Scoped seed-catalog-driven deck counts and chapter-membership validation implemented on worker/weird-humboldt-t030-seed-counts-9f2c. Added tests for duplicate seeds, editorial-only references, wrong chapter and missing cards; awaiting PR CI before merging.

Merged conductor PR #6661 (78457fa78aab65a96a4498c173ac9201cbcd6567) after exact-head Worker PR CI run 40270863200, Security Audit run 40270863238 and handoff checks all completed successfully. Ecotone card totals and chapter membership now derive from ENCOUNTER-SEEDS.md; tests cover duplicate/missing premises and wrong chapters. No runtime deployment or ArtJobs.
<!-- note:end t-030 -->

## t-031 — Write cards for Silas's location atlas (marsh, Bayshore Mall, zoo, Fickle Hill, Ferndale, more)

<!-- note:begin t-031 -->
From LOCATIONS.md (Silas, 2026-10-19 PT). Draft text cards for the new places: - Arcata Marsh: ecology and engineering in one place. - Bayshore Mall "Anchor Stores": dark storefronts open onto the
  county futures.
- Sequoia Park Zoo "The Friends Who Aren't Here": Kit's troupe
  performs the lost animals; lens decides whether you see actors.
  Past animals never appear as current zoo residents.
- Fickle Hill, the Luffenholtz/Baker Beach detour (PG-13), a
  Heartwood-inspired SoHum card, and the Ferndale village and
  cemetery (invented dead only).
Do not add tribe-specific casino or Hupa history cards as substitutes for withdrawn content. Devil's Playground "Behind the Mall" is now located (Silas). Answer or carry forward the questions in LOCATIONS.md. Text only. 2026-10-19 PT: kind_robots#3871 (merged b5ab270) plays six of these as cards, with art round 2 (art/ROUND-2.yaml, ArtJobs 40875-40883): WH-122 Arcata Marsh, WH-123 Fickle Hill, legacy WH-121 (excluded, audit only), WH-124 the zoo tribute (actors only), WH-125 Bayshore Mall "Anchor Stores", and WH-126 Devil's Playground "Behind the Mall". The deck now draws two cards per chapter from these pools. Still to write: Luffenholtz/Baker Beach, Heartwood, the Ferndale village and cemetery. Tribe-specific locations and WH-121 are withdrawn from development. The zoo-tribute art was withdrawn as anthro; re-render it on the lane art/CHECKPOINT-BAKEOFF.yaml picks.

Authored and integrated four missing non-sensitive local atlas quests as Kind Robots PR #4020, with 12 meaningful choices, checked successes and failures, lasting flags and evidence, and no changes to the route indexing or prior save schema. Scenarios cover Baker Beach privacy and tide safety, a fictional SoHum consent-based arts clinic, a Ferndale shop's maker-credit dispute and an invented hillside cemetery future committee. Added deterministic adversarial seeded encounter and art-slot validation. Prepared 28 image-ready story and outcome briefs for the separately claimed t-042 art worker, without duplicate queue submissions or fabricated image IDs. No Wiyot/Tuluwat-dependent material, outreach or production deploy. Awaiting all PR CI gates before merge.

Kind Robots PR #4020 merged to main as ddd4bdace1a20fc6aed6e72bf3ccd3af7ee7d968, with all 13 workflows green. The existing Arcata Marsh, zoo, Fickle Hill, Bayshore and coastal/regional cards are joined by four previously uncovered atlas stories: Baker Beach, a fictional SoHum arts clinic, Victorian Ferndale's tailoring shop, and fictional Ferndale cemetery residents. Twelve new authored decisions include two checked options with actual success/failure each card, persistent flags and evidence, and a third meaningful solution. Gameplay suite completed 1764 broad seeded journeys plus 6000 added atlas choice continuations (2075 successful checks and 1925 failures), demonstrating real random draw availability, stable saves and art-slot coverage. A new 28-subject story/outcome art brief handoff is in Kind Robots docs/ecotone/ATLAS-ART-BRIEFS-PASS3.md; t-042 owns actual job enqueues and style export. Ledger has 948 DONE records but the current style art manifest is empty, so priority is verified image export and no duplicate regeneration. Respect the withdrawn Wiyot/Tuluwat subject scope and keep unrelated release gate intact. No production deploy.
<!-- note:end t-031 -->

## t-032 — Rebuild the opening: festival or Kinetic race, area then offer then companion, loner path, race conscription

<!-- note:begin t-032 -->
Silas, 2026-10-20 PT (notes_from_silas). In kind_robots /play/ecotone: the first choice is the event: a fictional cannabis festival (partner acro on the lawn leads to Kit, the drum circle in the woods to Juniper; offers sober, stoned or tripping) or the real Kinetic Grand Championship with a fictional afterparty (pit row leads to Cedar, the tattoo tent to Mara; offers sober, tipsy, or the party lenses still being written). Order is area, then the offer, then meet the companion or go alone. On the Kinetic route a racer is hurt at the afterparty and you are conscripted to ride the rest of the race with your companion, then the days that follow. Every beat offers at least two choices, each day opens with face-up "where to" cards, companions can be re-met in other capacities, the opening lens persists, and endings are the companion (or alone) x opening lens x hope/dark from end-of-journey stats. DONE 2026-10-20 PT: kind_robots#3872 squash-merged (f6e1b86), all 21 checks green. The Green Ribbon Fair and the Kinetic Grand Championship routes, Conscripted / The Bay Crossing / The Ferndale Finish, the fair's GR-4 and GR-5 spine beats, white-rabbit forks, the loner path and 70 endings with first-draft finales (bar 5 fair, 7 race; random play near 50/50). Playwright walked both routes to an ending at three widths with zero overflow. Design of record: OPENING-AND-ROUTES.md.
<!-- note:end t-032 -->

## t-033 — Playbook Manager: admin view of Ecotone beats as chained choices, with edits, comments and art requests

<!-- note:begin t-033 -->
Silas, 2026-10-20 PT (notes_from_silas). kind_robots /admin/playbook-manager with an Admin channel tab (requiredRole ADMIN): the playbook as chained choices with sub-choices; sort and filter by day, companion and lens variation; endings and story-spine beats highlighted against random encounters; edit text, comment, add choices, submit or flag images and request art for beats without it. Edits are a database overlay on the authored source, with an export so agents fold them into the code. Schema-affecting (additive tables). 2026-10-20 PT: implementation PR kind_robots#3875 (schema-affecting: additive PlaybookEdit and PlaybookNote tables), merging when CI is green. DONE 2026-10-20 PT: kind_robots#3875 squash-merged (51af450), all 30 checks green including the MariaDB migration replay. /admin/playbook-manager with an Admin tab: route chains, fork pools, crossroads, finale and the five ending storylines; filters by route, day, companion, lens variation and status; edit text, choices, variations and add choices; draft, live (applied in /play/ecotone via /api/playbook/ecotone/live) or revert; comments, image flags and submissions, art requests with job status; JSON export. Schema-affecting: additive PlaybookEdit and PlaybookNote, deployed by the normal Unraid migration step.
<!-- note:end t-033 -->

## t-034 — Finish the checkpoint bake-off and review art round 3 (zoo tribute re-render, seven new story beats)

<!-- note:begin t-034 -->
Art/CHECKPOINT-BAKEOFF.yaml review (2026-10-20 PT): Z-Image Turbo is the provisional Ecotone house lane for people and places, Krea 2 the alternate; Arthemy is retired for Ecotone. The art worker stalled about 01:16 UTC with ArtJob 40891 (flux2, Mara) stuck RUNNING, so Flux 2 and most tag-lane settings are still pending (ck-grove krea2/flux2 failed [frame-noun]; prose fixed and resubmitted as 41205/41206, 2026-10-20). When the queue moves: run --status on CHECKPOINT-BAKEOFF.yaml and ROUND-3.yaml, compare Flux 2 and the remaining settings, confirm or change the house lane, then review ROUND-3 (ArtJobs 40963-40970: the WH-124 zoo tribute with adult performers, GR-2, GR-4, GR-5, KN-2, KN-4, KN-5, KN-6), export keepers to kind_robots public/ecotone/<asset>.webp, add them to ECOTONE_ART and the cards' art fields, and PR it. If Silas prefers another lane, the Playbook Manager's art lanes (utils/playbook/artLanes.ts) should follow.
2026-11-02 PT: Bake-off decided: a SPLIT house lane. Z-Image Turbo for people, companions and story beats; Krea 2 for real-Humboldt places (it won all four settings); Arthemy retired for Ecotone. Details are in the CHECKPOINT-BAKEOFF.yaml header. Three ck-bigfoot renders are withdrawn as off-brief. 248895 (nude, youthful-reading figure) must be deleted, and that is Silas's action: the session's recycle call was blocked. No Mara render is canon. ROUND-3: GR-2 and KN-2 kept and wired as spine-card art in silasfelinus/kind_robots#4634. The other six are redone in ROUND-3B.yaml (auto_submit, Krea 2 + Z-Image, 12 cells): the zoo tribute now uses half-masks with faces showing; the banana slug is described as the real land slug; the wicker redwood is fully aflame. Next: curate ROUND-3B and ship the keepers.
2026-11-02 PT correction: Silas reviewed ArtImage 248895 and marked it mature. It is not to be deleted, just withdrawn from Ecotone; the 'must be deleted' line above is superseded. Rule added to docs/agents/roles/art-medic.md: an off-brief adult render gets isMature set and is withdrawn, with no deletion and no escalation.
2026-11-04: ROUND-3B curated. Krea 2 won all six redone plates (zoo tribute, GR-4, GR-5, KN-4, KN-5, KN-6; Z-Image rendered the slug as a banana or left the tree unlit). Shipped and wired in kind_robots#4739 with GR-2/KN-2 from #4634.
<!-- note:end t-034 -->

## t-035 — The Quiet Way: a third, solo opening (marsh, zoo, deer trail) and the Wild Way ecotopia endings

<!-- note:begin t-035 -->
Silas, 2026-10-20 PT (notes_from_silas). A third event at the opening: a contemplative day alone. The marsh leads to Juniper and the zoo to Kit (alternate routes to them), and a deer trail nobody knows goes straight onto the solo path. Animal-first choices are tagged across the route and the animal cards; finishing that route alone is the Wild Way: enough animal-first choices earns the ecological paradise, fewer the bittersweet hermit who never made a real choice. DONE 2026-10-20 PT: kind_robots#3877 squash-merged (dd34104), all 21 checks green. The Quiet Way: A Day to Yourself (marsh to Juniper, zoo to Kit, the deer trail straight to solo), The Bench by the Water (offer), the meeting only if the opening led to someone, The Elk Meadow and The Long Quiet. Animal-first choices are tagged on the route and the marsh, zoo-tribute and Bigfoot cards; finishing the route alone is the Wild Way: four or more is the ecological paradise, fewer the bittersweet Mad River hermit. 84 endings. A loner still meets a newcomer at the crossroads.
<!-- note:end t-035 -->

## t-036 — Playbook Manager for every story game: Shifting Lands, Shifting Desks, the Zuzu gamebook and Emperor of Dust follower and quest lines

<!-- note:begin t-036 -->
Silas, 2026-10-20 PT (notes_from_silas). Generalize /admin/playbook-manager to a game picker with adapters reading each game's authored source: Shifting Lands (lands, locations, deck pools, trials), Shifting Desks (departments, locations, encounters, window shifts, bosses), the Zuzu gamebook (chapters and scenes with explicit next pointers), and Emperor of Dust (days, audiences and options, quests, follower lines and flag-gated quest lines). Read, comment, flag and request art everywhere; text edits go live only where a game reads the overlay (Ecotone first). Emperor of Dust is read-only here, so it never collides with its own active tasks. DONE 2026-10-20 PT: kind_robots#3878 squash-merged (e278cf1), all 23 checks green. The game picker loads Ecotone, Emperor of Dust (50 days, 77 audiences, 77 quests, 20 follower lines, 20 flag-gated quest lines, 8 endings), Zuzu: Shifting Lands (15 location draws, 120 cards, 5 trials), Shifting Desks (draws, window shifts, bosses, 10 endings) and the Zuzu gamebook (377 scenes with explicit turns, no special case needed). Text edits stay Ecotone-only; notes and art requests work for every game, tagged to each game's project and preferred lane.
<!-- note:end t-036 -->

## t-037 — Playbook content layer: live text edits in Shifting Lands, Shifting Desks, the Zuzu gamebook and Emperor of Dust

<!-- note:begin t-037 -->
Step 1 of Silas's 2026-10-20 plan (notes_from_silas). Each game's single lookup (v6Card and trialForLand; encounterById and the boss in currentCard; scene(); questDef and dayDef) consults a live text overlay loaded from /api/playbook/<game>/live, so Save and go live in the Playbook Manager works for every game. Text only: titles, story text, choice labels and outcome text; ids, rolls, effects and structure stay authored, and seeded play is unchanged. Touches those games' lookup functions and stores in a few lines each (cross-project: zuzu-shifting- lands, shifting-desks, zuzu-gamebook, emperor-of-dust).
DONE 2026-10-20 PT: kind_robots#3880 squash-merged (06cc4fe), all checks green. Shifting Lands (v6Card, trialForLand), Shifting Desks (encounterById, windowApplicant, boss), the Zuzu gamebook (scene) and Emperor of Dust (questDef, dayDef with audiences) read a live text overlay loaded from /api/playbook/<game>/live, so Save and go live works in every game. Words only; ids, rolls, effects and links stay authored. verifyPlaybook proves the round trip for every editable beat in all four games. The image-first manager layout Silas asked for next follows in kind_robots#3881.
<!-- note:end t-037 -->

## t-038 — Ecotone play layout to the 2026-10-20 mockups

<!-- note:begin t-038 -->
Silas's mockups (design/2026-10-20/). The play view takes the mockup structure: - top bar: the mark, the day and event line, place and time, and Clarity
  and Endings pills;
- full-bleed scene art, with a left headline column (kind pill, serif
  title, subtitle, narration, and a companion block on encounters with
  the portrait on the right);
- a dialogue panel with a gold kicker, and a choices panel where each
  choice shows its roll and where it leads;
- a bottom nav on every width (Journey, Guides, Map, Journal, Endings). Navy, gold and cream throughout. Real stats and the real ending count replace the mockup's placeholder numbers.
DONE 2026-10-20 PT: kind_robots#3882 squash-merged (ce628a6), all 20 checks green. The play view follows the mockups: navy, gold and cream; top bar with the mark, day and event line, place and day, Nerve, Clarity and Endings pills; full-bleed scene with a left headline column (kind pill, serif title, subtitle, and on companion encounters the name, role and line with the portrait on the right); dialogue and choices panels (each choice shows its roll and where it leads); a Journey / Guides / Map / Journal / Endings bottom nav. Phones stack art, panel and choices in one scroll.
<!-- note:end t-038 -->

## t-039 — Ecotone art styles, the Shifting Desks way

<!-- note:begin t-039 -->
A player-selectable art style, like Shifting Desks. It is view-only, so runs and saves are unaffected, and the choice is remembered per browser. Styles: Painted (the current Z-Image house lane) and Storybook (the code-drawn scenes the mockups show). Each further style keeps its renders under /ecotone/styles/<id>/; any beat it hasn't drawn yet falls back to the base painting, then to the drawn scene. Which checkpoints become styles waits on Silas's bake-off review (t-034).
DONE 2026-10-20 PT: kind_robots#3882 squash-merged (ce628a6). utils/ecotone/artStyles.ts: Painted (default, the shipped paintings) and Storybook (the drawn scenes), picked from the palette button and remembered per browser; view-only, never in the run. A further style lists its renders under /ecotone/styles/<id>/ and falls back to Painted, then the drawn scene, per beat. Which checkpoints become styles is Silas's call after the bake-off review (t-034).
<!-- note:end t-039 -->

## t-040 — Playbook Studio: Story Atlas gallery and focused scene editor

<!-- note:begin t-040 -->
The Playbook Manager becomes the Playbook Studio of the 2026-10-20 mockups. - Story Atlas: a left rail (your stories with beat counts, a Collection
  of routes and sections, live story health with art requests), the
  STORY ATLAS headline with filter pills, and art cards with a numbered
  kind pill, a serif title, the place line, a status dot and an open
  arrow.
- Scene editor: a back link, a serif title, a breadcrumb, a gold-framed
  art card (scene and variant pills, a quoted line, art candidates,
  View art options), and the Edit Scene panel (draft pill, underlined
  Story / Choices / Variants / Art / Notes tabs, a summary footer and a
  gold Save draft button).
Chain view stays available from the Atlas. Every existing edit, note and art tool keeps working.
DONE 2026-10-20 PT: kind_robots#3883 squash-merged (29f1bef), all 21 checks green. The Playbook Manager is now the Playbook Studio (same /admin/playbook-manager route): navy, gold and cream; the Story Atlas (stories rail with beat counts, Collection of routes and sections, Refine filters, live story health with open art requests; art cards with numbered kind pill, serif title, place, status dot) and the scene editor (back link, title and breadcrumb, gold-framed art card with candidates and View art options, Edit Scene panel with draft pill, underlined Story / Choices / Variants / Art / Notes tabs, player choices with rolls, summary and gold Save draft / Save and go live). Chain view one tap away. The mockup's + New beat is left for Silas: adding beats needs engine routing.
<!-- note:end t-040 -->

## t-041 — Playbook Studio: + New beat

<!-- note:begin t-041 -->
Silas approved the mockup's "+ New beat" (2026-10-20). A new beat needs a home in the game's flow: the Studio creates it as an edit row (title, text, choices with roll, outcome text and effects) attached to a place the engine already deals from (a route day, a fork pool, or a choice's outcome), and the engine reads those rows like authored cards. Start with Ecotone, where cards and fork pools already carry live edits; other games follow their own content layer. Tests prove a new beat can be reached and finished in seeded play.
<!-- note:end t-041 -->

## t-042 — Ecotone art standard: art for every card, outcome and ending, in 2-4 styles

<!-- note:begin t-042 -->
House standard from Silas (2026-10-20): every story card, every choice outcome (success and failure) and every one of the 84 endings gets its own picture, about 240 pieces per style, in each of the 2-4 styles he picks from the checkpoint review (t-043). Engine and art-style work: outcome and ending art slots in the game, a ledger per style, and ArtJobs by lane. Blocked on Silas's checkpoint picks.
Picked 2026-10-20 PT: Z-Image Turbo, Krea 2, Arthemy and Nova Comic XL, each a style with its own generation lane (kind_robots#3893 merged, b4740fb). Silas authorized all unique art generations for quests and consequences: 27 cards, 126 outcomes and 84 endings, about 237 per lane and about 950 renders, briefed per picture in art/ART-STANDARD.yaml.
2026-11-01 PT claim-staleness assessment (Silas: stale claims are more likely finished- but-unrecorded than abandoned): art slots for every card/outcome/ending (kind_robots#3896), art-standard review tab with 948 renders (#3900), 848 rendered pictures plugged in (#4028), literal prompts for the remaining beats (#4310). Claim never closed.
<!-- note:end t-042 -->

## t-043 — Temporary checkpoint review page with generation times

<!-- note:begin t-043 -->
Silas asked where to see the example generations; there was none. /admin/art-review (kind_robots) shows every Ecotone art ledger (the bake-off's 8 subjects x 8 lanes and rounds 1-3) side by side with live status, render time (claim to image saved) and queue wait, per-lane median, fastest and slowest, a lightbox with prompt and settings, and a shortlist per lane for picking the 2-4 styles. Temporary: retire it once the styles are picked.
DONE 2026-10-20 PT: kind_robots#3886 squash-merged (2825122), all 25 checks green. /admin/art-review (Admin > Checkpoint Review, admin only) shows the bake-off's 8 subjects x 8 lanes and rounds 1-3 side by side with live status, render time (relay claim to image saved, so it includes model load and upload) and queue wait; per-lane median, fastest and slowest; a lightbox with prompt and settings; and a per-lane shortlist. Retire the page (and its admin tab) once Silas picks the styles for t-042.
<!-- note:end t-043 -->

## t-044 — Kinetic race: the real course (road, dunes, water), recurring sculptures, a fun sinking

<!-- note:begin t-044 -->
Silas (2026-10-20): the race sections match the actual event, over road, over dunes and across water; failing the water roll is a fun story (the float sinks, the crew bonds); and the race has its own returning sculptures: a rainbow shrimp, a dragon, a shark, and the Snerfmobile (sea otters). kind_robots#3895: the party moves to the night before; you're conscripted at the noon whistle on the Plaza, then Dead Man's Drop on the Manila dunes (KN-7), the Humboldt Bay water entry, Melvin's Mile on Table Bluff (KN-8), and Crab Park up the Eel River to Ferndale. Every failed bay crossing sinks the slug with goodwill and a slug_sank flag that later cards remember, per guide.
2026-11-01 PT claim-staleness assessment (Silas: stale claims are more likely finished- but-unrecorded than abandoned): real-course kinetic race with recurring sculptures and the slug-sinking flag merged in kind_robots#3895; bay-rescue consequences in #4241. Claim never closed.
<!-- note:end t-044 -->

## t-045 — Ecotone: optional time with every companion, and a chosen-family (polycule) utopia ending

<!-- note:begin t-045 -->
Silas (2026-10-20): the companions shouldn't be single-lead only; give optional routes to spend time with everyone, and an endpoint where the weekend ends with more than one of them, "the polyamorist utopia". Not a romance sim: frame it as found family and open-hearted connection, romance optional and PG-13, no jealousy mechanic punishing the player. Design sketch: (1) companion hangout beats a run can take with any companion already met, not only the active lead (a bond count per companion instead of one activeLead); (2) the crossroads gains "bring them along" beside follow/stay, so the party can grow; (3) ending lines for finishing together: Silas's count is four new branches (e.g. one per group shape, or the four three-companion groups plus all four); settle which before writing. Each new ending line is 7 lenses x 2 fates = 14 endings, and under the art standard (t-042) 14 pictures x 4 styles. Keep existing saves and the single-lead endings intact; seeded-replay tests cover reaching each new line.

First reviewed implementation slice: a shared optional potluck encounter now names only actually met companions, with four distinct voices and a callback for the Kinetic Bay sinking. Original choices, IDs, saved games, and art keys remain stable. Full group-travel/collectible-ending scope remains pending and will be returned to ready after the merged slice.

First scoped optional ensemble-scene slice merged as silasfelinus/kind_robots#4007 (eb8c435428c81077e66987a053fe2de1144b8250). All 13 GitHub Actions workflows on PR head completed successfully, including Ecotone Gameplay Contract, TypeScript, Contract Tests and formatting. FR-ASSEMBLY-01 renders two actually-met guides' unique voices and remembers the slug_sank setback; existing saves, endings, story branches and art IDs are unchanged. Larger t-045 work remains ready: optional bonding/hangouts, bring-them-along party state, multi-companion finale lines, and matching art.

Implemented the first playable two-guide companion slice in Kind Robots: the real mid-journey crossroads has a third consensual invite choice, a validated optional co-traveler saved field preserving version-4 saves, a non-stacking single-assist skill rule, current co-traveler reactions, eligibility for each co-guide's own quests, and a bespoke future passage for each of six pairs across hopeful/dark county outcomes. The existing 56 collectible signature IDs and illustrations remain unchanged; full optional hangouts, larger traveling groups, new collectible group futures and artwork remain to develop. Added seeded replay and legacy-save tests. No cultural-review-held text or images changed, no art submitted, and no public deployment authorized. Merge only after fully green CI.

Merged Kind Robots PR #4014 as 4203595d66d959e54a3ad7c825e706ca958cd558 after all 15 PR workflows completed with success, including TypeScript, Ecotone gameplay and all four contract shards. The playable crossroads can now invite a new guide to travel with the existing lead. Optional validated co-travelers survive version-4 save/restore, inherited solo saves remain valid, guides help without stacking, their relevant quests remain eligible and formerly met guides do not materialize as present companions. Six uniquely written two-guide pairs each have hopeful and dark final passages in the play UI, while the 56 old collectible endings stay intact. Deterministic seeded tests cover all pairs and legacy saves. Return t-045 to ready, not done: still need optional bond-building hangouts, third/fourth party-member opportunities, collectible joint signatures and art in four styles coordinated with t-042. No Wiyot/Tuluwat-review-held work, new ArtJobs, or deployment.

Second playable t-045 slice prepared: four bespoke opt-in personal interludes after a consensual two-guide invitation, each with three choices, meaningful checked success/failure, partner perspective, unique art asset slots, and 16 distinct earned ending callbacks. The scene is inserted after crossroads via state transition, without changing authored route indices or old version-4 saves. The new authored cards are excluded from random white-rabbit forks and no image generation is submitted while t-042 owns art. Added deterministic game/saving/asset-slot tests and editorial document. Held Wiyot/Tuluwat content and deployment unchanged. Merge only after all CI checks succeed.

Second playable t-045 slice merged as Kind Robots PR #4017 c261f353a3a68c1694c176b0f80a65bcbffe0d42. All 15 CI workflows completed successfully, including the Ecotone gameplay contract, TypeScript, formatting and four contract shards plus verifiers. New companionHangouts.ts provides four different opt-in scenes with three meaningful decisions apiece after an explicit two-guide invitation. Separately authored successful and failed rolls leave distinct flags, and all 16 choices/results get earned finale callbacks; card and outcome art keys are planned but no ArtJobs have been generated. New private cards cannot enter random forks. Route arrays and version-4 saved games remain stable. Seeded tests cover 12 party permutations times 120 seeds, choices, successes, failures, art slots, mid-scene restore, and declined invitations. t-045 remains ready for true bond progression, additional guide reunion routes, three/four-person parties, dedicated group ending unlocks and their four-style art. No Wiyot/Tuluwat held contents or public deployment were touched.

Third t-045 slice merged as kind_robots#4740 (c56e897): hopeful/dark shared futures for
all four three-guide crews and the full four-guide crew, with a distinctness test; all
CI green. Still pending: bond progression, hangouts for later invitees, four-style art
(t-042).

Fourth t-045 slice merged as kind_robots#4741 (bd8889c): test locks in that a third
invited guide gets a hangout; derived companionBondCounts(flags) helper (no save
change). All CI green. Still pending: UI use of bond counts, bring-along beyond
crossroads, four-style art (t-042).

Fifth t-045 slice merged as kind_robots#4742 (52e6d06): Guides-tab cards show per-guide
shared-memory count from companionBondCounts (derived, no save change). All 12 checks
green. Still pending: bring-along beyond crossroads, four-style art (t-042). Local
prettier differs from CI; trust CI Changed-file Prettier.

Sixth t-045 slice merged as kind_robots#4743 (e4be07c): after the invitee's hangout, the
already-traveling guide gets their own scene once per run; all CI green. Still pending:
bring-along beyond crossroads, four-style art (t-042).

2026-11-04 PT seventh slice merged as kind_robots#4744 (f7d5a6a): derived bond tier
wording (New friend / Close friend / Chosen family) on Guides cards; 13 checks green.
Still pending: bring-along beyond crossroads, four-style art (t-042).

2026-11-04 PT seventh slice merged as kind_robots#4744 (f7d5a6a): derived bond tier
wording (New friend / Close friend / Chosen family) on Guides cards; 13 checks green.
Still pending: bring-along beyond crossroads, four-style art (t-042).

Eighth t-045 slice merged as kind_robots#4750 (6c1c0e5): chosen-family finale coda when
two or more guides reach Close friend; derived from flags, no save change; all 13 checks
green. Still pending: bring-along beyond crossroads, four-style art (t-042).

2026-11-04 PT: no slice shipped. Remaining gameplay item (bring-along beyond crossroads)
contradicts verifyEcotoneHangouts.test.ts, which deliberately asserts 'follow' does not
invent a group scene; needs a design call before more code. Art is t-042.

2026-11-04 PT: Prepared t-045 slice "free hours + The Long Table" (patch vs 153abdeb, PR
pending). Every guide the player has met now offers one optional, dice-free free-hour
scene per run (Mara grapefruit line / Kit streetlight juggling / Juniper redwood vigil /
Cedar tailgate supper with his still-married folks' leftovers): two warm options each
(one +1 nerve) plus a no-cost "not tonight". The scenes come one per evening, with any
remaining ones just before the finale, through the mystery/#4774 digression slot, so
ROUTES indices and v4 saves are unchanged. A derived chosen-family ending, "The Long
Table" (found family, consensual and non-explicit, no ranking), appears above the normal
ending when the player spent free hours with 3+ guides and the county is hopeful. Free
hours now count toward bonds, so the #4750 coda is reachable in play. The new
verifyEcotoneCompanionTime covers 1,512 seeded runs: each free hour is reachable, mid-
scene restore works, decline is a no-op, the ending is reached on all routes by warm
play and never by careless play, dark stays reachable, meters are finite. All Ecotone
tests, KrChoiceHand and playbook pass (84/84 audit slots). Still pending: deciding
whether The Long Table gets a ledger/gallery slot, its four-style art (t-042), and
bring-along beyond crossroads (still blocked on the design call).  Merged as kind_robots
#4814; back to ready for the remaining scope.

2026-11-17 PT: no code slice; every remaining t-045 item needs a design call. QUESTION
FOR SILAS: (1) Should The Long Table chosen-family ending get its own collectible
ledger/gallery slot (new ending ID; touches save/ledger counts, and t-042-style art in 4
styles), or stay a derived coda above the normal ending? (2) 'Bring-along beyond
crossroads': today 'follow' resets the travel party, and verifyEcotoneHangouts.test.ts
asserts that following does not create a group scene. Should following a newcomer keep
the current crew, or offer a later chance to re-invite a guide you left behind? Party
growth via 'together' at each crossroads already works (3- and 4-guide crews have
futures). Answer either one and t-045 returns to ready.

2026-11-17 PT gate-triage re-check: both open questions (Long Table ledger slot; bring-
along beyond crossroads) are creative design calls asked today, not yet answered; no
CONTROL.md/notes_from_silas entry answers them, and all remaining code depends on them
(art is t-042). gate_reason: creative-approval. RECOMMENDATION (adopt under the
2026-09-30 default-recommendation rule if unanswered by 2026-11-24 PT): (1) keep The
Long Table as a derived coda, no new ledger ID, so save/ledger counts and t-042 art
scope stay unchanged; (2) keep 'follow' resetting the party (existing test stays
authoritative) since 'together' already grows crews to 3-4; then close t-045's gameplay
scope as done and leave art to t-042.

2026-11-17 PT gate-triage (APPROVED_PARKED): approved_by_human already covers the
sketch, and its item (3) is not finished: each group ending line was specified as 7
lenses x 2 fates = 14 endings, but the five group crews (four three-guide + all four)
only have hopeful/dark futures. Returned to ready. NEXT AGENT STEP: give each of the five
group futures lens-aware variants (opening lens x hopeful/dark), derived at render time
with no save or ledger-ID change, plus a seeded test that every crew x lens x fate text is
distinct and reachable; leave art slots planned only (t-042). The two extra questions
above stay open with the recommendation and are not blockers for this step.

Ninth t-045 slice merged as kind_robots#5284 (c0ef5d4): lens-aware crew futures, 5 crews
x 7 lenses x 2 fates = 70 distinct texts derived from openingState (no save/ending-
ID/art-slot change; pairs unchanged); seeded distinctness test; all 14 checks green.
Still pending: the two open design questions (recommendation adopts 2026-11-24 PT) and
four-style art (t-042).

2026-11-17 PT routine: parked at needs-human. Item (3) is now complete (#5284: 5 crews x
7 lenses x 2 fates). The only remaining gameplay scope is the two open design questions
above (Long Table ledger slot; bring-along beyond crossroads); art belongs to t-042. FOR
SILAS: answer either question to return t-045 to ready. Recommendation stands and is
adopted by gate-triage 2026-11-24 PT if unanswered: keep The Long Table as a derived
coda, keep 'follow' resetting the party, then close t-045 done.

2026-11-17 PT gate-triage (APPROVED_PARKED, third pass): the approved sketch is fully
delivered. (1) Hangouts with every met guide plus bond counts and tiers:
#4017/#4741-#4744/#4814. (2) 'together' at the crossroads grows the crew to 3-4 guides:
#4014/#4740. (3) Group ending lines: 5 crews x 7 lenses x 2 fates in #5284, plus the
Long Table coda. Existing saves and endings stay intact, with seeded tests. Closed as
done to end the ready/needs-human loop. The two later questions (a Long Table ledger
slot; bring-along beyond the crossroads) go beyond the approved scope, so they moved to
their own gated task, t-075, which keeps the recommendation and the 2026-11-24 PT
adoption date. Art stays with t-042.
<!-- note:end t-045 -->

## t-046 — Second draft I: make high-leverage regional decisions genuinely distinct

<!-- note:begin t-046 -->
Silas (2026-10-20 PT): publish/review/iterate, 80% improve and test vs 20% targeted new prose. Audit 120 authored encounters for mechanical sameness. Replace the invest-or-help boilerplate at 10+ pivotal cards across the six regions with third/fourth specific alternatives, authored outcomes, surprising failures, persistent distinct flags and earned callbacks. Preserve the 2d6/save/art-slot schema, no mandatory moral/substance verdict, 2-4 choices, history/cultural gates, and add deterministic tests for uniqueness and reachability.

Scoped user-approved second-draft implementation adds 13 region-spanning bespoke third alternatives, six complete seven-lens narrated encounters, six uniquely earned future callbacks and conditional ballot/journey memory. Kind Robots PR forthcoming; retain active editing/review loop and no historical/tribal publication waiver.

Merged kind_robots PR #3908 as 8932bb0659c103e1f14c9a7b31eaf5578ede8520. Added 13 bespoke third choices across all six regional chapters, six seven-lens passages (42 path-specific asides), six earned future callbacks and conditional county ballot acknowledgments. All 13 current head workflows passed including Ecotone gameplay, TypeScript, Prettier, and full contract shards. Editorial examples are distinct wry narrative, not imitation of named authors.
<!-- note:end t-046 -->

## t-047 — Second draft II: companion continuity and chosen-family optional scenes

<!-- note:begin t-047 -->
Audit every lead/lens encounter and stay/follow relationship for contradictions; create bespoke recurring callbacks, optional scenes with former companions, and earned found-family outcomes without forcing romance or implying unseen meetings. Coordinate with t-045 chosen-family design and preserve the existing 56 primary companion signatures and 84 overall solo/Wild Way gallery slots.

Implemented four individually gated former-guide meetings and an optional two-meet community potluck, with consequential choices, seven-lens potluck narration, six earned future callbacks, and seeded-eligibility regression tests. This independent portion intentionally does not overwrite the separate pending t-045 chosen-family design from Conductor PR #6394. Kind Robots PR forthcoming.

Kind Robots PR #3910 merged at fa8ebb9d83cda4545b3b652683cb4cc27273385d. The four former-guide encounters plus optional multi-meeting potluck, six earned callbacks, and eligibility/reachability tests shipped. The final PR head passed all 13 required checks, including full contract tests, Ecotone gameplay, TypeScript, and changed-file Prettier. Branch janitor subsequently passed. The separately approved Conductor #6394 art and chosen-family plan is merged; future full seed coverage and save migration remain t-048 and editorial redline is t-049.
<!-- note:end t-047 -->

## t-048 — Second draft III: thousands of seeded journeys and save compatibility

<!-- note:begin t-048 -->
Simulate seeded campaigns across openings, routes, archetypes and switches to prove all reachable endings, safe choice offers, coherent flags, no duplicate cards, no phantom callbacks, replay variety and 45-75 minute pacing. Explicitly protect legacy WH-004/WH-037/WH-058 save IDs as LX variant cards replaced these bonus identifiers. Add regression coverage for recoverable failures, gallery counts and art-outcome identity.

Seeded QA implementation: 8400 additional deterministic playthroughs with card/result art, callbacks, continuity and save roundtrips; title-confirmed migration of older WH-004/037/058 chemical quest references. Audit found that Quiet Way has only three opening lenses while the 84-slot ending gallery includes seven, making four Wild Way lens pairs unreachable. Review PR, preserve release gates, and file a dedicated seven-lens opening fix.

Stage 3 automation complete: merged kind_robots #3932 as ddab6cc and #3939 as 351264e2bbfd83a8e24a4004503f60878ca770d5, each after full passing CI (13 and 15 workflows). The final 8400-run report witnessed all 84/84 ending slots, 564 distinct card/outcome art keys, 17408 failed checks and 1048 earned callbacks. All three routes now offer every voluntary opening lens with authored outcomes; save IDs remain stable and legacy WH-004/037/058 chemical quest references migrate only when log titles prove the old identity. Issue kind_robots #3933 fixed by the merged PR. Human 45-75-minute pacing is NOT validated by automated click counts; carry that as a manual editorial/playtest follow-up during t-049.
<!-- note:end t-048 -->

## t-049 — Second draft IV: prose, history, culture and quality redline

<!-- note:begin t-049 -->
Run chapter-by-chapter editorial review for humor, character agency, distinct mood, source provenance, sober parity, diverse lived-in identities and real-world historical care. Human consultation is required before Tuluwat/Wiyot historical player-facing text ships; do not randomize atrocity or frame history as occult explanation. Leave final publication and creative acceptance gates intact.

First editorial batch underway: twelve rewritten encounters across six regional chapters. Reconciled playable JSON with editorial chapter Markdown, added manuscript synchronization tests and a provenance-conscious redline checklist. Keep 108 other canonical cards and deeper cultural/historical review as remaining scope. No new published Indigenous historical text, production deployment or ArtJobs were included.

Editorial batch one merged on Kind Robots PR #3941 as 01bd03dd299010429f6c7201f5f4d1463ae477bf after all 13 workflows passed. Sharpened WH-001/002, 023/025, 041/044, 063/064, 081/082, 102/103 across all six regional chapters, synchronized six editable reading-kit documents with playable narrative data, and added regression checks for synchronization. Keep t-049 READY for the remaining 108 scene reviews, cultural provenance checks, chemical-path voice consistency and real 45-75-minute human-paced playtesting. Wiyot/Tuluwat player-facing history still requires living-community consultation before publication. Learning (moved from a learning: field, which the processor only accepts on done or blocked events): Prefer a small verified sample from each region and keep the playable manuscript and art-informed editorial copies synchronized. Dry comedy works best after believable details and consequences, not purple prose.

Second focused prose review adds 18 newly redlined regional encounters across six chapters (now 30 of 120 reviewed in this stage), synchronized all six chapter reading kits, and authored 42 distinct lens observations across six representative encounters. Code review and test suite are under way; 90 remaining scenes plus history/provenance and human 45-75 minute playtest gates stay open. No Wiyot/Tuluwat historical prose, image jobs or external publication changed.

PR #3943 merged after all 13 checks green as 65b2df85c831d25a5e4aa76b51969fb375d79d17. Second editorial batch completed 18 additional scenes, 42 new lens asides and storybook parity. Leave 90 canonical scenes plus human playtesting and consultation review open for subsequent sessions. Return t-049 to ready for continued work.

Third editor pass includes 18 more fictional encounters (48/120 cumulative) and 42 new lens-specific asides (84 new asides across rounds two and three). All six editable chapter manuscripts updated, gameplay parity contract extended to 48 selected cards and 12 seven-lens collections. Awaiting CI/review before merge. Cultural consultation, 72 other scene passes and human 45-75-minute gameplay pacing remain open.

Third editorial batch merged to Kind Robots main on PR #3949 as 33b9e928b99389e978cfd969e87c1763588998c6 after all 13 exact-head workflows passed, including seeded Ecotone gameplay, TypeScript, changed-file Prettier and the full contract suite. Added 18 more distinct regional scene revisions (48/120 cumulative), 42 more unique seven-path narrator asides (84 total in rounds 2-3), synchronized six playable/editorial chapter manuscripts and expanded contract tests. Return t-049 to ready for 72 remaining canonical scene line edits, provenance/consultation and measured human 45-75-minute playtesting. Indigenous historical release gates remain intact, with no new art jobs or external deployment.

Editorial completion PR prepared: 63 remaining regional scenes reviewed and revised, all six canonical chapter reading kits synchronized, nine original encounter cards audited and targeted, and test parity expanded to all 111 regional scripts. Full 120/120 encounter editorial coverage; separate historical consultation, subjective creative acceptance, and human 45–75-minute playtesting remain gated.

Editorial completion merged to kind_robots main in PR #3952 at a9cdf8cc1c09e41c9bbba159a6d82b0b1848637b. All 13 exact-head GitHub workflow checks completed successfully including Ecotone gameplay, TypeScript, Changed-file Prettier and the four Contract Tests shards. Finished 63 previously unreviewed regional encounter revisions across all six chapters, synchronized 111 of 111 playable regional scripts with their six chapter reading kits, and audited all nine legacy original encounters for 120/120 editorial coverage. Added full manuscript parity checks and seven-lens Moonstone picnic continuity. This closes the manuscript redline task only; genuine timed human playtesting, Wiyot/Tuluwat community consultation, art matching, subjective creative approval and any public release remain unapproved and tracked by the separate acceptance/creative gate tasks (t-004 and t-007). No ArtJobs or deploys.
<!-- note:end t-049 -->

## t-050 — Third pass: adversarial playthroughs, meaningful setbacks and art-brief completeness

<!-- note:begin t-050 -->
Silas-directed 2026-10-20 PT: simulate many full seeded Ecotone journeys across events, archetypes, lenses, companions, successes and failures. Add permanent quality regressions for dead ends, inert or indistinguishable options, meaningful interesting failed rolls and earned lasting consequences. Audit concept art briefs for every playable event, alternative and result; enforce unique provenance-bearing slot keys and flag weak or missing briefs without stealing the separately claimed t-042 art generation work. Repair concrete defects found, keep canonical manuscript parity and Wiyot/Tuluwat consultation and publication gates intact.

Ecotone adversarial runtime and art-brief coverage implementation staged on worker/weird-humboldt-t-050-adversarial-20261020-b7e2 for CI and review. Distinct event-choice illustration pitches, all authored win/loss branches, thousands of seeded end-to-end personas, saved-state and earned callback checks.

Merged Kind Robots PR #3972 at 55ba1daf8a29b77f7fe7432acdd5b3fe891d2b34 after all 13 GitHub Actions workflows completed green, including TypeScript, formatting, Ecotone gameplay, and four full contract-test shards. The new permanent suite simulates 1764 seeded journeys across 3 events, 7 lenses, all archetypes and six strategies per entry, verifies 566 result branches including 206 forced failures, 5540 real successful and 4145 real failed rolls, earned callback provenance and save/reload. It checks 1236 unique concept-art briefs and adds 3 missing event-choice illustration slots. No production deployment, art-generation job, public release or historic Wiyot/Tuluwat content approval performed. t-042 separately owns the production art ledger and generation; human pacing and creative acceptance remain outside this automated QA completion.
<!-- note:end t-050 -->

## t-051 — Fourth pass: six distinct failed-roll echoes across the regional chapters

<!-- note:begin t-051 -->
Silas-directed follow-up to t-050, 2026-10-20 PT: one intentionally interesting failed investigation per chapter across the six-region Ecotone journey. Strengthen the prose where needed, keep source JSON and the six chapter reading kits exactly synchronized, and give failed rolls meaningful, non-fabricated downstream finale callbacks. Each setback retains agency and consequences distinct from success; no failure should grant the winning evidence or be a disguised success. Include source-linked independent art prompts for each result and consequence, plus deterministic forced-roll and callback provenance tests. Do not interfere with separately claimed t-042 generated art or change historical Wiyot/Tuluwat consultation and publication gates.

Fourth-pass implementation staged on Kind Robots branch worker/weird-humboldt-t-051-failure-echo-29b. One grounded failed investigate result rewritten in each of six regional chapters, all six editorial chapter documents synchronized, six opt-in earned finale callbacks with distinct art moments, and explicit failed-branch art prohibitions with automated provenance tests. Awaiting complete GitHub CI.

Merged Kind Robots PR #3976 as commit 1f12e1a5dc8ecf1c7546de44bd7980fbcae1fe10 after all 13 exact-head Actions checks passed, including Ecotone gameplay, TypeScript, changed-file Prettier and all four contract shards. Rewrote the failed investigations WH-014, WH-026, WH-052, WH-074, WH-094 and WH-114 across the six regions. Synchronized six chapter manuscripts including failure art descriptions, authored six new earned future callbacks and art briefs, prohibited fake success imagery in failure-echo art pitches, and tested every new callback for provenance and absent-flag exclusion. The game suite passed 1764 end-to-end seeded journeys with 566 tested result branches including 206 forced failures, and 1242 unique editorial art briefs. No new ArtJobs, production deploy, Wiyot/Tuluwat publication or final creative acceptance was performed. Art production remains with separately claimed t-042.
<!-- note:end t-051 -->

## t-052 — Submit six failed-roll finale consequence pictures through durable YAML backup

<!-- note:begin t-052 -->
2026-10-21 PT, Silas says keep developing Ecotone and asks whether the established YAML backup can submit art prompts. Use the actively consumed projects/art-prompts.yaml requests queue for six NEW investigation-failure future callback illustration slots added by kind_robots PR #3976, one per chapter. These scenes are additional to the 237 card/outcome/ending subjects already owned by t-042; do not edit t-042's four-style art ledger or duplicate submitted ArtJobs. Use conditional provenance-bearing unique image paths, concrete diffusion-friendly prompts with canonical local scenery, and submit only through the existing queue with no code deployments, external publishing, or history-tribal gated scenes. Verify the workflow accepted the entries, distinguish queued from rendered, and leave images pending if render box unavailable.

Authored six Krea 2 callback illustrations as durable pending requests in projects/art-prompts.yaml on branch worker/weird-humboldt-t-052-art-yaml-20261021-a39c. Unique render paths under public/images/ecotone/failure-echoes and scene-grounded prompts depict only the earned failed rolls in WH-014, WH-026, WH-052, WH-074, WH-094 and WH-114. Existing t-042 four-style ledger and all prior ArtJobs are untouched. No ArtJob claimed or rendered; awaiting PR CI and merge to activate Auto Art Generate trigger.

Merged Conductor PR #6451 at 1f7e8da285e44c0eb598790d3d4fa45bda54a66b after all exact-head CI workflows green. Added six uniquely keyed pending Krea2 art requests for WH-014, WH-026, WH-052, WH-074, WH-094 and WH-114 earned failed-investigation future callbacks to projects/art-prompts.yaml. Only additive YAML rows; existing art jobs and t-042 four-style ledger untouched. The merge triggered Auto Art Generate run #39565956764. Render box and Kind Robots API health both passed, and the workflow reached its live 'Submit + wait + verify art requests' step. Actual ArtJob IDs, finished images and successful file deliveries are NOT yet verified; the six requests remain durable and retriable in the YAML queue. No production deploy or history consultation/publishing gate crossed.
<!-- note:end t-052 -->

## t-053 — Fifth editorial pass: sixteen pivotal scenes, sharp voices and costly choices

<!-- note:begin t-053 -->
Explicit user authorization 2026-10-21 PT: deepen 12-20 pivotal Ecotone scenes across all six regional chapters, the three opening event contexts and the four main companion viewpoints. Rewrite 16 canonical pressure, dilemma, result, and care beats to replace repeated bureaucratic closure with sharp dialogue, humor, surprising character agency and earned losses. Where appropriate, add optional third choices carrying genuine cost or a check rather than pretending every encounter has a binary solution. Keep the regional JSON, editor-facing chapter reading kits and provenance-specific illustration pitches synchronized; preserve intentional continuity, outcome flags, Wiyot/Tuluwat consultation and publishing gates. Regression-test representative costly third choices and rerun adversarial full-path gameplay; do not overlap separately claimed art standard (t-042) or kinetic-course task (t-044).

Fifth-pass implementation staged in kind_robots branch worker/weird-humboldt-t-053-editorial-20261021-c8f4. Sixteen rewritten regional encounter pressures, investigation win/losses and care outcomes across six chapters, mirrored to all six editorial kits; six costly optional third choices (four checks with distinct failed outcomes), conditional returning flag-lines, sixteen unique actual-lead reactions at four pivot scenes, tests enforcing paid choices and no fake companion, and a focused human editorial review packet. No generated art jobs, deploy, public release or Wiyot/Tuluwat consultation gate crossed. PR tests next.

Merged Kind Robots PR #3985 as commit e34793a18c994706acaf448bb9f61c20021305e9, after all 13 exact-head GitHub Actions workflows succeeded, including all four Contract Tests shards, TypeScript, Prettier and Ecotone gameplay. Rewrote 16 pivotal regional encounter pressures, successful and failed investigations and care outcomes, with exact synchronized chapter kits. Six costly third-way options include four checked outcomes with genuine alternative failures and downstream flag-lines. Four pivot scenes feature sixteen authored Mara, Kit, Juniper and Cedar asides gated on the actual traveling guide, plus regression tests and a human editorial packet. Dedicated Ecotone QA passed 1764 seeded journeys, 576 result branches (210 forced failures) and 1252 source-backed unique editorial art briefs. No generated ArtJobs, deployment, public release or Wiyot/Tuluwat gate approval performed. Production art standard t-042 remains separately claimed.
<!-- note:end t-053 -->

## t-054 — Editorial Ecotone art rerolls and live delivery tracking

<!-- note:begin t-054 -->
Owner asked 2026-10-21 PT to edit and submit the Ecotone art. The 237-subject, four-lane standard already contains 948 ArtJob IDs, so never reset or duplicate those requests to repair an all-PENDING reporting ledger. Editorial round 1 revises 15 independent safe card/result/ending scenes (60 additional private art variants) with clearer visual cause/effect, recurring race-machine identity, four genuinely distinct styles and a no-lettering composition. Wire the existing six-hour art workflow to enqueue these missing revisions, refresh real delivery status for both ledgers, and validate privacy, original job integrity and cultural exclusions before submission. Exclude held WH-121, Mara-specific Indigenous imagery, Wiyot/Tuluwat history and sacred designs. Distinguish requests submitted from actual completed renders. Visual curation and integration remain a separate review step; human final release and cultural consultation gates remain unchanged.

Editorial Ecotone art reroll and status pipeline shipped on Conductor PR #6466, merged as 613d58ae3ca85274145492485d52282b1bd5a23f after all six checks green. Original 237 subject x four style ArtJob IDs (948 unique requests) preserved. Authored 15 culturally independent, specifically retouched scene prompts x four distinct private style lanes (60 more requests) plus pre-submit safety validator. The merge started Auto Art Generate run #39586689813, and its "Submit private Ecotone editorial art revisions" step finished successfully. The workflow's subsequent --status pass reconciles queued versus rendered images; do not represent either batch as accepted visual keepers, integrated or publicly published. Held WH-121 and Mara/Wiyot/Tuluwat content was excluded from new art generation. Human image curation and cultural consultation gates remain open.
<!-- note:end t-054 -->

## t-055 — Seventh editorial/playtest pass: sober evidence, earned setbacks and lasting route callbacks

<!-- note:begin t-055 -->
Owner 2026-10-21: continue editing and playtesting Ecotone for dramatic and enjoyable failures, genuinely compelling sober play, companion personality, and nontrivial decisions. Scope this iteration to untouched Green Ribbon and Quiet Way fixed-story beats; improve consequences with flags echoed at later beats, without rewriting card/choice IDs, save format, or art keys. Add deterministic seeded playtest assertions for success/failure and sober continuity. Avoid the t-042 art and t-044 Kinetic ownership, and all held Wiyot/Tuluwat-dependent material. Finish as a small green PR.

Round-seven non-sensitive editorial patch on working branch: rewrote Green Ribbon loop setbacks and their closing-fire memories, Quiet Way elk failures and their later cabin memories, and river restoration outcomes. Preserved all stable IDs, rolls, art slots, and the cultural hold. Added 200-campaign sober-path contract witnesses and a written editorial playtest dossier. Merge only after all checks pass; no new art jobs submitted.

Merged Kind Robots PR #4009 as 8d1e206483dc208317cbe61c69bb8f8bd426228d. All 13 PR workflows actually completed successfully, including Ecotone Gameplay Contract, TypeScript, format, and all four contract shards. Editorially revised three fixed-journey story sequences, providing meaningful failure stories, independent sober evidence, real human-scale restoration, and saved flags whose later bonfire/cabin asides only appear if earned. Added a reproducible 200-full-campaign sober Quiet Way playtest contract and forest-loop failure tests. Did not modify the art pipeline, Wiyot/Tuluwat-held material, core signature count, saves, choice IDs or stable art keys. Future human-paced editorial and visual QA remain separate.
<!-- note:end t-055 -->

## t-056 — Eighth editorial pass: playtest consequence costs and reactive guide voices

<!-- note:begin t-056 -->
Owner 2026-10-21: implement changes in response to the seventh editorial playtest. Improve green-ribbon ending and Quiet Way choices by cutting repetitive paperwork beats, making a few failed checks genuinely costly, retaining non-moralizing solo/sober options, and giving present companions distinct reactions to the *actual outcome* of a choice, not only entrance lines. Add seeded regression tests for consequence text, no phantom guides, failure costs, and saved replay. Scope excludes Wiyot/Tuluwat review-held cultural material, art tasks t-042, Kinetic course t-044, optional shared-route infrastructure t-045, and public deployment.

Prepared an eighth Ecotone editorial iteration on a working branch, with a genuine disputed forest land-use finale and non-free failed rolls. Introduced source-compatible optional outcome-specific reaction text for the guide actually present or the solo player, then authored voices for all outcomes of GR-5 and QW-5. Added timed sober investigation callbacks, credible stream restoration stakes, deterministic contract witnesses and editorial documentation. Preserved card and choice IDs, art keys, run-state schema, and all cultural and deployment holds. Merge only after complete green CI.

Merged Kind Robots PR #4011 as f9e7190c1a5ca595a55237aff9177cbc2643e767, after all 13 PR workflows completed successfully including TypeScript, all four contract shards plus verifiers, Ecotone Gameplay Contract, format and layout. Revised Green Ribbon finale to a real forest-access versus restoration dispute with credible competing interests and consequences that include lost trust, and rewrote quiet investigation failures with nerve costs and earned future callbacks. Added the optional Outcome.leadLines engine integration to voice present-companion successes/failures and solo reflections; the six pivotal final choices have five distinct voice responses per result. Added deterministic assertions for outcome voices, absent guide gating, failures and sober continuity, plus editorial notes. Existing art keys, save state, card IDs and choice IDs remain unchanged. No Wiyot/Tuluwat held content or art jobs changed and no deployment claimed.
<!-- note:end t-056 -->

## t-057 — Ecotone P0: make seven advertised origin perks genuinely playable

<!-- note:begin t-057 -->
Triage 2026-10-22 PT: content.ts advertises seven origin-specific powers that the reducer does not track or consume; the front end displays the promises. Implement visible and replay-safe limited-use actions for each archetype (once per chapter where specified), including spent-state tracking and old-save compatibility, or remove any promise that cannot be supported. Seven origin witnesses, cap enforcement and save/reload tests required. No cultural-history changes, public deployment, or art workstream edits. Source: PLAYSTYLE-TRIAGE-2026-10-22.md.

Implemented seven individually functional player-invoked origin perks on worker/weird-humboldt-t057-origin-perks-a83f21. Includes once-per-chapter spend, visible player control and in-character consequences, safe version-4 save restore, and seven-archetype seeded witnesses. Waiting for CI, formatting and code review; no outward-facing deployment or excluded content changes.

Completed and merged Kind Robots PR #4049 as 0f48614e373e4d37d94e21873687832560216f9e. All 15 latest-head workflows completed and passed, including Ecotone Gameplay, TypeScript, changed-file Prettier, all four Contract Tests shards and their verifiers, and Layout. The seven origin actions are selectable once per chapter, have distinct mechanical consequences, and preserve legacy version-4 saves. No art or excluded content changed. Production deployment not claimed.
<!-- note:end t-057 -->

## t-058 — Ecotone P1: consequential mid-story decisions change later playable options

<!-- note:begin t-058 -->
Triage 2026-10-22 PT: mechanical ending divergence is not enough. On fixed non-sensitive route beats, create two genuinely consequential choice pairs per opening event whose successes/failures lead to different subsequent playable options or negotiated trade-offs, rather than only stats, flavor asides or finale callbacks. Document source flags and reproducible paired seeds; guard saved games and solo agency. Coordinate ownership with claimed t-003 (regional encounters) and t-044 (Kinetic race) to avoid editing their in-flight material. No extra WH-ID dump. Source: PLAYSTYLE-TRIAGE-2026-10-22.md.

Scoped Green Ribbon forest-loop consequence implementation: GR-4 seam success/failure unlock different GR-5 negotiation actions, with reducer/UI gating and seeded save tests. Kind Robots implementation PR pending exact-head CI; t-058 retains other opening routes.

Merged Kind Robots PR #4217 (5ecd732c) for the first Green Ribbon causal pair: GR-4 seam success/failure unlock distinct GR-5 negotiations. All 13 exact-head workflows passed, including four contract shards, Ecotone seeded adversarial journeys, formatting, and TypeScript. Remaining: second Green Ribbon pair; two Quiet and two Kinetic pairs; full from-new-game witnesses; dedicated art jobs. Master issue kind_robots#4145 comment 6414310883.

Scoped second Green Ribbon causal pair implemented on Kind Robots worker branch: GR-4 slug glade discovery versus rescue-marker failure unlock separate GR-5 negotiated tradeoffs, with seeded reducer, forged-choice, save/restore and from-new-game witnesses. PR and exact-head CI pending; Quiet and Kinetic remain.

Merged Kind Robots PR #4231 at 80751ce3eed16ecc631635604be1910886e62e00: second Green Ribbon causal pair, GR-4 slug success loop_glade_music versus failed rescue loop_exit_marked, unlocking separate checked GR-5 negotiations and persistent outcomes. All 13 exact-head workflows passed, including 1764 Ecotone seeded journeys, both authentic new-game witness routes, forged-choice rejection and save/restore. Master issue kind_robots#4145 comment 6416923879. No ArtJobs or deployment. Still required: Quiet and Kinetic causal pairs, dedicated scene art, broader adversarial routes and UI/device QA.

Scoped Quiet Way ranger success/failure causal pair implemented on Kind Robots worker branch: copied log or follow-up safety incident unlocks separate QW-5 checked stewardship options, with genuine seeded from-new-game witnesses, anti-forgery, and save/restore tests. Awaiting PR and exact-head CI. Remaining Quiet road pair and Kinetic pairs keep t-058 active.

Merged Kind Robots PR silasfelinus/kind_robots#4233 at e12386e6e3a19351f10f5a5bc19546f0a735c527. Quiet Way QW-2 bench success/failure now unlocks mutually exclusive QW-4 checked stewardship options, with four distinct results and QW-5 callbacks. All 13 exact-head workflows passed, including 1764 Ecotone seeded journeys, 200 genuine new-game branch witnesses, TypeScript, formatting and four contract shards. No ArtJobs or deployment. Remaining t-058: second Quiet road/photo pair, two Kinetic pairs coordinated with the separate claimed owner, and dedicated outcome art and visual QA. This task remains ready, not done.

Quiet Way second causal pair implemented on worker/weird-humboldt-t-058-quiet-road-k0v37s: QW-4 road success/failure changes QW-5 monitoring plan, with distinct checked tradeoffs, companion/solo dialogue, and 300 fresh seeded witness journeys. PR and exact-head CI pending; Kinetic and dedicated art remain.

Merged Kind Robots PR #4235 at e06230c31e1c9eab5058c7d77a2b78d7f5078c01. Second Quiet Way causal pair: QW-4 coast-road success now records elk_road_tracks_vanished; its failed future-photo history remains elk_future_photo. QW-5 monitor preserves all four saved choice IDs but offers distinct wildlife corridor survey vs consent-based photo audit, each with checked success/failure, four-Saturday commitments, solo/companion dialogue, and persistent flags. All 13 exact-head workflows passed on f5cdf7cd4cbc0aead6510d9522f6a17f31bd18b8, including TypeScript, Prettier, four contract shards/verifier and Ecotone 1764 seeded adversarial journeys. 300 fresh Quiet journeys witnessed photo success seed 1, tracks success 5, tracks failure 8, photo failure 32; save/restore and solo paths passed. No ArtJobs or deployment. Still open: two Kinetic causal pairs coordinated with t-044, dedicated outcome art, broader UI/device and adversarial QA. Keep t-058 ready, not done.

Implemented first Kinetic causal pair on worker/weird-humboldt-t-058-kinetic-dot-r8f2: KN-4 Dot aboard versus chase-bike outcome unlocks mutually exclusive checked KN-5 rescue strategies, four persistent outcomes, KN-6 callbacks and 320 fresh-seed test witnesses. Awaiting exact-head CI and PR review; second Kinetic pair and dedicated art remain open.

Merged Kind Robots PR #4241 at 2314c801fa3f75547f2c1f9d471bf5187cac9de1: first Kinetic causal pair, KN-4 Dot aboard vs shore chase unlocks different checked KN-5 rescue choices, four persistent outcomes, KN-6 callbacks, consistent Dot location, and four reserved outcome art slots. All 13 exact-head workflows passed on 6fdc2dd724470c5b0e877558b77d451633b458d8, including TypeScript, formatting, all four contract shards and Ecotone gameplay with 1764 adversarial plus 320 new-game Kinetic journeys. Witness seeds: aboard success 1, aboard failure 2, ashore success 3, ashore failure 63. Master issue kind_robots#4145 comment 6426534150. No ArtJobs or deployment. Remaining: second Kinetic causal pair, real art, full UI/device and adversarial QA; task stays active.

Scoped second Kinetic causal pair prepared in worker/weird-humboldt-t-058-kinetic-finish-c7p4: KN-5 sinking vs upright crossing unlocks different KN-6 checked rescue compromises, with four persistent results, saved-game/solo/anti-forgery and seeded-route tests, plus four reserved art slots. Implementation PR and exact-head CI to follow.

2026-10-26 PT: Merged kind_robots PR #4243 (squash cb95fb30241873122ff100d1c0ee26f74ba65fbe). Completed the second Kinetic causal pair: KN-5 slug_sank vs upright crossing unlocks mutually exclusive KN-6 shared-wheel repair vs marshal-approved tandem tow, each with a checked success/failure, meaningful finish cost, four durable flags and solo/companion dialogue. Preserved original three choice positions and versioned saves. All 13 exact-head GitHub workflows passed at 0e91b2019bc77c71576f9b620b42394eddd8f94b, including TypeScript, formatting, Ecotone Gameplay Contract (run 40399980052), and four contract shards (run 40399980283). Genuine 320 Dot plus 360 original-bay new-game journeys; witnesses upright failure seed 1, sunk success seed 2, upright success seed 4, sunk failure seed 13. 1764 seeded Ecotone journeys. This closes all six P1 causal pairs across Green Ribbon, Quiet Way and Kinetic. Four KN-6 outcome art slots are reserved but NO ArtJobs submitted/rendered; art completeness remains with t-042 and master issue #4145, along with wider editorial/adversarial and device UI QA. No deployment or human gate.
<!-- note:end t-058 -->

## t-059 — Ecotone P1: earned hopeful and bittersweet solo ecotopia repair path

<!-- note:begin t-059 -->
Triage 2026-10-22 PT: computeEnding currently uses only wild >= 4 to determine Quiet Way solo fate. Assess whether a player who makes three animal-first choices and then completes a costly, concrete ecological restoration can earn an active hopeful future without trivializing the intentional hermit/inaction ending. If so, implement a narrowly authored alternative with correct flags, outcome art keys, 7-lens reachability, tested hope/dark routes and save compatibility. Avoid ideological or sobriety morality bonuses. Source: PLAYSTYLE-TRIAGE-2026-10-22.md.

Implemented optional four-Saturday creek-monitoring commitment in Quiet Way, with a true roll and distinct success/failure costs, two outcome art slots, future callbacks, and earned one-credit Wild Way restoration scoring that preserves all seven lens/end IDs. Rewrote inaccurate dark epilogue generalization. Dedicated deterministic seven-lens/roll witnesses and save compatibility test on Kind Robots branch worker/weird-humboldt-t059-creek-commitment-c62f4a. Awaiting CI.

Implemented and merged Kind Robots PR #4052 as e12ba035924b2484df3937db911937af9d19fe75 after all 13 final-head GitHub workflows finished green (including Ecotone Gameplay Contract, TypeScript, changed-file Prettier, four full contract shards + verifiers). Quiet Way now has a fourth costly, checked volunteer monitoring commitment, distinctive failure, honest callbacks and an earned restoration-credit path to the same collectible solo endings. All seven lenses, saved games and art slots tested. No deployment, public release, image generation or excluded content changes claimed.
<!-- note:end t-059 -->

## t-060 — Ecotone P2: report causal route overlap and encounter starvation

<!-- note:begin t-060 -->
Triage 2026-10-22 PT: existing 1260 unique decision-history signatures are not evidence of unique dramatic middle chapters. Extend the deterministic adversarial contract with played-card route signatures, per-chapter coverage, matched-seed overlap, meaningful later-option changes from saved flags, and rare-event visibility by persona. Emit counters, baseline and examples without inventing success thresholds or claiming human fun scores. Keep the 84 ending, art-slot and cultural exclusions unchanged. Source: PLAYSTYLE-TRIAGE-2026-10-22.md.

Implemented CI path-overlap instrumentation in the existing 1,260-run adversarial playstyle contract: distinct full card paths versus side-encounter paths, 10 pairwise Jaccard comparisons per matched group, per-chapter coverage, rare and never-seen side scenes, and flag-only eligibility deltas. Added editorial methodology doc explaining what counts are not human fun scores. Branch worker/weird-humboldt-t060-overlap-f98d6e; waiting for CI.

2026-11-15 PT intent audit (INTENT-AUDIT-2026-11-16.md): kind_robots#4053 (head
worker/weird-humboldt-t060-overlap-f98d6e) merged 2026-10-23 04:59Z. The 'waiting for
CI' line above was stale. The PR delivers the instrumentation the task specifies, with
no remaining scope listed. Closed done.
<!-- note:end t-060 -->

## t-061 — Add chapter-anchor scene schema to the card validator before authoring the six anchors

<!-- note:begin t-061 -->
Kaizen from #6533 review: extend validate_weird_humboldt_cards.py with a chapter-anchor scene schema check (one anchor per chapter, authored text, no-dead-end rules) so anchors are validated from their first commit.

Implemented stricter chapter-anchor validation and five adversarial regression tests on worker/weird-humboldt-t061-anchor-schema-b8e7. CI verification and PR merge pending.

Merged Conductor PR #6662 (2a56c81154624130f22396af2fe5b4ee590679c4) after all 8 Worker PR CI jobs, Security Audit and handoff checks passed on head 1fa98a9e578b85f8b5b40be2b3ae1ce41ed0219c. Python 3026 passed, 53 skipped. Five regression tests cover authored anchor schema, no-roll stay/follow and rolled failure routes. Ecotone master roadmap issue 4145 comment 6409288958. No ArtJobs or deployment.
<!-- note:end t-061 -->

## t-062 — Mysteries: twelve once-per-run local cases, three gates, true path, Real Endings and Case Files

<!-- note:begin t-062 -->
Silas, 2026-10-23 PT, in session: "a singular opportunity that occurs once a game to pursue a random local mystery" — twelve cases modeled on the zodiac without naming it ("unless it's buried in something like 'The mystery of the virgin sacrifice'"), fresh stories in Humboldt's backwoods and underbelly, "a college aged Scooby Doo vibe", unique Mystery cards with a hint of each sign in the art, a Case Files screen showing which mysteries were uncovered and which gates passed, about three gates per game told as digressions, two passes for the true path, and a final choice tree to Real Endings. Design and roster: MYSTERIES.md.

Implemented in kind_robots PR #4082 (branch claude/youthful-carson-7vs0zk): utils/ecotone/mysteries (types, compiler, validator, seeded pick preferring unopened cases, gate interludes before the first fork / crossroads / finale that keep route indexes and save v4 stable), twelve authored cases (84 scenes, 36 Real Endings), Case Files tab and ledger, code-drawn zodiac-hinted Mystery cards, digression message bubbles and Real Ending framing; verifyEcotoneMysteries contract in the Ecotone Gameplay workflow. Twelve Krea 2 card-art requests queued in projects/art-prompts.yaml (queued, not rendered).

Merged kind_robots PR #4082 as bffcc9cf2eb2ccdf91f616b8e8a0b85f7b10589c after all 21 exact-head checks green (Contract shards 1-4, TypeScript, layout-contract, Changed-file Prettier, Ecotone Gameplay incl. test:ecotone-mysteries). One CI fix along the way: the capture-group guard flagged an unguarded match index in the case validator (4c6e1cc). Merge is not deploy: live after the next Alexandria deploy. Card art is queued, not rendered. Follow-ups noted in MYSTERIES.md (Playbook Manager listing, scene art, true-path balance after real play).
<!-- note:end t-062 -->

## t-063 — Mysteries: Playbook Manager scenes, 336 art requests, and a blind pass/fail playtest of all twelve cases

<!-- note:begin t-063 -->
Silas, 2026-10-23 PT: "add the mystery scenes to the Playbook Manager, submit art requests, playtest mystery interactions, and the originality and 'funness' of the experiences, pass or fail."

kind_robots PR #4087: utils/playbook/ecotoneMysteries.ts (120 Playbook nodes, 12 Collections, live edits reach mystery cards); missed-trap reveals (reveal.afterMiss), approach memory and recall lines so gate results carry forward, validator rules for them; transcript tool; all twelve cases rewritten through three rounds of blind playtest. Final grades: 12/12 cases PASS, set originality/culprits/mechanics/companions PASS (MYSTERIES-PLAYTEST.md). Browser click-through on the final text passed (true path via missed trap to a Real Ending, cold case, ledger, zero page errors). Art: art/MYSTERIES-ROUND-1.yaml, 336 Z-Image subjects (every scene card, gate outcome and Real Ending), auto_submit, live prompt contract 376/376 — queued on merge, not rendered.

Merged 2026-10-24 PT: kind_robots #4087 squash d928b45bd4cce9df7f4d96c62a3addeb3d5d5b78 (all 20 checks green, including the Ecotone mysteries contract). Open, not blocking: Silas's editorial read, culprit gender skew (11 of 12 women), optional Case VIII pun title.
<!-- note:end t-063 -->

## t-064 — Mysteries: vary the culprit genders across the twelve cases

<!-- note:begin t-064 -->
Silas, 2026-10-24 PT: "vary the culprit genders across the twelve cases".

On the final t-063 text the person under the mask was a woman in eight cases (the "11 of 12" in the playtest record was stale), three men, one couple, and every man under a mask was a wrongdoer. Three sympathetic culprits change: Case I Bev Ostrander -> Hollis Ostrander; Case IV the widow Ione -> the widower Arne Sorensen (the yellow oilskins are Ione's, so the ghost still reads as hers); Case IX Dr. Wren Okonkwo-Barlow uses they/them, with no commentary (ending "The Arrow That Points at Wren", id unchanged). Result: five women, five men, one nonbinary, one couple; wrongdoers three men, two women. Plot, clues, gates, ids and effects unchanged; validator, test:ecotone-mysteries and test:playbook pass. Culprit-depicting art briefs in art/MYSTERIES-ROUND-1.yaml re-briefed and resubmitted (old job ids kept as superseded_jobs).

Merged 2026-10-23 PT: kind_robots #4088 squash ecb889605e8dd78a90c4106c02d6f0e9961896f4 (all 17 checks green). The 19 new art prompts are queued by the next Auto Art Generate sweep; queued is not rendered.
<!-- note:end t-064 -->

## t-065 — Create 12 coherent player-avatar portrait ArtJobs and wire character selection

<!-- note:begin t-065 -->
Silas explicitly approved 12 full character-select portraits for Ecotone and instructed us to submit them to the GitHub-backed art queue (October 23 2026 PT). Match the 12 persistent PLAYER_AVATARS IDs, generate coordinated painterly 2:3 images through the existing Conductor ArtJob pipeline with private traceable prompts, and replace emoji-only onboarding selection with responsive image-first cards, retaining accessible labels and missing-image fallbacks. Verify deduplication, durable submission, UI mapping, and CI.

Submitted 12 idempotent private Krea 2 portrait art requests under canonical public/images/ecotone/avatars/<saved-avatar-id>.webp paths in Conductor projects/art-prompts.yaml; authored matching image-first Ecotone onboarding player selection cards and 12-identity regression checks in kind_robots. Pending exact-head CI, art-queue workflow submission, and UI review.

Merged Conductor PR #6585 (0647ea1742e233c9f77d94b2f7ee1c41408dad5c): 12 distinct private Krea 2 512x768 portrait requests committed to projects/art-prompts.yaml without deleting any previous entry, keyed to stable ecotone/avatar IDs and self-hosted media paths. GitHub triggered Auto Art Generate run 40072994485; at last inspection it was still sweeping earlier art ledgers. All 12 requests remain pending with no last_art_job_id assigned yet. This is queue submission, NOT proof of rendering or final delivery. Merged kind_robots PR #4108 (710887a8e966213e92508a931e5884c5ca4c67b9) after all 15 final-head CI checks passed. Onboarding uses responsive swipeable portrait cards, image-error fallbacks, stable saved identities and path/selection regression tests. Both working branches cleaned. No production deploy or image-render completion claimed.
<!-- note:end t-065 -->

## t-066 — Polish Ecotone opening, route previews, customizable player portraits, and tablet layout

<!-- note:begin t-066 -->
Silas's October 24 2026 PT tablet screenshot: PC portraits are not visible, players need to change/upload their own image, opening route cards must preview what might happen before committing, and opening prose must be shorter without advance companion or drug spoilers. Reduce fixed left-column title footprint; preserve one-screen reading and existing saved games and art IDs. Verify exact-head CI, queue/media delivery state, and tablet presentation.

Silas-directed Ecotone stage repair: encounter prose and immediate choices occupy a scrollable left column, portraits/scene art their own right panel; earned endings render a collectible image card. Responsive mobile stage retains bounded art above content, and existing onboarding test asserts layout, direct-choice and ending behaviors. Kind Robots worker PR follows; no art jobs or deploy.

2026-10-26 PT: Silas-directed encounter/ending layout slice MERGED to Kind Robots main as PR #4252 (squash 059d1035007c76e8d435a5d8c110b737b0d6eb3b). All 15 latest-head workflows on a8ea7ee4aa3c49327dcaa60bfab736cc33d16e63 completed successfully: TypeScript, layout, formatting, Ecotone gameplay and full contract tests included. Art is now isolated on right at wide screens, narration and immediate choices on left, responsive art above text at phone widths, unlocked ending card shown in art panel. No new ArtJobs or deploy. Keep this broader t-066 ready for outstanding actual rendered phone/tablet/desktop verification after self-hosted deployment and remaining portrait media delivery.

2026-11-04 PT: Text/clarity half of t-066 prepared as patch weird-
humboldt-t-066-r2.patch against kind_robots origin/main
a13933a79d51aa06257f32e70356eb65d7df181c. Changes: the opening story panel now says what
the player is choosing and shows a tablet-readable preview for each route (real day
range, "feels like", "at stake"), with no companion or substance spoilers; route cards
show a short kind line and an accurate Fri–Sun / Fri–Wed / Sat–Mon chip; the title pitch
names all three routes and says that identity choices are flavor only; the "explore the
whole cast" copy is fixed; the header restart now confirms before abandoning a run in
progress; the tablet title wordmark is reduced. verifyEcotoneOnboarding pins these
invariants: each preview hook is reachable in its own route's beats, difficulty and Wild
Way claims match futureTarget/wildTarget, random play reaches hope on every route, and
identity never changes the run. All 21 verifyEcotone*.test.ts, KrChoiceHand and Playbook
tests pass, and prettier and eslint are clean; full vue-tsc was OOM-killed locally.
Still open: rendered phone/tablet/desktop verification after deploy, the Guides tab
revealing companions before a run, portrait media delivery, and PR/CI/merge by the
coordinator.  Merged as kind_robots #4789. Back to ready for the remaining scope.

2026-11-06 PT, Silas-directed Ecotone screenshot pass: complete visible choice cards with art fallbacks and full hover/focus text, tighter prose/typography and outcomes, companion portrait dialogue, no player-facing rewind controls, plus Midnight Mane editorial rewrite and a regression contract. Implementation on kind_robots worker/weird-humboldt-t-066-ecotone-screen-7c9f, awaiting PR CI; no publish/deploy or art-job writes.

2026-11-06 PT: Ecotone screenshot-led UX pass merged to kind_robots main in PR #4854, squash aa540d9a1cf614957837ef55ecf1112120af9b4a. Nine of nine completed latest-head CI suites passed: Ecotone Gameplay, layout, TypeScript, formatting, narrative accessibility, architecture, Playbook Kit, migration parity, and contract shards. Visible full-height choice cards and art/scene fallback, full hover/focus copy, smaller narrator text, companion portrait dialogue, compact outcomes with optional illustrated second view, no visible undo/rewind, and Midnight Mane wording improved. Remaining t-066 scope includes rendered phone/tablet/desktop verification post-deploy, portrait asset delivery and guide spoilers; broader prose rewrite and art export remain open. Specific new art finding: all three Bellwether case-card scenes MY-05-G1/G2/G3 have DONE entries in art/ART-STANDARD-ROUND-2.yaml in each of four styles (ArtJobs 47600-47611), but cards/my-05-g1/g2/g3 are absent from kind_robots utils/ecotone/artManifest.ts and public/ecotone/styles cards. The export script supports ledger input but needs API token and a checkout; do not claim these private finished ArtImages shipped or render to clients before export. No production deploy or art export performed.

2026-11-17 PT: guide-spoiler slice merged as kind_robots#5282 (4b88458), all 14 checks
green. Guides tab now shows unmet guides as a no-spoiler silhouette (no
name/portrait/bio/line/meeting place) until met this run or named as lead by an earned
ending; derived only, no save/ledger change; verifyEcotoneGuideReveal added to Ecotone
Gameplay CI. Still open: rendered phone/tablet/desktop verification post-deploy,
portrait asset delivery, Bellwether MY-05-G1..G3 art export (needs token).

2026-11-17 PT: (a) Rendered production check of kindrobots.org/play/ecotone with
Playwright on iPhone 13, iPad (portrait and landscape) and 1440px desktop: no horizontal
overflow, no page errors, 12 player portraits plus upload visible, 3 route previews
shown, Guides tab shows 4 no-spoiler silhouettes (so #5282 is live). (b) Bellwether art
exported: kind_robots#5283 (c620fce) ships all 7 MY-05 case cards (cold, G1-G3, reveal,
unmasked, encore) x 4 styles = 28 webp (1.9MB); the contract now counts MYSTERY_CARDS
keys as known art. All CI green (shard 1 needed one re-run after timing out in an
unrelated Slime City test). Still open: ~1,000 other unexported ART-STANDARD-ROUND-2
renders (~70MB), to ship in per-case batches with the same recipe (filter subjects by
asset prefix, then export_ecotone_art.export + write_manifest).

2026-11-17 PT routine: two more per-case art batches merged: kind_robots#5285 (b745275)
MY-01..MY-04 and #5286 (d5898c8) MY-06..MY-09, each 28 case cards x 4 styles = 112 webp
(~8 MB), manifest regenerated from disk; all CI green; no held art, no ArtJobs. Each
style now ships 275 pictures. Still open: MY-10..MY-12 case cards (84 webp), mysteries/*
Real Endings, events/*, and cards/wh|co|fr|la|lx (~650 renders; check the contract
accepts those keys first). Local Pillow was broken; export from a venv with
pillow+pyyaml.

2026-11-17 PT routine: MY-10..MY-12 case cards merged as kind_robots#5287 (194bd7d). 21
cards x 4 styles = 84 webp (5.6 MB), manifest regenerated from disk. All 13 checks
green, no held art, no ArtJobs. Mystery case cards are now complete for MY-01..MY-12
across all four styles. Still open: mysteries/* Real Endings, events/*, and
cards/wh|co|fr|la|lx (~570 renders; first check that the contract accepts those keys).
Export from a venv with pillow+pyyaml.

2026-11-17 PT routine: mystery Real Ending art merged as kind_robots#5288 (6c88c13). 36
endings (mysteries/<case>/<ending>, drawn by mysteryEndingArtKey) x 4 styles = 144 webp
(~10 MB), manifest regenerated from disk (332 pictures per style). The contract now
counts mysteryEndingArtKey keys as known pictures. All 14 checks green, no held art, no
ArtJobs. Still open: events/* (12 webp) and cards/wh|co|fr|la|lx (~516 renders, 460 of
them cards/wh). Check that the contract accepts those keys first. Export from a venv
with pillow+pyyaml.

2026-11-17 PT routine: WH-001..WH-030 card art merged as kind_robots#5289 (c96445c). 28
cards x 4 styles = 112 webp (~7.5 MB), manifest regenerated from disk; contract passes
locally and all 13 checks green; no held art, no ArtJobs. events/* (12 renders)
deliberately NOT shipped: eventArtKey has no in-game consumer and the contract excludes
slots.events, so ship them only once the board draws event art. Still open:
cards/wh-031..wh-120 plus la/fr/co/lx cards (~376 renders). Export from a venv with
pillow+pyyaml.

2026-11-17 PT routine: WH-031..WH-060 card art merged as kind_robots#5290 (1af14b6). 29
cards x 4 styles = 116 webp (~8.7 MB), manifest regenerated from disk; contract passes,
all 13 checks green; no held art, no ArtJobs. Still open: cards/wh-061..wh-120 plus
la/fr/co/lx cards (~260 renders); events/* stays unshipped until the board draws event
art.

2026-11-17 PT routine: remaining card art merged in three kind_robots PRs, all CI green:
#5292 (64cd0b4) WH-061..WH-090, 112 webp; #5293 (8bb7660) WH-091..WH-120, 120 webp
(contract shard 4 timed out once in unrelated pinball tests, passed on the single re-
run); #5294 (3acf3a3) la/fr/co/lx cards, 56 webp. Every finished ART-STANDARD-ROUND-2
card render now ships in all four styles; manifest regenerated from disk; no held art,
no ArtJobs. Still open: events/* (12 renders) until the board draws event art; broader
prose rewrite.

2026-11-17 PT intent audit (INTENT-AUDIT-2026-11-18.md): checkpoint before closing; see
the next note.

2026-11-17 PT intent audit: every item in Silas's 10-24 tablet-screenshot brief is
merged and verified on production. Checked on 11-17 PT with Playwright on iPhone 13,
iPad portrait and landscape, and 1440 desktop: 12 player portraits plus upload are
visible, 3 route previews show, the Guides tab shows no spoilers (#5282), and there is
no overflow. The shorter opening prose and tablet wordmark shipped in #4789 and #4854.
Since then, five hourly cycles reused this task to export the ART-STANDARD-ROUND-2
backlog (#5283-#5294). That export is finished. The rest is not t-066 scope: events/*
art waits on a board feature that doesn't exist yet, and 'broader prose rewrite' has no
acceptance criteria. Closed done, so the next weird-humboldt claim goes to real open
work instead of re-claiming a satisfied polish task.
<!-- note:end t-066 -->

## t-067 — Grep Ecotone docs for the withdrawn Mara tribal/casino-grant backstory and correct leftovers

<!-- note:begin t-067 -->
Kaizen from t-009 (#6640): COMPANION-OPTIMAL-PATHS.md carried the stale backstory; other docs, cards or art prompts may too. Search projects/weird-humboldt for tribal, casino, grant, Indigenous-tattoo wording tied to Mara and fix per EXCLUDED-CONTENT-2026-10-22.md. Text only.

Corrected current Mara bio in three Ecotone design documents, flagged withdrawn Mara ArtJobs 40846/40847 and checkpoint candidates as noncanon audit-only, and added a regression test. PR and CI verification in progress.

Merged conductor PR #6664 (742c0f3a6adf3da1965851a25237c3eb1f2e1d18). Removed obsolete Mara biography from active Ecotone docs, flagged original portrait ArtJobs 40846/40847 and checkpoint jobs 40884-40891 as noncanon provenance, and added tests. All 23 exact-head checks completed successfully, including full Python suite; no ArtJobs generated and no deployment. Master issue master issue 4145 comment 6410038612 tracks replacement-art/export follow-up.
<!-- note:end t-067 -->

## t-068 — Ecotone: author art prompts for the Wild Way (ecotopia) ending storyline renders

<!-- note:begin t-068 -->
2026-10-26 Playbook Forge audit: every ending storyline except ecotopia (and the
consultation-held Mara) has endings/<lead>-<lens>-<fate> renders in all four styles. Write
described-picture prompts for ecotopia × each open lens × hope/dark as an auto_submit round
in four styles, with no titles or lettering, then export with export_ecotone_art.py. The
Forge ledger shows the storyline as unpainted until then.

2026-11-04 PT reconciliation: the ecotopia x 7 lenses x hope/dark ending renders (14
subjects, four styles) already exist in art/ART-STANDARD.yaml, all DONE; 13 are exported
in kind_robots public/ecotone/styles and artManifest.ts (52 entries), ecotopia-mdma-dark
is withdrawn for review hold. Task was stale; no new prompts needed.
<!-- note:end t-068 -->

## t-069 — Playbook Forge upgrade: literal prompts for all 254 unpainted Ecotone beats

<!-- note:begin t-069 -->
Silas, 2026-10-27 PT: "Anything that is in playbook forge and has quests unwritten or art prompts unwritten should be upgraded. (Memory dungeon will take the longest and should be last). Space couch has a lot of fresh writing still in need and still looking to capture that right blend of space comedy and satire. All art prompts should be written for the appropriate engine, no metaphors for krea2." Shared bar: kind_robots PR #4308 (verifyPlaybookArtPrompts, artPromptsComplete). Forge 2026-10-27: 254 unpainted beats have no prompt surfaced to the Forge. Never anthro; Ecotone renders in four styles. The ending gap (45/56) stays behind the t-004 creative review and t-020.
DONE 2026-10-27 PT: kind_robots #4310 merged as 2cb1e80 after 19/19 checks. Forge: ecotone complete, needsArt=254 prompted=254 failing=0, artPromptsComplete on. 249 prompts ported from art/ART-STANDARD-ROUND-2.yaml by asset key (about 110 rewritten to remove similes, negations, mood tails, text props and animal clothing); 5 consultation- held beats authored without showing Mara. Endings 45/56 stay behind t-004/t-020. Prompts only; no ArtJobs queued.
<!-- note:end t-069 -->

## t-070 — Ecotone: Weird Humboldt — Master Roadmap to Verified Playtest Readiness

<!-- note:begin t-070 -->
2026-11-18 PT owner directive supersedes the historical FINAL CREATIVE
APPROVAL language below: the finite roadmap closes at agent-verified
human-playtest readiness. Complete all art, authored endings, saves and
browser QA first; then set playtest/normal and flag and CLOSE #4145.
Human fun/design feedback and separate publication approval occur later.
FROM GITHUB ISSUE silasfelinus/kind_robots#4145 (https://github.com/silasfelinus/kind_robots/issues/4145), opened by @silasfelinus on 2026-10-25. Imported by scripts/sync_github_issues.py. Reference the canonical roadmap in implementation PRs with `Refs silasfelinus/kind_robots#4145`, never `Closes`. Keep #4145 open throughout finite build, art and QA work. Only the verified playtest handoff workflow may prefix `[FLAGGED FOR HUMAN TESTING]` and close the single master issue after Conductor lifecycle, priority, evidence and genuine `needs-human` subjective-acceptance gate are confirmed; closing the issue is not human approval or permission to publish.

# Ecotone: Weird Humboldt | Master production and adversarial-quality roadmap

**Status: IN DEVELOPMENT. This is a standing work-tracking issue, not a request for approval yet.**
**Source of truth:** [Conductor weird-humboldt roadmap](https://github.com/silasfelinus/conductor/blob/main/projects/weird-humboldt/roadmap.yaml) and [current steering](https://github.com/silasfelinus/conductor/blob/main/CONTROL.md). This issue collects the *entire game-quality finish line* across existing and future scoped PRs; it does not replace or reset individual Conductor tasks.

## Mandate and end state

Make Ecotone a genuinely replayable, image-led, polished Humboldt County dark-comic interactive story worth recommending as a finished game. Finish the writing, divergent stories, companion agency, systems, portrait and scene art, accessibility, and adversarial testing *before* asking Silas for final creative approval. The agent team should keep iterating, testing, and merging green, reversible scoped PRs; no "awaiting human" pause just because a draft or some art prompts exist.

**Final title transition, and ONLY after every agent-completable item below is verified:**

> **Ecotone: Weird Humboldt — WAITING FOR HUMAN GATE: Final Design Approval or Rewrites**

At that point the issue stays **open** with `waiting-for-human`/creative-review status, a release-candidate report, playable preview, complete artwork gallery, finished playtest evidence, and a concise list of genuinely subjective choices. Silas can **approve final design** or **request rewrites**. On rewrites, revert to **IN DEVELOPMENT**, complete the changes and adversarial retests, then return to the gate. **Never rename early.** No automated public launch, publication, external outreach, spending, or irreversible deployment is authorized by this issue.

## 1. Foundation, story structure and canon

- [ ] Reconcile the canonical game spec, count and content inventory: **at least 120 fully authored encounters**, six regional chapters and usable side encounters; reconcile the [current 121-card editorial inventory](https://github.com/silasfelinus/conductor/blob/main/projects/weird-humboldt/WRITING-REVIEW-2026-10-24.md), chapter anchors, special cards, variations, and existing seeds rather than treating old 32/56/84 drafts as simultaneously current.
- [ ] Each encounter offers **2–4 substantive, believable choices**, with real context, consequence, accessible descriptions of risk, and distinct success/failure/decline prose. No filler disguised as content; each card has a dramatic function.
- [ ] Map each chapter's opening, anchors, transitions, denouement, theme and causal flags. No discontinuous jumps, invalid prerequisites, forgotten companions, unused seeded scenes, unreachable cards or empty story branches.
- [ ] World tone: lived-in Humboldt, hip but never straining for quirk; eerie/satirical/absurd/warm when earned. Preserve the optimistic core and grounded, historically sourced locations; supernatural i

[... truncated; read the full issue at https://github.com/silasfelinus/kind_robots/issues/4145]

2026-11-17 PT: Settings gap from STANDARD-AUDIT-2026-11-12 closed — Motion
(system/reduce) and Contrast (standard/high) reader toggles plus a two-press 'Reset
endings & cases' that keeps the run, save slots and achievements (kind_robots#5301,
merged 9c3375b). Umbrella stays open. Next from that audit: title screen with
Continue/Settings/Endings when a run exists; 15 missing ending plates (14 Mara +
ecotopia-mdma-dark); guides-met and per-run scrapbook pages.

2026-11-18 PT: Title-screen gap from STANDARD-AUDIT-2026-11-12 closed. A saved run with
at least one choice now opens on a welcome-back Ecotone title (key art, run summary,
Continue / Endings / Settings & saves / Start a new weekend) instead of dropping back
mid-beat (kind_robots#5317). Verified via local nuxi dev + Playwright at 390 and 1440
widths. Umbrella stays open. Next from that audit: 15 missing ending plates (14 Mara +
ecotopia-mdma-dark); guides-met and per-run scrapbook pages.

2026-11-19 PT: The master roadmap reached verified readiness for human tests, so the
finite build queue is empty. Under the playtest policy (AGENTS.md 'Human gates'), the
roadmap ends at that verified readiness. The final subjective design approval named in
the issue happens after playtesting, outside this roadmap. Owner calls left open: t-007
(publish), t-027 (optional candidates), t-075 and t-076 (creative). Handoff:
projects/weird-humboldt/PLAYTEST-HANDOFF-2026-11-18.md. kind_robots#4145 is renamed
'ready for human tests' and closed as completed. That closure records agent production
being complete, not human acceptance.
<!-- note:end t-070 -->

## t-071 — Roadmap lint: flag stub tasks followed by a mismatched note (t-023 carries t-024's note text)

<!-- note:begin t-071 -->
Kaizen from the t-024 reconciliation review (PR #7143): t-023's note text describes the three-lens opening journeys, which belong to t-024. Add a validator check and fix the t-023 note.
2026-11-07 PT: shipped scripts/check_roadmap_note_mismatch.py (advisory heuristic: verbatim-prefix copies and notes matching only a sibling's title; 10 current hits repo- wide, some legitimate shared headers) with tests, and appended a correction to t-023's note. The heuristic would not have caught the original t-023 case (t-024's note has since been rewritten), so it is not wired into CI.
<!-- note:end t-071 -->

## t-072 — Main-game standard: audit and close the gaps for Ecotone: Weird Humboldt

<!-- note:begin t-072 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

AUDIT DONE 2026-11-12: projects/weird-humboldt/STANDARD-AUDIT-2026-11-12.md holds the Met/Partial/Missing table, a proposed achievement list with award points, character-fit notes and the three smallest next PRs. Start there.

Start with the audit table from docs/agents/main-game-standard.md (title screen; settings menu; save/load and persistent progress; 12+ achievements; scrapbook; multiple endings with painted plates; customizable characters; 3+ replay hooks), marking each Met / Partial / Missing with evidence (file, route, live record). Put the table in this note and the first PR. Then close each gap in small CI-tested PRs; queue any needed ending, scrapbook or portrait art in an auto_submit ledger.

Item 7 (customizable characters) applies "in most cases": if this genre makes it a poor fit, say so in the audit with the reason and leave it for Silas rather than skipping silently.

Achievements are tracked by their own task; this one covers everything else.

2026-11-18 PT: Last two gaps from STANDARD-AUDIT-2026-11-12 closed in kind_robots#5320.
Scrapbook (kr.ecotone.runs.v1): one page per finished weekend, written only by a played
step (met/followed guides, decisive checks, ending), shown in Journal and cleared by the
collection reset. Guides tab now remembers guides met on earlier weekends.
verifyEcotoneScrapbook covers 36 played weekends. Remaining audit row: 15 ending plates
(14 mara-* + ecotopia-mdma-dark) stay withheld by the fail-closed reviewHold.ts owner
directive (2026-10-22 PT 'keep existing runtime/art suppression in place'). They render
the code-drawn fallback scene and are now owner decision t-076, not agent work. Title,
settings, save/load, achievements (t-073), endings, characters and replay hooks are all
Met.

2026-11-19 PT: kind_robots#5320 merged (607724d), all 16 checks green. Main-game
standard audit closed; the held plates moved to owner call t-076.
<!-- note:end t-072 -->

## t-073 — Ecotone: Weird Humboldt achievement upgrade: 12 or more live achievements

<!-- note:begin t-073 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 0 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5035 (d50b2eb), all checks green: 18 live achievements awarded only from ecotoneStore.update() diffs (never on load/import/restore), none for choosing a drug lens; ending-tied ones for each guide's hopeful ending, the Wild Way and the Long Table. Catalog seed run succeeded. Left: strip not mounted inside the Endings tab (sidebar strip shows on /play/ecotone).
<!-- note:end t-073 -->

## t-074 — Ecotone: ending cards open a dossier with the full picture and epilogue

<!-- note:begin t-074 -->
Silas 2026-11-12 PT, in session, with a screenshot of the Endings gallery: "clicking the ending card on ecotone should show me a dossier and paragraph + about the ending, with closer image". Directed work, built and recorded in the same session; no separate claim.

Merged in kind_robots#5088 (ba72fdd), all 13 checks green. Every card in the Endings gallery is a button. An earned ending opens a dossier: its art uncropped at dialog width, a fact sheet (guide and role, where you met, their anomaly, opening lens and question, the future and what decided it, number of 84, a link to the other future for that guide and lens), then the signature line, the one / ten / thirty year epilogue and the lens coda. A locked card opens a sealed view with the card back and the three things that earn it, never the title or epilogue. Content comes from utils/ecotone/endingDossier.ts with a contract test in test:ecotone. Checked in a local build at 390 / 768 / 1440 with localStorage-seeded endings; not yet seen on production (merged, not deployed).

Open for Silas: locked cards opening the "how to find it" view goes beyond the literal ask; it is one v-else block and can be removed.
<!-- note:end t-074 -->

## t-075 — Ecotone design call: Long Table ledger slot and bring-along beyond the crossroads

<!-- note:begin t-075 -->
Split from t-045 (closed done 2026-11-17 PT; its approved sketch is delivered). These two
questions came up after the approval and are new creative scope, not covered by it.
FOR SILAS: (1) Should The Long Table chosen-family ending get its own collectible
ledger/gallery slot? That means a new ending ID, changes to save/ledger counts, and
t-042-style art in 4 styles. Or should it stay a derived coda above the normal ending?
(2) Bring-along beyond the crossroads: today 'follow' resets the travel party, and
verifyEcotoneHangouts.test.ts asserts that following does not create a group scene.
Should following a newcomer keep the current crew, or offer a later chance to re-invite
a guide left behind?
RECOMMENDATION (ADOPT under the 2026-09-30 default-recommendation rule if unanswered by
2026-11-24 PT): keep The Long Table as a derived coda with no new ledger ID, and keep
'follow' resetting the party ('together' already grows crews to 3-4). If adopted, close
this as done with no code change. If Silas picks otherwise, set the task to ready and
scope the chosen change in kind_robots.

2026-11-19 PT DECIDED by Silas in session: 'we are expecting all roadmaps before human
testing are okayed. do it.' The written recommendation is adopted. The Long Table stays
a derived coda above the normal ending with no new ledger ID, and 'follow' keeps
resetting the party ('together' already grows crews to 3-4). No code change;
verifyEcotoneHangouts already asserts this behavior.
<!-- note:end t-075 -->

## t-076 — Ecotone owner call: paint the 15 withheld ending plates (Mara x 14, ecotopia-mdma-dark) or keep the fallback

<!-- note:begin t-076 -->
Split from t-072 (main-game standard audit, 2026-11-18 PT). 69 of 84 ending plates are
painted in all four styles. The other 15 (all 14 endings/mara-* plus
endings/ecotopia-mdma-dark) are withheld by the fail-closed hold in kind_robots
utils/ecotone/reviewHold.ts. Silas's 2026-10-22 PT directive says to keep existing
runtime/art suppression in place, and the file says removal needs a separate documented
review and owner signoff. So this is the owner's call, not agent work. In play these
endings show the code-drawn scene fallback with full text, title, epilogue and dossier.
Nothing is broken or blank.
FOR SILAS: (1) Approve a NEW Mara visual design for ending plates: a fictional,
independent Humboldt tattoo artist with her studio, apprentices and the six-winged bird
design, and no tribal, reservation or culturally coded imagery (EXCLUDED-CONTENT-2026-10-22.md)?
(2) Re-render ecotopia-mdma-dark without the portrait that triggered the hold?
RECOMMENDATION: yes to both. An agent writes 15 literal prompts, queues them x4 styles
through ART-STANDARD.yaml (auto_submit), narrows reviewHold.ts so new renders show while
every old held asset stays held, and adds a test for that. Until then, playtest uses the
fallback. Creative and cultural judgment, so no default adoption: this waits for Silas.

2026-11-19 PT DECIDED by Silas in session: the withheld plates 'should be generated'. A
new Mara design was written: a fictional independent tattoo artist with a dark bob,
bangs, freckles and botanical forearm tattoos, and no cultural coding. 19 pictures x 4
styles were rendered (ArtJob 69917-69992): her 14 plates, ecotopia-mdma-dark, her guide
portrait and the KN-1 card and two outcomes. They are exported under reviewed/<key>
(kind_robots#5325 allowlist, #5331 art). Original held renders stay unserved and WH-121
stays excluded. One Comic render was withdrawn on review (blood-like droplets) and falls
back to Painted.
<!-- note:end t-076 -->

## t-077 — Ecotone: build the 8 curated middle encounters (MC-001 to MC-008) with finale callbacks and art

<!-- note:begin t-077 -->
Silas, 2026-11-19 PT, in session: "Go ahead and build the 8 candidate encounters."
Source: candidates/MIDDLE-CANDIDATES-2026-11-09.yaml (t-027). Playtest iteration:
owner-directed new content after the 2026-11-18 handoff, not unfinished original scope.
Build: kind_robots utils/ecotone/middleEncounters.ts. Eight cards in chapters 2-5 (two
per region). Each has two rolled choices plus one honest slower third way, every
outcome leaves a flag, there are lines for all four guides and for solo play, and each
card gets one finale callback. Card picture prompts are in artPrompts.ts.
verifyEcotoneMiddleEncounters plays 7,200 choices; all 8 cards are drawn on all 3
routes. Art: art/MIDDLE-ENCOUNTERS-2026-11-19.yaml, 8 cards + 40 outcomes x 4 lanes =
192 ArtJobs (69993-70184).
Next: merge the kind_robots PR; export renders when done; close.

2026-11-19 PT: built in kind_robots#5330 (merged), art in #5337. 192/192 ArtJobs DONE,
exported 189 after review; three Comic outcomes withdrawn for unprompted creatures and
fall back to Painted. All Ecotone suites green.
<!-- note:end t-077 -->

## t-078 — Ecotone: re-render the 3 withdrawn middle-encounter Comic outcomes with a no-creature negative so all 48 pictures ship in four styles

<!-- note:begin t-078 -->
Reviewer kaizen from t-077 (kind_robots#5337). Three Comic renders drew unprompted
creatures and were withdrawn (mc-005/stay-close-failure, mc-006/open-survey-failure,
mc-007/repaint-failure); they fall back to Painted. Add "creature, monster, giant" to the
Comic-lane negative for these prompts, re-queue 3 ArtJobs via
art/MIDDLE-ENCOUNTERS-2026-11-19.yaml, review the contact sheet, export and regenerate
artManifest.ts. Done when all 48 middle-encounter pictures have four accepted styles.

2026-11-19 PT: Silas asked to 'Redo the three art pieces.' mc-005 re-rendered clean on
its first retry. mc-006 and mc-007 drew creatures again on their original seed and were
retried with concrete daylight tags and new seeds (ArtJob 71154-71158; rejected renders
kept on record in the ledger). Exported in kind_robots#5365. All 48 middle-encounter
pictures now ship in four styles.
<!-- note:end t-078 -->

## t-079 — Ecotone: pre-playtest art completeness audit (every card, outcome and ending painted)

<!-- note:begin t-079 -->
Silas, 2026-11-19 PT: "Are we done done before human play tests?" A slot-by-slot audit of
the default style found cards 163/171 and outcomes 160/680 (endings 84/84).
Fixes: 542 rendered-but-unexported outcomes shipped (OUTCOMES-BACKLOG + MYSTERIES-ROUND-1,
kind_robots#5343). 8 missing cards rendered in 4 styles (CARD-GAPS-2026-11-19.yaml, 32
ArtJobs; 8 off-prompt tag-lane renders withdrawn). 194 final outcome pictures (182
failure plates + 12 companion-time successes) written, validated and rendered
(OUTCOMES-FINAL-2026-11-19.yaml), shipped in #5346 and #5358.
Result: 171/171 cards, 680/680 outcomes, 84/84 endings. verifyEcotone enforces 100%
coverage (WH-121 exempt); the Forge reports needsArt=0. t-007 was cancelled by Silas the
same day. Nothing open before human tests except the Unraid Force Update.
Flagged, not changed: WH-062 "The Casino of Lost Tuesdays" is set at a Blue Lake casino.
Blue Lake's real casino is tribally owned. Silas may want to review it against
EXCLUDED-CONTENT-2026-10-22.md.
<!-- note:end t-079 -->

## t-080 — Adopt the shared save and the daily, weekly and evergreen quest board

<!-- note:begin t-080 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game's progress lives only in the browser today. Save: list every storage key that holds its progress in utils/gameSaves/registry.ts, call the game save store's `prepare` before the game store loads and `watch` after, and mount `<kr-save-panel>` in its settings; then test a save on one device and a load on another, the device-or-account choice and a backup restore. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, mount the board on the front screen and add the game to verifyGameSaves and verifyQuests.

Kind Robots branch worker/weird-humboldt-t080-shared-21af at a9fd912082423400af8004e5fb5b185b3dfe9d63. Uses the existing shared save and quests across Ecotone's nine progress and preference keys, with four daily, four weekly and five evergreen quests. Two fixture contracts using real Ecotone play transitions and a two-device backup round trip passed; Vue script and template compiled. Browser acceptance pending. No production deployment or real-account mutation.

Kind Robots #7929 merged at 44938e44a8c82d430195d1712c7735f48699d63b from exact head a9fd912082423400af8004e5fb5b185b3dfe9d63. TypeScript 52246047128, contract 52246047068, schema 52246047078, formatting 52246047140 and GitGuardian passed. Adds Ecotone's nine shared save keys, Settings conflict and backup, and four daily, four weekly and five evergreen quests with accepted-action receipts. Two TypeScript tests and offline Chromium game entry with real stores, hand, quests and save panels passed at 390 and 1440 px: guest quest progress, fake account Save Now, fresh device adoption, conflict/account choice, backup download and restore. No deployment, public release or real-account production test.
<!-- note:end t-080 -->
