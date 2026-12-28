# shifting-desks — task history archive

Full `note:` prose for completed shifting-desks tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Design brief, pitch menu and project scaffold

<!-- note:begin t-001 -->
Silas-directed session 2026-10-12 PT. Scaffolded via intake.py; wrote DESIGN-BRIEF.md (best-of-both table from Shifting Lands + Gamebook, no-clean-wins rule, five meters, Rules v1 "File, Stamp, Survive", Successors, Society and Mutation cards, recommended world Consolidated Wellness & Defense with PAL, five departments, ten endings, art direction, tone and IP guardrails) and PITCHES.md (seven directions A-G, six expansions, a recommended synthesis, title options).
<!-- note:end t-001 -->

## t-002 — Pick the spine, title and party-mode scope from PITCHES.md

<!-- note:begin t-002 -->
DECIDED by Silas in session, 2026-10-12 PT. Spine: "Combination of synthesis with vault test facility. I liked them best" (the restructuring campus + Paranoia social layer + Toy Division + window shifts + Kind Rewrite ending, fused with Pitch B: the campus is the surface of a sealed test vault, every department is a level deeper, PAL is HR and test proctor, and hidden Test Results grade the player). Party mode: "Not at all" (removed from the roadmap). Emphasis: "Secret societies & traitors" and "Paperwork & psych tests" (validator now requires at least half of each pack's cards to carry conspiracy, psych-test or paperwork tags). Title: CONFIRMED "Shifting Desks" (Silas, 2026-10-12 PT: "I confirmed shifting desks but it didn't get confirmed"; the question offered no keep-as-is option, so his pick did not register).
<!-- note:end t-002 -->

## t-003 — Encounter-pack contract, validator and Orientation department pack

<!-- note:begin t-003 -->
encounters/ENCOUNTER-PACK.schema.json (fork of Shifting Lands v1: five meters, cost per choice, optional roll, requires gates, tags, callback, boss review), validate_pack.py (CI authority; enforces shape, positive-only art prompts, flag and outcome reachability and NO CLEAN WINS), tests/test_shifting_desks_encounters.py (8 tests), and ORIENTATION-12.json: 3 locations x 4 cards (4 good / 4 bad / 4 mixed), 36 choices and the 5-route "Your 90-Day Review, Today at 3" boss with 6 department outcomes. All art is design-only.
<!-- note:end t-003 -->

## t-004 — World bible: the Company, PAL, departments, recurring cast, societies, mutations, callback ledger

<!-- note:begin t-004 -->
Write projects/shifting-desks/WORLD-BIBLE.md against the DECIDED world (t-002 and DESIGN-BRIEF "Decided world": the campus is the surface of a sealed test vault, each department one level deeper, PAL as HR and test proctor, hidden Test Results axes). Secret societies/traitors and paperwork/psych tests are the lead flavors, so give them the most depth. Cover Consolidated Wellness & Defense and its euphemism-speak; PAL's voice rules (cheerful, concerned, never cruel on purpose); all five departments with 3 locations each and a boss review sketch; the recurring cast (Dale, Pip, Marguerite, Gus and the Roach Union, Dr. Halvorsen, the Supervisor, the Founder, the Successor line); 6 Secret Society cards (objective, favor, betrayal condition); 8 Mutation cards (power, use window, witnessed cost); 5 Job Title cards (6-point skill spread + perk); a callback ledger listing every homage with its source and the "allusion, not quotation" boundary; and the ten endings with unlock conditions. Keep the IP and tone guardrails from DESIGN-BRIEF.md.
DONE 2026-10-12 PT: WORLD-BIBLE.md and encounters/DECKS.json (6 societies with flag- keyed objectives/betrayals, 8 mutations, 5 job titles), validated by validate_pack.py + tests/test_shifting_desks_encounters.py (12 pass). Unblocks t-008 and the department packs t-010..t-013.
<!-- note:end t-004 -->

## t-005 — Art direction sheet, card backs and three style-test card faces

<!-- note:begin t-005 -->
Write projects/shifting-desks/ART-DIRECTION.md (mid-century safety-poster x retro-futurist beige office, limited palette, halftone, positive-only prompts ending "every surface bare and unmarked"). Queue internal ArtJobs for: the encounter card back (manila folder, coffee ring, stamp silhouette), the boss/review card back (oxblood folder, wax seal), and three Orientation style-test faces (Gus Shop Steward, Something Ticking in the Toner, Trust Fall Over the Shredder). Record prompt, model, seed, ArtJob and ArtImage IDs in art/ROUND-1.yaml. Never list art as delivered before its URL loads. Generated internal art is pre-approved.
Art round 1 queued 2026-10-13 (session 2026-10-13T00:00:00Z-sd-art-q7k2): ART- DIRECTION.md written; five krea2 requests (shifting-desks-r1-*) added to projects/art- prompts.yaml requests and recorded in art/ROUND-1.yaml, all status requested. ArtJob and ArtImage ids arrive with the auto-art-generate run (watch each row's last_art_job_id); mark a subject delivered only after its media_url returns 200, then review the renders against ART-DIRECTION.md before setting art_ref on the cards.
DONE 2026-10-13 PT: all five round-1 renders answer 200 on media.acrocatranch.com and kindrobots.org (encounter back, review back, Gus, Something Ticking in the Toner, Trust Fall Over the Shredder). Reviewed against ART-DIRECTION.md: on palette, halftone, single readable scene, no lettering; verdict keep for all five (ROUND-1.yaml). Style test accepted internally, which unblocks t-015 (its faces are already queued in ROUND-2).
<!-- note:end t-005 -->

## t-006 — Public /play front page, Projects tab and card board shell

<!-- note:begin t-006 -->
kind_robots: public /play/shifting-desks (Silas, 2026-10-12 PT: "a real, front end, non admin front page") with a Projects channel tab. Do not mount the Shifting Lands or Gamebook pages or share their stores. Content is a provenance-stamped snapshot of ORIENTATION-12.json.
DONE 2026-10-12 PT in kind_robots#3620: public /play/shifting-desks (front page with PAL's welcome, three pillars and the five-level descent), Projects channel tab content/channels/projects/shifting-desks.md, original poster public/shifting-desks/ front-poster.svg, provenance-stamped content snapshot utils/shiftingDesks/orientation.json. Screenshots: projects/shifting-desks/screenshots/.
<!-- note:end t-006 -->

## t-007 — Seeded run reducer: meters, Successors, Suspicion, Clearance gates, save v1

<!-- note:begin t-007 -->
kind_robots utils/shiftingDesks/ pure reducer + stores/shiftingDesksStore.ts (Pinia 3 thin wrapper). Seeded weighted draw per location (persisted, no refresh reroll); choice resolution with cost, 2d6 + skill + Form boost vs 7/9/11, natural 12 Commendation / natural 2 Incident hooks; the five meters with limits from DESIGN-BRIEF; Successor arrival flow (keep flags and Clearance, halve Suspicion rounded up, reset Composure, drop carried items); Suspicion 10 triggers the disciplinary card; requires gates with explained disabled choices; boss department outcomes; Restructuring map effects with written reasons; browser-local versioned save. Unit tests for every rule plus a seeded replay test.
DONE 2026-10-12 PT in kind_robots#3620: utils/shiftingDesks/rules.ts (seeded draw, cost + 2d6 + skill + Form boost, natural 12/2, five clamped meters, Successor arrival with the Temp perk, Suspicion 10 conversation, requires gates with reasons, boss outcomes and reorientation re-deal, versioned save guard) and stores/shiftingDesksStore.ts. verifyShiftingDesks.test.ts simulates 3,000 seeded runs. Not yet built: Restructuring map effects between departments (moved to t-023; meaningful only once Department 2 exists) and carried items (none are authored yet).
<!-- note:end t-007 -->

## t-008 — Secret Society and Mutation decks in the engine (Job Titles shipped in t-007)

<!-- note:begin t-008 -->
Deal a face-down Society card and a Mutation card at run start; Job Title select sets the skill spread and perk. Society objectives and betrayal conditions evaluate against run flags; the Mutation is once per department, with +2 Suspicion on witnessed cards. Never reveal the player's Society to other cards. Tests for dealing, seeding, objective scoring and witnessed costs.
DONE 2026-10-12 PT in kind_robots#3622 (merged 98da421): every run deals a face-down society and mutation from a sealed envelope; per-department orders and betrayals keyed to flags; favors (force success, +3, ignore requirement, instant effects) and mutations (reroll, auto-success, +3, restore Composure) with +2 Suspicion when witnessed; v1/v2 saves upgrade. Verified by test:shifting-desks (3,000 seeded runs) and Playwright playthroughs at 390/768/1440.
<!-- note:end t-008 -->

## t-009 — Playable Orientation slice end to end at the public route

<!-- note:begin t-009 -->
MVP from DESIGN-BRIEF: Job Title select, the 12 Orientation cards drawn 3-per-run (one per location), choice cards showing intent, risk, skill and target, dice roll, success/failure prose and effects, journal, Successor deaths, the 90-Day Review with its 5 routes, and at least 3 reachable department outcomes. Placeholder art clearly labeled pending. Screenshots at 375/768/1440 in the PR.
DONE 2026-10-12 PT in kind_robots#3620, at the PUBLIC route per Silas's direction. Verified by a local nuxi dev + Playwright full playthrough at 390/768/1440 px: zero horizontal overflow, zero page errors, result screen reached at every width.
<!-- note:end t-009 -->

## t-010 — Department 2 pack: Records & Forms (Brazil / Bureaucracy)

<!-- note:begin t-010 -->
encounters/RECORDS-12.json: Pneumatic Tube Exchange, The Sub-Archive, Window 9 (Papers-Please-style applicant cards are a later engine feature, t-016; author this location as ordinary cards now). 3 x 4 cards, balanced polarity, boss "The Form That Requires Itself" with at least 3 routes. Must pass validate_pack.py. Pays off forged-dale, halvorsen-envelope and the Stapler Liberation Front contact from Orientation.
DONE 2026-10-13 PT: encounters/RECORDS-12.json ships Pneumatic Tube Exchange, The Sub-Archive and Window 9 with 4 authored cards each (12 cards, 4 good / 4 bad / 4 mixed, 11 of 12 tagged conspiracy, psych-test or paperwork, 3 ledger-bounded callbacks), and every choice pays a cost. Nine choices are gated on Orientation flags (forged-dale, halvorsen-envelope, stapler-front-contact, has-master-key, knows-the-ducts, roach-union-ally, roach-union-member, pip-trusts-you, wearing-a-dead-mans-badge). Boss "The Form That Requires Itself" has 5 routes and 5 department outcomes plus the refiled re-deal. validate_pack.py now lets requires.flag be granted by any pack with a lower department.order; DECKS.json gains records objectives and betrayals for all six societies; WORLD-BIBLE callback ledger updated. validate_pack.py OK for both packs and the decks; pytest tests/test_shifting_desks_encounters.py 17 passed. Wiring the pack into the kind_robots game is separate work.
<!-- note:end t-010 -->

## t-011 — Department 3 pack: Product Safety, Toy Division (Snuggle Sentinel)

<!-- note:begin t-011 -->
encounters/TOY-DIVISION-12.json: Concept Lab, Focus Group Room, Proving Grounds; boss "Snuggle Sentinel's Launch Party". Nuclear-capable toys are played for corporate cheer; nothing ever detonates near a child (tone guardrail). Pays off bear-imprinted, defused-mk0 and mailed-the-bear-upstairs. Must pass validate_pack.py.
DONE 2026-10-13 PT: pack conductor#6104 (TOY-DIVISION-12.json: Concept Lab, Focus Group Room, Proving Grounds, 12 graded cards, Launch Party boss with seven routes incl. Empathy 4 and Spite 4 gates, Restructuring memos for every Records outcome, society orders, art round 4 queued), wiring kind_robots#3629 (merged 8dc5530: third department registered, fallback, PAL memos). Three-department playthrough verified at 390 and 1440 with no errors or overflow; sim 2,666/3,000 complete.
<!-- note:end t-011 -->

## t-012 — Department 4 pack: Wellness & Testing (vault tests, psych tests, mutation suite)

<!-- note:begin t-012 -->
encounters/WELLNESS-12.json (Level -3, the Vault proper and the heart of the decided vault-test spine): Nutrition Studies, Cognitive Testing Chamber, the Mutation Suite; boss "The Final Wellness Exam" (the test is whether you will administer the test). Heaviest psych-test density in the game, and where hidden Test Results are partly revealed. Original facility, voice and framing, with no Aperture or Vault-Tec likeness. Must pass validate_pack.py.
DONE 2026-10-13 PT: pack conductor#6108 (WELLNESS-12.json: Nutrition Studies, Cognitive Testing Chamber, Mutation Suite; 11 of 12 cards psych tests; The Final Wellness Exam with seven routes incl. the Window 9 lab coat and Obedience 5 / Ingenuity 5 gates; Restructuring for every Toy Division outcome; society orders; art round 5), wiring kind_robots#3632 (merged 5a1c181). Four-floor playthrough verified on phone: the Vault reached and all four Test Results revealed at its review; no errors or overflow.
<!-- note:end t-012 -->

## t-013 — Department 5 pack: Sub-Level Zero, The Board and the Kind Rewrite true ending

<!-- note:begin t-013 -->
encounters/SUBLEVEL-ZERO-12.json (the executives live at the very bottom of the vault): Boardroom Antechamber, the Founder's Office, Server Room Zero; boss "The Board" with routes to Society Coup, Roach Union General Strike, Whistleblower, Promoted to Management and the hidden Kind Rewrite (gain admin access, rewrite PAL to remember people). Society objectives come due here. Must pass validate_pack.py.

Reviewer pass 1 failed (quality) on conductor#6110 head 758d8aa8aba1d524b629cf5c1854183dc7a623c9. Actual Kind Robots enqueue contract rejects The Founder's Desk corner-of-the-frame wording. See retry_context, project TALKBACK and PR comment 6142649623. Retain #6110 for original worker, re-claim before repair, correct all three prompt copies and validate all 17 actual krea2 requests. Consumer wiring and its CI are still required; no human gate, deployment or delivered-art claim is introduced.

DONE 2026-10-13 PT: pack conductor#6110 (SUBLEVEL-ZERO-12.json: Boardroom Antechamber,
the Founder's Office, Server Room Zero; PAL revealed; The Board, whose eight routes are
the endings incl. the hidden Kind Rewrite at admin-access plus Empathy 5; Restructuring
for every Wellness outcome; final society orders; art round 6), wiring kind_robots#3633
(all five departments playable; the Board's ending closes the Personnel File; low-staff
Successor thaw keeps seeded elimination near 17%). Five-floor playthrough verified on
phone and desktop with no errors or overflow.
<!-- note:end t-013 -->

## t-014 — Endings ledger and cross-department flag map

<!-- note:begin t-014 -->
encounters/ENDINGS.json + a validator extension: at least ten distinct endings with authored epilogue cards and unlock conditions; a static check that every ending is reachable from some seeded route and that every flag a later pack reads is granted by an earlier pack.
DONE 2026-10-13 PT: data conductor#6113 (ENDINGS.json with ten endings, epilogue cards and flag-keyed variants; FLAG-MAP.json for all 254 flags; validator coverage and staleness checks; art round 7), consumer kind_robots#3634 (merged 525a0f2: endingFor/endingLines, epilogue card in the Personnel File). Evidence per the #6113 review: all eight Board endings forced through their real routes on deterministic seeds and surviving save/reload, secret Posthumous Affairs outranks the default elimination, variant lines verified, and the seeded 3,000-run random sim reaches all ten endings.

Independent post-merge review session2026-10-13T112357Z-shifting-desks-closeout-r9k2 confirms consumer3634 merged525a0f278c21c5a23390b516cb7e7d380dadddd9 with32 completed green checks for exact headb81722f44eb67641449fd8f830a40ce119bfa160; coordinator6118 merged5713cffd6947408c2d001d410dd543c58c11de9f atfinalhead2e3832e9057e4b243c3bc13566faea6fc15dc173 with27 completed green/intentionalskip checks. Full consumer/coordination diffs inspected. Independent engine suite2475/3000 completed525 eliminated reachesall10 endings. Actual Vue/Pinia Personnel File and genuine natural saved states tested in native Chromium at390/768/1440:30 epilogue+real-localStorage-reload cases,15 variantchecks, no overflow/errors; scoped component fixture, not deployment. Secret elimination precedence verified. Currentmain preserves6119 art lifecycle test/ledger recovery. Clear residual owner from original close_task PR; historical claim provenance retained. t019 ready after dependencies; t026 ready browser-contract kaizen. No new render, email or publication.
<!-- note:end t-014 -->

## t-015 — Illustrate the 13 Orientation card faces (12 encounters + review)

<!-- note:begin t-015 -->
Queue internal ArtJobs from each card's art.brief once t-005's style test is accepted internally. Verify delivered URLs, then set art.status to approved-ArtImage and art_ref to the verified ArtImage id in ORIENTATION-12.json. Ledger in art/ROUND-2.yaml.
2026-10-13 PT: conductor #6127 (bc9b4b2) records delivery for every Shifting Desks station image: all 121 subjects across rounds 1-8 answered GET media_url with 200 image/webp, and Kind Robots serves /images from the media origin, so the art is live. Round 8 is reviewed (keep x5). Remaining for this task: Orientation cards' art.status approved-ArtImage and art_ref need ArtImage ids, which most ledger rows lack (a Kind Robots ArtImage lookup). Claim released.
2026-10-20 PT: closed by the art link pass on claude/shifting-desks-art-link. All 163 pack slots now map to the exact path kind_robots stationArt() serves; encounters/link_art.py links a slot (verified-repository-art, art_ref = public path) when its latest art ledger row is delivered and its visual verdict is keep. 143/163 linked and probed 200 image/webp. Every delivered render in rounds 2-12 (184) was reviewed: 159 keep, 25 sent back to ROUND-13 re-renders, tracked as t-032. ArtImage ids were not pursued: these images are files on the media host, not ArtImage records, so verified-repository-art is the accurate status.
<!-- note:end t-015 -->

## t-016 — Window shifts: the Papers-Please-style desk card type

<!-- note:begin t-016 -->
Pitch D as a recurring card type: inspect 3-5 applicant cards against the day's rule memo, stamp APPROVED/DENIED, with consequences written as flags that later cards read. Schema v2 extension + validator + reducer + UI. Original country-free office setting and original UI.
DONE 2026-10-13 PT. Data: conductor #6124 (17a71a7, RECORDS-12 window_shift, validator, schema, FLAG-MAP, art round 8) and #6125 (1d20d96, balance pass: two by-the-book denials cost a Form, approving your Successor costs 2 Suspicion for 2 composure). Engine and UI: kind_robots #3636 (8ddf03f). Window 9: The Tuesday Line deals four applicants before the Records review; you stamp APPROVED or DENIED against a three-rule memo; off-memo stamps draw PAL's audit and +1 Suspicion; a Restructuring that closes Window 9 skips the shift; mid-shift saves reload. Verified in CI and in local Chromium at 390/768/1440 (stamps, slam, audit, review follows, zero overflow and errors). t-019 balance thresholds hold (Schemer 44.5%). Art round 8 pending render.
<!-- note:end t-016 -->

## t-017 — Comic timing: memo ticker, stamp animation, Successor arrival and personnel file export

<!-- note:begin t-017 -->
Scrolling PA/memo crawl reacting to flags; stamp and flip animations with a reduced-motion path; Successor arrival card with an orientation line; an end-of-run Personnel File (cause of each termination, societies betrayed, forms filed) as a local printable/downloadable card. No external sharing, which is a publish gate.
DONE 2026-10-12 PT in kind_robots#3622: scrolling PAL memo ticker keyed to flags, APPROVED/DENIED stamp slam, Successor-thawed card, elevator interstitial with restructuring memo, and a printable Personnel File finale (both departments, society verdict, causes of termination, Print button). Reduced-motion paths for all of it.
<!-- note:end t-017 -->

## t-018 — Accessibility and device pass at 375 / 768 / 1440

<!-- note:begin t-018 -->
Keyboard and screen reader through a full department, roll results announced immediately, developer notes never spoken, disabled choices explained, focus return after flip, no hover-only actions, no horizontal overflow. Screenshots in the PR.
DONE 2026-10-13 PT: axe-core WCAG 2.1 A/AA audit through a full three-department run at 375, 768 and 1440 (front, hire, envelope, keyboard-opened choices, result, elevator, review, Personnel File): no overflow, no page errors. Fixed site-wide html lang, contrast on labels/chips/badges, focus return to the new card after Next and the elevator. Only remaining findings are two shared workspace-header elements at 1440 (outside the game; separate change). kind_robots#3630 merged e905484.
<!-- note:end t-018 -->

## t-019 — Seeded balance simulation across all five departments

<!-- note:begin t-019 -->
Simulate thousands of seeded runs with several policy bots (complier, rebel, coward, saint). Report the Successor death rate per department, ending distribution, meter-limit hits and dominant choices. Tune targets and costs so no policy wins clean and every ending appears. Commit the report and tuned packs.
DONE 2026-10-13 PT. Conductor #6122 (84b3f13): BALANCE-REPORT.md and the data-driven tuning (swap-the-file spends its Successor on success and is Risky 9; squeeze-the-duck is Risky 9; Humming Door and Spare Mustaches weight 3; thaw kept at 2). Kind Robots #3635 (68a0ed8): utils/shiftingDesks/balance.ts, five temperament bots plus a random baseline at 2,000 seeded runs each; verifyShiftingDesksBalance.test.ts runs in the gameplay CI (green, same numbers as the report). Elimination: complier 18.7%, rebel 35.8%, coward 0.1%, saint 19.9%, schemer 45.0% (was 54.0%), random 14.4%; every ending reached; no dominant or ungated dead choices. The Coward's near-total survival, paid for in Successors and with no payoff endings, is flagged for Silas's t-020 verdict.
<!-- note:end t-019 -->

## t-020 — Make shifting-desks art-readiness tests assert parsed report fields instead of raw markdown substrings

<!-- note:begin t-020 -->
Kaizen from the reviewer rescue of conductor#7437 as #7441 (2026-11-15 PT). The only Python-suite failure was a test looking for 'Optional variant catalog ready: NO' while markdown() renders it bold. Add a small helper in tests/test_shifting_desks_art_readiness.py (or a structured summary dict from the script) so readiness assertions check the value of each header field, independent of emphasis or column formatting. Keep every existing behavioural assertion; no ArtJobs, no gate changes.

Structured readiness header assertions; no art or lifecycle changes.

Implemented structured boolean readiness assertions in conductor PR #7444 (head ccca484f28b826e381fb53468a4aae67ada00c62). Awaiting exact-head CI and review before merge; no art, production, or lifecycle changes.

2026-11-15 PT reviewer: merged #7444 (squash 2e9f983). Tests now assert
ready/catalog_ready fields; CI green after handoff template was added.
<!-- note:end t-020 -->

## t-022 — Hidden Test Results: Obedience, Empathy, Ingenuity and Spite grading

<!-- note:begin t-022 -->
The vault-test half of the decided spine. Extend the pack schema/validator with an optional per-outcome grades object (obedience, empathy, ingenuity, spite; small integers), backfill ORIENTATION-12.json, and add reducer support. Grades stay hidden during play, are partly revealed at each department review ("PAL has prepared your interim results"), gate some boss routes, and set the ending's flavor text in the Personnel File. Tests for accumulation, gating and that no grade is shown early.
DONE 2026-10-13 PT: data half conductor#6100 (grades on all 82 choices, grade-gated review routes, DECKS test_results, validator checks), engine/UI kind_robots#3627 (save v4, interim results at each review revealing one more grade per level, Personnel File verdict). 3,000-run sim asserts every grade route is earned and four or more verdicts occur.
<!-- note:end t-022 -->

## t-023 — Restructuring: map changes between departments with written reasons

<!-- note:begin t-023 -->
Split from t-007 (2026-10-12 PT). When a department is cleared, a Restructuring memo may merge, eliminate or add unvisited locations in the next department, always with a written reason, and visited history stays pinned (DESIGN-BRIEF Rules v1). Needs Department 2 content (t-010) to mean anything. Reducer, journal entry, UI memo card and tests.
PARTIAL 2026-10-12 PT (kind_robots#3622): department progression shipped (descend, per-department outcomes, elevator with a PAL restructuring memo). Still open: memos that actually merge, eliminate or add unvisited locations in the next department, with the reason pinned in the journal.
DONE 2026-10-13 PT: data half conductor#6102 (RECORDS-12 restructurings keyed on every Orientation outcome plus knows-the-ducts; validator requires memos below the surface), engine/UI kind_robots#3628 (departmentBoard eliminate/merge/add/none, elevator notice and floor plan, restructured breadcrumb and card location, banner, journal pin, Personnel File line, save v5; re-deals never reopen a closed location). Sim asserts all four kinds occur in play.
<!-- note:end t-023 -->

## t-024 — Repair rejected Shifting Desks art prompts using the live enqueue contract

<!-- note:begin t-024 -->
Kaizen from conductor#6113 source review; next_free_task_id.py returned t-024. Actual Auto Art Generate run 38364751716 rejects Hungry Detector and Security Desk frame-noun prompts; actual TypeScript enqueue validation also rejects Founder's Desk. Replace inner frame with inner arch for requests shifting-desks-r2-the-hungry-detector and shifting-desks-r3-location-security-desk; replace corner of the frame with corner of the desk for shifting-desks-r6-the-founders-desk. Fix corresponding ROUND-2/3/6 ledgers and ORIENTATION-12/SUBLEVEL-ZERO-12 art briefs so every producer agrees. The Python negation detector is not the full server contract: validate changed/new requests with actual current Kind Robots checkArtPromptContract for krea2, cfg 1, steps 8. Read complete current files in explicit ranges, patch text in place, use current blob SHAs, preserve all pending durable ArtJobs, and coordinate with the active t-014 worker before shared root edits. Do not copy server regexes, weaken checks, overwrite queue state or mark requested art delivered. Verify the next generator adopts/renders the original targets and health clears without hand editing it. t-013's consumer is merged; these art defects remain independent unfinished work.

Recover the three independently verified frame-noun enqueue failures. Endings source and its review/kaizen handoff are merged in conductor#6113/#6114; t-014 remains with its original consumer worker. This claim reserves only the focused canonical prompt/ledger repair and generator verification.

Focused canonical prompt repair submitted from worker/shifting-desks-t024-art-prompts-j3p8. All nine changed request/ledger/source copies pass actual Kind Robots checkArtPromptContract (krea2 cfg1 steps8); originals reproduce frame-noun. 75 Python tests pass. Source merge and next generator adoption/rendering/health verification remain required; do not mark requested art delivered or close task from source changes alone.

Canonical source repair merged as conductor#6116 at 24cdb603f2634285af1ab7f8180ab8728a30f169 after all 23 exact-head checks completed success/intentional skip. Nine prompt copies pass actual current Kind Robots enqueue contract, all originals reproduce frame-noun; 75 focused Python tests and full pack/deck/ending validators pass. Job IDs/statuses/seeds/output paths retained. Task unfinished: inspect merge-triggered Auto Art Generate run on repaired main for original Hungry Detector, Security Desk and Founder Desk acceptance/adoption/rendered ArtImage and generated health clearance; do not close on source-only evidence or duplicate active jobs. Releases this session for sequential daily-delivery verification.

Resume own prior source repair: generator38386864668 completed successfully, original targets ArtJobs38506/38507/38508 DONE with ArtImages246648/246649/246650 and generated health failures empty. Recover the new producer consistency test's incorrect assumption that fulfilled requests remain forever: the generator legitimately prunes satisfied root rows, so verify live submissions against authoring ledgers without requiring retired history in the active queue. Preserve checks and add retirement/drift/duplicate regression coverage; record target delivery evidence and close only after exact-head green CI and live media verification.

Branch worker/shifting-desks-t024-queue-lifecycle-r9k2 fixes test assumptions about completed root requests legitimately pruned by build_workspace, preserving active request prompt/settings/uniqueness checks and adding eight lifecycle/drift/duplicate tests. 63 focused tests and all pack/deck/endings validators pass against drained current main. ROUND2/3/6 record actual ArtJobs38506/38507/38508 and ArtImages246648/246649/246650, rendered status with workflow successful2xxHEAD evidence; no invented exact200 or visual verdict. Auto Art Generate38386864668 succeeded and health failures empty. Await exact-head CI before merging/closing.

Prompt source repair6116 and lifecycle/evidence recovery6119 merged, latter df7a4da1eeb25bf1cbf43311d19925dcbc55e86e after all23 exact-head checks completed success/intentional skip. Original Hungry Detector, Security Desk and Founder Desk ArtJobs38506/38507/38508 DONE as ArtImages246648/246649/246650 in successful Auto Art Generate38386864668; .media-direct output requires successful2xx media HEAD in the runner, generated failures[] verified on main. Local proxy403 limits independent repeat, not the confirmed runner delivery. ROUND2/3/6 preserve durable IDs and rendered status with no invented exact200/visual verdict. 63 focused tests and all pack/deck/endings validators passed; live drift/duplicate assertions preserved and retirement regression covered. Source cause and original incident repaired without duplicate jobs. t025 ready tracks automated durable ledger synchronization.
<!-- note:end t-024 -->

## t-025 — Persist round-ledger render evidence before completed queue rows retire

<!-- note:begin t-025 -->
Kaizen from conductor#6119. Successful Auto Art Generate38386864668 legitimately pruned fulfilled active requests but ROUND2/3/6 still said requested with null job/image IDs until manual recovery. Add a scoped comment-preserving synchronization utility that copies confirmed ArtJob/ArtImage and media-probe evidence into matching Shifting Desks round subjects before queue retirement, preserving prompts, seeds, pending jobs and curation verdicts. Distinguish submitted, rendered and independently delivered; no fake exact200 or automatic visual acceptance. Test successful fulfillment, pending job retention, idempotent repeat, unknown subject and concurrent edits without resubmitting completed art. Keep server prompt contract authoritative.

2026-11-01 PT: Added comment-preserving round-ledger ArtJob snapshot before completed Shifting Desks queue rows retire. Missing/ambiguous provenance stays status done in the queue (never resubmitted) until resolved. Added focused unit tests including concurrent edits; PR/CI and independent source review pending.

Merged 2026-11-01 as 50408aaf4; 24 checks green. Retains completed queue rows until
ledger holds ArtImage + probed media; no visual verdicts granted.
<!-- note:end t-025 -->

## t-026 — Exercise epilogue cards and real save reload in the browser contract

<!-- note:begin t-026 -->
Kaizen from independent review of kind_robots#3634/conductor#6118. The shipped verifier checks Personnel File template text with a regex, which cannot establish mounted Vue/Pinia behavior or real localStorage reload. Independent native Chromium fixture of actual components/store/engine/scoped repository CSS passed30 cases: all10 naturally reached endings at390/768/1440,15 flag-variant checks, no overflow/runtime errors, persisted seed survives reload, art failure fallback remains visible. Add a focused reproducible equivalent to the app's permitted browser verification suite, retaining natural saved-state provenance and isolation from live APIs/deployment. Include secret-versus-default elimination and text-transform-safe DOM assertions; do not weaken engine gates or claim a fixture is a production deployment.
Done 2026-10-16 (overnight free rein): kind_robots#3761 (97b4465). utils/shiftingDesks/endingSaves.ts lets the balance policies reach every ending through the real engine and keeps each save's seed, job and policy as provenance; cypress/public/shifting-desks-endings.cy.ts loads each save through real localStorage at 390/768/1440 (epilogue title, flag variant lines, no other ending's card so secret and default elimination stay distinct, no overflow, gallery record), plus a real reload and an art 404 fallback, with textContent assertions. 33 passing against a local dev build. It runs read-only on demand (shifting-desks-gameplay.yml workflow_dispatch, default production); PR CI asserts a natural save exists for every ending. Not yet run against production: dispatch it after the next Alexandria deploy.
<!-- note:end t-026 -->

## t-027 — Daily Memo: one seeded Wellness Weekend a day, shareable result

<!-- note:begin t-027 -->
Silas, 2026-10-16: free rein overnight on levels, art and features. Built PITCHES.md expansion "Daily Memo" in kind_robots#3743 (merged 7572586): a Daily Memo button on the front desk deals the seed daily-YYYY-MM-DD on the Company's Pacific calendar, so every player gets the same files, society and mutation; the hire screen and heads-up floor tip name the memo; a daily Personnel File gets "Share today's memo" (native share sheet, else clipboard). No save-schema change. Tests cover the Pacific day boundary, identical daily runs, isRunState and the share text; Playwright fit verified at phone and both iPad orientations.
<!-- note:end t-027 -->

## t-028 — Toy Division Recall Desk: a second Papers, Please window shift

<!-- note:begin t-028 -->
Silas, 2026-10-16: free rein on levels to design/release and art to submit. TOY-DIVISION-12.json gains window_shift recall-desk-friday at the Proving Grounds: a Product Safety Memo (no payloads, drop-tested in writing, no toy that asks where it is shipped) and four applicants: Wendell's ticking rabbit (payload), Intern Pip's lunch-break bear (clean), the Supervisor's Snuggle Sentinel Mk 0 with a Defense-waived drop test, and Tinbert the wind-up robot who asks where it is going (recalling it by the book costs Empathy). Six ENDINGS variants remember the stamps. Balance: every bot stays under two Successor losses on Toy Division (Rebel 1.87, Saint 1.64, Schemer 1.87) and the Schemer is eliminated 47.6% (<50%); BALANCE-REPORT regenerated. Art round 9 (ROUND-9.yaml): five Classic Krea 2 requests plus Western Cartoon and Noir style rows (STYLE-CATALOG 126 subjects, 252 v2 requests); all ten Krea prompts pass the live checkArtPromptContract. Kind Robots snapshot merged in kind_robots#3749 (65cc968), with the window component showing each desk's own stamp words. Remaining: deliver round 9 art, then close.

2026-10-20 PT: art delivery verified on claude/shifting-desks-art-link. Every render
this task queued answers 200 image/webp on the media host in Classic, Western Cartoon
and Noir. Classic verdicts are recorded in its round ledger, and sent-back renders are
re-queued in ROUND-13 (t-032).
<!-- note:end t-028 -->

## t-029 — Wellness Consent Window: a third Papers, Please window shift

<!-- note:begin t-029 -->
Silas, 2026-10-16 free rein. WELLNESS-12.json gains window_shift consent-window-rounds at the Mutation Suite: an Informed Consent Memo (awake while signing; no test result may volunteer again) and three volunteers from the recurring cast: Kevin knocking from inside Tank Nine (already a result; keeping him in by the book costs Empathy), Doris from Accounting signing in her sleep, and Marguerite volunteering to map every duct (clean). Stamps read CONSENT / VOID. Three ENDINGS variants remember them. A four-applicant draft (Dale signing for Pip) pushed the Rebel to 52% eliminated through Suspicion, so the line is three; every policy now stays under 50% (Rebel 47.5%, Schemer 48%) and BALANCE-REPORT is regenerated. Art round 10 (ROUND-10.yaml): four Classic Krea 2 requests plus Western Cartoon and Noir rows (STYLE-CATALOG 130, 260 v2 rows); all eight Krea prompts pass the live checkArtPromptContract. Remaining: Kind Robots snapshot PR, art delivery.

2026-10-20 PT: art delivery verified on claude/shifting-desks-art-link. Every render
this task queued answers 200 image/webp on the media host in Classic, Western Cartoon
and Noir. Classic verdicts are recorded in its round ledger, and sent-back renders are
re-queued in ROUND-13 (t-032).
<!-- note:end t-029 -->

## t-030 — Sub-Level Zero Antechamber Sign-In: a fourth Papers, Please window shift

<!-- note:begin t-030 -->
Silas, 2026-10-16 free rein. SUBLEVEL-ZERO-12.json gains window_shift antechamber-sign-in at the Boardroom Antechamber: you mind the Board's sign-in ledger, stamped ADMIT / TURN AWAY, under the Board Visitor Protocol (attend alive and entirely attached; wear no one else's face, mustache or badge). Three visitors: the Founder's head on a tea cart (turning him away costs Empathy), Dale from Compliance in the Founder's 1962 mustache, and Delegate Six of the Roach Union, who booked ahead (clean). Five ENDINGS variants remember them (promoted-to-management, position-eliminated, society-coup, roach-union-general-strike, posthumous-affairs). Balance: the first draft put the Rebel at 57% and the Schemer at 52.5% eliminated through finale Suspicion; returning Dale's mustache now earns PAL's approval (-1 Suspicion, -1 composure) and the by-the-book stamps carry the Rebel's and Schemer's grades. Every threshold holds (Rebel 49.4%, Schemer 49.3%, both within a point of the ceiling, so the next finale content needs a margin pass) and BALANCE-REPORT is regenerated. Art round 11 (ROUND-11.yaml): four Classic Krea 2 requests plus Western Cartoon and Noir rows (STYLE-CATALOG 134, 268 v2 rows); all eight Krea prompts pass the live checkArtPromptContract. Kind Robots snapshot kind_robots#3762 merged (84e6734); the Sign-In fits at 390/768/820/1180/1440 with no scroll. Remaining: art round 11 delivery, then close.

2026-10-20 PT: art delivery verified on claude/shifting-desks-art-link. Every render
this task queued answers 200 image/webp on the media host in Classic, Western Cartoon
and Noir. Classic verdicts are recorded in its round ledger, and sent-back renders are
re-queued in ROUND-13 (t-032).
<!-- note:end t-030 -->

## t-031 — Double every encounter deck: 24 cards per department, 8 per location

<!-- note:begin t-031 -->
Silas, 2026-10-17: "I like the pacing of 3 encounters before boss. What I want to do is double the encounters, so we have a possible 24 per." A run still deals one card from each of a floor's three locations, so pacing is unchanged; every location's pool is now 8 deep instead of 4. 60 new encounters (12 per department, 4 per location, polarity 4/4/4 each, every card graded): Orientation (Refreshments Are Served, The Red Stapler, Fumigation Thursday...), Records (The Tube That Goes Up, The Founding Charter, Forty-Two Years Overdue...), Toy Division (My First Reactor, The Robot Panel, The Hug Test...), Wellness (The Taste Panel, The Graduates' Lounge, Form M: Declaration of Powers...), Sub-Level Zero (Item Four, The Fifth Jar, Kevin's Cabinet, Ticket Number Two...). 40 new choices pay off earlier-floor flags, and 15 new ENDINGS variants read the strongest new flags (42 variants total); FLAG-MAP regenerated. Balance: halving the old deathtraps' draw rate dropped the Coward below its two-Successor floor, so the classic deathtrap cards keep their old frequency through doubled weights (Orientation x4, Jam in Tube 14, Thursday Door and Successor Waiting Room to 6), free paperwork picks now cost composure, and the new cards' -2 Suspicion reliefs are -1. Every threshold holds with more margin than before (Rebel 47.1%, Schemer 44.0%, Saint 35.1%, Complier 21.6%). Art round 12 (ROUND-12.yaml): 60 Classic Krea 2 card faces plus Western Cartoon and Noir rows (STYLE-CATALOG 194 subjects, 388 style rows); all 180 prompts pass the live checkArtPromptContract. Kind Robots kind_robots#3793 merged (188b6ec): the 24-card snapshot plus a denser four-route desk (four-route cards one size down, locked routes fold into lock chips) so the longer new cards fit at 390/768/820/1180/1440. Remaining: art round 12 delivery, then close.

2026-10-20 PT: art delivery verified on claude/shifting-desks-art-link. Every render
this task queued answers 200 image/webp on the media host in Classic, Western Cartoon
and Noir. Classic verdicts are recorded in its round ledger, and sent-back renders are
re-queued in ROUND-13 (t-032).
<!-- note:end t-031 -->

## t-032 — Land, review and link the art round 13 re-renders and round 14 tone-ladder renders

<!-- note:begin t-032 -->
From t-015's 2026-10-20 PT art pass: all 184 delivered renders (rounds 2-12) were reviewed against their briefs; 159 keep, 25 sent back for garbled lettering on the focal prop (The Safe-Distance Memo, The Founder's Desk, Which Office Supply Are You?), a missing core gag (The Hungry Detector's teeth, Dale's false mustache, the precognition echo tripping, the Suppression Drill fog) or an off-style render (Security Desk). Mail for Kevin rendered its capsules as ammunition with one held to the worker's temple. ROUND-13.yaml queues 25 forced Krea 2 re-renders at the same paths with prompts rewritten to each review note (all pass the live checkArtPromptContract). To finish: once Auto Art Generate fulfills shifting-desks-r13-*, GET each media_url, record delivery_check and art_job_id, view each render against its prompt and set verdict keep/redo, then run python projects/shifting-desks/encounters/link_art.py --write --probe (20 pack slots link; the other 5 are job, mutation and ending art) and commit. Western Cartoon and Noir editions of these 25 subjects were rendered from the old prompts and were not reviewed here.
2026-10-20 PT: art round 14 (t-033) adds nine tone-ladder renders for the Wellness and Sub-Level Zero department arrivals, six locations and the Board. Review them the same way, and also against ART-DIRECTION.md "Tone ladder": body-horror texture that stays smooth and upholstered is a keep, while blood, wounds, exposed organs or anyone in distress is a redo. Then run link_art.py --write (all 29 pending slots link once kept).
2026-10-20 PT: round 13 reviewed. 24/25 landed (all new files); 15 keep, linked (link_art.py 148/163, probed live); 9 still missed their gag and are recomposed in ROUND-15. Remaining: ending-the-kind-rewrite (round 13, still rendering), the 9 tone- ladder renders in ROUND-14 and the 9 in ROUND-15. Review each, then link_art.py --write --probe.
Art delivery first: created provenance-verified round-13-15 reconciler, tests, a generator-workflow step, and keep-only art-linking semantics. Open PR and verify CI; remaining art must be independently rendered, reviewed, and linked before t-032 can be closed.
Art delivery is Silas's explicit priority (2026-10-22 PT). Merged source PR silasfelinus/conductor#6515 at 7c6d36c43f48dc92876304b801cd9c1aa59e1d8b with 24 completed checks (23 success, one intentionally skipped). The scheduled Auto Art Generate job now reconciles ROUND-13 through ROUND-15 against completed ArtJobs and newer media files, records ArtJob and ArtImage IDs only with evidence, and never grants a visual keep verdict. link_art.py now links only delivered and explicitly kept renders. Remain READY: one round-13 and nine each round-14/15 rows still need delivery evidence, visual keep/redo decisions and link_art.py --write --probe before closure. Review production workflow logs and actual media, do not reenqueue jobs merely because ledger status says requested; source queue had already pruned these requests. [...]
[Earlier history (17,655 chars) archived verbatim to projects/shifting-desks/T032-HISTORY.md -- read it there only when you need a specific past cycle. Append new cycles below, one short paragraph each.]
Verified real Alexandria production code by Kind Robots Tzaddik run 43827962036; /api/version reported exact Krea backend commit 61737d7900cdb59136ea2508f709ec66a5329a32 at 08:06:11Z. Prepared Conductor branch worker/shifting-desks-t-032-activate-krea-e71c to opt in the three existing private Krea ArtImage-source corrections 271721-271723 to the durable art sweep and keep strict no-live-link and visual KEEP/REDO protections. Await CI and merge; no job id yet.
Merged scoped private Krea img2img activation and automatic V4 evidence capture as Conductor PR #7474, squash 7a72e0043a8de65c7942089e21fedf39ca6231f8, exact head 34bde41552a6ddffcf8966104044249c43b95ab9, 24 completed successful checks plus 2 skipped. Alexandria /api/version was independently verified serving Krea-enabled Kind Robots backend commit 61737d7900cdb59136ea2508f709ec66a5329a32 by run 43827962036. Private Krea ledger auto_submit is now true for original ArtImages 271721, 271722, 271723 (rear eyes, living corridor, three-arm tank). Auto Art Generate run 43832607328 triggered by merge and is still progressing through earlier shared queue phases; Krea pilot ArtJob IDs remain unrecorded as of this note. Do not claim renders or repeat the submission: ledger request keys dedupe retried jobs. Inspect its checkpointed jobs/art IDs after the sweep, then fetch V4 full-size previews and record evidence-backed KEEP/REDO before any Classic production linking. Fourteen Classic REDOs and agent browser QA still block playtest, master issue #4150 stays open.
Prepared a second PRIVATE inactive Krea 2 img2img correction ledger covering the eleven Classic Round 19 REDO scenes NOT covered by submitted pilot ArtJobs 69448-69450. All eleven use actual delivered original ArtImage sources from ROUND-19, targeted individual pass/fail composition briefs, unique seeds and strength settings. No jobs were submitted in this batch; auto_submit remains false pending actual visual KEEP/REDO verdicts on the three-image pilot. Regression tests assert exact 14-scene union, source image IDs, request payloads and no automatic production links. Implementation PR and CI pending.
Previous worker's scoped Kontext masked PR #7480 merged on 2026-11-16, and ArtJobs 69456-69458 delivered ArtImages 273629-273631. The prior review claim is stale; resume t-032 with Silas's explicit instruction for a reusable SDXL multi-target masked-inpainting API with strict bleed. Do not assume any new ArtImage is KEEP without full pixel review.
Implemented the Kind Robots SDXL targeted-inpainting API branch worker/shifting-desks-t-032-targeted-sdxl-inpaint-p7a4 with reusable multi-box/polygon normalized targets, per-target bleed and feather, full-frame/crop modes, exact original-pixel final Comfy composite, previewOnly mask responses, private durable ArtJobs, retry dedup and source/mask provenance. Added the DB-free regression contract to CI. Prepare PR and verify all exact-head checks. Do not mark source art accepted or submit private render jobs before this backend deploys.

Kind Robots PR #5249 merged as b514d9973415129d33d99d45c4b67ccbba4590ad. Exact-head CI: 14 successful, 1 skipped, zero failed. New private authenticated /api/art/inpaint-targets route supports box/polygon regions, bleed, feather, crop/full-frame, pixel-locked SDXL compositing, mask previews and ArtJob provenance. Source code merged, Alexandria deployment not verified. Do not enqueue new targeted SDXL ArtJobs until deployed backend serves the merge. Then submit exactly three private, deduplicated corrections (rear eyes, living ribbed doorways, third arm), inspect full-size results, and link only accepted ArtImages. Fourteen Classic REDOs and agent QA still block playtest; keep canonical roadmap issue #4150 open.

Independent production evidence in Kind Robots Tzaddik run 44000603006: /api/version served 7edbe1d35c4b05bf20fc2ef033488512c87d82f0 at 2026-11-17T02:10:57Z, a verified descendant of SDXL targeted-inpainting backend merge b514d997. Activated only the already prepared third-arm private targeted pilot for the next durable ArtJob sweep; retained source ArtImage 273631, explicit mask, per-region bleed and feather, deduplication, no public asset link, and KEEP/REDO human/agent review gate. Existing rear-eyes and living-doors private KEEP images are not requeued. CI and PR review pending; t-032 and master issue #4150 remain open.

Production-gated private SDXL third-arm correction was activated in merged Conductor PR #7512, squash 7c37462baf449ce2df3b1078f9ac22bc11c5d92a, after all exact-head CI checks passed. Auto Art Generate workflow 44004142755 launched on that merge and reached the opted-in art-ledger submission sweep. It is still running at this checkpoint; the ArtJob ID, ArtImage delivery and pixel KEEP/REDO verdict are NOT yet verified. Follow the committed ledger subject three-arm-tank / sdxl-targeted-local, then inspect actual full-resolution output and transfer only approved art. The 14 Classic redo scenes, t-041 and cross-device QA remain blockers.

Rendered private SDXL pilot ArtJob 69681 has ArtImage 274183. The current visual-review workflow omitted pilot V6, so a scoped Conductor PR adds authenticated full-image V6 capture, provenance and fail-closed regression tests before any KEEP/REDO decision. No automatic publishing or Classic asset replacement.

Reviewer merged Conductor PR #7513 (squash 2003300, exact head d94f0fe, all 25 checks green or skipped): V6 authenticated capture plus REDO verdict for SDXL targeted ArtJob 69681 / ArtImage 274183 (clerk still two-armed, ~1.29/255 mean diff from source). Checkpoint only; master art task stays open. Released claim. Next cycle: diagnose why the targeted SDXL composite barely diverges from source (mask/latent/denoise) before spending another ArtJob; kaizen t-058.

Investigating near-no-op private ArtImage 274183 without submitting a duplicate: one scoped Conductor PR adds exact-source previewOnly hard/soft mask validation, inside/outside target pixel-difference measurements, and an evidence artifact with tests. t-032 remains unfinished until actual Classic art and production-link verification.

2026-11-16 PT continuation: Conductor #7517 merged green (35a49bb) with authenticated mask/pixel diagnostic; V6 ArtImage 274183 remains private REDO, 95,908 hard-mask pixels but only 0.001 percent of them significantly changed. Kind Robots #5271 merged after all nine completed green workflows (6c897c72): opt-in masked-source VAE backend, default behavior unchanged. Conductor #7518 merged green (311c5aa): V7 two-region/pen relocation trial staged with auto_submit false, zero jobs. Publish Production Container workflow 44018824100 was in progress on merge, NOT proof of Alexandria live deploy. Next: verify production serves backend commit 6c897c72 and previewOnly echoes masked-vae; then enable exactly one private V7 render, inspect real pixels and continue 14 Classic REDO deliveries. Do not close t-032 or master issue #4150 yet.

After live Kind Robots version 1d43a4ed was verified to contain backend commit 6c897c72, a scoped Conductor PR opts the one private V7 two-target ledger into automation, but adds an authenticated previewOnly masked-vae echo plus hard/soft-mask validation before any paid ArtJob. It refuses submission on stale backend, blank/escaping mask, or bad crop. Dedup durable requestKey remains; full test suite and PR review pending. This is a submission checkpoint, not t-032 completion or public art acceptance.

Merged Conductor PR #7520 at 1efa2562 after all five exact-head checks green, activating only the private two-region masked-VAE V7 ledger behind free live previewOnly encoding+mask validation. Kind Robots deployment 1d43a4ed verified to descend from backend 6c897c72. Auto Art Generate run 44027456778 reached its ledger sweep and completed its job-ID checkpoint, but the canonical V7 ledger still showed jobs {} and art {}. Its Continue-on-error sweep can mask a failed or skipped submission; the overall workflow remains in Refresh art ledger statuses, so full logs are not yet downloadable. Next action: read completed sweep logs, diagnose V7 specific reason, repair and submit once via stable requestKey. No V7 ArtJob, ArtImage, KEEP, public Classic link or playtest readiness is claimed. See kind_robots#4150 comment 6940238421. Existing other Classic 14 REDO and browser QA remain; keep t-032 ready and master issue open.

Found root cause of private V6 near-no-op and V7 preflight rejection: Sharp blur inflated grayscale mask to three channels; one-channel indexing made soft composite all black. Node reproduction and V6 artifact 14298374729 establish the failure. Kind Robots PR #5273 fixes encoding after blur and adds fail-closed empty-soft-mask defense with full-size two-region regression tests. Companion scoped Conductor PR adds an evidence-only V7 diagnostic that reports pending until DONE image, then captures actual hard/soft masks and source/render pixel-delta for editorial inspection. Both PRs must pass exact-head CI; V7 still needs Alexandria deployment and authentic ArtJob/ArtImage acceptance. This is NOT task completion.

Exact root cause of V6 black composite mask fixed and shipped in Kind Robots #5273 merge 65cca70d, after all 7 required checks green. Conductor #7523 merged green for private V7 source/render hard/soft mask and actual pixel-delta evidence. Conductor #7524 adds missing inpaint_encoding to durable request key; its V7 ledger has no ArtJob and must NOT merge/trigger art until Alexandria production version confirms backend 65cca70d or descendant. Build image workflow 44035068573 in progress at review. This t-032 task remains unfinished until image inspected and remaining 14 Classic REDO plus QA fixed.

Kind Robots PR #5273 merged and Alexandria served its exact mask repair commit 65cca70d. Conductor PR #7524 merged green (91d8e90b), fixing inpaint_encoding request-key uniqueness, after full test/security/visual checks. Auto Art Generate #44036966930 accepted and durable- checkpointed the ONE private V7 masked-VAE ArtJob 69726. Canonical V7 ledger still has art {} while workflow runs Refresh art ledger statuses: ArtImage and actual full-size acceptance are pending. Do not resubmit duplicate; poll #69726, inspect genuine pixels and three attached arms/pen transfer against source #273631 and V6 failed #274183; do not publish or link public Classic art before accepted. Other 14 Classic REDO and browser QA remain. See kind_robots issue #4150 comment 6941536534. Task remains unfinished and ready for continuation.

Actual private V7 ArtJob 69726 / ArtImage 274359 inspected against source 273631 from visual evidence run 44120268742, artifact 14345505662. V7 still has only two arms; pen stays in the wrong hand. Pixel diagnostics artifact 14343659935 confirms effective mask changes but failed composition. Scoped PR records REDO and disables further automatic V7 submissions. Fourteen Classic REDOs, final ending images and browser QA remain unfinished.

Verified and merged Conductor PR #7548 at abb9a0c41f3d0c60b9d25d6e9bbc36bed7f88020 after all exact-head workflow checks completed successfully (Python suite, Shifting Desks visual review, Security Audit, handoff, task events). V7 private ArtJob 69726 / ArtImage 274359 is durably REDO: two attached arms and pen in original hand, though mask is materially editing. Art review run 44120268742 artifacts 14345505662 and 14343659935. Auto submission of this failed recipe is now disabled; no new ArtJob or public link was made. See Kind Robots master issue #4150 comment 6962742037. Continue other fourteen Classic art REDOs and accepted asset linking, t-041 illustrated ending verification, browser QA t-046 and standard t-049. This original finite build task is NOT done, so remain active/high; no playtest promotion, issue closure or publication is authorized yet.

Manual install evidence audit PR prepared: 14 approved-source SHA-256 targets, read-only public live-media bytes/mime/dimension probe, offline tests, CI artifact. Original ROUND-19 REDO states remain until true live image evidence.

2026-11-17 PT: Art gap closed. Conductor PR #7555 merged e58995d after 23 green checks (2 skipped), recording 14 exact source SHA fingerprints and independently checking live kindrobots.org media (run 44227907057, artifact 14393243808, 14/14 HTTP 200 WebP/dimensions/SHA256 matches). Conductor PR #7556 merged 2fa579ff after 23 successful checks (2 skipped), adding Round 20 provenance-verified KEEP verdicts, linking eleven encounter art slots, and making Classic art strict readiness, linked slots and manual bytes part of CI. Superseded Round 19 REDOs remain historical. Optional Western Cartoon art is suspended, not required for Classic playtest. Browser end-of-run visuals, accessibility, t-041 and t-049 remain separate.
<!-- note:end t-032 -->

## t-033 — Tone ladder: lower floors grow more Cronenbergian (rules and station art)

<!-- note:begin t-033 -->
Silas, 2026-10-20 PT: "In later levels, things might get more cronenbergian. I loved the giant cockroach appearance in the first act. Great tone." ART-DIRECTION.md now carries a per-floor tone ladder: one impossible thing treated as normal on the surface (Gus is the benchmark), toys a little too alive in Toy Division, the body starting to do paperwork in the Vault, and corporate biology in Sub-Level Zero. Its limits are no blood, wounds, exposed organs, pain, nudity or distress, and flesh that is always smooth and upholstered. DESIGN-BRIEF "Tone guardrails" points to it. Art round 14 (ROUND-14.yaml) queues nine forced Krea 2 renders, all passing the live checkArtPromptContract: the Wellness and Sub-Level Zero department arrivals, their six location card backs, and the Board grown into one long suit. The pack briefs take the new prompts, and the replaced prompts and seeds stay in ROUND-5/6 for a one-request revert. Delivery and review ride t-032; card text follows in t-034.
<!-- note:end t-033 -->

## t-034 — Tone ladder text pass: Wellness and Sub-Level Zero card flavor

<!-- note:begin t-034 -->
Carry the t-033 tone ladder into the words players actually read. The 48 Wellness and Sub-Level Zero encounter cards, both reviews and both window shifts should gain body-horror texture in their flavor_text and outcome text, in the ART-DIRECTION.md "Tone ladder" register: PAL's grilles that lean in, furniture that breathes, mutations reported cheerfully by HR, and the Board as one organism. Change no mechanics, ids, flags or grades, so BALANCE-REPORT and FLAG-MAP stay byte-identical, which proves it. Keep the brief's tone guardrails (no blood, wounds or self-harm). Mirror the text into the kind_robots utils/shiftingDesks/wellness.json and sub-level-zero.json snapshots (art_prompt too, so the nine t-033 station prompts and the Western Cartoon/Noir STYLE-CATALOG rows can follow), then check the desk at 390 and 1440.

Lower-floor prose pass on canonical Conductor and Kind Robots branches. The source changes cover 48 encounter introductions, every choice-result text, two bosses and window shifts; runtime additionally adopts current station art prompts. Mechanical JSON fields remain unchanged. Preparing scoped PRs and CI.

Shifting Desks lower-floor tone ladder is merged. Canonical Conductor PR https://github.com/silasfelinus/conductor/pull/6513 merged e29a4b59ec960baff5df2dfb41ff7b9e47527bae with all 23 checks completed green or intentionally skipped. Runtime Kind Robots PR https://github.com/silasfelinus/kind_robots/pull/4043 merged 055f442158a2fab69b9cbdcd2772b51d7ea3c134 with all 19 final-head checks completed green or intentionally skipped. All 48 Wellness and Sub-Level Zero encounter intros and every available choice outcome, both boss reviews, and two window shifts received distinct living-office details. Runtime prose matches canonical source and ten station art prompts match canonical briefs, with both runtime sourceSha fields stamped to Conductor merge e29a4b59ec960baff5df2dfb41ff7b9e47527bae. Structured before/after diff allowed only prose and art prompts; no flags, grades, costs, rolls or ending identifiers changed. t-032 art review and t-025 render evidence synchronization remain open, so playtest-only focus is not yet justified. No ArtJobs were submitted and no Alexandria deployment or browser screenshots were verified.
<!-- note:end t-034 -->

## t-035 — Narrative coherence audit of Shifting Desks encounters and endings

<!-- note:begin t-035 -->
Silas, 2026-10-21 PT: Approved a full-deck creative quality pass following
the four-office-supply identity fix. Evaluate all 120 cards, reviews, window
shifts, and ending variants for clear setup-to-choice relationships,
surprising but earned outcomes, character continuity and later callbacks.
Record an evidence-backed audit and make scoped narrative improvements with
canonical pack, runtime snapshot, flag-map and regression-test parity.
Avoid overlapping Wellness/Sub-Level tone-ladder work in t-034.

Audited all five department inventories and ending variants; Conductor PR and Kind Robots companion implementation add three conditional narrative callbacks, five setup/outcome repairs and six ending echoes. Complete first scoped pass; prioritize further remaining flags and t-034 integration separately.

First scoped narrative audit completed. Full 120-card inventory and prioritized follow-up ledger merged on conductor PR #6465 (864ef2f, Worker PR CI, Python suite and security all green); runtime stories, ending callbacks and regression checks merged on kind_robots PR #3993 (28754b7, all 14 CI workflows green). Fixed the chronology trap discovered by adversarial review. Remaining Records callbacks and deeper deck polish are tracked by kind_robots issue #3994; t-034 Wellness/Sub-Level tone work remains independently unclaimed here.
<!-- note:end t-035 -->

## t-036 — Shifting Desks quality pass II: Records consequences and reachable callbacks

<!-- note:begin t-036 -->
FROM GITHUB ISSUE silasfelinus/kind_robots#3994 (https://github.com/silasfelinus/kind_robots/issues/3994), opened by @silasfelinus on 2026-10-21. Imported by scripts/sync_github_issues.py. Reference the issue in the implementing PR (`Closes silasfelinus/kind_robots#3994`) so it closes on merge; the bridge closes it otherwise once this task is done.

Follow-up to Conductor #6465 / Kind Robots #3993 and the evidence in `projects/shifting-desks/NARRATIVE-AUDIT-2026-10-21.md`.

**Goal:** Continue Silas's approved full-deck narrative quality work rather than treating the first five-card pass as completion.

**Priority 1:** Inspect all Records & Forms cards for authored future promises; prioritize `the-tube-that-goes-up`, `the-suggestion-tube`, `pip-at-window-10`, and the earlier reported-on-Pip / permanent-record threads. Make at least one *reachable* downstream scene or ending echo per consequential major choice. Challenge outcomes should stay causally linked on both success and failure.

**Priority 2:** Review Toy Division's `the-robot-panel` dissent flags, Beverly's inspector callbacks, and the moral effect of product decisions. Ensure no answer is offered without setup and no callback requires a flag obtainable only later in a run.

**Hard checks:** 2-4 routes per card; same run seeded deterministic, no clean wins; accurate Risky/Routine/Dire target 9/7/11; validate canonical pack, generate exact FLAG-MAP, sync Kind Robots snapshots, typecheck, simulation, phone/desktop layout. Preserve all existing art and images. Avoid conflicting with shifting-desks t-034 Wellness/Sub-Level tone-ladder work. Keep user-facing publication within approved scope and report deploy separately.

This should be the next independently claimable task, not a duplicate of t-035.

Conductor PR #6467 has merged at c17ec700b4ca6d56a97b9872863cd20ec24d28a1, after Worker PR CI, security and 2933 Python tests passed. Companion kind_robots PR #3996 has all story snapshots stamped to this source and is under final CI. Repaired six earlier-choice continuities and added 26 ending paragraphs; final completion waits for app checks and merge.

Pass II complete: Conductor PR #6467 merged as c17ec700b4ca6d56a97b9872863cd20ec24d28a1 after 2933 Python tests, security and all Worker CI; Kind Robots PR #3996 merged as d943618bb6582fcfc2bbbef2e6b1f8ea65849926 after all 14 workflows completed green. The PR closes issue #3994. Shipped 25 Records prose improvements, six reachable Toy callbacks, 26 flag-aware epilogue passages, verified exact flag map; no ArtJobs, DB migrations or app visual layout edits. No Vercel preview found; Alexandria production deploy remains unverified.
<!-- note:end t-036 -->

## t-037 — Narrative pass III: reviews remember employee history and Board endings

<!-- note:begin t-037 -->
Silas, 2026-10-21 PT: "sounds great, keep it up" after passes I and II.
Improve Records and Toy Division mandatory reviews with gated choices that
recognize prior actions, then add final Board ending acknowledgements tied
to the actual choices. Preserve seeded engine behavior, validators and art.
Keep Wellness/Sub-Level Zero pack text free for independent t-034.
Source and runtime snapshots must stay synchronized and both PRs green.

Pass III merged on Conductor PR #6474 at f793d56caaf50cfd00376ef9baf44b967bde01ab (full Worker PR CI, security and handoff green) and Kind Robots PR #4006 at dfe5050368f012342049f69f7de1bf32690a79eb (all 17 applicable workflows green). Kept the seven-choice limit and added two-maximum deterministic case-file exhibits on Records and Toy review screens, plus 18 real flag-keyed Board ending passages. Canonical ending data is stamped in Kind Robots to the merged Conductor SHA. No new art jobs or database schema edits. Live Alexandria deployment and cross-device visual rendering were not verified.
<!-- note:end t-037 -->

## t-038 — Adversarial playtest follow-up: risk rewards, successor memory and gated-choice coverage

<!-- note:begin t-038 -->
Silas-directed follow-up 2026-10-22 PT after 2,000 adversarial seeded runs. Reward authored costly interventions, make safe outcomes feel consequential, make Successor terminations remembered in epilogues, and distinguish unreachable gated options from declined available ones in CI telemetry. Mirror canonical Conductor encounter changes into Kind Robots runtime; preserve no-clean-wins, source parity and all eleven endings.

Canonical source PR silasfelinus/conductor#6490 merged d88e1a1f2cb13124fb7976b739ad0fd74372c6c4 and runtime PR silasfelinus/kind_robots#4021 merged 14a1b7762b8e1f1558b52ab4cdb756e2cc45563f. Added four success-only risky Forms with visible hints, persistent successor and choice consequences, and split 26 unpicked routes into 9 never offered versus 17 offered but not picked. Tested 2,000 seeded runs, 0 engine violations, all 11 endings. Conductor 25/25 and Kind Robots 23/23 GitHub check runs completed successfully or intentionally skipped. No external promotion or production deployment performed.

Implemented and merged Conductor PR #6490 and Kind Robots PR #4021. All 25 Conductor and 23 application GitHub checks passed or were intentionally skipped. Canonical and runtime reward manifests are byte-identical on main. New risk awards and epilogue receipts shipped to main, with a green 2,000-run adversarial playtest (zero softlocks and all eleven endings observed). Browser rendering and Alexandria production deployment remain unverified. Wider public promotion stays gated by t-020.
<!-- note:end t-038 -->

## t-039 — Adversarial pass III: discoverable prerequisite chains and earned callbacks

<!-- note:begin t-039 -->
Silas, 2026-10-22 PT: approved follow-through on Shifting Desks adversarial playtest. Examine the nine never-offered conditional routes. Preserve original unlocks and no-clean-wins, but establish new earned alternate discovery paths with honest narrative cues and matching canonical/runtime source data. Add deterministic source-to-target gate tests and compare standard simulated choice coverage. No public promotion, deployment or art generation.

Conductor PR #6494 merged fd58fbd13efb7f30439e9e365b08956f273fffa8 after all 25 check runs passed or were intentionally skipped. Kind Robots PR #4025 merged 619f791a070773fbda7474c7a9aeea1a1bca3eec after all 23 check runs passed or were intentionally skipped. Nine earned alternate prereq story chains, visible hints, distinct ending callbacks and tests added with canonical and runtime data byte-identical. Standard 2000-run adversarial test reduced never-offered choices from nine to two, never-picked from 26 to 24, without engine violations, stalls or losing any of eleven endings. No production deployment or promotion verified.

Canonical Conductor PR #6494 and Kind Robots PR #4025 merged, 25 and 23 respective check runs green or intentionally skipped. Original hidden routes retained, nine alternative earned clue chains and nine epilogue callbacks tested. 2,000 standard seeded runs yielded zero engine violations, zero stalls, all eleven endings and two (formerly nine) never-offered options. No verified production deployment, browser render or promotion.
<!-- note:end t-039 -->

## t-040 — First-clear Personnel Archive: persistent illustrated milestones, endings and run dossiers

<!-- note:begin t-040 -->
P1, owner directive 2026-10-23 PT. A finished run must leave visible evidence of accomplishment, immediately and across browser reloads. First naturally reached ending unlocks an accessible one-screen Personnel Archive and clearly announces the unlock on the ending screen, with persistent navigation at the front desk and from the ending. Tabs: Milestones, Endings, Achievements, Runs (discoveries optional). Cards show art/badges, earned timestamp, progress, silhouette/redaction for locked, filled/partial for progress, distinct rare treatment without spoilers. Initial milestones: first completion, first ending, full five-department clear, first mutation, secret-society membership, successor use, Board approval, first test report, form thresholds; never award a milestone unearned. Persist bounded finished-run dossiers (end ID, job, society, mutation, floors, employee count, forms, grades, date, seed) idempotently on reload; migrate existing endingsFound/current finished save as fairly as evidence permits and never invent unseen run histories. Honor reduced motion and responsive internal gallery scroll. Existing ending-gallery collection must remain available and 11 ending IDs unchanged. Test first win, refresh, repeat win, no win, tampered saves, mobile widths.

First-clear archive and mixed test reports landed in merged silasfelinus/kind_robots#4066 on 2026-10-23 PT; its Shifting Desks gameplay contract, TypeScript typecheck, and other recorded CI workflows passed. This task's original implementation scope is complete. Ending hero/badge art, ceremony, print cabinet, full visual acceptance and real-device QA remain independent follow-ups (t-032, t-041, t-042, t-044 through t-046).
<!-- note:end t-040 -->

## t-042 — End-of-run reward ceremony: achievement unlock, milestone progress and clear run summary

<!-- note:begin t-042 -->
P1. On first win show unlocked archive call-to-action; on every finish show earned ending hero, at least one linked achievement or milestone image/card, newly earned awards without duplicate unlock spam, progress toward remaining milestones, levels and departments cleared, mutations, society, files, successors, key incidents and next-play motivation. Render rewards above fold in the one-screen end panel without stealing all story text; no fake rewards and no spoilers for unseen paths. Existing Kind Robots achievements must remain authoritative when an achievement code exists; local milestone gallery supplements rather than duplicating global account rewards. Adversarial reload/double-resolve checks.

Implemented an end-of-run reward ceremony on Kind Robots branch worker/shifting-desks-t-042-20261027T173845Z-gpt6-74a9. One-screen ending hero now shows earned and previously filed distinctions, authentic receipt stats and a non-spoiler milestone next target. Session-scoped award announcements are idempotent and do not retrigger on reload. Added pure tests for duplicate and phantom award suppression. PR and CI review in progress; no rendered art, public promotion or deployment claimed.

DONE: silasfelinus/kind_robots#4306 merged as 824302d29e22cb560c21bf137e68b20245c0b262. End-of-run Personnel File now presents larger ending art, icon-backed awarded distinction, honest departments/files/employees/forms totals, job/society/mutation and next milestone progress. Newly-earned notices are session-only and deduplicated across repeated endings/reloads. Canonical Kind Robots achievements are unchanged. Verified the full PR workflow set: Shifting Desks gameplay contract, TypeScript Type Check, Layout Contract, changed-file Prettier, art/icon safety, schema parity, all four Contract Tests shards and verifier completed successfully. No PR preview exists and this merge is not evidence of a production deploy or visual acceptance. Remaining artwork and achievement images belong to t-032/t-041, printable dossier t-044, cabinet t-045 and full QA t-046; final fun/promotion gate t-020 remains human-controlled.
<!-- note:end t-042 -->

## t-043 — Test Results: credible mixed evaluations, liabilities and sharper HR writing

<!-- note:begin t-043 -->
P1. The first human full run had Empathy 13, Ingenuity 8, Obedience 7, Spite 6, all tagged Exceptional: unfun. Keep raw grades, seed, skill gates, thresholds and engine balance unchanged. Presentation may award at most one Exceptional; others gain relative or corporate liability descriptors (e.g. Productive Liability, Admirably Compliant, Valuable in Limited Amounts), with score-dependent and rank-dependent observations, paradoxical counterbalances and different report verdicts on repeat builds. No invented stat penalties or downgrading hidden numeric rolls. Preserve level/bar accessibility. Add golden case with 13/8/7/6, all-low and tied scores, varied seeded playthrough reports and first-read humor review. Any gameplay tradeoff proposal must be separate and balance-tested before touching mechanics.

First-clear archive and mixed test reports landed in merged silasfelinus/kind_robots#4066 on 2026-10-23 PT; its Shifting Desks gameplay contract, TypeScript typecheck, and other recorded CI workflows passed. This task's original implementation scope is complete. Ending hero/badge art, ceremony, print cabinet, full visual acceptance and real-device QA remain independent follow-ups (t-032, t-041, t-042, t-044 through t-046).
<!-- note:end t-043 -->

## t-044 — Collectible printable personnel dossier with ending art, awards and run receipt

<!-- note:begin t-044 -->
P2. Print/share layout includes verified ending splash and achievement imagery, ending text, unlocked milestone(s), file number, actual job, mutation, society, departments, tests, terminations, counts and dates. Print-only styles make a useful single-page or multipage personnel souvenir rather than a cropped tab. No third-party posting by default. Verify print CSS, imagery fallback, dark/light and long notes.

Print/PDF dossier on Kind Robots branch worker/shifting-desks-t-044-20261027T182520Z-gpt6-c5f7. Genuine RunReceipt ID, completion date, stats, ending epilogue and rendered artwork fallback, real grades, local milestone dates, and detailed departments/termination incidents only where matching live run evidence exists. Print markup Teleports to body, isolates the game shell at print time and paginates long notes; mobile print control enabled. Contract assertions added. PR CI still required; self-hosted deployment and actual physical print not verified.

2026-11-01 PT: Closed stale review after verifying Kind Robots PR #4315 merged 2026-10-27T19:20Z and all 17 associated GitHub Actions workflows completed successfully. Printable personnel dossier with real archive receipts and truthful grades is on main; physical print and post-deploy visual review remain separate validation.
<!-- note:end t-044 -->

## t-045 — Personnel Archive achievement cabinet: global progress, badges and replay targets

<!-- note:begin t-045 -->
P2. Build the illustrated archive achievements wall and unify it with existing Kind Robots codes (survived review, faced Board, Sub-Level Zero) without double awarding account achievements. Show meaningful title, flavor, image/icon, unlocked date, locked silhouettes and progress. New feat codes for endings and rare achievements only after checking canonical achievement registry; optional rare foil treatment and replay prompts. Avoid security-sensitive client-only claims of server rewards.

Implemented achievement cabinet on Kind Robots branch worker/shifting-desks-t-045-20261027T183252Z-gpt6-4b8c. Distinct personnel stamp cards use saved milestone dates/progress with rare foil, earned Employee of the Month image or honest icon fallback. Account medals derive from the canonical three achievementsForGame('shifting-desks') codes, accountStore records and optional saved artwork, with explicit catalog-unavailable and queued states; no client-side award calls or fabricated achievement dates. Added replay targets and a new review action. PR CI must pass. The print-dossier t-044 PR is separately in review.

2026-11-01 PT: Closed stale review after verifying Kind Robots PR #4317 merged 2026-10-27T19:09Z and all 16 associated GitHub Actions workflows completed successfully. Illustrated Personnel Archive cabinet with honest earned medal and replay status is on main; production deployment and pixel-level visual signoff remain independently unverified.
<!-- note:end t-045 -->

## t-047 — Playbook Forge upgrade: write the missing 135th encounter

<!-- note:begin t-047 -->
Silas, 2026-10-27 PT: "Anything that is in playbook forge and has quests unwritten or art prompts unwritten should be upgraded. (Memory dungeon will take the longest and should be last). Space couch has a lot of fresh writing still in need and still looking to capture that right blend of space comedy and satire. All art prompts should be written for the appropriate engine, no metaphors for krea2." Shared bar: kind_robots PR #4308 (verifyPlaybookArtPrompts, artPromptsComplete). Forge 2026-10-27: encounters 134/135.
DONE 2026-10-27 PT: kind_robots #4326 merged as 68c89a0 after 20/20 checks. Encounters 134->135: a fourth Consent Window applicant, Nadia the night nurse, who starts her signature awake and finishes it asleep. Seeded balance holds: rebel 47.5% eliminated, coward just over 2 Successors lost. No rendered window art yet.
<!-- note:end t-047 -->

## t-050 — Shifting Desks achievement upgrade: 12 or more live achievements

<!-- note:begin t-050 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 3 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5055 (530b270), all checks green: 14 new + 3 kept = 17 (nine milestones, Kind Rewrite and Posthumous Affairs endings, every ending, Daily Memo run, all five jobs). verifyShiftingDesks now checks the three live codes remain rather than exactly three. Catalog seed succeeded.
<!-- note:end t-050 -->

## t-051 — Fail the art visual-review workflow when check_request_queue.py finds missing or duplicate Classic rerender request IDs

<!-- note:begin t-051 -->
Kaizen from reviewer merge of conductor#7316 (2026-11-12 PT). The new read-only check_request_queue.py only reports missing_from_queue and duplicates in an uploaded JSON artifact, so a CI run that finds stale or duplicated Classic rerender requests still goes green and nobody reads the result. Add a --strict flag that exits non-zero on missing_from_queue > 0 or any duplicates, use it in shifting-desks-art-visual-review.yml once the current 20 stale requests are reconciled, and cover both cases in tests/test_shifting_desks_art_request_queue.py.

Implement strict read-only Classic queue audit and focused regression coverage; defer workflow enforcement until stale queue is reconciled.

Recovered a 2026-11-12 claim after five days. No open implementation PR or Shifting Desks task branch for this queue strictness guard exists. The check_request_queue.py CLI and visual review workflow still lack --strict enforcement; resume task rather than treating claim as delivery.

Added the missing --strict CLI failure mode, regression coverage for missing, duplicate and clean request IDs, and post-artifact-upload workflow enforcement. Confirmed live art-review run 43999272773 baseline: zero unmet, zero missing and zero duplicates. Focused Conductor branch worker/shifting-desks-t-051-strict-queue-f3d8; exact-head CI to follow. No art state or renders mutated.

Merged Conductor PR #7510, squash 26f5d41d4dba4ff0c3bdf0a1fca5439e8d616fb0, exact head fcab62543ffc7012ade84d86a7322ab151ce95be. All current-head checks passed including Worker PR CI, full pytest suite, Security Audit, art visual review and handoff. Strict queue audit fails on missing or duplicate Classic request IDs after evidence artifacts have been saved.
<!-- note:end t-051 -->

## t-053 — Install Pillow in the ci.yml pytest-suite job so PIL-dependent shifting-desks art tests run instead of skipping

<!-- note:begin t-053 -->
Kaizen from the reviewer merge of conductor#7363 (2026-11-13 PT). The new tests/test_shifting_desks_private_pilot_capture.py failed suite collection because the Python test suite job installs only pytest and pyyaml. The reviewer fix importorskips PIL there and runs the tests in shifting-desks-art-visual-review.yml instead. Add Pillow to the pytest-suite install, fix or ticket any art test that newly runs and fails, and confirm the pilot capture tests report as passed, not skipped, in the full suite.

PR #7367 installs Pillow in full pytest suite so private pilot art tests execute instead of skipping. Awaiting exact-head CI; do not mark done before green checks and merge.

Verified merged Conductor PR #7367 at a24f71519c8016ea488b1da6f31e6b3f8afcdbad. Exact PR head feb312a146b6cac6c3a8bfbaaa1959c4628b47b3: Worker PR CI run 43555008422 completed success; Python test suite job 132325773204 completed success, including image-test dependencies installation and full pytest suite. Handoff template, Security Audit and task-event workflow also completed success. This closes the Pillow CI dependency task only, not t-032 art acceptance or playtest readiness.
<!-- note:end t-053 -->

## t-054 — Drop the label-mapping report_field helper in test_shifting_desks_art_readiness.py and assert report["ready"]/["catalog_ready"] directly

<!-- note:begin t-054 -->
Kaizen from the reviewer merge of conductor#7444 (2026-11-15 PT). The helper maps Markdown label strings to dict keys, an indirection that re-couples the test to report wording; direct key assertions read clearer. Test-only, one file.

Replaced label-mapping helper with direct structured readiness assertions in tests/test_shifting_desks_art_readiness.py. PR and CI verification pending.

2026-11-15 PT reviewer: merged #7449 (squash f99d648). Direct ready/catalog_ready
assertions; CI green after reviewer added the handoff template to the PR body.
<!-- note:end t-054 -->

## t-055 — Collapse the duplicate catalog_ready assertion in test_classic_and_western_have_separate_acceptance

<!-- note:begin t-055 -->
Kaizen from the reviewer merge of conductor#7449 (2026-11-15 PT). After t-054 the test asserts both `not report["catalog_ready"]` and `report["catalog_ready"] is False` a few lines apart; keep the `is False` form only. Test-only, one file.

Removed the redundant catalog_ready negative assertion while preserving the explicit False check. Implementation commit cc545503; PR verification pending.

Reviewer 2026-11-15 PT: merged conductor#7461 (squash 2b53d9c) after rewriting the PR
body to the AGENTS.md handoff template so 'Validate Worker PR handoff' passed; all other
exact-head checks green. Kaizen: t-056.
<!-- note:end t-055 -->

## t-056 — Cover the --all-styles-strict exit code of shifting_desks_art_readiness.py for both-styles-accepted and Western-blocked inventories

<!-- note:begin t-056 -->
Reviewer kaizen from the merge of conductor#7461 (t-055), 2026-11-15 PT. The readiness
tests exercise inventory() only; main()'s `--all-styles-strict` branch (exit non-zero when
catalog_ready is False) has no test, and no fixture has Classic and Western-cartoon both
accepted (ready and catalog_ready both True). Add two tmp_path cases to
tests/test_shifting_desks_art_readiness.py asserting the exit codes. Test-only, one file.

Added two main()-level tests: both styles accepted -> --strict and --all-styles-strict
exit 0; unaccepted Western variant -> --strict 0, --all-styles-strict 1. 9/9 readiness
tests pass locally.

2026-11-15 PT: merged conductor#7464 (squash 8bf66f4) with every check green after
resolving a claim/close-out roadmap conflict.
<!-- note:end t-056 -->

## t-057 — Test that enqueue_art_requests.py dry-run prints the request body size for non-targeted lanes and the subject size for sdxl-targeted lanes

<!-- note:begin t-057 -->
Reviewer kaizen from the review of the t-032 V5-verdict/SDXL-targets worker branch,
2026-11-16 PT. The branch switched the dry-run print to core.parse_size(subject size),
silently dropping lane-derived body width/height; the Reviewer restored body size when
present. Add a capsys test in tests/test_enqueue_art_requests.py covering both paths.
Test-only, one file.

Added a two-lane dry-run regression that distinguishes printed normal request geometry from the targeted inpainting subject dimensions. Scoped Conductor branch worker/shifting-desks-t-057-dry-run-size-e4c9, CI to follow; no private art submitted, linked or marked accepted.

Completed two-lane dry-run geometry regression in merged Conductor PR #7509 (merge 84d1ea7d5443d21cc95fef3b60235db6d8d22a88). Exact head 849a2ee passed Worker PR CI, Security Audit, and the rerun Worker PR handoff template. No art was submitted or linked.
<!-- note:end t-057 -->

## t-058 — Report an in-mask mean pixel difference for each captured sdxl-targeted pilot and flag near-zero changes as a no-op REDO

<!-- note:begin t-058 -->
Reviewer kaizen from merged Conductor PR #7513 (t-032 V6), 2026-11-17 PT. V6 ArtImage
274183 differed from its source by ~1.29/255 mean, found only by a manual pixel check.
Add a machine-checkable in-target-region difference to build_recovery_sheets.py's V6
capture plus a test, so a near-zero change is flagged before anyone reviews anatomy.
The metric is a no-op guard only; it never counts as KEEP. CI-only, no ArtJob submitted.

Scoped CI implementation on worker/shifting-desks-t-058-pixel-noop-gpt6-a91c8: private SDXL V6/V7 captures measure authenticated source/render deltas in requested target regions and explicitly flag near-no-op edits as REDO_NO_OP, never KEEP. Synthetic tests cover unchanged, meaningful changes, and unavailable geometry. Await exact-head PR checks before any task completion.

Merged Conductor PR #7547 at 0f60a298edbcc9d66abe58cbde10056fe2cbdd54. All eight Worker CI jobs passed, Python test suite completed successfully; Shifting Desks visual review, Security Audit, task-events and corrected handoff checks passed. Private V6/V7 source/render target-region no-op guard is recorded in evidence without automatically marking KEEP, submitting ArtJobs, or changing production links.
<!-- note:end t-058 -->

## t-059 — Retire the one-shot Downward Mobility Project-title workflow now that it has applied the rename

<!-- note:begin t-059 -->
Reviewer kaizen from merged Conductor PR #7569, 2026-11-18 PT. Run 44269967281 applied the
owner-approved title via `downward-mobility-project-title.yml`. That workflow still fires on any
push touching the handoff doc or script and would silently revert a future owner retitle to
"Downward Mobility". Remove the push trigger (or the workflow and script) and record the
applied run in the handoff, so a one-shot production write cannot replay. CI-only change.

Implemented in Conductor PR #7572: push trigger removed, workflow is manual-dispatch only, and
the applied run is recorded in the workflow header and the playtest handoff.
<!-- note:end t-059 -->

## t-041 — Deliver unique illustrated ending hero artwork and linked achievement badges for all endings

<!-- note:begin t-041 -->
P1 ART DELIVERY. Eleven authored endings already have art_prompt in canonical/runtime endings; don't re-request existing confirmed ArtJobs. Audit job/media evidence per ending ID, submit only truly missing internal art using the existing durable queue and style system, review image against ending punchline, attach accepted hero render. Employee of the Month must visibly show the identical portraits in every elevator. Design matching achievement stamps/badges with real art or honest branded fallback, never claim generated image until verified. Ending screen must display a large, unmissable image on phone/tablet/desktop and visually celebrate earned ending + achievement. Keep no-gore PG-13 and distinct ending pictures instead of one generic backdrop.
2026-12-04 PT roadmap/art sync: The ending art already exists: all 11 /images/shifting- desks/endings/<id>.webp files return 200 and are used by the ending screen, personnel file, archive and print dossier. Still to do: per-ending achievement badges for the 8 endings that lack one (only Employee of the Month, The Kind Rewrite and Posthumous Affairs have them, plus the first, three and all endings badges), and the subjective check that every Employee of the Month elevator shows the identical portraits. Verify those, then close done or narrow the task to that.
2026-12-04 PT: the 8 missing per-ending badges were submitted in art/ENDING- BADGES-2026-12-04.yaml (jobs 81100-81107: promoted-to-management, escape-through-the- ducts, roach-union-general-strike, society-coup, whistleblower, early-retirement, position-eliminated, permanent-adjournment). They copy the live badge settings from kind_robots scripts/generate_achievement_art.ts (krea2, 1024x1024, steps 8, no lettering). To wire them: (1) add 8 tier-3 entries keyed by ending id to utils/achievements/catalog/main/shifting-desks.ts, which makes 25 achievements; (2) add the ids to ENDING_ACHIEVEMENTS in utils/shiftingDesks/achievements.ts; (3) attach each curated keeper to its achievement record before achievement-catalog-maintenance runs generate:achievement-art, or it will queue duplicates; (4) update verifyGameAchievements and the verifyShiftingDesks* tests. Close t-041 once they're wired and the Employee of the Month elevator check passes.
2026-12-05 PT: DONE. Curated the eight per-ending badges in art/ENDING- BADGES-2026-12-04.yaml: 8/8 KEEP (ArtImages 286293-286300, verdicts and review notes in the ledger). Delivered by making each ArtImage public; anonymous GET /api/art/images/<id>/file returns 302 to /images/generated/2026/12/artimage-<id>-*.webp, which returns 200 image/webp (57-119 KB) for all eight. Wired on kind_robots branch wt/downward (b7acfd5d): eight tier-3 entries keyed by ending id in utils/achievements/catalog/main/shifting-desks.ts (25 achievements), added to ENDING_ACHIEVEMENTS, each with artImageId; scripts/seed_achievements.ts curatedArtFor attaches the keeper (imagePath /api/art/images/<id>/file) only to a row with no art, so the catalog-maintenance seed fills the badge before generate:achievement-art and no duplicate is queued. verifyShiftingDesksAchievements (every ending has exactly one badge, eight keepers), verifyGameAchievements (seed guard), verifyAchievementArtPromptContract and the full Shifting Desks suite pass. Employee of the Month check: the Classic hero /images/shifting-desks/endings/employee-of-the-month.webp shows the same smiling grey-suit portrait in every frame on all three elevator walls (identical); the opt-in Noir plate shows the same man in its three frames with slight face drift, acceptable. After merge, the achievement-catalog-maintenance workflow must run seed_achievements --write for the eight rows to exist; that is the normal post-merge step.
<!-- note:end t-041 -->

## t-052 — Fail verifyShiftingDesksArtStyles when a style is available while most of its reviewed renders are REDO

<!-- note:begin t-052 -->
Kaizen from the t-032 review (kind_robots#5089). Western Cartoon stayed selectable until a hand edit set phase: suspended, after 170 of 196 renders were rejected. Export the per-style KEEP/REDO counts from the conductor verdict ledger into a small kind_robots data file and make verifyShiftingDesksArtStyles.test.ts fail when a style is phase: available with more than half its reviewed renders REDO, and when a style is suspended with none. That also tells the next session when Western Cartoon can come back. Reversible; no ArtJobs, no deploy.

2026-12-05 PT: DONE on kind_robots wt/downward b7acfd5d. Conductor projects/shifting-
desks/art/export_style_verdicts.py counts KEEP/REDO per style from the latest row per
destination across art/ROUND-*.yaml (Classic 195/0, Western Cartoon 26/170; Noir has no
ledger verdicts) and writes kind_robots utils/shiftingDesks/artStyleVerdicts.json.
verifyShiftingDesksArtStyles now fails when an available style has more than half its
reviewed renders REDO, or a suspended style has none; checked both failure messages by
editing the counts. Western Cartoon can come back when its REDO count reaches 0.
<!-- note:end t-052 -->

## t-049 — Main-game standard: audit and close the gaps for Shifting Desks

<!-- note:begin t-049 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

AUDIT DONE 2026-11-12: projects/shifting-desks/STANDARD-AUDIT-2026-11-12.md holds the Met/Partial/Missing table, a proposed achievement list with award points, character-fit notes and the three smallest next PRs. Start there.

Start with the audit table from docs/agents/main-game-standard.md (title screen; settings menu; save/load and persistent progress; 12+ achievements; scrapbook; multiple endings with painted plates; customizable characters; 3+ replay hooks), marking each Met / Partial / Missing with evidence (file, route, live record). Put the table in this note and the first PR. Then close each gap in small CI-tested PRs; queue any needed ending, scrapbook or portrait art in an auto_submit ledger.

Item 7 (customizable characters) applies "in most cases": if this genre makes it a poor fit, say so in the audit with the reason and leave it for Silas rather than skipping silently.

Achievements are tracked by their own task; this one covers everything else.

Shifting Desks settings and employee customization implementation: front desk and in-play settings console; persistent text size, flip speed, contrast, reduced motion, audio-volume preferences, art style; explicit confirmed reset; per-run name, pronouns and badge-photo treatment; v5-to-v6 save migration, receipt/print/archive identity, and regression coverage. Opening a Kind Robots PR for full CI. No art, API, schema, deployment or human gate changes.

2026-11-12 PT: Silas-requested settings and employee customization merged as Kind Robots #5095, squash b23e42613e3749c69fd27a9fed81cb5c036374a2. All eight PR CI workflows completed success (Shifting Desks gameplay including migration/receipt tests, TypeScript, layout, formatting, contract shards, schema parity, architecture, Ecotone). Public front desk + in-play settings: persistent text/transition speed, contrast, reduced motion, art style and future audio volumes, explicit confirmed local reset. Per-hire name/pronouns/four badge-photo variants with stat-based jobs, v1-v5 migration to save v6, named Board dossier, Archive and print receipts, historical fingerprint preservation, Cypress scenarios at 390/768/1440. Self-hosted deploy and real browser screenshots not claimed. Remaining t-049 standard gap: richer scrapbook character/art discovery collection and any follow-up account save design; do not close complete standard until evaluated. No playtest transition, art or human t-020 gate cleared.

Opened Kind Robots PR #5111 for a saved-receipt-backed former-employee gallery in the Personnel Archive. CI pending. t-049 remains unfinished pending verification and account-save design evaluation.

Kind Robots PR #5111 merged at c91347a976dd0de2a7942995c3cd6d44ab821e8c after all seven exact-head checks passed on 2d447504f1dd60bf88a6e268de09c1c40699b2b2. Personnel Archive now shows saved former-employee dossiers. This is a partial standard increment: account-save design, complete browser playthrough, production deployment, and subjective handoff remain unverified. Return t-049 to ready, not done.

Scoped portable browser progress backup/restore implemented in kind_robots branch worker/shifting-desks-t-049-backup-c8d1. Review and CI pending; broader main-game standard remains incomplete.

Reconciled stale 2026-11-13 review: Kind Robots PRs #5111, #5115 and #5123 are merged; no open Shifting Desks PR was found. Portable backup/restore landed, but full store recovery regression coverage and browser/account-backed acceptance remain open. Return t-049 to ready for the next independent verified implementation slice.

Shifting Desks t-049 independent recovery QA slice: guarded store hydration against one localStorage getItem failure without clearing valid run, and retained existing slots without write-through on incomplete reads. Added live Pinia store regression coverage for five individually blocked keys, malformed imports, failed-write rollback and portable backup restoration. Kind Robots branch worker/shifting-desks-t-049-recovery-guard-e6c2; PR and exact-head CI pending. This does not complete account-backed saves, browser/device acceptance or art readiness, so keep t-049 open after landing.

2026-11-15 PT: Kind Robots PR #5219 merged as 047e0abcea2371fd735fe75978b9d96e3df9d7bf. Exact head 6ae3f28de77afdda25be4c0f1a17f9492d2a67b5: Shifting Desks gameplay, TypeScript, changed-file formatting, layout, schema-parity, architecture and repository contracts all completed success. Saved runs now survive unreadable neighboring browser storage without rewriting partially reconstructed records; live Pinia tests cover blocked slots, guarded backup import and rollback. Return to ready: account-backed save decision, full deployed browser/device acceptance and remaining main-game standard items are NOT verified. Art t-032/t-041 and reward t-046 remain separate blockers.

Scoped Personnel Archive Art Files gallery: show earned job, society and mutation artwork with classified locked entries; preserve validated art-unlock keys across receipt rotation and legacy saves. Kind Robots branch worker/shifting-desks-t-049-archive-art-gallery-c7e9 with test and CI integration. t-049 remains unfinished beyond this slice: account-backed save decision and deployed browser/device acceptance. Independent Shifting Desks art task t-032 remains claimed, with 14 Classic REDO paints awaiting actual correction.

Kind Robots #5227 merged on verified exact head 51f2834b9cd3aa7b16a71d8d5b28ec8665ac18d3 (all eight GitHub checks completed successful), merge ea74d2f43a30b7843637a61c8c22e441a1c98505. Art Files archive discovery/gallery, permanent unlocks, and rejected-mutation image withholding shipped to main. Further t-049 work includes account-backed save evaluation and deployed-browser acceptance; do not mark the full standard finished or claim production deploy.

Silas explicitly chose Downward Mobility as the player-facing title on 2026-11-17 PT. Scope this t-049 increment to rebranding visible UI, promotion and metadata while preserving route /play/shifting-desks, storage keys, game ids and existing art identifiers. Treat public publishing as a human gate; prepare a PR but do not deploy or silently publish.

Scoped owner-approved new display title Downward Mobility in a Kind Robots worker branch. Updated game start plate, route metadata/nav, home highlights, Advert Studio poster copy, achievements, daily shares, Playbook gallery, screen-reader metadata, SVG title and social-preview SVG lettering. Preserved /play/shifting-desks, stable game ids, art slot slug and local save keys; added linked regression assertions. This is outward-facing branding, so final publication remains the real human gate: leave the PR open for Silas, do not auto-merge or deploy. t-049's broader main-game-standard acceptance remains unfinished.

2026-12-04 PT roadmap sync: returned from review to ready. The claim sat in review since
2026-11-18 with no open PR. Since the 2026-11-12 audit these merged: #5055 (17
achievements, t-050), #5115 (progress backup and restore), #5219 (save-slot resilience)
and #5111 (Personnel Archive). Re-run the STANDARD-AUDIT table against main and close
done or narrow to the real remaining gaps, including the 2026-12-02 shared save and
quest standard tracked in t-060. kind_robots#4150 reopened for this.

2026-12-05 PT reconfirmation: re-ran the audit table against current main (STANDARD-
AUDIT-2026-11-12.md, section 'Re-run 2026-12-05'). Met: title screen, achievements (25
with art once wt/downward merges), scrapbook, endings and plates, characters, replay
hooks, console (after the t-046 fix), generated art, gameplay QA. Shared account save and
quests are t-060 (playtest_iteration). The one real remaining gap is item 11, sound and
music: there is no audio anywhere in the game, and the settings volume sliders control
nothing. Narrowed to that: add an original score and UI/gameplay cues through the existing
site audio approach, wire the existing volume settings to live volume and mute, gesture
unlock, and a test. Covered by the 2026-11-17 early-playtest waiver.

2026-12-05 PT DONE (item 11, sound and music): kind_robots commit 28161d5a on local
branch wt/sound (lead merges and opens the PR). utils/shiftingDesks/sound.ts plays six
original WebAudio loops through the shared arcade kit (utils/arcade/sound.ts): lobby hold
music, fluorescent-hum shift theme, elevator muzak, Sub-Level Zero drone, performance-
review theme and a celebratory-but-ominous severance ending. Mood changes crossfade. 24
office cues (typewriter, drawers, paper, stamps, dice, elevator ding, commendation chime,
incident klaxon, suspicion/composure/forms/Successor cues, three ending stings, milestone
fanfare) come from a pure run-state diff, so rules and replays stay silent. The settings
panel's music and effects sliders now drive live levels, and a new persisted mute switch
sits beside them in the same settings record and backup. Reduced motion lowers the score.
Audio starts on the first tap or key press, never while muted, pauses on a hidden tab,
and is a no-op without AudioContext. Evidence: new verifyShiftingDesksSound.test.ts
(settings persistence through the live store, mute/volume, crossfade, cue mapping over
160 real runs, no-throw without AudioContext), added to the gameplay workflow; all ten
Shifting Desks suites, eslint and prettier pass on the changed files. No gameplay rule
changes. Listening on a deployed build is post-gate playtest feedback, not a blocker.
<!-- note:end t-049 -->

## t-046 — Reward-layer adversarial QA across all eleven endings and screen shapes

<!-- note:begin t-046 -->
P2, independent of art delivery per Silas 2026-11-01 PT. Simulate at least 2000 seeded diverse styles; every reachable ending shows distinct payoff and a saved evidence card. Check replay rewards, correct lock/unlock progress, saved migrations, no duplicate accounts or achievements, true raw grade values, no four-Exceptional result, keyboard/screenreader, no forced page scroll at phone/tablet/desktop, and image fallback. Run mock reviews asking whether the ending and archive feel earned, funny and replayable. Do not override t-020 owner's subjective fun and promotion gate.

2026-11-01 PT: Identified an impossible first-floor secret and improbable Dale callback. Shipped candidate code: signed exit form gives policy evidence and red stapler later offers costly opt-out; prior Dale choices favor eligible future encounters, while closures still work. Added chronology/replay tests and canonical source plus quality/fun audit. Awaiting fresh PR CI and browser signoff; do not claim entire gated final acceptance.

2026-11-01 PT: Finished this review slice. Kind Robots PR #4610 merged after 14 green checks (earned chronological policy secret, Dale scenes, natural seeded tests); Conductor PR #6931 merged after full green CI (canonical clue and flag-map parity, quality/fun audit). Historical 2000-seed and 600-reward QA passes, but live Cypress showed repeated failures before timeout; browser validation and final reward/visual review remain agent-owned work independent of art. Released review claim for follow-up; t-020 human approval remains untouched.

2026-11-03 PT: Completed a scoped adversarial persistence repair candidate for Shifting Desks reward archives: distinct authored ending IDs, resilient corrupt companion keys, valid deduplicated receipts and targeted regression assertions. Kind Robots worker branch has three changed files; implementation PR and CI remain to be verified. Full browser/visual acceptance is still open.

2026-11-03 PT: Merged Kind Robots PR #4716 at 59066f604b5268904ecc76d023f11bb7913350e0 with all eight GitHub Actions workflows completed green, including gameplay QA, TypeScript, formatting, layout and contract tests. Reward/archive recovery and duplicate gallery integrity repaired with regression coverage. Remaining t-046 browser screen-width/accessibility and independent creative acceptance still require agent work; release claim for the next session, not done.

2026-11-05 PT: Adversarial reward-layer slice, art-independent. Finding: receipt IDs
were seed:ending, and every Daily Memo replay shares one seed, so a second completion
reaching the same ending was never filed, announced nothing, and the Personnel File and
Print/Save PDF showed the earlier run's receipt (75 seeded daily completions over three
days collapsed into 14 receipts). Kind Robots PR #4769 fingerprints receipts by job and
choices played, keeps legacy seed:ending receipts matching their own run (no double-
file, no award replay), routes the Personnel File and print dossier through
filedReceiptFor/sameCompletion, stops locked endings in the Personnel Archive from
loading their art under the lock overlay (spoiler leak once t-041 lands), and gives
archive progress bars progressbar semantics. Release QA also pins at most one
Exceptional label and raw grade values across 600 reward runs. All six Shifting Desks
tsx suites pass locally; vue-tsc/ESLint left to CI. Still open for t-046: browser
390/768/1440 viewport, keyboard and screen-reader acceptance, and mock
earned/funny/replayable reviews. t-020 untouched.

2026-11-04 PT: reward-layer slice merged as kind_robots #4769 (squash 9c14fef): Daily
Memo receipt collision fixed, locked endings no longer load art, archive progress bars
announced. Back to ready for the browser half: endings contract at 390/768/1440,
keyboard/screen reader, the h-52 reward panel clipping suspicion at 390px, and an
ending-specific repeat ceremony award.

2026-11-04 PT: Repeat-ceremony and reward-panel slice (patch against kind_robots
816009ae). After the first run, the Personnel File ceremony always showed "A Permanent
Position · Previously filed distinction". Now each of the eleven endings files its own
authored commendation via rewards.ts ENDING_COMMENDATIONS/ceremonyAwardFor: a first-
filing line, then a counted repeat line ("Refiled · 3rd time"). A newly earned milestone
still takes precedence, and the count comes from the receipt's archive position so a
reload never escalates it. The ending reward panel moved from a fixed h-52/sm:h-56 to
min-h-*. A headless render at 390px showed the fixed height had squeezed the "Next:"
milestone line to zero height; with the new line it grows to about 312px with nothing
clipped at 390/768/1440. ReleaseQA pins the ceremony for all 600 reward runs, all 11
natural ending saves filed three times, the fallbacks, icons and ordinals, plus a markup
guard against fixed panel heights. The dispatch-only Cypress endings contract gained an
archive-button-inside-panel check at all three widths and 11 repeat-commendation tests.
All six Shifting Desks tsx suites pass. vue-tsc on the Personnel File shows no Shifting
Desks errors. Still open for t-046: running that Cypress contract against a deploy,
real-device keyboard/screen-reader acceptance, and an independent funny/earned review of
the commendation copy. t-020 untouched.  Merged as kind_robots #4791. Back to ready for
the remaining scope.

Keyboard accessibility QA slice: shared ArrowLeft/ArrowRight/Home/End tab handler, roving focus, and labeled ARIA tabpanels in the Personnel File and Personnel Archive. Regressions added to the 3000-run Shifting Desks contract suite. Browser-device and independent humor acceptance remain open; no achievement work was changed.

2026-11-11 PT: Non-achievement keyboard accessibility QA slice MERGED as Kind Robots PR #5065 (830599d0). Personnel File and Personnel Archive tabs support ArrowLeft/ArrowRight/Home/End, roving focus and ARIA panel references, with contract regressions; all 8/8 PR workflows completed green including full Shifting Desks game suite and repository-wide lint, type, layout and contract tests. Still open: browser device-size and screen-reader acceptance, independent earned/funny/replayable writing review; t-020 human fun verdict remains untouched. Released t-046 for the next slice.

Non-achievement QA slice: archive run cards gain a direct Print / Save PDF action using the exact filed receipt; the printable dossier lists only milestones recorded by that run's completion, not medals from future runs. Regression tests cover receipt chronology, repeated print affordance and print-render timing. Other browser/accessibility checks and final human fun verdict remain open.

2026-11-12 PT: Non-achievement historical archive QA merged as Kind Robots PR #5067 (squash ff2467e03529). Completed run cards can Print / Save PDF using their own saved receipt; printable dossiers omit milestones earned after that run. Added regression contracts for historic chronology, print action and render synchronization. All 8/8 CI workflows completed green, including Shifting Desks gameplay, TypeScript, Prettier, ESLint and four-shard Contracts. The final 390/768/1440 browser review, screen-reader audit, and independent comedy/fun assessment remain agent-owned work; final t-020 human acceptance and publication stay gated. Return t-046 to ready for remaining QA.

Accessibility QA slice: all four Personnel File tab panels and the Archive panel are keyboard-focusable. Added a Cypress browser contract at 390/768/1440 for roving arrow/Home/End keyboard focus, named panels, locked ending art and archive dialog dismissal, plus release-QA template assertions. Scoped Kind Robots PR and CI to follow. Actual browser/device and human humor acceptance remain open; do not close t-046 or promote playtest.

Shifting Desks keyboard accessibility QA slice merged as Kind Robots #5094 (16689e15addf7f19b64e6365006f97bce1c276de), with all seven PR workflows completed successfully including the 2000-seed gameplay/reward QA, TypeScript, layout and contracts. Four Personnel File tab panels plus the Archive panel are keyboard-focusable, with new Cypress assertions for arrow/Home/End, archive modal and locked endings at 390/768/1440. The dispatched browser Cypress suite was NOT run against a deployed build; screen-reader/device acceptance and editorial funny/earned/replayable evaluation remain open. This task returns to ready for remaining QA. Human t-020 gate untouched; not playtest-ready yet.

Scoped CI evidence repair: correct the Actions upload-artifact multiline path so the 2000-seed release QA report and adversarial report are both retained; missing files now fail the upload. Browser and creative acceptance remain unfinished.

Recovered stale review claim 2026-11-13T161600Z-shifting-desks-t-046-p7q4: over two days old, no open Shifting Desks PR or t-046 branch in conductor/kind_robots. Prior reward QA and CI upload fix are merged; live deployed Cypress 390/768/1440, cross-device acceptance and adversarial editorial verification remain unfinished. Keep ready, not done, until actual browser evidence is checked.

Added compact-phone and wide-tablet browser coverage and repeat-ending reward reload idempotence assertions in Kind Robots commit 9198bbb1. Awaiting exact-head CI and deployed browser execution; remaining art and human-device acceptance are not complete.

2026-12-04 PT roadmap sync: returned from review to ready. The claim sat in review for
18 days with no open PR. Related work already merged: #4605 (2,000 seeded campaigns plus
reward-archive QA), #4769 (Daily Memo filing and classified locked endings) and #5065
(keyboard-accessible tabs). Reconfirm against those first: if they cover the acceptance,
close done with evidence; otherwise do only the remaining checks. kind_robots#4150
reopened for this.

2026-12-05 PT reconfirmation: DONE, with a fix pending merge. Automated evidence on
kind_robots a2f21a36 + wt/downward: 3000-run contract (11/11 endings), release QA (2000
seeded campaigns over 10 strategies, 600 reward replays, 11/11 reward endings, 600
receipts verified, 0 invariant findings, at most one Exceptional), 750-run adversarial (0
violations), backup, art discovery, achievements and clue chains all pass. First-ever run
of the dispatch-only endings browser contract against kindrobots.org (Cypress 15 /
Electron, 2026-12-05): 1 pass, every ending/keyboard/repeat-commendation test failed
because the Epilogue was never visible. Measured cause in headless Chromium: the
PlaybookRunReview panel sat beside the Personnel File and took ~330px (verdict pane 0px at
390/768/1440), and below 640px the reward art's frame w-full overrode w-[38%], growing the
reward panel to 700-770px. Fixed on kind_robots wt/downward 52b33d6f: review moved into
the verdict pane via a slot, art keeps its column, phone folder may scroll with a 10rem
pane; Release QA pins the markup. Simulated on the deployed DOM the reward panel drops to
301px at 390 and the verdict pane is 93-203px at 390/768/1440 with no page scroll; 375x667
reaches the epilogue by scrolling the folder, so the contract's compact-phone be.visible
assertions may still need a scrollIntoView. Handoff note per the 2026-11-27 owner
direction: rerun the browser-contract workflow after deploy; screen-reader/device and
comedy review stay playtest observations. t-020 untouched.

2026-12-05 PT lead check: back to ready, not done. Ran the endings Cypress contract against
a local nuxt dev server of this branch; with no database the page never fires its load
event, so all 7 tests timed out before any assertion (not evidence either way). Instead
measured with Playwright on the same build: the Epilogue article renders at 390, 768 and
1440, and at 1440 it is visible below the reward panel without scrolling. At 390x844 it
sits below the verdict inside the folder's scroll area and needs a scroll to read. Remaining:
run the browser-contract workflow against the deploy after kind_robots#6564 merges, and add
scrollIntoView to the phone be.visible assertions if they fail only for that reason. Covered
by the 2026-11-17 early-playtest waiver, so this does not hold kind_robots#4150 open.

2026-12-05 PT browser contract: DONE. cypress/public/shifting-desks-endings.cy.ts before:
48/81 passing against kindrobots.org (first full run, deployed main with #6564). After
kind_robots wt/qa 916d0980: 81/81 passing, 0 retries, against a local nuxt dev server of
that branch (no DB; /images 404ed by a proxy). The art-dependent tests (keyboard/archive
at all five shapes incl. the Art Files tab, rejected Classic illustration withheld,
art-failure fallback, saved-run reload, settings/identity at all five shapes, erase
confirmation) also pass 14/14 against kindrobots.org with real art. App fixes: below
640px the folder is the single scroll owner (the 160px verdict pane nested inside the
scrolling folder hid the epilogue behind a second scroll at 375x667); portrait tablets
take the compact headline, growing the epilogue window at 768x1024 from ~115px to
~237px. Test fixes (explained in the commit): epilogue scrollIntoView plus a new
page-never-scrolls assertion; first ending card and art header instead of whole
collections taller than the screen (Cypress centre-point check in the fixed dialog);
scrollIntoView for the discovered file in the art gallery; CDP cache disabled for the
art-failure test (memory cache bypassed the 404 intercept); /^\s*Hire on as / because
Cypress does not trim regex text. All nine Shifting Desks tsx suites pass. Not pushed;
the lead merges. Screen-reader/device and comedy review stay playtest observations.
<!-- note:end t-046 -->

## t-060 — Adopt the shared save and the daily, weekly and evergreen quest board

<!-- note:begin t-060 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game's progress lives only in the browser today. Save: list every storage key that holds its progress in utils/gameSaves/registry.ts, call the game save store's `prepare` before the game store loads and `watch` after, and mount `<kr-save-panel>` in its settings; then test a save on one device and a load on another, the device-or-account choice and a backup restore. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, mount the board on the front screen and add the game to verifyGameSaves and verifyQuests.

kind_robots#7085 merged at 5c5b7af181d72256d315f3af778f61fd928cd4e0 with every latest-head check green. Shared save registration and the Performance Objectives quest board (5 daily, 5 weekly, 7 evergreen) shipped with contract tests; full scope delivered.
<!-- note:end t-060 -->

## t-048 — Shifting Desks Roadmap — Complete Content, Art, Rewards, Adversarial QA and Final Polish

<!-- note:begin t-048 -->
FROM GITHUB ISSUE silasfelinus/kind_robots#4150 (https://github.com/silasfelinus/kind_robots/issues/4150), opened by @silasfelinus on 2026-10-25. Imported by scripts/sync_github_issues.py. Reference the canonical roadmap in implementation PRs with `Refs silasfelinus/kind_robots#4150`, never `Closes`. Keep #4150 open throughout finite build, art and QA work. Only the verified playtest handoff workflow may prefix `[FLAGGED FOR HUMAN TESTING]` and close the single master issue after Conductor lifecycle, priority, and completed finite art/build/QA evidence are confirmed; human trials and subjective approval follow *after* roadmap closure and never authorize publication.

# Shifting Desks: roadmap to completion

**Project:** `/play/shifting-desks` in Kind Robots. **Status:** ACTIVE BUILD / QUALITY, **not** awaiting human approval. **Priority:** finish outstanding art and the first-clear reward loop, then iterate on game quality until independently tested and polished. This is the durable, single **completion-tracking issue** for Shifting Desks; keep it current instead of opening competing full-roadmap issues.

**Authoritative working sources:** [Conductor roadmap](https://github.com/silasfelinus/conductor/blob/main/projects/shifting-desks/roadmap.yaml), [design brief](https://github.com/silasfelinus/conductor/blob/main/projects/shifting-desks/DESIGN-BRIEF.md), [art direction](https://github.com/silasfelinus/conductor/blob/main/projects/shifting-desks/ART-DIRECTION.md), [project steering](https://github.com/silasfelinus/conductor/blob/main/CONTROL.md), [runtime route](https://github.com/silasfelinus/kind_robots/blob/main/pages/play/shifting-desks.vue), [game engine](https://github.com/silasfelinus/kind_robots/blob/main/utils/shiftingDesks/rules.ts). Conductor's detailed task statuses take precedence over any stale checklist in this issue. When an agent is assigned Shifting Desks, read this issue and only the linked source sections relevant to their task; post major shared changes, verified evidence and links to merged PRs here. Do not flood agent prompts with the whole design bible.

## Non-negotiable finish line

A **complete, genuinely fun, illustrated, console-quality one-screen game**, not a web-form demo. Player can replay five deeply distinctive departments (3 locations each, presently 24 authored cards/department), make difficult no-clean-win decisions, discover every authored ending (currently **11**), acquire mutations/society entanglements, earn real persistent visual rewards, and keep a satisfying collectible personnel archive. Every art-facing beat should use coherent, reviewed images rather than permanent blank or generic placeholders. The last release candidate must survive adversarial simulations, browser playthroughs, accessibility/device testing, hostile save/data tests, and editorial/mocked player reviews. No outstanding actionable art, text, design, balance, or UI polish work may remain before the **Human Gate** transition.

A green PR is not proof of an Alexandria deployment or of a good player experience. Verify source, published image, actual self-hosted deployment (when authorized), and real-device/browser acceptance separately. Human approval controls final design signoff and wider promotion; human testing and wider-promotion approvals remain separate decisions documented in [POST-PLAYTEST-DECISIONS.md](https://github.com/silasfelinus/conductor/blob/main/projects/shifting-desks/POST-PLAYTEST-DECISIONS.md).

## Workstreams and completion checklist

### P0. Real art delivery and curation (finish before declaring visual completeness)
- [ ] Inventory **every required art slot** across 120 encounter cards, 15 locations, department arrivals, five boss re

[... truncated; read the full issue at https://github.com/silasfelinus/kind_robots/issues/4150]

2026-11-01 PT: In response to explicit Silas direction, began independent Shifting Desks release gameplay QA with 200 seeds for each of ten adversarial attack strategies (2,000 total) and 600 additional real reducer/reward receipt replay campaigns. Added automatic ending reachability, state invariants, archive idempotency and reload checks; CI stores an evidence artifact. This does not depend on delivered art. PR tests and browser/production acceptance pending; not a claim of whole-project completion.

2026-11-04 PT reconciliation: umbrella roadmap (kind_robots issue #4150). 11-01 QA slice
merged as kind_robots #4605, then #4716 and conductor #6931; claim stale. Checklist
incomplete, so back to ready.

Scoped UI choice-hand improvement is ready for PR/CI: more portrait artwork and legible in-card information, larger three-card layout, compact fallback for tablet and dense hands. The art/QA umbrella remains open beyond this slice.

2026-11-06 PT: Silas-directed choice-hand visual pass merged in kind_robots PR #4859 (92c68b9); all seven CI suites passed on e1faf7b. Cards now expand on desktop, display more legible intent, and use contextual encounter art when unique outcome art is absent. Tablet/dense-hand geometry stays bounded. Umbrella completion issue #4150 remains open for unique choice art, game QA and human verdict.

2026-12-10 PT finish-line audit against live production: all 192 station image slots
fetched and decoded (Nadia gap fixed with 288481), 11 ending heroes, milestone
medallions and ending badges (#7095, phone fix #7098), shared save + quests (#7085),
2000-campaign release QA with 0 stalls and all 11 endings. Device/accessibility/fun
verdicts are post-gate human playtest; t-021 remains Silas's optional creative pitch
gate.
<!-- note:end t-048 -->

## t-061 — Implement the optional Posthumous Affairs route reducer and receipt contract

<!-- note:begin t-061 -->
Owner-approved 2026-12-27 PT; source_pitch: pitches/2026-11-14-shifting-desks-posthumous-affairs.md. Authored design and card data: projects/shifting-desks/POSTHUMOUS-AFFAIRS.md and posthumous-affairs/route.json (contract simulation 1,152 paths). Mirror authored route data into Kind Robots; implement/test pure three-scene reducer, stable source receipt and pinned flags/aid context, harmful state/lasting burdens, deterministic outcomes and sidecar validation. No change to eleven existing base endings or dead-badge secret. Tests cover all choices, locked aids, malformed/stale/double choices, terminal replay and no mutation of the main RunState. No production route or UI advertising in this slice.

Kind Robots #7904 implements the authored route reducer and separate receipt and sidecar contract. Strict TypeScript and exhaustive 1,152 legal paths pass locally; hosted CI pending. No runtime UI, art, or deployment.

Reducer and isolated receipt contract merged as 0c8cdf95f347fdc708560beef3df0482a8184684. All four hosted checks, strict local type-check, and exhaustive traversal of 1,152 legal paths passed. Separate artwork and integration tasks remain.
<!-- note:end t-061 -->

## t-062 — Deliver original illustrations for the Posthumous Affairs scenes and outcomes

<!-- note:begin t-062 -->
Source: projects/shifting-desks/POSTHUMOUS-AFFAIRS.md and posthumous-affairs/route.json. Audit actual existing secret ending art (ArtImage 270388 is a candidate, not verified delivery) and catalog for reuse; retain original secret. Commission only missing 3 scene / 3 outcome slots using existing approved art lane, artwork linked with job/image IDs and verified URLs, style match, visual curation. All roles illustrated; no speculative duplicates or permanent placeholders.

Audit existing standalone illustration slots, then queue only the missing authored scenes and outcomes.

Verify approved illustrated scenes and outcome assets for playtest.

Conductor #9423 commissioned the six missing slots only. All six completed renders were visually reviewed, and Silas cleared the artwork for public use. In route order: waiting room 85319/291489, probate copier 85320/291490, exit interview 85321/291491, clean desk 85322/291492, one night strike 85323/291493, next manager 85324/291494 (ArtJob/ArtImage). Each exact content-addressed asset URL returned HTTP 200 image/webp signed out. Existing secret-ending art remains unchanged. No rerenders, queue publication or promotion. Archive integration and QA remain separate tasks.
<!-- note:end t-062 -->

## t-063 — Integrate Posthumous Files archive entry, choices and persistent saves

<!-- note:begin t-063 -->
Use existing Downward Mobility Personnel Archive and single console view; explicit opt-in after a filed ordinary Position Eliminated receipt on subsequent archive visit, never automatic or on an unqualified secret ending. Bind route reducer, authored/verified art, optional favor and mutation choices, a resume/exit path, distinct outcome receipts and spoiler-protected subcollection. Sidecar persisted through the existing store, export/import and shared save without collisions, duplicate quest/achievement awards, phantom successors or changes to core ending gallery. Legacy receipt migration with unknown aids disabled. No new game ID or public promotion.

Kind Robots branch worker/shifting-desks-t063-posthumous-archive-dot at 59807051f2f515fbb751f31256b8abc23577aa56 implements explicit archive opt-in, all three scenes and outcomes, spoiler-safe portraits, resumable sidecar, backup and shared-save registration. Real Vue/Pinia Chromium fixture at 390/768/1440 exercised touch and keyboard, locked aids, exit/resume, all three distinct outcomes, signed-out live loading of six approved portraits, hidden locked art and reload. Four reducer/map tests, one separate save fixture and independent eleven-original-ending regression passed. No deployed route, actual account-sync or physical device claim. Hosted PR checks and final t-064 handoff remain.

Kind Robots #7933 merged cf309ba73e488239dcb24306bc1d063d15b1c331 after all required exact-head checks passed. The existing Personnel Archive now opens the optional Posthumous Files only after a filed ordinary Position Eliminated receipt: three illustrated scenes, locked and optional choices, exit/resume, spoiler-safe outcome receipts, and isolated persisted progress using the existing store, backups and shared save. Real archive components rendered all outcomes and six signed-out live image bytes at 390/768/1440 with synthetic saves. Existing original secret and eleven base endings remained intact. Actual deployed front-desk smoke is tracked separately in t-064.
<!-- note:end t-063 -->

## t-064 — Verify the complete Posthumous Affairs route and preserve existing playtest behavior

<!-- note:begin t-064 -->
Exercise source receipts, all paths/outcomes, repeat taps/reloads, locked/unlocked aids, earlier choices, saved/imported legacy data, eviction, deterministic receipts, reset, quest/achievement idempotency and old 11-ending simulations. Test 390/768/1440 browser layout, keyboard/touch, actual scene/outcome art and existing public route from front desk. Record actual tests and playtest handoff; no subjective verdict or release gate inferred. Keep existing game in playtest and no automatic promotion.

Validate complete route with the signed-out production browser smoke and existing reducer/save checks.

Verified production revision cf309ba73e488239dcb24306bc1d063d15b1c331 after normal publish 52269750330. The actual public /play/shifting-desks front desk entered Personnel Archive and Posthumous Files at browser widths 390, 768 and 1440 using isolated signed-out natural synthetic Position Eliminated saves. All three distinct outcomes and six authorized public illustrations decoded; touch, keyboard, explicit opening, resume after reload, spoiler locks, and unchanged original ending ledger passed. Candidate reducer/store fixtures exercised 1,152 legal paths, aids, stale or repeated choices, receipt persistence and eviction, backup/reset, legacy and malformed sidecars; optional choices do not write base quest, ending or award counters. All 11 base endings remained naturally reachable. Keep Playtest; no subjective verdict, live account save, or physical device is claimed.
<!-- note:end t-064 -->
