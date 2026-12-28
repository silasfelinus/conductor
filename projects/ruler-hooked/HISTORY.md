# ruler-hooked — task history archive

Full `note:` prose for completed ruler-hooked tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — Confirm scope with Silas

<!-- note:begin t-002 -->
CLEARED 2026-07-06 (Silas in-session, daily standup): scope + PoC exit criteria confirmed (Prime Monster as the primary UI/structure reference). approved_by_human set per the CONTROL.md in-session clearance rule. FOR SILAS: soft checkpoint, nothing is blocked on it — you pitched this in session so it's mostly a fidelity check. Read DESIGN-BRIEF.md and confirm the PoC exit criteria. (The "prime monster" question is resolved: it's the Steam game Prime Monster, now the brief's primary UI/structure reference — card selections, navigable pre-baked screens, honestly-evil moral decisions.) TO APPROVE: set approved_by_human: true and status: done, or correct the brief in a note here. Development continues meanwhile.
<!-- note:end t-002 -->

## t-003 — Create the matching kind_robots Project (slug parity)

<!-- note:begin t-003 -->
DONE 2026-07-16 (claude-build-sxndmc). Slug parity satisfied: kind_robots Project id 95 ("Ruler Hooked") already exists with conductorSlug=ruler-hooked (verified via GET /api/projects/ruler-hooked). The friendly definition-of-done goal is now recorded in this roadmap's top-level `goal:` field (the source of truth sync_projects.py reads), so it backfills onto the live Project row on the next successful sync. A direct PATCH /api/projects/95 to set goal immediately returned 503 "Database connection temporarily unavailable" (transient DB-write outage; reads succeed) and was not retried further — the goal is captured durably and syncs automatically when writes recover. No live gameplay depends on this row (the PoC is offline-first).
<!-- note:end t-003 -->

## t-004 — Spec the play-loop data model and save system

<!-- note:begin t-004 -->
docs/data-model.md — runs, save slots (multiple named saves), kingdom health axes/sliders, region states, event/choice records, character references. Keep game content as data (JSON/YAML) so it survives a future Unreal migration. Design for offline play: state lives client side, backend is for account sync and nothing gameplay-critical. TIME PILLAR (Silas 2026-07-05, see DESIGN-BRIEF.md): no clock, hidden or shown — time-of-day is a turn-driven presentation state, and NOTHING (events, choices, content) may key off it or expire. Model it as a cosmetic cycle position advanced by actions, never wall-clock time.
<!-- note:end t-004 -->

## t-005 — Spec the environment layer compositing (regions, states, merge)

<!-- note:begin t-005 -->
docs/compositing.md — name the landscape regions (sky, treeline, far shore, village edge, castle grounds...), the states each can be in, how slider values map to states, and how layered images merge into the one play-screen image (z-order, transparent webp/png layers, optional subtle animation). Include the pitch example: warlock development vs druid preservation visibly changing a region. TIME-OF-DAY DIMENSION (Silas 2026-07-05): every region state needs time-of-day variants (day, night, plus brief transitional treats — morning dew, golden hour — that show only for a short beat before settling into day/night). Spec the variant matrix and asset naming so region-state × time-of-day stays generatable and the transitions are purely visual — never content gates.
<!-- note:end t-005 -->

## t-006 — Spec the event/character card deck format

<!-- note:begin t-006 -->
docs/decks.md — the card/deck data format for kingdom tasks and narrative arcs: trigger conditions, choices, slider effects, region effects, character hooks (kind_robots Character model — reuse existing Characters where they fit), and per-run variation so different characters/events appear on different playthroughs (example arc: the ruler's child wants to elope). Adding an arc must be a content task, not a code task.
<!-- note:end t-006 -->

## t-007 — Build the slideshow play-loop proof of concept in kind_robots

<!-- note:begin t-007 -->
Cross-repo task (kind_robots). PoC exit criteria are in DESIGN-BRIEF.md. PHASE 1 (foundation) DELIVERED + MERGED 2026-07-16 (claude-build-sxndmc): kind_robots PR #328 (MERGED) added the pure, framework-free game engine + type contracts — types/ruler-hooked.ts and utils/rulerHooked/* (seed RNG, applyEffects reducer, triggers, compositor, seeded select) plus a runtime engine.selftest.ts. Verified via isolated strict `tsc --noEmit` (exit 0) and the tsx self-test (all pass); the full vue-tsc gate could not run in-session (kind_robots toolchain OOM-restarts the sandbox) — flagged for CI. PHASE 2 (the visible play screen: Pinia store + Vue components + content bundle + wire into the /ruler-hooked #interactive slot, placeholder art) is split to t-012. Mark t-007 done once PR #328 merges AND t-012 lands the playable screen meeting all four DESIGN-BRIEF m2 exit criteria.
UPDATE 2026-07-16T21:55Z (Reviewer): PR #328 merged, but its merge commit (df89de7c) already left kind_robots `main` red on the TypeScript check — 9 pre-existing "possibly undefined" errors across applyEffects.ts/ compositor.ts/engine.selftest.ts/select.ts (GH Actions run 29536584357, confirmed by local reproduction, not an OOM artifact). t-012 (PR #329) rejected pass 1 for 3 further new errors plus needing to clean up these 9 — see t-012's retry_context. Re-added as an explicit t-007 dependency; will flip back to ready once t-012 lands with a green vue-tsc gate.
DONE 2026-07-21 (scheduled session, claude-conductor-scheduled-20260721T1214Z): both remaining conditions hold on current kind_robots main (736b663f): PR #328 is merged, and t-012 (PR #811, merged 2026-07-21) landed the playable screen. Did not just trust t-012's prior note — re-verified independently against a fresh kind_robots checkout: `npx tsx utils/rulerHooked/engine.selftest.ts` and `game.selftest.ts` both ALL PASS, and the full `npm run test` (vue-tsc --noEmit) gate is green (exit 0), so the 2026-07-16 red-main TypeScript regression this task's own note flagged is resolved. All four DESIGN-BRIEF m2 exit criteria are structurally present and wired: components/ruler-hooked/ruler-hooked-page.vue (mounted at content/ruler-hooked.md's #interactive slot) composes ruler-hooked-game.vue (playable session + event cards/narrative arc), ruler-hooked-stage.vue (composited landscape regions), ruler-hooked-health.vue, and ruler-hooked-slots.vue (multiple save slots). No kind_robots code change needed this cycle — purely a verification + bookkeeping close-out.
CORRECTION (ruler-hooked/t-013, 2026-08-10): the file named above, components/ruler-hooked/ruler-hooked-page.vue, does not exist in silasfelinus/kind_robots. The component actually lives at components/conductor/ruler-hooked-page.vue. Nuxt's flat auto-import means the app still works regardless, but a future contributor searching by the documented path would not find it. Documentation-only; no code changed.
<!-- note:end t-007 -->

## t-008 — Write the art direction doc and first landscape prompt pack

<!-- note:begin t-008 -->
docs/art-direction.md — pin the look (cartoony, goofy, exaggerated good/evil with wry twists; Monkey Island / Bakshi / Treasure Planet / Steven Universe / She-Ra references) and add the first landscape-layer prompt entries to projects/art-prompts.yaml (inspirations for ruler-hooked). Icon/card/hero entries already queued 2026-07-05. Account for the time-of-day variant matrix (t-005): each region state generates in day/night plus brief morning-dew and golden-hour treat variants — write prompts as templates (region + state + time) so the set scales without hand-writing every combination.
<!-- note:end t-008 -->

## t-010 — Polish and upgrade Ruler Hooked front-end surface

<!-- note:begin t-010 -->
RECHECK 2026-08-15 (~19:30 UTC, conductor scheduled Agent run, sched-conductor-rh-t010-20260815T1930Z): all four steps now verified complete against kind_robots main and production. (1) Art: relay is back online (relay-status API confirms agent 'Silas-PC' reporting live) -- and per curl against production, both public/images/dashboard-tabs/wonder/ruler-hooked.webp (200, image/webp, 104586 bytes) and public/images/tutorials/wonder/ruler-hooked.webp (200, image/webp, 93712 bytes) already exist and are live; the tutorial asset traces to taskmaster/t-004's earlier audit (art-prompts.yaml id asset-audit-t004-tutorial-wonder-ruler-hooked, status: done, last_art_job_id 8246) and the dashboard-tab asset is confirmed live too, so no new art request was needed. (2) tutorialCards.ts: confirmed via GitHub code search -- stores/helpers/tutorialCards.ts has the 'ruler-hooked' entry under tutorialChannels.wonder.sections with image: tutorialImage('wonder', 'ruler-hooked'), matching the live asset path. (3) Placement: utils/projectPlacements.ts PROJECT_PLACEMENTS['ruler-hooked'] = { channelKey: 'plan', tabKey: 'projects', route: '/plan/projects/ruler-hooked' } -- confirmed this repo's project-overrides.yaml ruler-hooked entry (liveUrl/channelKey/tabKey) was already corrected to match on 2026-08-14 (coat-dance/t-010 cycle's lab-channel-dissolution fix swept this project too). (4) Interactive component: components/ruler-hooked/ruler-hooked-page.vue mounts the real components/ruler-hooked/ruler-hooked-game.vue in the #interactive slot -- an offline-first, client-only playable PoC backed by a localStorage store, not a placeholder. Live spot check: https://kindrobots.org/plan/projects/ruler-hooked returns 200 with real SSR markup ("Ruler Hooked" title/content present). No kind_robots code change needed this cycle -- every remaining step from the original task note is independently confirmed done. Closing as done rather than re-arming; this task's scope was a bounded 4-step checklist (unlike the open-ended recurring bug-hunt convention used by storybook/model-builder/kapowarr's "polish" tasks), and all four are now met.
<!-- note:end t-010 -->

## t-011 — CI lint check for ruler-hooked docs cross-references and art-prompts.yaml inspirations entries

<!-- note:begin t-011 -->
Kaizen from the m1 design-doc merge (Reviewer, autonomous hourly cycle, 2026-07-16). The m1 design docs (data-model.md, compositing.md, decks.md, art-direction.md, unreal-migration.md) share vocabulary that must stay in sync by hand today: region names (treeline, far_shore, village_edge, castle_grounds), slider axes (nature, prosperity), regionOverride, and the asset-naming convention. Add a small CI check that (1) lint- validates cross-references between projects/ruler-hooked/docs/*.md stay consistent (region/axis vocabulary doesn't silently drift when one doc is edited without the others), and (2) confirms any queued projects/art-prompts.yaml `inspirations:` entries parse against the schema scripts/distribute_images.py actually reads — so a future spec/prompt edit can't silently break the art pipeline.
<!-- note:end t-011 -->

## t-012 — Ruler Hooked PoC — Phase 2: play-screen UI, store, and content bundle

<!-- note:begin t-012 -->
DELIVERED 2026-07-16 (claude-build-sxndmc) — kind_robots PR #329 (open, for review/CI). Makes /ruler-hooked playable: content bundle (utils/rulerHooked/content.ts — 4 ramp-driven regions, warlock/druid interrupt, heir-elopes arc, 4 characters, 3 rewards, 2 endings), newGame/loop/save (pure), the Pinia store, and 5 Vue components wired into ProjectFrontPage's #interactive slot. Placeholder art via state-coloured bands + the asset fallback ladder for real webp. VERIFIED (given the kind_robots vue-tsc toolchain OOMs this sandbox): strict isolated tsc over engine+logic+store (exit 0), headless engine.selftest + game.selftest all pass — proving the four DESIGN-BRIEF m2 exit criteria at the logic layer — and all 6 SFCs compile via @vue/compiler-sfc. CI to confirm the full vue-tsc pass. When #329 merges, set t-012 AND t-007 to done. Original plan below. Cross-repo (kind_robots). Phase 2 of the PoC, on top of the Phase-1 engine foundation landed in kind_robots PR #328 (MERGED; types/ruler-hooked.ts + utils/rulerHooked/*). Build the visible play screen and make it playable: (1) stores/rulerHookedStore.ts — a Pinia setup-store holding the active RunSave, wrapping the engine + a localStorage SaveStore (multi-slot; reuse the stores/compositionStore.ts safeGet/SetLocalStorage + canUseDom idiom — the app has no IndexedDB/persist plugin); fish(), resolveChoice(), slot new/continue/rename/delete. (2) Components (ssr:false + onMounted, like components/pages/memory-dungeon.vue): ruler-hooked-game (orchestrator), ruler-hooked-stage (layered absolute-inset-0 compositor with per-region crossfade + the assetCandidates fallback ladder), ruler-hooked-card (event card + N choices; adapt components/navigation/swipe-deck.vue / components/scenarios/choice-*), ruler-hooked-health (axis meters, fill-% like components/butterfly/single-slider.vue), ruler-hooked-slots. (3) Content bundle under content/ruler-hooked/ (or assets) loaded via the stores/helpers/snapshotLoader.ts import.meta.glob idiom: regions manifest, the warlock/druid interrupt deck, the heir-elopes arc, >=2 Characters, 1 SKILL + 1 ITEM Reward, endings. (4) Wire ruler-hooked-game into components/conductor/ruler-hooked-page.vue's #interactive slot. Placeholder art is fine (reuse the 9 staged /images/ruler-hooked/*.webp + gradients). DONE when the four DESIGN-BRIEF m2 exit criteria hold: playable fish->card->choice loop; >=2 regions x >=2 states composited live and responding to choices; one full character arc + the warlock/druid choice; multi-slot save/load. VERIFY with `source scripts/provision_kind_robots_deps.sh` then `npm run test` (vue-tsc) and `npm run dev` — note the kind_robots toolchain is memory-heavy and has OOM-restarted this sandbox, so run the vue-tsc/dev gate carefully. RECHECK 2026-07-21 (burst-mode session, claude-conductor-burst-20260721T1130Z): re-verified this task from scratch rather than trusting the stale retry_context above — PR #329 was actually merged directly by Silas on 2026-07-16T22:04:56Z (5 days after the pass-1 rejection at 21:55Z the same day), so the retry_context's "push a fix to PR #329" instruction was already moot. Provisioned kind_robots deps via scripts/provision_kind_robots_deps.sh and ran the real gates against current main (branch claude/keen-fermat-njvo76, in sync with origin/main): `npm run test` (vue-tsc --noEmit) exits 0 — none of the 12 type errors from the retry_context reproduce; also cross-checked kind_robots CI directly (typecheck.yml run 29821460238, conclusion success, on main tip 48ed8265). Both headless self-tests (engine.selftest.ts, game.selftest.ts) ALL PASS, confirming the four DESIGN-BRIEF m2 exit criteria still hold at the logic layer. ruler-hooked-page.vue wires <RulerHookedGame /> into ProjectFrontPage's #interactive slot, so /ruler-hooked is genuinely playable. eslint (not part of npm run test / CI, but repo convention) found 2 small pre-existing errors outside the retry_context's scope (stores/rulerHookedStore.ts prefer-const, applyEffects.ts no-dynamic-delete) — fixed both and re-verified vue-tsc/eslint/self-tests all still green; opened kind_robots PR #811 for that 2-line lint-only diff. Setting status: review (not done yet) pending that PR's merge; retry_context left in place for now per convention (removed only once this reaches done). When PR #811 merges, set t-012 to done and re-run scripts/resolve_deps.py to unblock t-007 (all its other deps — t-004, t-005, t-006 — are already done).
CORRECTION (ruler-hooked/t-013, 2026-08-10): the original plan above cited three reuse targets that never existed under those names in silasfelinus/kind_robots — components/navigation/swipe-deck.vue was never built, components/butterfly/single-slider.vue now lives at components/abandonware/butterfly/single-slider.vue, and stores/compositionStore.ts never existed (rulerHookedStore.ts ships its own localStorage handling directly, per the DELIVERED section above). Recorded here so a future contributor does not try to import nonexistent files. Documentation-only; no code changed.
<!-- note:end t-012 -->

## t-013 — Weekly site audit (2026-08-07): correct t-012's stale file paths

<!-- note:begin t-013 -->
Filed by the weekly site-audit gap scan. t-012 (done, 2026-07-21) asserts components/ruler-hooked/ruler-hooked-page.vue is "structurally present and wired" -- the file actually lives at components/conductor/ruler-hooked-page.vue (Nuxt's flat auto-import means the app still works, but the documented path is wrong). The same task cites components/navigation/swipe-deck.vue and components/butterfly/single-slider.vue as reuse patterns and stores/compositionStore.ts as a reuse idiom for local-storage persistence; none of the three exist under those names (swipe-deck.vue was never built, single-slider.vue now lives at components/abandonware/butterfly/single-slider.vue, and compositionStore.ts never existed -- rulerHookedStore.ts ships its own local-storage handling directly). Add a one-line correction addendum to t-012's note recording the actual current paths so a future contributor does not try to import nonexistent reuse targets.
<!-- note:end t-013 -->

## t-014 — Audit and expand the event/character card deck for real content depth

<!-- note:begin t-014 -->
With t-010 closed (2026-08-15), every m1/m2 task is done and the PoC (slideshow play-loop, save slots, kingdom-health compositing, real dashboard-tab/tutorial art) is live at /plan/projects/ruler-hooked. m3 ("content depth, app packaging, Steam/Unreal research") is the only remaining real work: t-009 already covered the Steam/Unreal research half. This task covers the "content depth" half. Read the current event/character card deck the game actually ships with (components/ ruler-hooked/ruler-hooked-card.vue + whatever data source it draws from -- decks.md per the component's own header comment) and count how many distinct event/character cards exist versus what the design brief implies ("different characters/events appear on different runs"). If the deck is thin (a handful of cards, low replay variety), author a meaningfully larger set of new event cards in the established format -- using existing kind_robots Characters where they fit per notes_from_silas, cartoony/goofy tone with nuanced sides on each choice, each choice wired to real kingdom-health-axis and landscape-region effects (not cosmetic-only) -- and add them through the deck's real data path, not a one-off hack. If the audit finds the deck already has strong content depth, document that finding instead of inventing padding, and consider whether "app packaging" (an installable/offline PWA wrapper, distinct from the client-side localStorage offline-play that already works) is the more useful next slice for a follow-up task. DONE (conductor scheduled Agent run, kind_robots PR #1911, squash-merged 93783f2): audit confirmed the deck was genuinely thin -- utils/rulerHooked/content.ts (the real data path components/ruler-hooked/ruler-hooked-card.vue reads from) shipped exactly 1 deck (kingdom-core, 3 free-draw cards) + 1 arc (child-elopes, 3 steps) = 6 distinct cards total, plus 4 characters, 3 rewards, 2 endings -- well short of the design brief's explicit replay-variety goal. Expanded rather than documented: 10 new free-draw cards added to kingdom-core; 1 new deck (lake-mysteries, 4 cards); 2 new arcs (envoy-treaty, bog-witch-bargain), 3 steps each, same branch-into-two-endings shape as child-elopes; 7 new characters (existing 4 -- Vex, Sela, Robin, Ash -- reused across several new cards per the brief); 5 new rewards; 2 new endings (one MIXED, one SECRET). Result: 6 cards/1 arc/2 endings -> 25 cards/3 arcs/4 endings. Every new choice moves real kingdomHealth sliders and/or pins a real region state (only states already defined in the regions manifest: far_shore/treeline/village_edge) -- no cosmetic-only choices, matching the existing cards' effects structure exactly; every new interrupt card keeps the mandatory requeue: true defer path. Verified: engine.selftest.ts and game.selftest.ts both ALL PASS, vue-tsc --noEmit (repo-wide) exit 0, eslint clean, prettier --check clean, test:layout-contract holds with no new violations, git status --porcelain showed exactly one file touched (utils/rulerHooked/content.ts). All 23 kind_robots CI checks passed, mergeable_state: clean, squash-merged. App-packaging (an installable/offline PWA wrapper, distinct from the client-side localStorage offline-play that already works) was NOT built this cycle -- filed as ruler-hooked/t-015 for a future slice per this task's own note.
<!-- note:end t-014 -->

## t-015 — Ship an installable/offline PWA wrapper for Ruler Hooked

<!-- note:begin t-015 -->
DONE (conductor scheduled Agent run, 2026-08-18T18:28-scheduled-ruler-hooked-t015): shipped an installable/offline PWA wrapper for the Ruler Hooked route. Convention audit found kind_robots already has a shared, site-wide install-chrome-only @vite-pwa/nuxt convention (added for ai-art-academy/t-062/t-063/t-066, with a dedicated CI budget guard verifyPwaPrecacheBudget.ts) -- reused and extended it rather than building a ruler-hooked-specific manifest/service-worker, per the task note's explicit preference. Two narrow nuxt.config.ts additions: (1) pwa.client.installPrompt, which was never set and left the shared $pwa composable's beforeinstallprompt/install() flow permanently dead site-wide -- enabling it is what makes an install affordance possible anywhere, though only ruler-hooked-page.vue actually renders the UI for it; (2) pwa.workbox.runtimeCaching, one NetworkFirst cache entry scoped by regex to exactly /plan/projects/ruler-hooked's document (maxEntries: 1), closing the real gap -- the game already played fully offline via localStorage once loaded, but a hard reload with network off failed because Nitro does not give SSR HTML the long-lived cache headers hashed build assets get. Did not touch globPatterns (still icons/manifest only, confirmed by the unchanged-and-passing precache budget check) and did not attempt a site-wide PWA conversion, per the task's narrow-first-slice instruction. Added an explicit Install/Not-now banner in components/conductor/ruler-hooked-page.vue. Verified: production build succeeds; manifest.webmanifest unchanged; sw.js precache list unchanged plus the new NetworkFirst registerRoute entry; vue-tsc --noEmit clean; eslint on changed files clean and the repo lint ratchet holds (339 problems, -53, no rule regressed); verifyPwaPrecacheBudget.ts passes locally and in CI. NOT verified (no real browser in this sandbox): an actual beforeinstallprompt event/native install dialog, or a real network-disabled reload-after-first-visit check -- flagged explicitly in the PR body per this task's own honesty discipline. One transient CI anomaly (Contract Tests job hung 15+ min at checkout on first run, unrelated to this diff, confirmed by a clean ~2.5min re-run) resolved via cancel+rerun. kind_robots PR #1939 (squash bd1e6d9f), all 28 checks green, merged. Deliberately left for follow-up: site-wide PWA conversion, caching Nuxt Content's data-fetch path for offline client-side SPA navigation into the route, and install-prompt UI on any other route.
<!-- note:end t-015 -->

## t-016 — Generate the concept-art batch that pins the look for full-game production

<!-- note:begin t-016 -->
FOR SILAS: 25 concept pieces are rendering right now on the home box (ArtJobs 9910-9934) and will appear at https://media.acrocatranch.com/images/ruler-hooked/ — 14 under concept/ and 11 under characters/. This is the batch you asked for on 2026-08-26 ("start as concept pieces... our art generator is unused").
What it contains: four full lakeside vistas of the same monarch fishing at day / golden hour / night / dawn, so you can see the time-of-day cycle read as one place; three kingdom poles showing the nature-vs-development hue axis end to end (preserved, prosperous, developed-by-warlock); four story beats (the courier interrupting a cast, the Vex-vs-Sela standoff, landing an absurd fish, sneaking past the courtiers); three UI concepts (event-card scene, Fishopedia specimen plate, title screen); and a portrait of all eleven cast members from the shipped content bundle, archetype-then-twist per docs/art-direction.md.
TO APPROVE: look at the batch and say whether the house look is right. If it is, set approved_by_human: true and status: done — that unblocks t-018 (the 37-piece environment matrix) and every production batch after it. If it is not, say what is wrong in a note and the prompts get corrected in one place: STYLE_TAIL / CAST_LOOK / SCENE_CONCEPTS in scripts/build_ruler_hooked_art_queue.py, which is the single source these prompts are generated from. Nothing is hand-typed, so a style correction is one edit and a re-run, not 25 rewrites.
APPROVED (Silas, in session 2026-08-26, verbatim): "I really love the art assets created, they hit the intended vibe perfectly." All 25 pieces rendered and are live under https://media.acrocatranch.com/images/ruler-hooked/. The house look defined in docs/art-direction.md is now settled and every subsequent batch inherits it, so later art batches do not each need their own look gate.
ONE CRITIQUE, carried forward, verbatim: "My only critique is that the ruler should absolutely not always be male in our mockups, and we will need to add a character creator element that lets the user pick body shapes, skin color, and ruler title, etc." Correct, and self-inflicted: this batch pinned a single monarch across all four time-of-day vistas so the cycle would read as one person in one place, and paid for that consistency by making every hero mockup a king. Split into t-020 (the art fix, plus ruler cosmetic presets) and t-021 (the character creator itself).
<!-- note:end t-016 -->

## t-017 — Resolve the region-layer format contract before rendering the environment matrix

<!-- note:begin t-017 -->
Two shipped specs disagree about what a region layer file actually is, and they cannot both be satisfied by one rendered image. docs/art-direction.md §2 (t-008) specifies every layer as a full-play-screen image with everything outside its own depth band transparent, registered so layers stack into one frame. What actually shipped in kind_robots components/ruler-hooked/ruler-hooked-stage.vue renders each region as its own `flex-1` band inside an `h-72 sm:h-96` column — eight bands, so roughly a 20:1 strip — with the layer image as `object-cover` inside that strip. A full-frame transparent layer sent through that component is cropped to a thin slice of its own middle; a strip authored for the component cannot be generated at 20:1 by any image model.
Pick one and make the other follow: either (a) change the stage to absolutely position full-frame layers over one shared canvas, which is what the compositing spec assumed and what makes the art direction's registration and shared-key-light rules mean anything, or (b) keep banded rendering and respec the art direction to per-band crops with a generatable aspect ratio and a documented crop rectangle per region. (a) is the recommendation — it is what docs/compositing.md already describes and it does not require re-deriving the art direction — but the call is a real one, not a formality.
RESOLVED (kind_robots PR #2139) in favour of (a), the compositing spec. ruler-hooked-stage.vue now composites full-frame layers in z-order over one canvas, keeping the banded gradients underneath as the placeholder floor so the artless state and the graceful degradation are unchanged. Verified: vue-tsc exit 0, eslint clean, prettier clean, both headless self-tests ALL PASS, test:layout-contract holds. Not verified: real pixels -- no browser in this sandbox, and no layer art existed yet at the time.
Storage turned out to need no change, which was not obvious: the pipeline writes to self-hosted media while the compositor asks for a relative /images/ruler-hooked/... path, and those are the same store -- kind_robots' own images route serves /images/** from IMAGES_PATH, which in production is the mounted media root. Confirmed live rather than assumed (key-art-day.webp and characters/warlock-vex.webp both 200, byte-identical to the media origin).
DONE: kind_robots PR #2139 squash-merged 2026-08-26 (f36f87b), all 38 checks green. Unblocked t-018, whose 37 renders went out the same session.
RECONCILED 2026-08-27 (conductor scheduled Agent run): kind_robots#2139 confirmed merged (merged_by silasfelinus). Task's own note says 'Flip to done when #2139 merges' -- doing so. Unblocks t-018 (already submitted, still status: review pending its own art-render verification).
<!-- note:end t-017 -->

## t-018 — Render the 37-piece region/state/time environment matrix

<!-- note:begin t-018 -->
The full environment layer matrix implied by the live regions manifest in kind_robots utils/rulerHooked/content.ts: sky 1x3, far_shore 3x2, treeline 4x3, village_edge 3x2, castle_grounds 3x2, lake 1x2, near_bank 1, ruler 1 = 37 assets, named exactly as compositor.ts assetCandidates() resolves them ({region}-{state}[-{time}].webp under /images/ruler-hooked/).
Already implemented and verified end to end — `python scripts/build_ruler_hooked_art_queue.py --include-layers` builds all 37 from the manifest plus the docs/art-direction.md BASE strings, and its prompt contract self-check passes on every one. Deliberately not staged: it waits on t-016 (is the look right?) and t-017 (what shape is a layer file?). When both clear, this is one command plus a submit run, and the count self-updates if a region or state is added upstream.
State reconciliation (2026-08-27): status was 'review' but this task's own note says the 37-asset batch was 'Deliberately not staged' pending t-016/t-017 -- nothing was ever actually submitted for review (no PR, no ArtJob batch referencing this task), and no evidence of a submission run exists. Both dependencies (t-016, t-017) are now status: done (t-017 finished 2026-08-27T01:34Z, after this task's own claim at 23:30Z the prior day). Correcting status to 'ready' so the next session picks this up as real, now- unblocked work (run build_ruler_hooked_art_queue.py --include-layers, submit the 37 renders, verify delivery) rather than leaving it looking already-submitted-and-pending- review when it isn't.
Verified in-flight delivery (2026-08-27, this session): the 37-asset batch was already submitted to the ArtJob queue by auto-art-generate.yml automation (commit f97ccdb, 06:13:07Z) -- all 37 entries carry last_art_job_id 10020-10056, none still 'Deliberately not staged'. Spot-checked queue health via recheck_render_queue.py: PENDING=46 (all- time, spans other lanes too), RUNNING=2, no recentFailed; oldest pending age ~5.4h, engine=COMFY. Cross-checked projects/art-prompts.yaml directly: 16/37 layer entries status=done, 21/37 still status=pending (ids 10036-10056), none failed. curl-verified all 16 'done' source_urls on https://media.acrocatranch.com -- all 16 return HTTP 200 and serve real image bytes; delivery lands on self-hosted media directly per auto-art- generate.yml's design ('Kind Robots image binaries are no longer checked out or committed by this workflow'), so an empty local/git public/images/ruler-hooked is expected, not a failure signal. No code or roadmap changes needed beyond this verification -- draining normally, nothing stuck. Leaving status=ready (not done) since 21/37 assets have not landed yet; next session/automation should re-run this same spot- check and only flip to done once all 37 verify 200.
Verified delivery complete (2026-08-28, this session): all 36 environment-layer assets from --include-layers (sky x3, far_shore x6, treeline x12, village_edge x6, castle_grounds x6, lake x2, near_bank x1) return HTTP 200 with real image/webp bytes (24KB-125KB, not placeholders) at https://media.acrocatranch.com/images/ruler- hooked/<region>-<state>[-<time>].webp -- spot-checked content-type/content-length on 4, curl-verified HTTP status on all 36. The note's 37th asset ('ruler 1') is not a static layer: content.ts's own comment confirms compositor.ts's ruler special-case draws it from save.ruler.cosmetics.presetId (t-020's cosmetic presets, already approved_by_human and done), not a build_ruler_hooked_art_queue.py --include-layers entry -- --include- layers dry-run correctly emits only 36 layer entries, no 37th. Global render queue is backlogged (639 pending all-time per recheck_render_queue.py) but that is unrelated to this task -- every asset this task's own scope covers already landed before this session started. No code change; this is a verification-only close-out.
<!-- note:end t-018 -->

## t-019 — Generate species designs for the 15-fish vertical-slice roster

<!-- note:begin t-019 -->
FOR SILAS: 15 fish species designs are rendering (ArtJobs 9935-9949), one per entry in projects/ruler-hooked/fish/vertical-slice.yaml, landing at https://media.acrocatranch.com/images/ruler-hooked/fish/<slug>/bestiary.webp. Same batch and same look as t-016's concept art -- the roster merged (PR #2944) about twenty minutes before the art pipeline was staged, so it went out on the same rails rather than waiting for a cycle.
Each prompt is built from that fish's own `silhouette` and `distinction` fields, used verbatim, so the roster stays the single source: editing a species' description there and re-running regenerates its art with no prompt rewriting. The path follows docs/fish-ecology.md's art key convention (<creature-slug>/<variant>), and `bestiary` is deliberately the first variant -- it is the species design that every later presentation variant (ruler-catch-card, ruler-silhouette, lake context) derives from, and it is the one Cthulhuquarium shares.
TO APPROVE: look at the five shared-with-Cthulhuquarium species first (choirfish, parlour-rustfish, errand-guppy, moebius-crab, lamplight-angler, the-pleasant-island) and say whether each still reads as the same creature as its Ichthyonomicon version. That shared identity is the thing a regeneration is most likely to lose. Then set approved_by_human: true and status: done, or note what to change.
Soft gate, same as t-016: a look call, not a safety gate.


Release under Silas's 2026-09-07 human-gate simplification policy. Internal generated-art curation is agent-owned. Review the 15-fish species batch against docs/art-direction.md and, for the shared Cthulhuquarium species, compare directly against their Ichthyonomicon identity anchors. Regenerate only specific designs that materially drift. Once the documented house look and shared-species identity pass, close and unblock the production batches; do not require Silas to rubber-stamp every internal art batch.

PARTIAL REVIEW (conductor scheduled sweep): 13/15 species pass -- same creature as their
Cthulhuquarium Ichthyonomicon anchor (choirfish, moebius-crab, lamplight-angler, the-
pleasant-island have anchors; parlour-rustfish/errand-guppy do not yet -- 2 of
cthulhuquarium/t-073's 32 unplated species) and/or their own silhouette/distinction
text. 2 fail: choirfish rendered as one clownfish-style fish instead of the three
ribbon-finned fish its own spec and anchor require (root cause: FISH_FRAME's 'a single
fish specimen study' contradicted the multi-fish silhouette); the-pleasant-island
rendered as a fish instead of the sea turtle its anchor/species name establish (its
silhouette was the one entry naming no creature type at all). Fixed both root causes and
requeued corrected prompts for regeneration: silasfelinus/conductor#4526. Re-arming to
ready rather than closing -- a future session should re-check these two once the
corrected renders land via auto-art-generate.yml and close this task if they pass.

Re-checked before doing any work (per convention), conductor scheduled sweep 2026-09-17.
Downloaded and visually inspected both re-rendered species from
silasfelinus/conductor#4526: the-pleasant-island now reads correctly as a sea turtle
with a small tropical island growing from its back, matching its corrected silhouette --
PASSES, 14/15 species now confirmed. choirfish still fails: despite the FISH_FRAME fix
(single fish specimen study -> clean specimen study), the render is still one ornate
fish with elaborate fins rather than three separate small fish. Root cause this time is
prompt phrasing, not the frame contradiction: the prompt described the trio only in
aggregate (three slender ribbon-finned fish moving as one ascending chord) without
describing each of the three bodies individually, and this engine (krea2, cfg 1) treats
guidance as inert, so any negation would have landed as positive conditioning anyway --
there was nothing to remove, only something to add. Rewrote the choirfish entry prompt
(positive-only, no negation) to describe three individually-sized, individually-colored
fish explicitly (first/second/third, red/blue/gold throats) and reset its status to
pending in projects/art-prompts.yaml; validated with
build_ruler_hooked_art_queue.contract_violations() (clean) and repair_art_prompt_yaml.py
(not flagged). Re-arming to ready rather than closing -- a future session should check
this single remaining species once the corrected render lands via auto-art-generate.yml
and close this task if it passes.

Cycle (2026-09-20 scheduled Conductor sweep): re-checked choirfish per convention before
doing work. Confirmed via direct image fetch (media.acrocatranch.com/images/ruler-
hooked/fish/choirfish/bestiary.webp, Last-Modified 2026-08-30, predating the #4577 fix)
and visual inspection that the render is still the single ornate fish -- #4577's fix
never actually landed a corrected render. Root cause found: #4577 rewrote the prompt
directly in art-prompts.yaml (a downstream, one-off staged copy) rather than the
roster's own silhouette field in vertical-slice.yaml, which
build_ruler_hooked_art_queue.py treats as the single source of truth -- so the fix was
never durable, and the staged entry itself is gone from the file now (either consumed by
a prior submission that rendered the OLD text, or never actually submitted -- unclear
which, but either way there was no ruler-hooked-fish-choirfish entry in art-prompts.yaml
at session start). Fixed durably this time: rewrote vertical-slice.yaml's choirfish
silhouette to explicitly describe three individual fish (first/second/third,
red/blue/gold throat patches) instead of only in aggregate, kept the distinction field
positive-only (avoided repeating the earlier negation mistake -- this engine runs at cfg
1, where negations land as positive conditioning), and re-staged a fresh ruler-hooked-
fish-choirfish entry into art-prompts.yaml via build_ruler_hooked_art_queue.py's own
fish_entries()+render_block() (single-entry only -- the script's own --write would
have staged 84 unrelated other entries across the whole project, out of scope, so
appended just this one by hand). Validated: contract_violations() clean,
check_ruler_hooked_docs.py OK, repair_art_prompt_yaml.py does not flag the new entry,
YAML re-parses (37 requests, 15 fish). auto-art-generate.yml will submit this to the
ArtJob queue on merge to main. check_render_box.py currently reports the render box DOWN
(same conductor/t-165 and t-167 relay-wedge class), so the job will queue but not render
until the box recovers -- not actionable further this cycle. Re-arming to ready; a
future session should check the new render once it lands.

Re-checked before doing more work (per convention), conductor scheduled sweep
2026-09-21. Fetched media.acrocatranch.com/images/ruler-
hooked/fish/choirfish/bestiary.webp directly: still Last-Modified 30 Aug 2026 -- the
2026-09-20 corrected re-stage (fresh ruler-hooked-fish-choirfish entry in art-
prompts.yaml, now status: done meaning submitted) has not rendered yet.
check_render_box.py reports the render box UP (recovered from the prior DOWN state).
recheck_render_queue.py: queueDepth PENDING=729/DONE=15377/CANCELLED=12937 (all-time),
oldestPending ArtJob 23040 aged ~140h, 24h windowThroughput PENDING=17 vs DONE=27 --
classified draining, not stuck; the box is slowly working through a large backlog rather
than failing. Not actionable further this cycle (transient/queue-depth, no pass
consumed). Re-arming to ready; a future session should check the choirfish render again
once it lands.

Cycle (2026-09-22, scheduled Conductor sweep): re-checked choirfish per convention.
media.acrocatranch.com/images/ruler-hooked/fish/choirfish/bestiary.webp is still
Last-Modified 30 Aug 2026 -- unchanged. Root cause of the stall found: the 2026-09-20
cycle's claim of having "re-staged a fresh ruler-hooked-fish-choirfish entry into
art-prompts.yaml" never actually landed -- confirmed via a direct grep of the current
file (zero matches for "choirfish") and via the live ArtJob queue (GET
/api/art/queue?projectSlug=ruler-hooked, paged through all 487 jobs): the only
choirfish job on record is still 10128, created 2026-08-27, DONE/updated 2026-08-30 --
the pre-fix render. No second choirfish ArtJob of any status exists, so the September 20
fix was written to vertical-slice.yaml (confirmed present and correct: three individually
described fish, red/blue/gold throat patches) but the art-prompts.yaml staging half of
that cycle silently didn't take (edited in a worktree that was never committed, or lost
to a since-superseded branch -- git history here is a shallow clone so the exact commit
couldn't be traced).
Redid the staging step this cycle, this time verified end-to-end: imported
build_ruler_hooked_art_queue.py's own fish_entries()/render_block(), generated the
choirfish entry fresh from vertical-slice.yaml's current (corrected) silhouette,
confirmed contract_violations() is empty, and appended just this one entry to
art-prompts.yaml (not the full --write, which would have restaged all 15 already-rendered
fish). Verified after writing: build_ruler_hooked_art_queue.py --lane fish no longer
lists choirfish as unstaged, repair_art_prompt_yaml.py reports 0 unresolved, and
check_ruler_hooked_docs.py passes. auto-art-generate.yml will submit this to the ArtJob
queue on merge to main. Re-arming to ready; a future session should confirm a NEW
choirfish ArtJob actually appears in the queue after merge (not just assume it, per this
cycle's own lesson) and check the resulting render once it lands.

Cycle (2026-09-22, scheduled Conductor sweep, later same day): the #4991 re-stage DID land
this time and DID render -- `chore: auto-generate project art [skip ci]` (766b0b9,
2026-09-22T06:02:03Z) flipped the entry back to status: done, confirming a fresh ArtJob ran
against the fully-corrected three-fish silhouette. Downloaded and visually inspected the
result: still a single ornate fish, not three. This rules out "the silhouette wording wasn't
explicit enough" as the remaining cause -- the silhouette is now about as explicit as text
gets (first/second/third fish, individual colors) and it still collapsed to one fish.
Found the actual remaining root cause: FISH_FRAME, the frame-text constant shared by ALL 15
fish entries in build_ruler_hooked_art_queue.py, reads "a clean specimen study, THE WHOLE
CREATURE clearly visible in profile against soft open water" -- singular "the whole
creature" directly contradicts a three-body silhouette on every render, no matter how the
silhouette itself is worded, because it's appended after the silhouette/distinction text in
the same prompt. Confirmed choirfish is the only entry in vertical-slice.yaml that is a
multi-body composition (checked all 15 silhouette fields), so this never surfaced for any
other species. Fixed by adding an optional per-species `frame_override` field to the roster
schema (vertical-slice.yaml) and reading it in fish_entries() (`species.get("frame_override")
or FISH_FRAME`) instead of hardcoding FISH_FRAME -- keeps the roster as the single source of
truth and doesn't touch the other 14 species' prompts. choirfish's frame_override reads "all
three fish of the trio clearly visible together in profile against soft open water" instead
of "the whole creature". Re-generated the entry via fish_entries()/render_block(), verified
contract_violations() empty, repair_art_prompt_yaml.py 0 unresolved, check_ruler_hooked_docs.py
OK, and the local pytest suite (tests/test_art_prompt_conditional_check.py, 5 passed) after
fixing the sandbox's isolated pytest missing PyYAML (`uv tool install pytest --with pyyaml
--force`, per AGENTS.md's documented fix). Re-staged as status: pending in art-prompts.yaml.
Also audited the other two shared prompt-suffix constants (STYLE_TAIL, NO_TEXT) for the same
singular-creature contradiction -- clean, neither mentions creature count. Re-arming to
ready; a future session should confirm this render lands correctly (three distinct fish)
once auto-art-generate.yml processes it -- if it still fails despite the frame fix, the
remaining candidate is a genuine model limitation with multi-subject composition at this
engine/cfg setting, which would need a different mitigation (e.g. compositing three
single-fish renders) rather than another prompt-wording pass.

Cycle (2026-09-22, scheduled Conductor Agent run): the "genuine model limitation" theory from
the immediately-prior cycle was wrong -- the frame_override fix from #5008 never actually got
a chance to prove or disprove itself. Found the real cause by tracing the auto-art-generate.yml
push-triggered run (35714383752, 2026-09-22T10:08:59Z) job-by-job: its "Submit + wait + verify
art requests" step logged `LIVE: 0 to generate, 1 already-present, via https://kindrobots.org /
already present, will mark done: public/images/ruler-hooked/fish/choirfish/bestiary.webp`.
consume_art_requests_to_media.py's already_satisfied() only checks whether the destination file
already exists on kind_robots -- it has no concept of "this pending request wants the existing
file regenerated." Since choirfish's bestiary.webp already existed from the original 2026-08-27
render, the re-staged status: pending request was short-circuited straight to done with ZERO new
ArtJob submitted, no different from every prior cycle back to the original silhouette fix (#4991
most likely hit the exact same short-circuit, never actually rendering the corrected silhouette
either -- "confirmed... a fresh ArtJob ran" in that cycle's note was an inference from status
flipping to done, not a checked ArtJob id, and this is why). Verified independently: the
ruler-hooked ArtJob queue's most recent 200 entries (ids up to 30082, spanning back to
2026-08-27) contain exactly one choirfish job -- 10128, the original pre-fix render -- and zero
choirfish jobs created after today's 10:08:56Z merge.

Second, compounding bug found in the same PR (#5008): its diff added the corrected
label/engine/size/negative_prompt/prompt fields as NEW lines inserted into the EXISTING
choirfish entry rather than replacing its old fields, producing one YAML mapping with each of
those five keys duplicated. PyYAML's safe_load silently keeps the LAST occurrence of a
duplicate key, and the old (pre-fix, "the whole creature clearly visible in profile", singular)
block was appended after the corrected one -- so even on the rare path where already_satisfied
wouldn't have short-circuited, the effective prompt in the committed file was still the
un-fixed original. repair_art_prompt_yaml.py and check_ruler_hooked_docs.py both passed anyway
because neither validates for duplicate mapping keys.

Fixed both: deduplicated the entry (kept only the frame_override-corrected block), confirmed
via `yaml.safe_load` that exactly one ruler-hooked-fish-choirfish entry exists with the trio
prompt, and re-verified with repair_art_prompt_yaml.py (0 unresolved) and
check_ruler_hooked_docs.py (OK). Then used the pipeline's own documented escape hatch for this
exact situation -- consume_art_requests_to_media.py's --force flag, whose docstring literally
says "Use after correcting a prompt, scoped with --id-prefix" -- scoped to just this one entry
(dry-run confirmed exactly 1 entry selected, 0 already-present) and ran it live:
`python scripts/consume_art_requests_to_media.py --id-prefix ruler-hooked-fish-choirfish --force
--live --timeout 300`. This queued a genuinely new ArtJob, 30651, this time carrying the
corrected trio prompt. It did not complete within the 300s wait -- checked directly via GET
/api/art/queue/30651 afterward: still PENDING, createdAt == updatedAt, i.e. the relay never
even started it in the ~5 minutes waited, consistent with the render-relay-hang class already
tracked hard needs-human at conductor/t-165 and t-167 (render box otherwise reported UP/healthy
via check_render_box.py throughout). Left the request at status: pending with
last_art_job_id: 30651 recorded so the next cycle's rescue pass (recover_finished_submissions)
picks it up once the job actually resolves, rather than re-submitting a duplicate.

A future session should: (1) check ArtJob 30651 directly and, once it lands, visually inspect
the render for the first time against a prompt that was actually correct end-to-end -- only
then does "genuine model limitation, needs compositing" become a live hypothesis again; (2) if
30651 is itself stuck/abandoned by the relay, treat it as more evidence for the t-165/t-167
relay-hang pattern rather than anything ruler-hooked-specific; (3) consider whether
consume_art_requests_to_media.py's file-existence-only already_satisfied() deserves a narrower
fix for the general regeneration case (e.g. treating a fresh pending->done transition with no
last_art_job_id bump as suspect) -- flagged here rather than changed now, since that function is
shared across five consumer scripts (consume_art_inspirations.py,
consume_art_inspirations_to_media.py, consume_art_requests.py, consume_art_requests_to_media.py)
and a behavior change there needs its own scoped task, not a rider on this one.

Cycle (2026-09-23, scheduled Conductor Agent sweep): checked ArtJob 30651 (the choirfish
re-render queued 2026-09-22 after the prompt was corrected and deduplicated in the
source YAML). It is DONE (completed 2026-09-22T18:57:44Z, resolved by the render-relay
recovering from the t-165/t-167 hang class this cycle). Downloaded and visually
inspected the result (media.acrocatranch.com/images/ruler-
hooked/fish/choirfish/bestiary.webp, artImageId 30520): it now correctly shows three
separate, individually-sized, individually-colored ribbon-finned fish (small red throat,
mid blue throat, larger gold throat) ascending in a line, matching the roster's trio
spec and its Cthulhuquarium Ichthyonomicon anchor -- PASSES. All 15/15 species in the
vertical-slice roster now confirmed passing.\n\nFOR SILAS: all 15 fish species designs
for the vertical-slice roster are done and pass agent-side review against docs/art-
direction.md and the shared Cthulhuquarium identity anchors -- see the roadmap note's
cycle-by-cycle history for what was checked and fixed (2 species needed prompt
corrections and re-renders: choirfish and the-pleasant-island, both now confirmed
correct). Renders live at https://kindrobots.org/images/ruler-
hooked/fish/<slug>/bestiary.webp for each of the 15 vertical-slice.yaml entries.\nTO
APPROVE: spot-check a few renders (the 6 shared-with-Cthulhuquarium species are the ones
most worth a look: choirfish, parlour-rustfish, errand-guppy, moebius-crab, lamplight-
angler, the-pleasant-island) and set approved_by_human: true and status: done, or leave
notes on what to regenerate.\nWhat unblocks when you do: the production art batches that
build on this bestiary variant (ruler-catch-card, ruler-silhouette, lake context per
docs/fish-ecology.md's art key convention).

GATE TRIAGE 2026-09-30 (session 20260930T0600Z-gate-triage, requested by Silas in
session): Legitimate: a look/feel or play verdict that only Silas can give. Note:
AGENTS.md pre-approves generated art, and all 15 species pass agent review. Recommended:
Silas clears this in one line.

APPROVED by silasfelinus in session 20260930T0600Z-gate-triage (Claude Code, 2026-09-30;
recorded under CONTROL.md's human gate clearance rule): The 15 vertical-slice fish
designs are accepted.
<!-- note:end t-019 -->

## t-020 — Stop the ruler defaulting to one body; ship ruler cosmetic presets as art

<!-- note:begin t-020 -->
FOR SILAS: fixes your t-016 critique. Twelve pieces are rendering (ArtJobs 9950-9957 and 9971-9974): eight ruler cosmetic presets at https://media.acrocatranch.com/images/ruler-hooked/ruler/<id>.webp, plus four alternate key-art vistas so the hero mockups themselves are not one body.
The eight presets deliberately span everything the character creator has to cover -- King Osric (the one already rendered, kept so the approved art stays canonical), Queen Mabel (broad-shouldered, fifties, silver crop), Sovereign Wren (young, androgynous, circlet worn at the throat), Regent Halvard (very old, wiry, robes too big), Matriarch Oshun (short, round, braided crown), Chieftain Brakka (orcish, antler crown), Queen Sedge (heron-folk), and Pip (mouse-folk, barely taller than a boot). Gender presentation, body shape and size, skin, age, species, and honorific all vary. All eight share one side-on seated pose and framing, so they read as one set and swap cleanly.
CORRECTION to how this was first written up: these are the PRESET REFERENCE SHEET, not drop-in composited layer files. They came back with painted lakeside backdrops, as portraits do, so a preset cannot be dropped into the `ruler` region layer as-is -- the composited layer needs the figure alone over an empty frame. `ruler-fishing.webp` (t-018, ArtJob 10011) is the actual layer, and it renders only the hero preset. Producing a per-preset layer is part of t-021's compositor work, either by rendering each preset again under LAYER_TAIL or by matting these; the pose and framing are already consistent enough that either path works. Flagged because the first version of this note claimed one file did both jobs, and it does not.
Root cause worth keeping: the builder treated the ruler as a CONSTANT (`THE_RULER`) because a single monarch is what makes four time-of-day vistas read as one place. That is a real constraint, and the wrong solution to it. It is now `RULER_PRESETS` with a named `HERO_RULER_ID` for the matched set, so the consistency survives and the default does not.
APPROVED (Silas, in session 2026-08-26): "those rulers are better than my suggestions, no reason to stick with speciesism" -- the nonhuman presets stay, and the range is endorsed as the basis for t-021.
EXTENDED to twelve on the same message. Silas's first instinct was "six different rulers... little boy and girl, middle aged, and old", and although he then preferred the existing eight, that message identified a real gap the eight did not cover: they ran young-adult to elderly with no ruler who is actually a CHILD. That is the most on-theme age the premise has -- a kid who would rather fish than rule is not shirking, so the joke lands differently and better. Added boy-king-tobin (~8), girl-queen-marisol (~9), cub-prince-bramble (bear-cub-folk child) and elder-tortoise-yew (fills elderly x nonhuman), as ArtJobs 10012-10015. Deliberately a spread rather than a boy/girl pair: Silas flagged the binary himself ("I hate to be binary") in the same breath as asking for both, so the set answers the ask and keeps going past it.
Twelve presets now span child to centuries-old, five species, and every presentation across them. Adding a thirteenth is one dict entry plus one render, so the count is not a design commitment.
STILL OPEN, moved to t-021 rather than held here: Silas's "Not sure if that is better than doing customized overlays." That is an architecture question about how the creator composes a ruler, not about this art, and t-021 carries the recommendation.
<!-- note:end t-020 -->

## t-021 — Build the ruler character creator (body, skin, honorific, species)

<!-- note:begin t-021 -->
Silas, 2026-08-26: "we will need to add a character creator element that lets the user pick body shapes, skin color, and ruler title, etc." Cross-repo: the code lands in kind_robots, this task holds the state.
The data model already anticipates this and is not yet wired to anything. docs/data-model.md defines `ruler.honorific` (King|Queen|other, a cosmetic label) and `ruler.cosmetics` (currently `{ outfit, crownTilt }`), and newGame.ts sets defaults nobody can change. Nothing in the UI reads or writes either, and the compositor's asset scheme has no cosmetic axis at all -- `assetCandidates()` resolves `{region}-{state}[-{time}]`, so there is currently no path shape that can address "the ruler layer, but Pip".
Three pieces of work, in order: (1) Widen `ruler.cosmetics` to carry the axes Silas named -- body, skin,
    species, plus the existing outfit/crownTilt -- and widen `honorific` past
    the King|Queen|other trio to the set t-020 settles. Save-format change:
    bump `contentVersion` and make old saves load with defaults rather than
    breaking, per the brief's multiple-named-saves guarantee.
(2) Give the compositor a cosmetic axis for the `ruler` region so a preset
    resolves to its own file, with the same graceful fallback ladder the time
    variants already use -- a missing cosmetic degrades to the base ruler
    layer, never a hole.
(3) A creation screen at new-game time, and the ability to change cosmetics
    later (they are cosmetic-only by design, so there is no reason to lock
    them at creation).

t-020's twelve presets are the art this builds against, at public/images/ruler-hooked/ruler/<id>.webp. Read the list as data; do not hardcode ids, since adding a preset is one dict entry plus one render.
DECIDED (Silas, in session 2026-08-26): "Agreed on your reasoning for custom ruler images being too complex for expansion, I like custom name and honorific, your presets are fine, we can always add more, and custom should be an option." So: preset figures, free-text name and honorific, no composable overlay system, and a custom escape hatch (see CUSTOM below).
The reasoning he agreed with, kept because it is the constraint, not a preference: presets for the figure, free text for the words, and overlays only where registration is genuinely free.
A composable overlay creator (pick a body, then a skin, then a crown) needs every part drawn to a shared skeleton with consistent anchor points. Diffusion models do not produce registered separable parts -- each render reinvents the proportions, so a crown generated against one body sits wrong on the next. Getting real overlays means a deliberately drawn paper-doll set, which is an illustration commission rather than a pipeline run. That is a legitimate thing to want, and it should be chosen knowingly, not arrived at by discovering the generator cannot do it.
Presets do not have that problem, and Silas's own "art is cheap" is the reason they win: a coherent new ruler costs one dict entry and one render, the compositor already swaps whole files by key so no new compositing axis is needed, and every preset is guaranteed internally consistent because one render drew all of it. The cost is combinatorial range -- twelve fixed figures instead of a body x skin x crown product.
Two axes are free either way, and Silas confirmed both: `honorific` and the ruler's name are pure data, no art, and they are the customisation that reads as most personal. Widen `honorific` past King|Queen|other to FREE TEXT, with the twelve preset titles (King, Queen, Sovereign, Regent, Matriarch, Chieftain, Monarch, Prince) offered as suggestions rather than as the set.
If the combinatorial range turns out to matter more than the coherence, the upgrade path is additive: keep presets as base figures and add a small set of overlays that do not need tight registration (a held item, a colour tint on the robes), rather than rebuilding the figure as parts.
CUSTOM -- what "custom should be an option" can mean here. Worth stating because the obvious reading is ruled out by a design pillar: DESIGN-BRIEF.md is explicit that AI is used for asset generation DURING DEVELOPMENT and that "there are NO live LLM interactions at runtime" -- the shipped game runs with no internet. So custom cannot mean describe-your-ruler-and-we-generate-it, and it cannot mean composable parts either, since that is the overlay system just rejected.
What is left, and what this task should build: the player supplies their own ruler picture from their own device. A file picker, held locally, alongside the free-text name and honorific -- "your picture, your name, your title" is a complete custom ruler with no runtime AI, no registration problem, and no network. It also degrades correctly: a save with a custom image that is no longer readable falls back to a preset rather than to a hole, using the same ladder as the missing-art case.
Storage caveat: saves are local (rulerHookedStore.ts, localStorage) and the brief requires multiple named saves. A 768x1024 webp is roughly 80-130KB, so base64 in localStorage costs ~110-175KB per save against a ~5MB quota -- workable for a handful of saves and fragile past that. Prefer IndexedDB for the image blob with the save holding only a key, and cap or downscale on import. Do not let a custom portrait be the thing that makes save #12 fail to write.
Flagged as interpretation rather than instruction: Silas said "custom should be an option" without saying which kind, and the offline pillar is what narrows it. If he meant something else -- a request queue that generates a new preset for him during development, say -- that is a different and simpler task, and this section should be corrected rather than built around.
COLLISION NOTE + close-out (this session, 2026-08-27 ~07:50 UTC): implemented and merged the full task before noticing a different concurrent session (claude- scheduled-20260827T0830Z-rh-t021) had also claimed this task in the roadmap at 07:33:19Z -- this session had already been working the kind_robots side since well before that timestamp (started ~07:22 UTC per its own PR's first commit) and had no visibility into the roadmap claim happening concurrently, since the kind_robots implementation itself needed no roadmap edit until this close-out. Implemented all three pieces the note specifies, in order: (1) widened ruler.cosmetics to a typed RulerCosmetics (presetId/customPortraitId/reserved body-skin-species-outfit-crownTilt), bumped SAVE_SCHEMA_VERSION 4->5, migrateSave() defaults old saves to the hero preset; (2) gave the compositor a real cosmetic axis for the ruler region (resolveScene special-cases it to save.ruler.cosmetics.presetId; assetCandidates gained a fallbackState param so any preset lacking its own rendered layer gracefully degrades to the existing ruler- fishing.webp hero layer, never a hole); (3) built the creation-time picker (free-text honorific with the twelve preset titles as suggestions, a preset grid read entirely from data, and a 'use my own picture instead' file input backed by a new IndexedDB portraitStore with downscale-on-import) plus a separate in-play 'change appearance' panel, since cosmetics are cosmetic-only by design and were never meant to lock at creation. Also fixed one real gap found along the way: utils/rulerHooked/engine.selftest.ts existed but was never wired into .github/workflows/ruler-hooked.yml, so added it as a third CI step (verified it actually runs in CI on this PR). Full verification: vue-tsc clean, eslint clean, layout-contract clean (fixed one new viewport-breakpoint grid violation along the way), all three selftest scripts pass including new coverage for the cosmetic axis/fallback ladder/migration defaults, all 38 kind_robots PR checks green. Merged silasfelinus/kind_robots#2142 (squash 4cf157b). Per-preset ruler layer ART (ruler-<id>.webp) is explicitly NOT part of this task -- that is the separate async ArtJob pipeline (t-020's own note flags it as follow-up); everything here degrades gracefully until that art lands. If claude-scheduled-20260827T0830Z-rh-t021 is still active: please check main before doing further work here -- this task is genuinely done and duplicate implementation would be wasted effort.
<!-- note:end t-021 -->

## t-022 — Reward and ending illustrations from the content bundle

<!-- note:begin t-022 -->
Thirteen pieces submitted (ArtJobs 9958-9970): one object study per Reward (9 -- druid-charm, gilded-lure, buildpermit-scroll, treaty-seal, smugglers-map, mossy-hex, captains-pin, bards-ballad, nix-pearl) and one closing illustration per ending (4 -- druid-utopia, warlock-metropolis, thistlewood-empire, fishers-peace), at public/images/ruler-hooked/rewards/<slug>.webp and public/images/ruler-hooked/endings/<outcomeKey>.webp.
Prompts are built from the bundle's own fields -- a reward's `effect` line and an ending's `body` line are already one vivid sentence about the thing, so they are used as the art direction rather than paraphrased. No new look gate: t-016 settled the house style and these inherit it.
Found while writing the reward parser, and worth keeping: three of the nine rewards had `effect:` wrapped onto its own line by prettier, so a same-line regex silently matched only six and the run reported a cheerful "6 entries". A parser that returns a subset is worse than one that crashes -- the batch still stages, still renders, still looks successful, and the gap only surfaces when something reaches for a missing asset. `expect_all()` now compares the match count against the declared entry count and names what it missed, for every block this script reads.
Flip to done once the media paths are live; the ArtJob ids are recorded on each request row in projects/art-prompts.yaml.
State reconciliation (2026-08-27): all 13 media paths spot-checked live at kindrobots.org and confirmed 200 -- rewards/{druid-charm,gilded-lure,buildpermit- scroll,treaty-seal,smugglers-map,mossy-hex,captains-pin,bards-ballad,nix-pearl}.webp and endings/{druid-utopia,warlock-metropolis,thistlewood-empire,fishers-peace}.webp all resolve. Matches this task's own stated completion criterion ('Flip to done once the media paths are live'). Flipping to done.
<!-- note:end t-022 -->

## t-023 — Strip conductor project-scaffold chrome out of the product surfaces

<!-- note:begin t-023 -->
Silas, playing Ruler Hooked 2026-09-11: "I don't need the install/not now section, we should just be showing the experience... Cast and catch and rule the realm sections seem like instructions and should just be a part of a tutorial icon link. Deliverables and status does not belong, that's more of a project info section that should be redundant."
THIS IS SYSTEMIC, NOT RULER-HOOKED'S. The "DELIVERABLES & STATUS / What 100% looks like / Shipped / Up next" block is components/conductor/project-deliverables-panel.vue, rendered by components/conductor/project-front-page.vue -- a SHARED wrapper mounted by at least four product pages: ruler-hooked-page.vue, aquarium-page.vue (Cthulhuquarium), coloring-book-page.vue and scoop-cms-page.vue. Conductor's internal roadmap state is being shown to players on every one of them. cthulhuquarium/t-066 was filed as an aquarium-specific version of this same complaint ("stop rendering the project pitch as player-facing copy") and should be closed by reference to this task rather than fixed twice; its own note already flagged the possibility that the leak was in a shared wrapper.
DO: (1) Stop rendering the deliverables/status panel on player-facing product surfaces. project-front-page is genuinely useful as a shared shell -- do not delete it; give it a way to omit the project-info chrome, and have the product pages use that. Whether it stays visible on an admin/conductor view is a separate question and fine to keep. (2) Remove the PWA "Install ... to play offline / Not now" banner from ruler-hooked-page.vue's top; installability can live behind a menu item rather than a banner ahead of the game. (3) Move the "Cast & catch" and "Rule the realm" explainer cards out of the page body and behind a tutorial affordance -- a help icon opening an overlay, not two cards competing with the game for the first screen.
Check the other three surfaces while in here: what reads as harmless boilerplate on an admin CMS page reads as scaffolding left on the set when it is the first thing a player sees.
CROSS-REFERENCE CHECKED 2026-09-11, after this task was written: cthulhuquarium/t-066 already closed a DIFFERENT leak through this same wrapper and must not be re-done here. kind_robots#2623 fixed view.description preferring the live Project.description field (frozen to Silas's raw pitch dictation at scaffold time) over each page's authored fallback. That is handled and verified. What remains, and what this task owns, is the separate project-deliverables-panel.vue block rendered at project-front-page.vue:163 -- confirmed still present on kind_robots main after #2623 merged. Read #2623's diff before starting: it establishes the precedent that the right fix is to change what the shared wrapper CHOOSES to render rather than to delete the wrapper or fork per-page copies of it.
PR silasfelinus/kind_robots#2788 opened: suppresses the deliverables panel on ruler- hooked/aquarium/scoop-cms (coloring-book already had it off), moves the PWA install banner behind an icon, and moves Cast & catch / Rule the realm into a How to play dialog. eslint/vue-tsc/layout-contract/pwa-precache/kr-class-coverage all pass locally.
Merged silasfelinus/kind_robots#2788 (squash e1bfec7). Deliverables panel suppressed on ruler-hooked, aquarium, scoop-cms (coloring-book already had it off); PWA install banner replaced with an icon-triggered install; Cast & catch / Rule the realm moved into a How to play dialog. Flagged aquarium-page.vue's analogous sections pair as a possible follow-on, left untouched (out of this task's scope).
<!-- note:end t-023 -->

## t-024 — Make Ruler Hooked one navigable screen instead of a scrolled document

<!-- note:begin t-024 -->
Silas, 2026-09-11: "Things should work within a single window, not a scrolled webpage... It should all be one navigable screen. the introduction could be on a centered window, but we need a background. basically, start with the game experience ready to go."
Today the page is a long vertical document: description blurb, install banner, save slots, ruler picker, two explainer cards, deliverables panel, then eventually the actual scene and the fishing panel, then the Fishopedia. A player scrolls past project furniture to reach the game.
DO: rebuild the surface as a single-viewport experience that opens READY TO PLAY -- the scene holds the frame, the game's own panels are placed within it rather than stacked below it, and setup (new reign, ruler choice) arrives as a centered modal over a background rather than as the first rows of a document. The shell already gives a viewport-height stage; the layout contract's `one-scroll`/`no-viewport` rules and the kr-surface/kr-stage primitives are the right tools, so coordinate with interface-vision rather than inventing a parallel layout system.
Depends on t-023 in practice: most of what makes this a scrolling document is the chrome that task removes, so do that first and re-judge how much restructuring is genuinely left.
<!-- note:end t-024 -->

## t-025 — Give the ruler presets real portraits, and stop cropping the ruler art

<!-- note:begin t-025 -->
Silas, 2026-09-11: "I should see images for the various rulers, right now most are just names so i can't see what kind of ruler I'm picking" and separately "ruler image is cut off."
VERIFIED CAUSE, so nobody hunts for missing files: utils/rulerHooked/rulerPresets.ts defines 12 presets carrying only `id`, `title` and `look` (a text description). There is NO image field on the type at all. The picker is not failing to load art -- there is no art to load, and no place to put it. Two tiles in Silas's screenshot do show pictures, which come from elsewhere (user-supplied/Character art), which is why the grid reads as broken rather than as uniformly text.
DO: (1) Add a portrait slot to the preset type and produce one plate per preset, in a single consistent style -- these are a choose-your-character grid, so they must read as a set. The 12 `look` strings are already written art direction; use them. Deliver through whatever route cthulhuquarium/t-065 settled on (bundled Vite assets under assets/images/, keyed by preset id) unless a real ArtImage pipeline exists by then. (2) Fix the cropping on the large ruler portrait in the play view -- Silas's screenshot shows the King's head cut off entirely, leaving a torso and a ship's wheel. Check the aspect/object-fit against the actual plate dimensions rather than assuming a square.
Cycle (claude-scheduled-20260917T233900Z-rulerhooked-t025): part (2) of this task (the play-view cropping fix) was already shipped separately as kind_robots#2789 (components/ruler-hooked/ruler-hooked-stage.vue now uses aspect-[7/4] matching the 1344x768 layer aspect, confirmed by reading the merged file and its own header comment, which explicitly attributes the fix to this task). Remaining scope is part (1), the 12 preset portraits.
FOUND A REAL PATH BUG: scripts/build_ruler_hooked_art_queue.py's ruler_entries() wrote image_path=public/images/ruler-hooked/ruler/{id}.webp (nested), but BOTH real consumers expect the flat, hyphenated form public/images/ruler-hooked/ruler-{id}.webp: components/ruler-hooked/ruler-hooked-cosmetics-picker.vue hardcodes :src="`/images/ruler-hooked/ruler-${preset.id}.webp`" (shipped in t-021, kind_robots#2142, 2026-08-27 -- before this task existed), and utils/rulerHooked/compositor.ts's assetCandidates() builds the exact same flat rung as one of the ruler region's fallback candidates for the composited play-scene stage. So the nested path this task's own 92-entry queue-builder would have staged was never going to reach either place that reads it -- fixed in this commit (image_path and the explanatory comment); a future --write for this lane now stages the right path.
FOUND A DEEPER DESIGN GAP while verifying the fix, serious enough that I did NOT let generation proceed on it blind: the SAME flat path serves two different jobs with different requirements. The picker just needs a nice thumbnail. The stage compositor uses it as a fallback rung for the full-frame composited layer (ruler-hooked-stage.vue draws every art layer , stacked in z-order over the WHOLE canvas per t-017's resolution) -- which per art-direction.md §2 and the LAYER_TAIL contract must be 'transparent'-safe (a single depth band, rest of frame empty), or it will paint over every other region whenever it's the topmost layer. ruler_entries()'s existing prompt is explicitly a 'character sheet' reference-style portrait WITH a backdrop ('full figure visible against a simple soft painted backdrop... side-on pose') -- t-020's own note already flagged this exact style as 'not drop-in composited layer files' when the same content was rendered at the (now known to be unused) nested path back in 2026-08-26. Putting that backdrop-bearing style at the flat path fixes the picker but would risk breaking stage compositing the same way t-020 already warned against.
Confirmed via curl that 3 of the 12 flat-path files already exist on media origin (ruler-king-osric.webp, ruler-queen-mabel.webp, ruler-little-monarch-pip.webp; last-modified 2026-09-11/12 -- the exact window this task was filed), but downloaded and read king-osric's: it is a realistic painterly style completely off the established cartoony storybook house look (matches neither ruler_entries()'s own prompt nor art-direction.md), almost certainly a stalled/abandoned earlier attempt at this same task that hit the same ambiguity and stopped after 3/12. Left those 3 files alone (did not overwrite) since I have no more confidence in guessing their replacement than in the style they used.
Staged the corrected 12-entry ruler lane into projects/art-prompts.yaml (build_ruler_hooked_art_queue.py's ruler_entries() only -- deliberately NOT the other 80 not-yet-staged concept/fish/reward/ending/card entries the same --write would also produce; those are separate, unrelated scope) and submitted all 12 via consume_art_requests.py --live --submit-only --id-prefix ruler-hooked-ruler- (ArtJob ids 28694-28705, ruler_entries()'s existing backdrop-portrait prompt, at the corrected flat path). Then set their status to blocked-design-review (not pending, so no unrelated future 'drain the art request queue' cycle auto-downloads and commits them into kind_robots before the design question below is resolved) rather than letting a render already in flight go to waste.
NEXT: decide whether (a) the flat path should stay dual-purpose and ruler_entries() needs a genuinely different prompt for a proper depth-band/figure-prominent layer (matching ruler-fishing.webp's original style, not the reference-sheet framing) -- probably the right long-term answer, since it's what HERO_RULER_PRESET_ID's fallback-ladder design already assumes every preset will eventually have; or (b) split the picker onto its own asset path distinct from the stage's fallback rung, so the existing reference-sheet-style renders (this cycle's 12, or a redo) can be used for the picker without ever risking stage compositing. Once decided: either flip these 12 back to status: pending (if (a) is rejected and the current renders are accepted as-is) or resubmit with a new prompt/path (if (a) is chosen) via --force --id-prefix ruler-hooked-ruler- so the accepted-but-wrong renders don't block a redo. No visual/browser verification possible from this session -- says what was checked (curl + downloaded-and-read three images) and what wasn't (nothing rendered by this session's own 12 jobs has been viewed yet, since they were still in flight).
Correction to the previous note in this cycle: a shell quoting mistake on my end dropped the literal CSS class list from one sentence describing ruler-hooked-stage.vue (it should read: "draws every art layer absolute-positioned full-bleed with object-cover, stacked in z-order over the whole canvas"). No other content in that note is affected.
Cycle (claude-scheduled-20260921T0910Z-rh-t025): resolved the open design question from the prior cycle in favor of (a) -- the flat ruler-{id}.webp path stays dual-purpose (picker thumbnail + stage compositor fallback rung), so ruler_entries() now generates a figure-in-depth-band layer (matching REGION_BASE[('ruler','fishing')]/ruler- fishing.webp's own style, per ruler-hooked/t-017's compositing contract) instead of the reference-sheet/character-sheet portrait, at the layer's own 1344x768 (7:4) aspect instead of a 768x1024 portrait crop. Cancelled the 12 stale ArtJobs (28694-28705, still PENDING with the old style/aspect) via POST /api/art/queue/:id/cancel, removed the corresponding stale requests from art-prompts.yaml, restaged all 12 with the corrected prompt/size via build_ruler_hooked_art_queue.py, and resubmitted via consume_art_requests.py --live --submit-only --force (new ArtJob ids 30071-30082). PR: silasfelinus/conductor (this branch). Remaining scope once these 12 render and are visually spot-checked: confirm none of the 12 painted over the stage's other layers when topmost (t-017's actual failure mode for a wrong-style layer), and decide whether rulerPresets.ts needs an explicit portrait-slot field or the existing hardcoded /images/ruler-hooked/ruler-${preset.id}.webp convention in ruler-hooked-cosmetics- picker.vue already satisfies part (1)'s intent. Left status: review rather than done -- no visual verification possible from this session while the render box is down and nothing has rendered yet.
PR silasfelinus/conductor#4922 merged (squash 990f9dc): reviewed and merged in the same session per the standing 'merge when green' instruction (all 25 CI checks passed, including Ruler-hooked docs & art-prompts guards and the Python test suite). The 12 corrected ArtJobs (30071-30082) are queued but the render box is currently down, so nothing has rendered yet. Re-arming to ready rather than done: remaining scope is to spot-check the 12 renders once they land (confirm the depth-band layer doesn't paint over other stage layers when topmost) and decide whether rulerPresets.ts needs an explicit portrait-slot field or the existing hardcoded picker path convention already satisfies part (1). Releasing the claim.
Cycle (claude-scheduled-20260921T185326Z-rh-t025): all 12 ArtJobs (30071-30082) confirmed DONE via GET /api/art/queue/:id. Downloaded and visually inspected all 12 renders (4 individually, the remaining 8 as a montage): every one reads correctly as its own preset (king-osric/queen-mabel/etc. as named monarchs, heron-queen-sedge as a heron, elder-tortoise-yew as a tortoise) in the corrected depth-band layer style -- single horizontal scenery band, open flat sky filling the rest of the frame, no reference-sheet backdrop -- consistent with ruler-fishing.webp and unlikely to paint over other stage layers when composited as the topmost region. Verified all 12 are live on production self-hosted media via public HEAD (HTTP 200 at https://media.acrocatranch.com/images/ruler-hooked/ruler-<id>.webp for every id), per ops/home-server/SELF-HOSTED-MEDIA.md's direct-delivery path -- the home relay writes these directly to KR_MEDIA_IMAGES_DIR, bypassing git/kind_robots entirely, so no PR into kind_robots is needed or possible (public/images/** is git-ignored there). Marked the remaining 9 art-prompts.yaml requests status: done (3 of the 12 -- king-osric, queen-mabel, little-monarch-pip -- were already marked done from an earlier cycle; this cycle verified those 3 are also genuinely live, not just flagged done, before trusting the flag). Design question resolved: read rulerPresets.ts and ruler-hooked-cosmetics- picker.vue directly -- the picker already hardcodes `/images/ruler-hooked/ruler-${preset.id}.webp` with an onPresetImgError fallback, and RULER_LAYER_FALLBACK_STATE/HERO_RULER_PRESET_ID already document every non-hero preset degrading to ruler-fishing.webp until its own layer exists -- no new portrait-slot field needed; the existing convention already satisfies part (1) now that the 12 files are live. Part (1) and part (2) (kind_robots#2789, already merged) are both complete. Task done.
<!-- note:end t-025 -->

## t-026 — Replace the text-button fishing panel with a real timing minigame

<!-- note:begin t-026 -->
Silas, 2026-09-11, twice: "The fishing game aspect should be a sliding animation that requires stopping in the green for optimal percentage chance. These things should be visual, not text based" and "as mentioned, on the line section should be visual experience."
Today "ON THE LINE" is a text panel: species name, rarity line, a prose cue, two labelled progress bars (Landing progress, Line tension), and three buttons -- Reel / Give slack / Wait -- with a footnote explaining that "Fishing is beat-based, not twitch-based." That footnote is the design decision he is overruling. He wants an actual skill moment.
DO: build a sliding-marker timing bar with a target band -- the player stops it, and where it lands sets the outcome chance. Visual first: the bar, the band, the marker and the result should be legible without reading a word. Keep what is good underneath: the existing encounter model already has tension, progress and per-species behaviour, and the deterministic seeded resolution is worth preserving -- record the player's stop positions as the input sequence so a replay of the same seed and the same stops reproduces the same encounter. Difficulty should come from band width and marker speed, varied per species and rarity, so the 15-fish roster's `catchBehavior` strings become mechanics rather than flavour text.
Do not simply animate the existing buttons. The complaint is that the mechanic is a menu, not that the menu lacks motion.
Merged: silasfelinus/kind_robots#2800. All 47 CI checks green (Contract verifiers, TypeScript/vue-tsc, layout-contract, GitGuardian, and every Storybook/Taskmaster/facet- catalog suite -- none touch ruler-hooked but all ran clean against the change). The old three-button Reel/Slack/Wait menu is gone; the "on the line" panel is now the sliding- marker timing bar Silas asked for twice (2026-09-11). Deterministic replay preserved (same seed + same recorded stop positions -> same encounter), and rarity now drives real difficulty (band width/sweep speed) across all 15 fish, not just draw weight.
<!-- note:end t-026 -->

## t-027 — Show the fish — catch reveal art and an image-first Fishopedia

<!-- note:begin t-027 -->
Silas, 2026-09-11: "Where is the fish picture when we catch them?"
The Fishopedia reads "0/15 discovered" over tiles labelled "Unknown specimen" with placeholder circles, and landing a catch produces no image at all. A collection game whose collection has no pictures has no collection.
DO: (1) A catch-reveal moment that shows the species plate when it lands -- this is the payoff the whole encounter builds to and it currently does not exist. (2) Make the Fishopedia image-first: discovered entries show the specimen, undiscovered ones show a deliberate silhouette or sealed card rather than a grey circle, so the grid itself communicates progress.
Art dependency, and it is the real blocker: there are no fish plates in kind_robots for this game. t-019 (generate species designs for the 15-fish roster) is the open m5 task that produces them; this task consumes them. Note that conductor's cthulhuquarium art directory holds 18 species tagged `games: [cthulhuquarium, ruler-hooked]` under the shared bestiary -- check utils/rulerHooked/fish.ts's cross-game entries against what cthulhuquarium/t-065 delivered before commissioning anything new, since some of this roster may already be drawn.
Implemented via kind_robots#2949: fish bestiary art now shown in the catch-reveal card and image-first Fishopedia (lock-icon sealed card for undiscovered species, no new art needed). vue-tsc/eslint/prettier/kr-class-coverage/layout-contract/prettier-ratchet all clean.
Merged: silasfelinus/kind_robots#2949 (squash 5d51bbe). All CI green (48/48 checks including the long Contract verifiers suite).
<!-- note:end t-027 -->

## t-028 — Build the advisor and the opening — someone to meet, a reason to be here

<!-- note:begin t-028 -->
Silas, 2026-09-11: "IS there an option to deal with ruler stuff? where is our advisor? We should have an introduction."
You name a ruler, pick a look, and are dropped at a fishing rod. Nothing establishes who you are, what the realm is, what is at stake, or who is talking to you. FULL-GAME-GAP-AUDIT.md's "Characters are content references, not a finished character system" is the same finding from the engineering side.
DO: (1) An opening that frames the reign -- short, skippable, image-led, shown once per new reign in the centered setup window t-024 introduces. Not a wall of text; the premise, the realm, and the first thing that needs doing. (2) A standing advisor character who is actually present during play: portrait, voice, and reactions to what the player does, so kingdom decisions arrive from someone rather than from a system. The advisor is the natural narrator for the decision prompts in t-030 and the obvious place to put tutorial guidance so it never becomes the explainer cards t-023 is removing. (3) Whatever "ruler stuff" means concretely -- at minimum the player should be able to look at their own reign: who they are, how the realm regards them, what their choices have done so far.
Build on the audit's character-parity item rather than inventing a parallel system: seed real Character entities, map the existing content slugs, and define portrait/expression requirements so the art has a schema to target.
Built and merged (kind_robots PR #2924, squash 5318f0bf): (1) a once-per-reign opening (utils/rulerHooked/opening.ts, ruler-hooked-opening.vue) hosted in t-024's centered setup window, RunSave gains typed openingSeen (schema v5->v6, migrated); (2) a standing advisor -- Quill, the Steward -- seeded as a real CharacterRef (utils/rulerHooked/advisor.ts, ruler-hooked-advisor.vue), a pure deterministic currentAdvisorLine() reacting to endings/catches/escapes/kingdom-health, and ruler- hooked-card.vue now credits the advisor as narrator whenever a card has no authored characters (t-030's future narrator seat); (3) ruler stuff -- ruler-hooked-reign- review.vue: identity, plain-language kingdomHealth read, and choiceLog history. Character-art schema (utils/rulerHooked/characterArt.ts): 4 expressions, portrait path convention with graceful fallback, ArtJob prompt builder -- no art rendered this session (render queue backlog, explicitly out of scope). scripts/seed_ruler_hooked_characters.ts seeds all 12 ruler-hooked CharacterRefs (advisor + existing 11) into real Character/ExpressionMedia rows, sourced from content.ts; dry-run only, --write not run against production this session (additive/idempotent, safe whenever someone with DB access runs it). Verified: vue-tsc, eslint (scoped), prettier (new files), kr-class- coverage, layout-contract, all 4 utils/rulerHooked/*.selftest.ts (engine/game/encounter/new advisor.selftest.ts) -- 49/49 CI checks green. Deferred: portrait art generation, t-030 (kingdom decisions) itself -- advisor built as its narrator seat only.
<!-- note:end t-028 -->

## t-029 — Fishing rewards, treasures, and a shop worth spending them in

<!-- note:begin t-029 -->
Silas, 2026-09-11: "no shop to purchase upgrades to finishing or to upgrade the kingdom, no ability to catch treasures when fishing that might be spent at said shop on gear or the kingdom."
This is FULL-GAME-GAP-AUDIT.md's progression/economy item, which that audit already called the reason catches need "to matter beyond an integer counter." Right now a catch increments a number. There is nothing to want and nothing to spend on.
DO: (1) Treasures and haul value as a fishing outcome alongside the species itself, so a cast can produce something other than a fish and rare pulls feel different from common ones. (2) A shop with two spend directions, because Silas named both: GEAR that changes fishing (rods, lures, line -- these should visibly alter t-026's timing minigame: band width, marker speed, a second chance) and KINGDOM investment that changes the realm's state and its art. (3) Wire it to the existing kingdom-health model rather than a parallel currency: spending should move the sliders the PoC already recomposites the landscape from.
Design before building: ECONOMY-shaped decisions (what currencies exist, what a rare catch is worth, whether gear is permanent) are cheap to change on paper and expensive to change in a save format. Cthulhuquarium's data/economy.yaml + simulate_economy.py pattern -- tunable constants plus a simulation proving the curve -- is the house precedent and worth copying here.
Implemented and opened kind_robots#2934: treasure drop (rarity-scaled odds/coin range, rolled after all existing rng draws in resolveFishingCatch so it never perturbs an existing seed's fish/size/quality outcome), a GEAR_CATALOG (permanent band-width/sweep- speed upgrades snapshotted onto FishingEncounter from save.flags at buildEncounter time, so the visual timing bar and game-logic resolution never diverge), and a KINGDOM_CATALOG (spends coins to move the real kingdomHealth sliders directly, per Silas's own note -- no parallel currency). Both purchase paths spend through the existing closed Effect reducer (applyEffects.ts) -- counters for coins, flags for owned gear, sliders for kingdom investment -- no new save-mutation path. New Shop UI (ruler-hooked-shop.vue) wired into ruler-hooked-game.vue behind a coin-balance button, same modal pattern as existing dialogs. Deliberately deferred: a 'second chance' gear effect (would touch the fight state machine, not just the timing-bar profile) -- left for a follow-up rather than implemented speculatively. Verified: all 5 ruler-hooked selftests pass (new economy.selftest.ts covers treasure determinism/rarity scaling, gear-bonus summation, and purchase-via-applyEffect), vue-tsc clean, eslint clean, kr-class-coverage clean (fixed one undefined class reference), layout-contract clean, prettier-ratchet clean (new files formatted; pre-existing edited files left at prior formatting per the ratchet's forward-only contract). Not verified: live browser/visual check of the Shop modal (no PR-preview environment).
Merged: silasfelinus/kind_robots#2934 (squash b3d48ba).
<!-- note:end t-029 -->

## t-030 — Make the kingdom visible and its decisions image-led

<!-- note:begin t-030 -->
Silas, 2026-09-11: "I see no visuals of the kingdom, no interactions with populous, no ability to see text based prompts with an image that asks me to decide important things."
The PoC does recomposite a landscape from kingdom-health sliders, so a kingdom view is not starting from nothing -- but the player never meets it. Half the title is "rule the realm" and the realm is currently a set of numbers behind a fishing screen.
DO: (1) A kingdom view the player can actually go to and read: the realm's state, what changed since last turn, what is going badly. Reuse the existing composited landscape as its centrepiece rather than drawing a second representation of the same state. (2) Decision encounters that arrive as an IMAGE plus a situation plus real choices with consequences -- the card shape the design brief describes and the audit's encounter-authoring item covers. The image is not decoration here; Silas is explicit that the prompt should be visual and ask him to decide something important. (3) Populace presence: the realm should contain people who want things and react, so decisions have someone on the other side of them.
Sequence note: the encounter AUTHORING pipeline (generation/import/validation, duplicate and dead-trigger checks) is the audit's item 5 and is what makes this scale past a handful of hand-written cards. Build enough cards by hand to prove the shape, then build the pipeline before writing the full deck.
Shipped this cycle (2026-09-22, scheduled Conductor Agent run): item (2)'s decision-card slice -- kind_robots#2990 (merged). ruler-hooked-card.vue rendered every card as title/body/buttons only, ignoring the per-card art: card-<id> key decks.md already defines and the characters: slugs every card can list. Added utils/rulerHooked/cardArt.ts (an image-candidate ladder: card's own art -> featured/relaying-advisor character's neutral portrait -> plain fallback -> none, mirroring the existing region and advisor degrade ladders) and wired it into ruler-hooked-card.vue + ruler-hooked-game.vue (passes the advisor's slug through for characterless cards). New utils/rulerHooked/cardArt.selftest.ts added to .github/workflows/ruler-hooked.yml. No new art or backend work needed -- every rung already has a defined asset-path contract, this just makes the renderer use it. Verified: all 6 ruler-hooked selftests pass, full-project vue-tsc clean, eslint clean, prettier-ratchet and lint-ratchet both hold (no regression). No browser/visual check possible non-interactively -- no art has actually rendered yet for any rung (render queue backlog, tracked at conductor/t-165 and t-167), so this is a code-path verification, not a pixel one. Remaining scope, still open: item (1) a dedicated kingdom view (a place to go read realm state / what changed / what's going badly, reusing the existing composited Stage as its centerpiece rather than a second representation) and item (3) populace presence. Sequence note from the original task stands: prove the card shape by hand first (done, this cycle), then the authoring/generation pipeline before writing a full deck -- not attempted here, out of this slice's scope. Re-arming to ready for the remaining scope.
Reconciliation 2026-09-23: PR silasfelinus/kind_robots#2990 merged 2026-09-22, landing the decision-card art slice (cardArt.ts image ladder + ruler-hooked-card.vue render). Per the PR body itself, remaining scope (a dedicated kingdom view, populace presence) is intentionally left open -- returning to ready rather than done, and clearing the stale claim (check_pr_merged_drift.py flagged it stuck at claimed/worker after merge).

Implemented the remaining kingdom-view and populace-presence slice on the Kind Robots worker branch. The existing Your reign affordance now opens an image-led realm view built around the live composited stage, weakest/strongest realm readings, cast portraits with graceful fallbacks, and recent decision consequences.

Completed the remaining kingdom-view and populace-presence slice. Kind Robots PR #3035 merged as 51d2eda94d6671ebdecacff75f27b1b0978b1c21 after the final head 8eb760a4111b066f9519e737adfeaa814f69defc passed Contract Tests, Ruler Hooked, Layout Contract, TypeScript, Schema Migration Parity, Project Architecture, and all other observed head workflows. The existing Your reign surface now centers the live composited realm, highlights pressure points, shows populace portraits/roles with fallbacks, and recent decision consequences.
<!-- note:end t-030 -->

## t-031 — Grow the fish roster past the 15-species vertical slice

<!-- note:begin t-031 -->
Silas, 2026-09-11: "only fifteen fishes?"
Verified: utils/rulerHooked/fish.ts holds exactly 15 species, and the Fishopedia's "0/15 discovered" surfaces that number directly to the player. FULL-GAME-GAP-AUDIT.md set 12-20 as a deliberate VERTICAL SLICE target -- "deliberately smaller than the final catalog" -- so 15 is the plan working as intended, not an oversight. What went wrong is that the slice number reached the player as if it were the game.
DO: (1) Decide the real catalog target for a shipped game and record it, so "how many fish" stops being an open question every time someone looks at the Fishopedia. (2) Expand the roster toward it, in style-consistent batches with art (t-027) rather than as name-only rows -- 15 species with plates beats 60 without. (3) While the roster is small, stop displaying the raw slice count as a completion denominator; a Fishopedia that says 0/15 invites exactly the reaction Silas had.
Cross-check before adding: 18 species in the shared bestiary are tagged for both this game and Cthulhuquarium, and cthulhuquarium/t-065 delivered 119 fish plates. Some of the roster this task would commission may already be drawn, and the two games are supposed to share a bestiary -- cthulhuquarium/t-022 is the open handshake task.
Shipped item (3) this cycle: silasfelinus/kind_robots#2927 replaces the Fishopedia badge's raw '0/15 discovered' denominator with a discovered-only count label, so the vertical-slice roster size no longer reads as an unfinished catalog. Verified: eslint, prettier, full-project vue-tsc, test:layout-contract, and test:kr-class-coverage all clean; no browser/visual check possible in this non-interactive session. Items (1) decide the real catalog target and (2) expand the roster with art remain open -- (2) is blocked on t-027's art dependency (t-019's species-design renders) and (1) is a product decision for Silas, not something this slice should force. Re-arming to ready for the remaining scope.

FOR SILAS: the Fishopedia no longer exposes the 15-species vertical-slice count as if it were the final catalog (kind_robots#2927 already shipped that fix), and the existing 15-species art set is complete. The remaining work is choosing the shipped-game fish catalog target, then expanding toward it in art-backed batches. The roadmap explicitly records that target size as a product decision for Silas rather than an agent guess. TO APPROVE: choose a target catalog size (or a target range) for the shipped game and return this task to ready. This is a soft gate only; it does not block t-030 or other Ruler Hooked work.

GATE TRIAGE 2026-09-30 (session 20260930T0600Z-gate-triage, requested by Silas in
session): Reversible product decision with a written recommendation. Recommended: a
40-60 species shipped catalog. The 18 species already shared with Cthulhuquarium's
151-species bible make the 40s cheap to reach. Under the proposed default-recommendation
policy, agents adopt this if Silas has not answered within 7 days.

APPROVED by silasfelinus in session 20260930T0600Z-gate-triage (Claude Code, 2026-09-30;
recorded under CONTROL.md's human gate clearance rule): Shipped fish catalog target:
40-60 species. Expand toward it in art-backed, style-consistent batches, starting with
the 18 species shared with Cthulhuquarium.

Partial roster expansion from 18 to 27 species (nine new balanced ecology entries) submitted in kind_robots#5638 with regression tests; companion art-generator roster in conductor#7899. Both PRs remain open awaiting completed CI; t-031 is not complete because final target is 40-60 fish.

Expanded Kind Robots fish catalog from 18 to 36 species in app PR #5638, with ecological gating, balanced affinities and fish art prompt coverage. Conductor #7899 merged 21 high-priority pending Krea 2 art requests; Conductor #7900 is the corrective follow-up to remove nine merged duplicate catalog entries. This is partial t-031; final approved target remains 40-60 illustrated species. Await completed green CI on #5638 and #7900, then rearm as ready for the remaining catalog and art work.

Reviewer (scheduled, 2026-11-23): kind_robots#5638 (36-species catalog) and conductor#7900 (dedupe of nine duplicate roster rows, keeping the copies that carry frame/style overrides) are both merged on green CI. Partial delivery; approved target is 40-60 illustrated species, so the task returns to ready for the next art-backed batch. The roster test now names duplicate slugs and accepts 36-60 species instead of pinning exactly 36.

App commit 11bdd027 adds six balanced policy-reactive fish (42 total), Fishopedia art keys and unlock tests. Conductor commit c8c6a7d adds matching roster descriptions and six pending auto-submit Krea 2 requests at priority 1000. This completes the minimum 40-species code roster but not delivered paintings or final t-031 scope; verify CI and generated art before done.

Reviewer (scheduled, 2026-11-23 PT): kind_robots#5657 merged on all-green CI (b7a12212). The conductor side of #7915 had an append-only art-prompts.yaml conflict with main, so this reviewer PR lands it with both sides' request rows kept: 543 requests, no duplicate ids, and ruler-hooked/art tests pass. The roster code reaches 42 species. Stays in review until the six queued Krea 2 Fishopedia plates render and get checked at game scale; then mark it done or rearm it for the 43-60 batch.

Reviewer (scheduled, 2026-11-23 PT): closing t-031. The approved 40-60 species target is met -- 42 species in the Conductor roster, the Kind Robots runtime (kind_robots#5657) and the CI-enforced runtime fixture (t-076). All six new Krea 2 Fishopedia plates rendered (ArtJobs 76961-76966) and were checked at a 448px game-scale grid: five are clean single specimens. Border Accordionfish (76962) rendered three cropped pipefish instead of one, so this PR tightens its frame_override and restages that one row with force: true via build_ruler_hooked_art_queue.py --write --restage (old job kept as superseded_art_job_id). The three leftover worker/ruler-hooked-{t-031,t-073,t075} branches are fully superseded on main (#7921, #7916, #7927/#7932) and need no PR. Further growth toward 60 is optional catalog work, not a t-031 gap; kaizen t-078 targets the multi-subject render weakness.
<!-- note:end t-031 -->

## t-033 — Per-species visual theming of the timing bar

<!-- note:begin t-033 -->
Kaizen task filed from t-026 (silasfelinus/kind_robots#2800), which replaced the three-button fishing menu with a sliding-marker timing bar (`components/ruler-hooked/ruler-hooked-timing-bar.vue`, `utils/rulerHooked/timingBar.ts`). That redesign already varies the band width and sweep speed by rarity (`timingProfileFor`), but the bar's visual presentation -- colors, marker shape/icon, sweep behaviour -- is identical across all three families (STANDARD_TENSION, PATIENCE, REVERSE_CONTROL) and all 15 fish.
DO: give the timing bar per-species/per-family visual identity once Silas has actually played the new mechanic and there is real signal on what reads well in motion, not speculatively ahead of that. Natural candidates: Moebius Crab (REVERSE_CONTROL) could sweep its marker in the opposite direction once `reversed` is true, rather than only flipping the REEL/SLACK zone mapping under the hood as it does today; Sunspoke Koi (PATIENCE) could slow/pause the sweep during APPROACH to visually reinforce the patience requirement; higher-rarity fish could get a distinct marker or band color beyond just a narrower/faster band. This is explicitly a follow-up polish layer, not a blocker on t-032's re-audit gate.
First bounded slice landed: silasfelinus/kind_robots#3051 gives the Moebius Crab (REVERSE_CONTROL family) a reversed timing-bar sweep once encounter.reversed flips true, mirroring the REEL/SLACK swap effectiveAction() already applies under the hood. eslint clean, prettier-ratchet holds (no directory worse), vue-tsc zero errors, all 30 kind_robots CI checks green, squash-merged. The other two suggested slices from the t-026 kaizen note (Sunspoke Koi patience-pause, rarity-based marker/band color) remain open follow-up scope -- filing as a new task rather than reopening this one, since this slice is itself complete and landed.
<!-- note:end t-033 -->

## t-034 — Simulate the ruler-hooked treasure/gear/shop economy before tuning it further

<!-- note:begin t-034 -->
Kaizen from t-029 (silasfelinus/kind_robots#2934), which shipped the first pass of treasure drops, a gear catalog, and a kingdom shop -- all with by-eye costs/odds, not simulated the way Cthulhuquarium's `data/economy.yaml` + `simulate_economy.py` pattern was (this task's own note pointed at that precedent).
DO: author `projects/ruler-hooked/data/economy.yaml` mirroring the treasure-drop table, GEAR_CATALOG, and KINGDOM_CATALOG already live in kind_robots' `utils/rulerHooked/economy.ts` (read from there as the source of current numbers, not reinvented), plus a `simulate_economy.py` that plays out N turns of fishing against those numbers and reports the coin-accrual curve and how many turns each gear/kingdom item takes to afford. Once Silas has actually played the shop (see t-029's own "Flags for Reviewer": costs/odds are a first-pass guess), use his read on pacing to decide whether the simulated curve needs retuning, then push any resulting numeric changes back into `economy.ts` -- the YAML is the design/simulation layer, `economy.ts` remains the live source of truth the game actually reads.
Implemented: projects/ruler-hooked/data/economy.yaml (mirrors kind_robots economy.ts/fish.ts numbers) + simulate_economy.py (Cthulhuquarium-pattern deterministic sim). Expected income 2.0274 coins/turn (turn = one resolved catch, not one cast -- escape rate isn't a modeled number anywhere in the live game, documented as an explicit assumption in the file). Turns to afford: Reinforced Rod 20, Silk Line 45, Balanced Lure 79, Riverbank Market 30, Lakeside Shrine 40, Festival Fund 35, Watch Patrol 37; all gear 144, all kingdom 141, everything 284. Added --check-drift, which regex-diffs economy.yaml against the live TypeScript and exits 1 on mismatch (self-tested: confirmed it catches an injected mismatch); confirmed clean against the current kind_robots checkout. No numeric changes pushed back to economy.ts this cycle -- task's own note says that waits on Silas actually playing the shop and reading the pacing curve.
Merged silasfelinus/conductor#4867 (squash 2821c4b).
<!-- note:end t-034 -->

## t-035 — Extend simulate_economy.py to model a chosen purchase order and a combined "fully kitted out" curve

<!-- note:begin t-035 -->
Kaizen from t-034 (silasfelinus/conductor#4867). The simulator currently reports independent "turns to afford" thresholds per gear/kingdom item from zero coins, which is the right first pass but doesn't model a real playthrough where earlier purchases consume coins before later ones. Once Silas has played the shop and given a pacing read (t-034's own note: costs/odds are still an unplayed first-pass guess), extend projects/ruler-hooked/data/simulate_economy.py to take a purchase order (e.g. cheapest-first, gear-first, kingdom-first) and report a single combined "turns to fully kitted out" curve reflecting actual coin spend along the way, alongside (not replacing) the existing independent-threshold report.
<!-- note:end t-035 -->

## t-036 — Add a --lane filter to build_ruler_hooked_art_queue.py

<!-- note:begin t-036 -->
Kaizen from t-025 (silasfelinus/conductor#4922). `--write` has no lane filter, so "stage the one lane I just fixed" and "stage everything not yet staged" are the same command -- t-025's first attempt to restage 12 corrected `ruler` entries also staged 81 unrelated concept/fish/reward/ending/card entries this task's own prior cycle had deliberately left unstaged, caught only by eyeballing `git diff --stat` before it shipped. Add `--lane <name>` so `--write --lane ruler` (or any other lane) stages only that lane's entries, matching the deliberate per-lane scoping this project's cycles already practice by hand.
Merged silasfelinus/conductor#4937 (squash 8cda0c6). All 25 CI checks green. --lane filter added, verified against ruler/fish lanes plus unfiltered dry-run/--check; full local suite 2163 passed, 30 skipped.
<!-- note:end t-036 -->

## t-037 — Add a --list-lanes summary to build_ruler_hooked_art_queue.py

<!-- note:begin t-037 -->
Kaizen from t-036 (silasfelinus/conductor#4937), which added --lane <name> to scope --write/--check to one lane at a time. Deciding *which* lane to work still means running a full dry-run and eyeballing the output. Add a --list-lanes flag that prints each lane's staged-vs-not-yet-staged entry counts in one short table, so a session can see at a glance which lane has unstaged work before choosing one to build/check.

Connector-only implementation inspected the exact main() flow and preserved an exact patch/test handoff at projects/ruler-hooked/docs/t-037-list-lanes-handoff.md. The required edit is inside a large existing script; this connector only supports whole-file replacement, and AGENTS.md forbids reconstructing that file from paged/truncated reads. No production/API work is involved. Apply the handoff with a line-patch-capable worker, then return this task to ready/review as appropriate.
GATE HYGIENE 2026-09-29: this was parked only because a connector-only session could not safely line-patch the large script. The exact patch/test handoff already exists and no human decision, credential, publication, or production action is required. Released to ready for a shell-capable worker.

DONE 2026-09-29: --list-lanes landed in #5406 (hermetic tests; CI green). Ladder rung:
model-builder/t-029 predicted no-op, so took next ready task.
<!-- note:end t-037 -->

## t-038 — Author card-specific art keys and a Character/mood matrix for the top interrupt/arc-step cards

<!-- note:begin t-038 -->
Kaizen from t-030's decision-card slice (silasfelinus/kind_robots#2990), which taught ruler-hooked-card.vue to render card.art / a featured character's portrait when either exists, but almost no card in content.ts actually sets art: (only the one demo entry, card-warlock-druid-north) and no character has a rendered portrait yet (the render queue is 1400+ jobs deep per characterArt.ts's own note). The ladder is real but has nothing to show for most cards today. Pick the highest-weight/most-frequently-drawn interrupt and arc-step cards, author art: card-<id> keys for them per decks.md and art-direction.md's card-art conventions, and submit the corresponding ArtRequests (or character portrait prompts via characterPortraitPrompt()) through the normal art pipeline so this cycle's UI change actually starts showing images rather than degrading to the no-art rung every time.
Implemented: fixed build_ruler_hooked_art_queue.py's card-lane image_path bug (was writing to public/images/ruler-hooked/cards/<id>.webp; cardArtPath() in kind_robots utils/rulerHooked/cardArt.ts actually resolves card.art to /images/ruler- hooked/<key>.webp, no cards/ subdirectory -- a render at the old path would never have been found by the UI). Staged all 25 card-lane entries into art-prompts.yaml. Wired art: card-<id> onto the six highest-weight/most-frequently-drawn cards not yet covered: the three weight-3 free-draw cards (bard-ballad, duck-census, nix-warning, alongside the existing weight-3 card-warlock-druid-north demo entry) and each arc's entry-point step (elope-1, envoy-1, bog-1 -- the card gating whether that arc's branch content is ever seen). Submitted --submit-only ArtRequests for those six (ArtJob ids 31526-31530, 31532); they stay status: pending in art-prompts.yaml until a later cycle finds the rendered media live. PRs: silasfelinus/conductor#5112 (script fix + staging), silasfelinus/kind_robots#3019 (content.ts art: keys), silasfelinus/conductor#5113 (ArtRequest submission) -- all merged. Remaining scope: the other 19 card-lane entries are staged but not yet wired/submitted -- follow-on kaizen task ruler-hooked/t-039.
<!-- note:end t-038 -->

## t-039 — Spot-check the six t-038 card renders, then wire and submit the remaining 19 card-lane art requests

<!-- note:begin t-039 -->
Kaizen from t-038 (silasfelinus/conductor#5112, #5113, silasfelinus/kind_robots#3019). t-038 fixed a real path-contract bug in build_ruler_hooked_art_queue.py's card lane (image_path was public/images/ruler-hooked/cards/<id>.webp; cardArtPath() actually resolves card.art to public/images/ruler-hooked/<key>.webp, no cards/ subdirectory) and submitted the first six ArtRequests against the corrected path (bard-ballad, duck-census, nix-warning, elope-1, envoy-1, bog-1 -- ArtJob ids 31526-31530, 31532). All 25 card-lane entries are already staged in art-prompts.yaml.
DO: (1) once those six renders complete, confirm at least one actually resolves via cardArtPath() in a real card render (or a direct fetch of https://kindrobots.org/images/ruler-hooked/card-<id>.webp) before trusting the fix at scale -- cheap insurance against a second path-contract mismatch. (2) Add art: card-<id> to the remaining 19 cards in kind_robots utils/rulerHooked/content.ts (all free-draw cards below weight 3, plus the three non-entry arc-step branches per arc). (3) Submit their ArtRequests via consume_art_requests.py --live --submit-only --id-prefix ruler-hooked-card-.
(1) Verified: fetched https://kindrobots.org/images/ruler-hooked/card-bard-ballad.webp directly -- real WEBP body (RIFF/WEBP header), 200, matching the ArtImage record's imagePath (/images/ruler-hooked/card-bard-ballad.webp) exactly. The t-038 path-contract fix holds at scale; a deliberately-fake path correctly 404s with the standard "Image not found" JSON error, confirming the contrast.
(2) Found the roadmap note's "19" was already stale by the time this cycle ran: checked kind_robots utils/rulerHooked/content.ts directly and only 18 cards were missing `art:` (warlock-druid-north already had it wired from an earlier pass, just never submitted). Added art: 'card-<id>' to all 18 (harvest-festival, rival-angler, warlock-return, druid-sanctuary, tax-season, guard-captain-wall, smuggler-dock, rival-angler-2, robin-ash-garden, nix-riddle, sunken-cache, golden-hour-catch, elope-blessing, elope-defiance, envoy-generous, envoy-tough, bog-accept, bog-refuse). Verified via a line-indexed insertion script (first attempt had an index bug that silently dropped sibling `deck:`/`kind:` lines -- caught by reviewing the diff before committing, reverted, and rewrote it with a correct line pointer before re-running). Confirmed the resulting diff was 18 pure additions, nothing else touched. eslint/vue-tsc/prettier all clean. Opened and pushed silasfelinus/kind_robots#3022.
(3) Checked art-prompts.yaml directly rather than trusting the note: 24 of the 25 card-lane requests (including warlock-druid-north) were already status: done -- later cycles beyond this note's last update had already generated and delivered them, so "submit the remaining 19" was mostly moot. Only nix-riddle (status: pending) actually needed submission. Its first --live attempt failed the prompt contract's [people-negation] guard on the card's own "not quite a fish, not quite a person" body text (the negated noun lands in positive conditioning on an engine with no working negative-prompt channel). Corrected the prompt to a positive-only phrasing ("taking a form all its own" in place of the negation) and resubmitted successfully -- ArtJob 31556, ArtImage 240046, confirmed reachable at https://kindrobots.org/images/ruler-hooked/card-nix-riddle.webp (200, image/webp, 94344 bytes). All 25 card-lane entries are now status: done in art-prompts.yaml, and all 25 have art: wired in content.ts once kind_robots#3022 merges. distribute_images.py correctly classifies these as RETAIN (relay/media-path delivery, not git) -- matching every other ruler-hooked render in this sandbox; no git-committed binary asset was expected or needed.
Scope fully closed. No follow-on task filed -- t-039's own three DO items are complete and nothing new surfaced.
<!-- note:end t-039 -->

## t-040 — Remaining per-species timing-bar visual identity (Sunspoke Koi pause, rarity marker/band color)

<!-- note:begin t-040 -->
Kaizen follow-up from t-033 (silasfelinus/kind_robots#3051), which landed the first of three suggested bounded slices from the original t-026 kaizen note: the Moebius Crab (REVERSE_CONTROL) timing-bar marker now visibly sweeps in reverse once `encounter.reversed` flips true.
DO: the two remaining candidates from that same note, each its own bounded slice -- (1) Sunspoke Koi (PATIENCE family) could slow or pause the marker's sweep during APPROACH to visually reinforce the patience requirement (components/ruler-hooked/ ruler-hooked-timing-bar.vue, utils/rulerHooked/timingBar.ts); (2) higher-rarity fish could get a distinct marker shape/icon or REEL-band color beyond just a narrower/faster band (RARITY_DIFFICULTY already exists in timingBar.ts as the natural hook). Both are display-only -- `resolveTimingStop()`'s position-to-action/quality resolution must stay unchanged so game-state determinism (same seed + same stops -> same outcome) holds. Land as separate PRs, not one combined diff, matching t-033's own bounded-slice discipline.
First bounded slice landed: silasfelinus/kind_robots#3052 gives Sunspoke Koi (PATIENCE family) a brief dwell at each end of the timing-bar marker's sweep during APPROACH, visually reinforcing the 'circles the lure without committing' cue text -- matching t-033's REVERSE_CONTROL mirror pattern (display-only, resolveTimingStop()/timingProfileFor() untouched, no determinism impact). eslint clean, prettier-ratchet held (improved by 19 files), vue-tsc zero errors, all 30 kind_robots CI checks green, squash-merged. The other suggested slice from the same t-026/t-033 kaizen note (higher-rarity fish getting a distinct marker shape/band color) remains open follow-up scope -- filing as a new task (t-041) rather than reopening this one, since this slice is itself complete and landed, per t-033's own precedent.
<!-- note:end t-040 -->

## t-041 — Rarity-based timing-bar marker shape/band color

<!-- note:begin t-041 -->
Kaizen follow-up from t-040 (silasfelinus/kind_robots#3052), which landed the Sunspoke Koi APPROACH-pause slice -- the second and last of the two remaining candidates from the original t-026/t-033 kaizen note. This task covers the one still-open candidate: higher-rarity fish could get a distinct marker shape/icon or REEL-band color beyond just a narrower/faster band. RARITY_DIFFICULTY already exists in utils/rulerHooked/timingBar.ts as the natural hook (components/ ruler-hooked/ruler-hooked-timing-bar.vue is the display surface). Display-only -- `resolveTimingStop()`'s position-to-action/quality resolution must stay unchanged so game-state determinism (same seed + same stops -> same outcome) holds.
<!-- note:end t-041 -->

## t-042 — Give MYTHIC/LEGENDARY a distinct REEL/SLACK/WAIT glyph, not just band color

<!-- note:begin t-042 -->
Kaizen follow-up from t-041 (silasfelinus/kind_robots#3053), which gave the timing bar a rarity-based REEL-band color and diamond marker from RARE up. That cue is entirely color-based, which is invisible to a colorblind player; the SLACK/REEL/WAIT zone glyphs (currently the fixed 🨢/🎣/👀 in ruler-hooked-timing-bar.vue) never change with rarity at all. Give the highest tiers (LEGENDARY/MYTHIC at least) a distinct glyph set alongside the existing color/shape cues, via timingVisualFor() in utils/rulerHooked/ timingBar.ts so it stays a single source of truth. Display-only, same constraint as t-041: resolveTimingStop()'s position-to-action/quality resolution must stay untouched.
Implemented: added zoneGlyphs (ZoneGlyphs type) to timingVisualFor()/TimingBarVisual in utils/rulerHooked/timingBar.ts -- COMMON..EPIC share the existing default glyph triple, LEGENDARY and MYTHIC each get a distinct set. Wired into ruler-hooked-timing-bar.vue. Extended timingBar.selftest.ts to cover the new contract. Verified: selftest + all sibling ruler-hooked selftests pass, vue-tsc clean, eslint clean, prettier clean. Opened silasfelinus/kind_robots#3054.
Merged silasfelinus/kind_robots#3054 (squash 67eb90ef5bbe48bf39372d2eab57511e1f9687bf). All required kind_robots CI checks green (TypeScript, Contract verifiers, plus the full contract-verifier/verify/layout-contract matrix), mergeable_state clean, squash-merged.
<!-- note:end t-042 -->

## t-043 — Give RARE/EPIC a non-color cue too, not just LEGENDARY/MYTHIC

<!-- note:begin t-043 -->
Kaizen follow-up from t-042 (silasfelinus/kind_robots#3054), which gave LEGENDARY/MYTHIC a distinct SLACK/REEL/WAIT glyph set on top of the existing band-color/marker-shape cues. RARE and EPIC still share the default glyph triple and the same 'diamond' marker shape (that shape only upgrades once, at RARE, and never again through MYTHIC) -- so a colorblind player can tell COMMON/UNCOMMON apart from RARE+ and can tell LEGENDARY/MYTHIC apart from everything below them, but cannot non-color-distinguish RARE from EPIC. Add a second non-color step at RARE/EPIC (e.g. a marker outline/pulse or a glyph-weight change) via timingVisualFor() in utils/rulerHooked/timingBar.ts, keeping it the single source of truth. Display-only, same constraint as t-041/t-042: resolveTimingStop()'s position-to-action/quality resolution must stay untouched.
Recovered a stranded, fully-implemented worker/* branch found via check_pr_merged_drift.py this session (no PR had ever been opened for it, likely a create_pull_request connector failure in the original openai-scheduled session). Verified the diff was scoped exactly to the task (timingBar.ts markerShape ladder + selftest + the .vue consumer, 19+/14- across 3 files), opened silasfelinus/kind_robots#3055, ran it through full CI (30 checks, all green), and merged.
<!-- note:end t-043 -->

## t-044 — Replace ruler cosmetics and overlay maze with a console-first briefing, map and fishing flow

<!-- note:begin t-044 -->
Silas, 2026-10-23 PT: remove ruler name, honorific and portrait selection. Replace overlays-on-overlays with navigable scene screens: royal briefing, fishing map with one initially accessible spot, cinematic NPC visits, and a persistent art-led lakeside stage. Keep saves and existing game logic. Replace the opaque fishing minigame with two timed target stops followed by clearly instructed tap/release reeling. A first-time player must be able to catch a common fish reliably, with deterministic reducer tests.

Built a new one-screen console flow with map, lake, inline opening, royal briefings, catch reveal, shop, records and saves. Removed ruler name/honorific/photo pickers, hid the unseen ruler sprite, replaced the old repeated timing/tension encounters with a two-stop cast and forgiving tap/slack reel reducer, and added deterministic catch tests. App branch worker/ruler-hooked-t044-console-20261023; CI pending.

Silas revised the original ruler-cosmetic-removal request on 2026-10-23 PT: preserve ruler name, honorific and avatar selection, but integrate all three into an illustrated full-stage in-game coronation. The ruler is the unseen player point-of-view thereafter and must not appear in world, fishing, map, quest, catch or chronicle art. Updated kind_robots PR #4060 with a portrait carousel, local portrait upload, in-game name/title inscriptions, non-scrolling console route, ruler-free compositor and chronicle, and mandatory POV contract tests. CI running; art prompt pipeline must honor opening-only portraits too.

Merged silasfelinus/kind_robots#4060 to main at commit 7cb8b695ad3dc4cb4884f21e747ae4d934f7208c after all 14 GitHub Actions workflows completed successfully (TypeScript, full contract suite, layout, icon audit, formatting, Ruler Hooked game tests). Under Silas's revised direction, ruler name, honorific and portrait selection now belong to an illustrated, in-game coronation with large preset previews and optional custom image. The world, fishing, briefings and chronicles never render the player's face; only the opening does. Separated scene screens, one initial fishing spot, and easier two-stop plus tap/pause fishing are merged. Canonical first-person prompt instructions and opening-only portrait generation also merged via silasfelinus/conductor#6550. Production self-hosted deploy and rendered tablet/mobile visual acceptance remain unverified and are not claimed done.
<!-- note:end t-044 -->

## t-045 — Deepen kingdom quest arcs and connect decisions to fishing spots and species

<!-- note:begin t-045 -->
Silas, 2026-10-23 PT: match Emperor of Dust's depth of kingdom incidents, dilemma writing, faction tradeoffs, long-running consequences and NPC follow-ups. Repeated choices must meaningfully transform the illustrated world map, alter which fishing spots unlock or close and change the fish available at each location. Keep the offline deterministic story engine and add adversarial playtests for distinct player philosophies and replay paths.

First substantial branch: five canon-linked delayed petitions (weir, moat, border, marina, royal wedding) with ten distinct policy outcomes, map and fish ecology changes, authored art prompts, and legal-quest regression witnesses. kind_robots worker/ruler-hooked-t-045-20261122-x7p4; follow-up art queue and CI in progress. The broader story-depth task is not fully complete.

2026-11-22 PT reviewer: merged kind_robots#5605 (five delayed petitions, ten policy outcomes, map/fish ecology changes) and conductor#7867 (five pending Krea 2 card requests for weir, moat, treaty, marina and wedding aftershocks; staged, not rendered). This was one slice: the broader Emperor-of-Dust-depth quest work is still incomplete, so the task goes back to ready for the next slice. Art counts as delivered only after the renders are inspected and bound in game (t-047).

Second authored story slice: three cross-faction late petitions and six distinct policy endings with map, fish-ecology and resource consequences, choice-path regression witnesses, and three high-priority pending Krea 2 card paintings. Kind Robots worker/ruler-hooked-t-045-20261123-b8e4c9 and Conductor worker/ruler-hooked-t-045-art-20261123-b8e4c9. This is partial t-045 scope: further depth and delivered/inspected art remain.

Second quest-depth slice kind_robots#5629 merged at 4b94c8bc49d117cc6c82b348b6311a1bbebc17ee; exact-head Ruler Hooked 45113826983 and Contract Tests 45113826977 passed. Return to ready for remaining interconnected quest writing rather than duplicate the three new petitions. Art delivery remains t-047.

Third quest-depth slice: flood-debt-council and harbour-apprentice-hearing, four late policy branches, reversible concession/pier flags, species and illustrated region consequences, authored scene prompts and regression tests. App head a7d2fed8df307338f0f379d985228c864ad61cc5; Conductor art head a774ec3f86016094968a660a5afd17dd3376b3b0. Partial t-045 scope; CI and delivered art pending.

Reviewer 2026-11-24 PT: third slice landed — app kind_robots#5792 merged; art requests
conductor#7997 merged at 24e9fac (CI green, latest handoff rerun passed). Returned to
ready for remaining interconnected quest depth; art delivery/inspection stays with
t-047.

Added real turn-loop, from-new-game seeded route witnesses for ten late river, harbour and water-rights policy combinations in Kind Robots commit 63f9d56076941f65d585368b2d0b66a7b593b283. Tests exercise only offered cards, deterministic replay and retirement; CI pending. Partial t-045 scope, no rendered QA or ending completion claimed.

Kind Robots #5803 merged at 004a95a12319a4ae09dac1b206b8b72920034b86. Ten legal late-petition routes are implemented; return to ready for remaining interconnected narrative consequences. Art inspection remains t-047.

Added water-stewards-strike, a delayed labor dispute after the water-rights hearing with three policy outcomes, mutually exclusive trust/monopoly flags, region and fish effects, six new seeded legal route witnesses, and canonical scene prompt. App head 2e04b535ad5a2d4688e3afcc471122f32fb969db; CI pending. Art request to be staged separately; no rendered art claimed. Partial t-045 pending verification.

Verified partial quest-depth slice kind_robots#5818 merged at 508fc0cb and conductor#8011 at 5e4e973b; all eight app PR workflows and five Conductor workflows completed successfully. Family reconciliation and expanded epilogues #5822 also merged at c072ea92 with eight successful app PR workflows. Return to ready for remaining interconnected quest writing, not done; art delivery and full ending-route QA remain separate. Deferred petition repair #5819 was synchronized with main at 4f48e987 and awaits fresh CI.

Added an independent royal-family reconciliation path that recognizes the marriage without forcing a return to the palace, with a distinct political and treasury cost and a later wedding petition. Added six seeded legal family route witnesses and focused estrangement tests. App branch worker/ruler-hooked-t045-family-autonomy-f8e2 at 0833288e; existing scene art reused for the same petition, no new render claimed. CI pending; partial t-045.

Verified family autonomy PR kind_robots#5842 merged at e374e546; all eight PR workflows and Branch janitor completed successfully. Six seeded family routes passed. Partial quest depth; return to ready for remaining work.

Fixed divergence between actual gameplay and headless quest witnesses: the pure choice reducer now owns resolved petition accounting, excluding deferrals. Quiet fishing turns can offer an eligible finale without requiring another court interruption. Added threshold, deferral and dismissal regression assertions. App branch worker/ruler-hooked-t045-finale-accounting-c9a7 at 46a35f49. Partial quest/ending integrity work, CI pending; no art or visual QA claim.

Verified kind_robots#5844 merged at fd7bb029 and all eight exact-head PR workflows passed, including gameplay 45719210928. Shared petition accounting and quiet-cast finale offers landed. Return to ready for seeded ending integrity work; remaining narrative and device/art QA are not certified.

Added full-reign deterministic policy witnesses for every authored ending, using actual per-cast seed derivation, daily proclamations, offered choices and legal finale dismissal/acceptance. Replays through JSON round-trips and prints exact actions for each successful witness. App branch worker/ruler-hooked-t045-ending-witnesses-b3d9 at 9d1c77ed; CI must establish reachability, not yet claimed. Partial preflight for later t-049; no interactive fishing, rendered QA or art claim.

Verified kind_robots#5855 merged at 7682f108, eight green latest-head workflows and successful branch janitor. Actual gameplay logs 45726592525/job/139598068573 prove all four endings at 35/35/36/36 casts using the first policy seed, with complete deterministic JSON replay. Full interactive, art and narrative QA remain. Return to ready for remaining quest scope.

Actual atlas fishing destinations added in Kind Robots fcb624c2: lake plus four quest-gated regional waters, location-specific species draws, locked/depleted access messaging, saved location and shared preview/catch parity, first-person regional art fallback. Legal quest route and 64-seed regional catch regression assertions added. CI pending; art delivery and full editorial/policy-matrix verification remain separate.

Completed the finite quest-depth and fishing-location implementation. Kind Robots #5880 merged at 4eb3bdef8de2d461993f26c3fc732a7a2f8b39f8 after all eight exact-head workflows on 0d2aefaefbff417403666cb66ef145ebdcabfd72 succeeded, including Ruler Hooked 45776956201 (job 139762809986) and Contract Tests 45776956141. Four additional actual fishing destinations unlock or close through kingdom choices, with persistent regional species pools and 64 seeded preview/reward parity assertions. The prior merged delayed/cross-faction petitions, family consequences, finale accounting and legal four-ending witnesses (#5855) cover the implementation scope. Full editorial audit, delivered art, expanded adversarial policy matrix and rendered acceptance are explicitly owned by t-046/t-047/t-049/t-050; no claim that those are complete. Release t-046 for its independent audit rather than repeating implementation slices indefinitely.
<!-- note:end t-045 -->

## t-046 — Audit and polish every kingdom quest, faction arc, NPC choice and ending

<!-- note:begin t-046 -->
Master completion issue kind_robots#4144. Inventory the entire card/deck, arc, faction, visiting NPC, multi-day choice and ending graph, then polish all story prose, dialogue, delayed callbacks and narrative consequences to Emperor of Dust standards for long-running depth. Ensure nuanced different philosophies, no generic consequence funnels, meaningful failure scenes, multiple revisits and every ending graph prerequisite. Provide full-run edited transcript evidence and make missing arcs/tasks explicit; no outstanding substantial text rewrites.

Editorial implementation at kind_robots 6072f27a: 45 prose revisions, five alternate arc conclusions, meaningful bargain/exile/one-time-event consequences, public dock fishing access, structural audit of every card and arc edge, all terminal arc path transcripts and complete four-ending reign transcripts from actual choice logs. Existing scenes reused. CI pending; inspect gameplay logs and assess acceptance before closing.

Verified Kind Robots #5891 merged at bf8f50993e631a308d9fed3e08dbe3183dc95f11. All eight exact-head PR workflows on 527392fbf61ccc5c9bfbccf63758026f1cbb5c2e passed and branch janitor 45811156863 succeeded. Inspected gameplay run 45808488376 job 139870045123: 60 narrative cards, six arcs, 25 terminal arc transcripts and four complete legal finale transcripts at 35/35/36/36 casts, with all gameplay self-tests successful. The merged editorial implementation adds 45 passage revisions and five alternate arc conclusions and fixes one-time grants, bargain and exile consequences and public dock access. Close the editorial task; comprehensive stochastic policy coverage belongs to t-049, actual art reconciliation/inspection to t-047, device QA to t-050/t-061. No rendered or deployment claim.
<!-- note:end t-046 -->

## t-049 — Full policy-matrix kingdom simulator and witnessed complete ending graph

<!-- note:begin t-049 -->
Master completion issue kind_robots#4144. Simulate compassionate, selfish, greedy, industrial, nature-positive, chaotic, fishing-only, completionist, diplomatic, low-resource, deliberately unlucky and exploiter runs. Verify all map location gates and closures, ecology and fish availability by world state, NPC arc/relationship consequences, impossible predicate detection and ALL authored endings from legal new-game seeds/actions. Require all quests/branches outcome coverage, save/load determinism, meaningful route difference and no softlocks; publish replay witnesses, full ending graph and independent editorial reports.

Kind Robots 7790cbe1 adds twelve distinct seeded policy agents, 144 full reigns with actual timing-stop encounters, regional unlock/closure checks, catch/reward parity, legal choices, duplicate purchase and invalid input checks, per-policy deterministic save replay and explicit coverage gaps. Exact-head CI is required; existing four legal ending witnesses remain in the same test. Full branch coverage and actual observed results must be reconciled before closure.

PR kind_robots#5909 merged 482b11bac738d2c21706e12af5bd2675a121085f; exact head 4695f0b0868042c95e08b547fc50bc7af217af36 all eight workflows completed success. Ruler Hooked run 45906232561 job 140203640882 logs verified 144 policy reigns, 16959 attempts, 2558 escapes, 89 purchases, 142 distinct worlds, all five destinations, 152/152 authored choices with no uncovered choices, ten targeted replay witnesses and four legal ending witnesses at 35/35/36/36 casts. Earlier editorial PR #5891 supplies independent narrative review and terminal arc transcripts. Art and rendered device acceptance remain separate tasks.
<!-- note:end t-049 -->

## t-052 — Playbook Forge upgrade: literal Krea 2 prompts for 87 beats and the missing encounters and quests

<!-- note:begin t-052 -->
Silas, 2026-10-27 PT: "Anything that is in playbook forge and has quests unwritten or art prompts unwritten should be upgraded. (Memory dungeon will take the longest and should be last). Space couch has a lot of fresh writing still in need and still looking to capture that right blend of space comedy and satire. All art prompts should be written for the appropriate engine, no metaphors for krea2." Shared bar: kind_robots PR #4308 (verifyPlaybookArtPrompts, artPromptsComplete). Forge 2026-10-27: 87 unpainted beats have no prompt; plan gaps encounters 25/40, quests 3/6. Advances t-045 without closing it.
DONE 2026-10-27 PT: kind_robots #4311 (515d4a6, prompts), #4319 (07ed0ed, 15 encounters) and #4324 (27f4dbb, 3 quest arcs), each merged with all checks green. Prompts are 114/114 with artPromptsComplete on, and one CAST_LOOK per character. Encounters went from 25 to 49 (plan 40): faction incidents with follow-ups. Quests went from 3 to 6 (plan 6): Millrace Weir, Reed Shallows and Castle Moat open and close fishing species through the new FishUnlock.closes. Species went from 15 to 18. Latent: arc.advance sets the step on every active arc; harmless while at most one arc is pending. Advances t-045.
<!-- note:end t-052 -->

## t-053 — Reconcile the fishing timing bar: utils/rulerHooked/timingBar.ts has no UI consumer

<!-- note:begin t-053 -->
Filed by the 2026-11-03 weekly site audit (global-ui). t-026/t-033 describe components/ruler-hooked/ruler-hooked-timing-bar.vue as the sliding-marker fishing control, but that file is absent from kind_robots main (a842b25) and nothing under components/ or pages/ imports utils/rulerHooked/timingBar.ts (only its selftests do); ruler-hooked-fishing-encounter.vue uses a plain tap button. Decide which is true: either wire the timing bar into the encounter (and honour per-species theming from t-033), or remove the dead util and correct the roadmap notes. Reversible; verify at phone width.
2026-11-07 PT daily-creative cycle: verified on kind_robots main dc3e98c — the audit finding was a false positive. The sliding-marker fishing control is inline in components/ruler-hooked/ruler-hooked-fishing-encounter.vue (needle, band, per-species profile via timingProfileFor from utils/rulerHooked/timingBar.ts) and ruler-hooked- game.vue imports fightAim/FIGHT_PROMPT from the same util, so the util has live consumers. Only the separate component file ruler-hooked-timing-bar.vue named in t-026/t-033 notes never existed as its own file. No code change; nothing deleted. Audit heuristic (path-existence) should also check imports of named utils.
<!-- note:end t-053 -->

## t-054 — Kingdom-decay console redesign: full-screen Lake/Map/Court/Gear/Fishopedia shell, meters, petitions, and lake/bank/sky decay ramps

<!-- note:begin t-054 -->
Silas, 2026-11-05 PT, with three mockups (lake, map, court) of the kingdom gone bad: "The designs have been too cutesy, so I had some demos done for when the kingdom goes bad due to poor management. This is still a work in progress, it needs more individuality, it looks like every other ai slop project. But it's a clear visual design and much closer than the webapp look we've had." Build the mockups' structure on the existing compositor and axes. Add decay ramps for the lake, near bank and sky, which today have one state each. Chrome tarnishes with the reign. Pick the individualizing art direction from the 2026-11-05 style test before mass-rendering layers. Details in source_reference. 2026-11-05 PT reconciliation (session 01L5NKxYbNo54acwERnr8y86, working in parallel from Silas's earlier "janky webapp" ask): kind_robots#4834 (merged) already ships much of the "Keep (structure)" list as a console shell, in the PRE-decision storybook palette. Covered: full-screen first-person lake with rod (1); title cartouche plus coin/day/time capsules (2); left Kingdom Health meters for all five axes (3); bottom five-tab deck (6); court with the petitioner on the left, the petition on parchment and up to three choice cards with signed deltas (8). Not covered: the petition pennant (4) (court tab badge only); button-prompt footer and t-053's timing bar (5); the painted map with its region card and objective (7) (today a postcard "Kingdom Atlas"). Also not covered: all the decay ramps, tarnishing chrome, and the Chronicle/Broadside restyle. Build on it: the `.rh-` chrome in ruler-hooked-game.vue becomes the Chronicle frame. Also landed in #4834 (from Silas's same ask): Quill's situational tutorial (tutorial.ts) and the Town Crier's daily proclamations (dailyEvents.ts, in-game days only). KEY FINDING for the ramp plan: all 36 rendered region layers are OPAQUE RGB paintings, so the full-frame z-stack only ever shows its top layer. #4834 uses layers as whole-scene vistas instead. See t-059 before rendering ramp layers.

Kingdom-decay console on kind_robots main: decay ramps (lake poisoned/murky/clear, near_bank dead/trampled/grassy, sky choked/overcast/open) with art fallbacks, the tyranny pins, previewChoiceDeltas, four-meter HUD, petition pennant, court choice hand with signed deltas, named-region map, tension meter, bumpers/keyboard/gamepad and A/X footer, and the stricter rotten tier (kind_robots#4868 via #4870). Silas's 2026-11-06 PT rainbow lock (art-direction.md section 10) superseded the Chronicle + Broadside chrome, so kind_robots#4882 restyled the console in the rainbow language (rotten clashes into chartreuse/hot pink/violet over indigo rather than darkening). The decay-state paintings are not rendered: the 165 Chronicle-style art requests are held (conductor#7122) until the rainbow specimen set is reviewed, then restaged with build_ruler_hooked_art_queue.py --restage; until then new states fall back to existing paintings.
<!-- note:end t-054 -->

## t-055 — Quiz-to-catch fishing: classic/learning settings, flags, capitals, and Mandarin Tutor spaced recall

<!-- note:begin t-055 -->
Silas, 2026-11-05 PT: preserve classic stop-in-the-green fishing as a selectable mode; offer modular quizzes for countries and their flags, US states and capitals, and Mandarin Tutor learning that introduces increasingly new words with available pictures and pronunciation. Correct answers catch a random fish through the normal reward/kingdom-turn path. Module selection, pacing, and progression belong in the game settings and should not conflict with concurrent console/art redesigns. Reuse Mandarin Tutor catalog, lesson completion and authenticated SRS review; do not make a separate pretend Mandarin progress database. Add regressions for module choices, question quality, catch rewards, and progression.

Quiz engine, painted settings, question hand, Mandarin lesson and shared SRS integration committed on worker/ruler-hooked-t-055-quiz-fishing-20261105T2340Z. Implementation PR and CI verification follow.

Delivered via silasfelinus/kind_robots#4837, merged squash SHA 2f2bae82c5868bbe7068088a80e30799dce2c160. Classic versus modular quiz fishing; 50 flags and all 50 state capitals; progressive Mandarin Tutor lessons, audio, art and shared account-backed SRS; matching catch and kingdom-turn rewards. All 10 PR workflows completed successfully, including typecheck, formatting, Ruler Hooked suite with new quiz selftest, architecture, layout, contract shards, and container publish workflow. Self-hosted production rollout separately verified after merge.
<!-- note:end t-055 -->

## t-056 — Illustrated console shell, situational tutorial and daily Town Crier (kind_robots#4834)

<!-- note:begin t-056 -->
2026-11-05 PT, Silas in session with four ChatGPT concept screens (Lake, Map, Court, Fishopedia): "We need a massive overhaul of the ruler is hooked. The current version looks like a janky webapp. This concept art ... is a little too shiny freeware style, but it's a lot closer to what we want in terms of an illustrated, art heavy design that doesn't look like a webapp. We need a significant redesign, fish, backgrounds, plus tutorial, daily kingdom events, illustrated characters, etc." ROOT CAUSE FIRST: 126 of 150 planned renders existed on media.acrocatranch.com but every /images/ruler-hooked/* request 404'd on kindrobots.org, because the image route only remote-fell-back for academy/ (fixed by kind_robots#4828, merged). SHIPPED (kind_robots#4834, merged, CI green): a full-bleed console with HUD meters, painted tabs, a first-person lake, court petitions with presenter portraits and effect-chip choice cards, a postcard Kingdom Atlas, gear, a Fishopedia plate and carousel, Quill's situational tutorial (utils/rulerHooked/tutorial.ts), and the Town Crier's daily proclamations (utils/rulerHooked/dailyEvents.ts: per in-game day, never expire, nudges not gates). Verified with vue-tsc, lint, the layout contract, 13 selftests and a local Chromium playthrough at 1440 and 390 widths. Built in the storybook palette BEFORE the same day's Chronicle + Broadside decision (t-054). That decision supersedes the look; t-054 owns the restyle and builds on this structure. Needs a Force Update to reach kindrobots.org.
<!-- note:end t-056 -->

## t-057 — Restyle the console art lane to Chronicle + Broadside, then stage and render it

<!-- note:begin t-057 -->
build_ruler_hooked_art_queue.py has a `console` lane: 28 entries whose image_path keys match what kind_robots utils/rulerHooked/artLibrary.ts loads. They are 5 screen backdrops, 5 nav-tab vignettes, 10 daily-proclamation scenes, 7 gear/kingdom still lifes, and a real Quill the Steward portrait (character-steward-quill.webp rendered as a literal feather pen; the console skips it). The lane was written in the storybook register and DELIBERATELY NOT STAGED, because Silas picked Chronicle (world) + Broadside (documents) the same day (t-054). Re-voice CONSOLE_FINISH and the prompts: backdrops, tabs and the map in Chronicle; proclamations and gear notices in Broadside. Then stage with `--write --lane console` and spot-check in place. Coordinate with t-054 so the frame and backdrops agree.

Silas rejected the Chronicle/Broadside medieval treatment on 2026-11-06 PT. Worker restyled the generator to psychedelic rainbow fantasy with restrained screenprint grain, updated 28 console ArtJob queue rows in place (pending, force true), restyled the Kind Robots console chrome, and made the newer direction authoritative in art-direction and t-054 notes. Conductor and Kind Robots implementation PRs under review; renders and deployed visuals are not yet verified. Opaque layer compositing remains t-059.

Reconciled historical review: Conductor #7114 and #7155 merged with all applicable workflows successful; Kind Robots #4857 and #4882 merged with all returned checks successful. Latest central art-prompts.yaml records 28/28 console rows done with source URLs and 28 ArtJob IDs (65298–65324 with 68336 and 68337 replacements). Rainbow direction supersedes the old title. Existing runtime chains are in artLibrary.ts. Direct media probe failed DNS in this environment; actual byte/visual inspection remains t-057/t-047/t-061. Do not resubmit these done rows; return ready for verification, not done.

Original 28/28 console entries are done with concrete ArtJob IDs 65298–65324 (68336 and 68337 replacements), and current main artLibrary resolves the matching backdrops, tab vignettes, original proclamations, gear and Quill portrait. Conductor #7114/#7155 and Kind Robots #4857/#4882 already merged green. Owner's 2026-11-26 main-game standard presumes completed generated art delivered; unavailable direct media inspection is not a separate graduation prerequisite. The 18 later proclamation requests from merged Conductor #8116 belong to t-047; old-build fallback observations and actual device evidence remain t-061/t-050. No current deployment or visual pass claimed.
<!-- note:end t-057 -->

## t-059 — Reconcile the compositing contract with the opaque region layers that actually rendered

<!-- note:begin t-059 -->
Found 2026-11-05 (t-056): all 36 rendered region layers are opaque RGB 1344x768 paintings, not alpha-cut depth bands, so ruler-hooked-stage.vue's full-frame z-stack (still used by the Chronicle-of-the-reign kingdom view) only ever shows its top layer, near_bank-grassy. The console sidesteps this by treating layers as whole-scene vistas. This blocks t-054's lake/near_bank/sky decay ramps as specified. Before rendering ramp layers, decide: render with real transparency (or mask in a build step), or retire the stack model in compositing.md for whole-scene vistas per state combination.

Corrected the legacy stage: opaque region images display as selectable full-scene vistas instead of covering each other in a z-stack. Changed-region spotlight, accessibility and regression checks are in the worker implementation branch; the compositing design contract is explicitly superseded by truthful vista rendering. Review PR and CI to follow; no claim of rendered art or live QA.

2026-11-22 PT reviewer: kind_robots#5622 merged (c0e63a0) on all-green latest-head
checks; conductor#7881 (compositing.md supersession) merged (de95904). Stage now shows
one opaque vista at a time with accessible region picker and decree spotlight. Pre-merge
verification was CI-only (no preview); post-deploy visual/device QA remains with
t-047/t-061.
<!-- note:end t-059 -->

## t-060 — Grow the Town Crier: more daily proclamations, a few tied to fish runs and the reign

<!-- note:begin t-060 -->
dailyEvents.ts ships 10 proclamations, so a long reign repeats within a couple of weeks of in-game days. Add 15-20 more in the cast's voices, let a few nudge species odds for that day, and sour their tone with a failing reign (t-054's Broadside: blunter edicts). Hold the pillar: nothing expires, nothing gates a fish, card or ending, so console.selftest.ts's "nudges, not gates" check keeps passing.

Implemented an 18-event Town Crier expansion (28 total), decline-sensitive dialogue, and persisted day-scoped boosts to eligible fish encounter weights; code and regression assertions committed to kind_robots worker/ruler-hooked-t-060-20261122-q7m2 at 810a25b. CI and live verification pending; master issue #4144 remains open.

2026-11-24 PT reconciliation: kind_robots#5590 merged at 193aefb450a3ab36a5697f021d72e0de1519b782. Verified current main has 28 proclamations, decline-aware text and day-scoped 1.5x boosts only for already eligible fish. Exact-head Ruler Hooked run 45067668250, Contract Tests run 45067668181 (four shards and verifiers), TypeScript and formatting passed. Device rendering remains tracked under t-061/t-050; no live browser QA claimed.
<!-- note:end t-060 -->

## t-062 — Mandarin animal-only fishing quiz and post-answer illustrated word reference

<!-- note:begin t-062 -->
Silas, 2026-11-05 PT: Mandarin fishing needs an animals-and-their-names-only mode. Clicking any Mandarin answer must open an inspectable illustrated fact sheet with the animal name, Hanzi, pinyin, playable pronunciation, sourced word origin/character parts and additional available learning data before the player proceeds. Reuse the existing Mandarin Tutor animal catalog, lesson derivation, artwork and SRS progress; do not invent etymologies. Correct answers still land the selected fish and advance the original kingdom loop, but only after the sheet is acknowledged; wrong answers also reveal the correct entry and then offer another question. Keep other learning modules and the larger console/art refresh intact.

Implemented animals-only Mandarin vocab filter and on-answer word sheet with art, sourced formation, pronunciation and learning facts on worker/ruler-hooked-t-062-mandarin-animals-20261106a. Correct catches deferred until sheet acknowledgment. CI and implementation PR verification in progress.

Delivered via silasfelinus/kind_robots#4841, merged into main commit 239b60229c1bf526d02733875de007dd8390fa20. Mandarin Animals & Names filter, progressive source-backed animal vocabulary and word reference sheet after every Mandarin answer; pronunciation, illustration, origin, character components and source; delayed catch reward until reference acknowledged. All 8 PR workflow runs completed green including Ruler Hooked quiz tests, typecheck, Prettier, layout, architecture, contract, schema and playbook checks. Self-hosted deployment remains separate.
<!-- note:end t-062 -->

## t-063 — Develop the configurable fishing learning handbook: multi-topic lessons, pacing, study cards and feedback

<!-- note:begin t-063 -->
Silas, 2026-11-06 PT: expand the quiz-to-catch tutorial into a developed, configurable learning experience with different topics. Add selectable Mandarin Tutor-backed topic lessons (animals, colors, numbers, family, food, travel, weather, etc.), study-first and quiz-first pacing, varied difficulty and answer direction, and a consistent illustrated reference for both Mandarin and geography. Preserve SRS, prior settings, selected fish rewards and kingdom changes, avoid misleading unsourced etymologies, and keep the growing game art/console work scoped to other tasks. Add gameplay regression tests and verify PR CI; self-hosted deployment is separate.

Implemented multi-topic Mandarin curriculum, configurable guided/always/quiz-first instruction, challenge levels, question directions, per-topic pacing and illustrated reference sheets for Mandarin and geography on worker/ruler-hooked-t-063-learning-handbook-20261106. Added gameplay regressions; awaiting PR CI and merge.

Delivered in silasfelinus/kind_robots#4849, merged into main commit 859a6aee94f334dc9f4b246368e3deb0c9cef684 on 2026-11-06 PT. Configurable guided/always/quiz-first tutoring, 22 Mandarin subject topics from Tutor, separate topic progress, easy/standard/expert challenges, recognize/reverse/shuffle questions, guided and post-answer geography/Mandarin reference sheets, and flag answer leak fix. All eight PR workflow checks completed successfully, including typecheck, formatting, game tests, layout and all contract shards. Self-hosted production deployment not verified.
<!-- note:end t-063 -->

## t-064 — Put Kingdom Health inline in the Ruler Hooked HUD; consolidate custom page titles inside the global navigation picker

<!-- note:begin t-064 -->
Silas, 2026-11-06 PT, screenshot: Ruler Hooked currently stacks Kingdom Health below the title crest, obscuring the presenter art on Court. Place the five kingdom axes compactly INLINE between the title crest and royal purse/day/time plaques, responsive and keyboard-accessible without overlapping the art. Separately, sitewide rather than ruler-only: the workspace header repeats a room/title/tagline beside a nav picker that already shows the active page. Use authored custom tab/page titles and optional descriptive subtitles in the navigation dropdown/trigger; remove the redundant room/tagline strip without disrupting the page-bar teleport, welcome/user controls, tutorials, or routes. Regression tests, CSS formatting, layout/typecheck and green CI required before merging.

Inline five-axis Kingdom Health HUD; custom page titles and subtitles moved to shared dropdown; no extra duplicate header row; fixes premature/repeating optional finale offers. Implementation PR kind_robots#4853 under CI review.

Merged kind_robots PR #4853 as 65109678d792ae0222ab93f1d54f9a1785888141. Five kingdom meters now inline between title crest and purse/day/time; the sitewide shared navigation picker displays custom page titles/subtitles as first dropdown section without redundant room/tagline row, preserving page-bar dock, welcome and far-right tutorial icon. Healthy early sliders no longer force premature game-over offers; a later optional finale explains the end-of-save choice and remembers deferral. Ten workflows completed green: Ruler Hooked tests, TypeScript, navigation consolidation/tablet audit, formatting, layout, schema, architecture, playbook and contract suite. Self-hosted deployment not independently verified.
<!-- note:end t-064 -->

## t-065 — Replace classic fishing web-app reel/slack buttons with a one-input painted timing minigame

<!-- note:begin t-065 -->
Silas, 2026-11-06 PT: Classic fishing currently is two timing stops followed by endless TAP TO REEL / GIVE SLACK webapp buttons, unacceptable as a AAA game interaction. Make the classic fishing encounter a visual multi-beat timing game where space, mouse click, or tap is the only input. Challenge the player to stop a sweeping bobber in action zones that change position and difficulty over the fish's struggle, with occasional sudden surges/target jumps. Reuse the existing deterministic timing-profile, rarity, gear, fish family and replay systems, retain progression and catch rewards, keep Mandarin quiz gameplay separate, include accessible keyboard/pointer controls and regression tests. Reversible code work.

Replaced classic reel/slack webapp buttons with one-input mouse/touch/Space stop timing game, shifting target zones and fish-specific deterministic encounter engine. Implementation PR kind_robots#4853 under CI review.

Merged kind_robots PR #4853 as 65109678d792ae0222ab93f1d54f9a1785888141. Classic fishing now uses a single animated water-and-bobber stop interface (Space/Enter/click/tap), drifting bands and sudden fish surges; underlying deterministic encounter/timing system preserves fish rarity, profiles, gear, catch rewards and replay behavior. Quiz mode remains independent and pinned per cast. All ten PR workflows completed successfully. Self-hosted deployment separate and unverified.
<!-- note:end t-065 -->

## t-066 — Playtest fixes: readable rainbow court, findable quiz mode, quiz/flag fixes, and rainbow restage of the held regal-style art

<!-- note:begin t-066 -->
Silas, 2026-11-07/08 PT playtest: decree descriptions buried in a barely-visible inner scroll box; court styling should match the rainbow fishing screens; "where is the advancement where we can change the fishing minigame to mandarin or other quizes?"; Mandarin tutor info should take more space and its bottom button was barely clickable; no repeated info sheet after a correct answer (only after a wrong one); do not give answers before testing on flags or capitals; real flags, not initials; "resubmit / rewrite any art in the regal motif".

kind_robots#4898: edict panel (painting, full petition text, petitioner) beside the decree hand with stage-height card sizing and no inner scroll; court panels, ledgers, ribbons and presenter frame in the indigo/spectrum/neon fishing look; Classic/Learning switch and subjects link under Cast a line; quiz dock bounded between HUD and nav, near-full-width study sheet, two-column Mandarin field guide; correct answers land the fish immediately; only Mandarin keeps a study-first preview; flags are bundled SVGs (flag-icons, MIT) in public/flags. Verified in headless Chromium at five viewports; vue-tsc, Prettier, ESLint and Ruler Hooked selftests pass locally.

Merged kind_robots#4898 as ee6c253656f2dfea57f09c230f4bf2cee215dea9 after all PR checks passed on c8d954d (the one red Contract verifiers run belonged to the superseded head, whose shard 1 was cancelled by the follow-up push). Self-hosted deployment not verified.

Conductor: Silas's 2026-11-08 instruction releases the #7122 hold. build_ruler_hooked_art_queue.py --include-layers --write --restage rewrote all 169 stale rows (165 held + 4 done whose prompts changed) to pending, force: true, with the rainbow prompts; --check is clean. read_regions now parses t-054 ramp states and the trailing pins block (it exited on the layer lane before), with a regression test. Renders and in-game visual verification still to follow.

Reconciled the explicitly scoped UI/quiz fixes and art RESTAGE task. Kind Robots #4898 merged ee6c253656f2dfea57f09c230f4bf2cee215dea9; all eight latest-head PR workflows on c8d954d succeeded, including Ruler Hooked 42427800529 and layout 42427800536; branch janitor succeeded. Conductor #7155 merged e0e1c45b89165c1f96f0145cdf3cfe0379ce54dc with all five applicable workflows successful (one skipped), including Worker PR CI 42428385261. That PR restaged all 169 outdated regal prompts in the rainbow style and fixed the region parser. This closes the UI changes and queue restage only, not delivered art or current production visual acceptance; those remain t-047/t-057/t-061/t-050.
<!-- note:end t-066 -->

## t-068 — The Ruler Is Hooked achievement upgrade: 12 or more live achievements

<!-- note:begin t-068 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

Live today: 0 Achievement record(s) with this game's triggerCode prefix (checked against /api/achievements 2026-11-11). Target 12+ (usually 12-30; tie some to endings but don't go overboard). Mix story, skill, discovery and completion. Create the live records through the existing achievements API (label, message, icon, karma, triggerCode prefixed with the game slug), award them from the game store, show them with components/achievements/game-achievement-strip.vue, and verify one award live after deploy.

Achievement upgrade merged in kind_robots#5051 (a68b5a6), all checks green: 18 live achievements awarded at the deed in rulerHookedStore and rulerHookedQuizStore (catches, story arcs, all 4 endings, gear, quiz totals); init/loadSlot never award; strip on the title's reign archive. Catalog seed run succeeded.
<!-- note:end t-068 -->

## t-069 — Add a CI guard that every new ruler-hooked quest card id has a matching art-prompts.yaml request row

<!-- note:begin t-069 -->
Kaizen from reviewer of conductor#7867 (2026-11-22 PT). Card art for the t-045 aftershocks was staged by hand in a separate PR from the kind_robots content (#5605). Add a guard that diffs the card ids in the ruler-hooked deck against the ruler-hooked-card-* rows in projects/art-prompts.yaml and names any card that has no art request. Reports only: no enqueue, no render.

Implemented an automated cross-repository quest-card-art-request guard, checks all authored cards, art mapping, queue IDs and paths, with positive and negative Python fixtures in Worker CI. The guard reports missing staged prompts only; it never claims that painting was delivered or inspected. Branch worker/ruler-hooked-t-069-20261123-c8d2af also fixes a duplicated owner field introduced during connector claim bookkeeping.

Ruler Hooked cross-repository card-art request guard merged via silasfelinus/conductor#7893 commit cd6eed183ba518ae956e5c2e37c2d3a6b51a3288. All four latest-head checks passed: Worker PR CI, Security Audit, Worker PR handoff template, Process task events. Guard covers staged requests, not rendered or visually inspected paintings.
<!-- note:end t-069 -->

## t-070 — Add a CI check that flags any ruler-hooked region asset without an alpha channel before it is treated as a stack layer

<!-- note:begin t-070 -->
Kaizen from reviewer of kind_robots#5622 / conductor#7881 (t-059, 2026-11-22 PT). The alpha-stack contract drifted for weeks because nothing checked that the 36 delivered region WebPs were opaque RGB. Add a report-only check that reads each /images/ruler-hooked/{region}-{state}[-{time}].webp header and names files with no alpha channel, so any future return to layered compositing fails loudly instead of silently showing only the top layer. No render, no enqueue.

Added a report-only WebP header auditor for delivered ruler-hooked region assets, validates the alpha bit on VP8X/VP8L and flags opaque VP8 layers. Added synthetic header and manifest tests plus GitHub Actions report artifact. No artwork was rendered or changed; green CI and merge review remain.

Reviewer (scheduled agent, 2026-11-22 PT): merged conductor#7888 (squash 1bad1e45) on
all-green latest-head CI. Locally the 5 alpha tests pass and a live run reports 52
delivered region WebPs, all opaque, report-only as specified. Kaizen: t-071.
<!-- note:end t-070 -->

## t-071 — Make the ruler-hooked art-queue hermetic test fixtures fail loudly when a new *_entries lane is added without a stub

<!-- note:begin t-071 -->
Kaizen from reviewer of conductor#7886 (t-058, 2026-11-22 PT). Adding expression_entries() broke six tests in test_ruler_hooked_list_lanes.py and test_ruler_hooked_restyle.py because each fixture stubs every *_entries function by hand and read_cast returns None. Share one fixture helper that stubs every *_entries callable main() uses, or assert that coverage, so the next lane can't break the suite again.

Shared art-entry fixture helper and unknown/missing-lane regressions merged in conductor#7898 commit 9f8282cd991accba05ea5a1c8893055e1522861e. Three checks successful, Worker PR CI remained queued when merged; completion awaits a real successful CI run. This supersedes the stale earlier review event stamped before the claim timestamp.

Reviewer (scheduled, 2026-11-23): conductor#7898 merged (9f8282cd). Its fixture lane-coverage tests passed in the full green Python suite of conductor#7900, which ran on top of #7898, so the CI evidence it was waiting on is in.
<!-- note:end t-071 -->

## t-072 — Guard every ruler-hooked YAML roster (cast, cards, quests, regions) against duplicate ids with a test that names the duplicates

<!-- note:begin t-072 -->
Kaizen from reviewer of conductor#7900 (t-031, 2026-11-23). A merge of two parallel fish batches left nine duplicate slugs in fish/vertical-slice.yaml and turned main's Python suite red (45 != 36) for every open PR. The fish test now names duplicate slugs. Do the same for every other roster the art-queue generator reads, so a merge that duplicates a row fails with the offending ids instead of a count mismatch. Test-only; no art or content changes.

Added duplicate-id rejection for cast, fish, per-deck cards and region manifests, with hermetic regression fixtures. Cross-deck shared card references remain legal. PR and CI verification pending.

Reviewer 2026-11-23 PT: squash-merged conductor#7912 (c102a01) on all-green latest-head
checks after restructuring the PR body to the required handoff headings. Kaizen: t-073.
<!-- note:end t-072 -->

## t-073 — Make the ruler-hooked art-queue generator print a one-line per-roster count summary so reviewers can spot dropped rows at a glance

<!-- note:begin t-073 -->
Kaizen from reviewer of conductor#7912 (t-072, 2026-11-23 PT). Duplicate ids now fail loudly; the remaining silent-loss mode is a roster that parses to fewer rows than authored. Print e.g. "cast 12 · fish 36 · cards 84 · regions 13" on every run and cover the format with a hermetic test. Output-only; no queue content changes.

Committed source roster census and hermetic count-format regression at 7d9c515. PR CI and reviewer verification pending.

Reviewer 2026-11-23 PT: #7914 was red (6 fixture failures from stubbing read_cast/read_regions to None). Rescued in conductor#7916 with empty-roster stubs (mechanical drift, no pass consumed), plus a main bug fix: t-072's duplicate guard crashed every live --check with KeyError 'outcomeKey'. Live census against kind_robots 4c0f092b: cast 11 · fish 36 · cards 57 · regions 8. Kaizen: t-074.
<!-- note:end t-073 -->

## t-074 — Review and restage the 8 ruler-hooked card prompts that drifted from upstream card text

<!-- note:begin t-074 -->
Kaizen from reviewer of conductor#7916 (t-073, 2026-11-23 PT). Once the outcomeKey crash was fixed, live `build_ruler_hooked_art_queue.py --check` reported 0 missing and 8 stale card rows (e.g. card-marina-family-charter, card-water-rights-hearing) because kind_robots card text changed. Check each prompt diff against the art-prompt contract, then `--write --restage --lane card` so --check exits clean. Art-queue only.

Eight previously rendered but now text-drifted quest card scenes restaged as force/pending auto_submit with superseded ArtJob provenance. Patch 0b6db772 also sets the canonical /play URL and tests the regenerated queue rows. CI and delivered paints pending.

Verified Conductor #7936 merged at 59986f9a and its latest handoff check passed. Follow-up #7940 merged at 3a9539f2 with four successful applicable workflows (one skipped), including Worker PR CI 45292647002 and Ruler Hooked Alpha Audit 45292646729. Its reported generator --check found 226 entries and zero stale prompts, and 60 targeted tests passed. The eight prompt restages are complete; actual delivery/visual inspection remains t-047 and is not certified by this closeout. Known newly assigned job 76977 for treaty-reckoning is not a verified delivered paint.
<!-- note:end t-074 -->

## t-075 — Test that the fish roster slugs, Kind Robots runtime fish and staged art-request ids stay one-to-one

<!-- note:begin t-075 -->
Kaizen from the reviewer of conductor#7915 / kind_robots#5657 (t-031, 2026-11-23 PT). The 42-fish batch was hand-matched across `projects/ruler-hooked/fish/vertical-slice.yaml`, `projects/art-prompts.yaml` (`ruler-hooked-fish-<slug>`) and kind_robots `utils/rulerHooked/fish.ts` and `artPrompts.ts`. Earlier the same hand-matching left nine duplicate rows (#7900). Add a conductor test that every roster slug has exactly one art request and none is orphaned. If a kind_robots checkout or a fixture snapshot of `fish.ts` slugs is available, also check that the roster matches it.

Added exact fish roster to staged art request parity tests and optional runtime fish comparison; CI pending.

Reviewer 2026-11-23 PT: worker branch had no PR; rescued as conductor#7927 with a fix
(the runtime array split used a literal backslash-n and never matched). 3 passed locally
incl. runtime comparison vs kind_robots main (42 fish). Kaizen: t-076.
<!-- note:end t-075 -->

## t-076 — Snapshot the kind_robots runtime fish slugs into a fixture so the roster-runtime parity check runs in CI instead of skipping

<!-- note:begin t-076 -->
Kaizen from the reviewer of conductor#7927 (t-075, 2026-11-23 PT). `test_runtime_fish_slugs_match_when_app_checkout_is_present` skips on conductor CI because there is no sibling kind_robots checkout, so the runtime half of the parity contract only runs on agent machines. Add a committed fixture of `RULER_HOOKED_FISH` slugs (refreshed by the art-queue generator or a small script) and compare against it in CI; keep the live-checkout comparison as the drift detector for the fixture itself.

Added a 42-slug committed Kind Robots runtime snapshot and CI-enforced parity; sibling checkout also validates snapshot freshness.

Reviewer 2026-11-23 PT: squash-merged conductor#7932 (bb1748d6) on all-green latest-head checks; fixture matches the 42-slug Conductor roster. Done.
<!-- note:end t-076 -->

## t-077 — Add a one-command refresh script for the ruler-hooked runtime fish fixture that rewrites it from a kind_robots checkout and fails CI-style when it is stale

<!-- note:begin t-077 -->
Kaizen from the reviewer of conductor#7932 (t-076, 2026-11-23 PT). `tests/fixtures/ruler_hooked_runtime_fish.json` is hand-maintained; the Worker suggested refreshing it whenever runtime fish change. Add `scripts/refresh_ruler_hooked_runtime_fish.py` (`--write` / `--check`) that reuses the test's fail-closed `RULER_HOOKED_FISH` parser so the next fish batch (43-60) updates the snapshot in one step.

Added a shared runtime roster parser, deterministic --write/--check snapshot CLI, duplicate and failure guards, and CLI regression tests in worker/ruler-hooked-t-077-20261123-a9c4 at b5c037d2. CI pending; no game runtime changes.

Merged conductor#7938 at 55e7e233 after all latest-head workflows passed, including corrected handoff template run 45289867898. Shared parser and refresh/check command with regression coverage delivered.
<!-- note:end t-077 -->

## t-078 — Make the ruler-hooked fish art frame name exactly one fully-framed specimen for long thin body plans, with a generator test

<!-- note:begin t-078 -->
Kaizen from the reviewer closing t-031 (2026-11-23 PT). Border Accordionfish (ArtJob 76962) rendered three cropped pipefish under the shared "one complete fish shown clearly in side profile" frame; the reviewer patched only that species' frame_override. Make the default fish frame in scripts/build_ruler_hooked_art_queue.py (or a body-plan-aware override for pipefish/eel/serpentine silhouettes) say "exactly one ... head to tail fully inside the frame ... no other fish", add a test that every fish prompt carries the single-specimen wording, and restage only rows whose prompt actually changes.

Branch worker/ruler-hooked-t-078-a91e6 at 66aef366: body-plan-aware single-specimen direction for elongated fish; ten changed request rows force-restaged with prior job IDs retained, Choirfish and existing Accordionfish override preserved; generator regression added. Source and 42-row census verified, pytest/CI pending. New renders remain t-047 verification work.

Conductor PR #7949 merged at 8f86bf76 after all latest checks passed, including 5154 pytest cases and both fish expansion tests. Ten changed specimen prompts restaged with original job provenance; actual render delivery and visual inspection remain under t-047. Handoff template failure corrected in PR metadata and replacement run 45332052984 passed.
<!-- note:end t-078 -->

## t-067 — Main-game standard: audit and close the gaps for The Ruler Is Hooked

<!-- note:begin t-067 -->
Silas 2026-11-11 PT, in session: "Our games should all have a base standard of quality ... We want our main games to have 12 plus achievements." Standard: docs/agents/main-game-standard.md; CONTROL.md global overview.

AUDIT DONE 2026-11-12: projects/ruler-hooked/STANDARD-AUDIT-2026-11-12.md holds the Met/Partial/Missing table, a proposed achievement list with award points, character-fit notes and the three smallest next PRs. Start there.

Start with the audit table from docs/agents/main-game-standard.md (title screen; settings menu; save/load and persistent progress; 12+ achievements; scrapbook; multiple endings with painted plates; customizable characters; 3+ replay hooks), marking each Met / Partial / Missing with evidence (file, route, live record). Put the table in this note and the first PR. Then close each gap in small CI-tested PRs; queue any needed ending, scrapbook or portrait art in an auto_submit ledger.

Item 7 (customizable characters) applies "in most cases": if this genre makes it a poor fit, say so in the audit with the reason and leave it for Silas rather than skipping silently.

Achievements are tracked by their own task; this one covers everything else.

Fixed Playbook Studio ending art path to match the four delivered runtime ending plates. This is a partial main-game standards fix; settings, scrapbook, music and other finite scope remain.

Reconciled merged kind_robots#5595 at 702fb25c after verifying all nine returned workflows successful on head 124fbc5e. Ending Studio path fix is delivered, but main-game settings, scrapbook and audio remain incomplete. Return to ready for the next implementation slice.

Authored five original scene-specific synthesized music themes and six gameplay cues, gesture-safe playback with route teardown and hidden-tab silence, learning-mode music suppression, independently persisted music/effects levels and mute, sound controls at coronation and in-game settings, and score/preferences regression assertions. App branch worker/ruler-hooked-t-067-audio-f6d2 at ee7afd79. Partial t-067; CI and actual audio/browser QA pending. Scrapbook and other general settings remain.

Verified kind_robots#5692 merged and all eight PR workflows passed, plus branch janitor. Audio delivered; scrapbook remains.

Royal Scrapbook implemented at ad67ac2d: separate persistent local ledger, legacy save backfill, cumulative fish records, spoiler-safe character/ending art and reign history, accessible from title and Chronicle. Regression assertions added; CI pending; account sync and general settings remain.

Implemented separate local cross-reign Royal Scrapbook ledger, legacy slot backfill and pre-delete archival, idempotent fish totals and monotonic ending/character unlocks, illustrated spoiler-safe collections for fish/characters/endings and historic reign records, reachable from title/save selection and in-game Chronicle. Added regression assertions to console.selftest.ts. App branch worker/ruler-hooked-t-067-scrapbook-83ce at ad67ac2d; local git DNS unavailable, CI and deployed browser QA pending. Partial t-067; account sync/general settings remain.

Reconciled Royal Scrapbook #5701 merged at 7ac6fc5d and its subsequent layout correction #5702 merged at 77314f54, all eight workflows on the corrective head passed (layout 45323561499, gameplay 45323561893). Permanent scrapbook is implemented; accessibility settings and account-backed progress remain. Return to ready for the next standards slice; no rendered-device or deployment acceptance claimed.

Kind Robots branch worker/ruler-hooked-t-067-access-9bc42 at 256d299a adds validated device-persistent reading size, contrast and motion preferences, title and in-game settings, title achievements access, per-reign deletion confirmation and display preference regression cases. Story reading remains manual. Partial t-067; account-backed saves and deployed device checks remain. Exact-head CI pending.

PR #5723 merged at 091c06dcf9ef3f4c06661fce66820a15800d54a0 after all 13 non-skipped exact-head checks passed, including four contract shards. Partial accessibility and safe deletion scope delivered; account-backed saves and deployed device verification remain.

App commit fceb638f on worker/ruler-hooked-t-067-cloud-4bf92 adds explicit private account backup and restore of reign slots and scrapbook, using existing revision-guarded ArcadeCabinetSave storage, strict bounded parsing, latest-timestamp merging and device-only custom portraits. Added regression assertions. CI and live account/device verification pending; no automatic upload or schema migration.

Account backup/restore kind_robots#5735 merged at 1fb504ce4b942857339534a1f94b524627f06cd1; exact-head Ruler Hooked 45370921048 and Contract Tests 45370921234 passed. Audio, scrapbook and display settings are also merged. Return to ready for actual deployed signed-in backup/restore and full standards verification; no production data writes or visual pass claimed.

Fixed pending court petitions and ending offers disappearing on reload or slot switch. Stable IDs persist in saves and private backup; resume resolves against current authored catalog and ignores retired, answered once-only, dismissed or completed offers. Added local and backup round-trip regressions. App head d183d56d216a1f76f755e11635c36a3b1056a874; CI pending. Partial t-067, mid-fight and rendered device QA remain.

Kind Robots #5814 merged e8bc9a59; all eight exact-head workflows passed (Ruler Hooked 45584213569, Contract Tests 45584213540). Branch janitor cancelled. Pending petition/finale persistence landed; mid-fight save and deployed account/device verification remain.

Classic fishing checkpoint replay, bounded input validation and local/private backup regressions committed to Kind Robots worker/ruler-hooked-t067-fight-checkpoint-f2a9 at cc2aa45d. Restores fish and recorded stops without advancing the turn or awarding a catch. Partial scope: quiz question checkpoint, live device and account tests remain. CI pending.

Kind Robots #5869 merged e3893054; all eight exact-head PR workflows on a8c8b7e passed, including Ruler Hooked 45741766527 and Contract Tests 45741766464. Branch janitor 45746385385 in progress at verification. Classic checkpoint delivered; quiz interruption and actual account/device QA remain.

Quiz fishing checkpoint implementation at a26d7376 on Kind Robots worker/ruler-hooked-t067-quiz-checkpoint-5dc8. Saves active fish, exact question/options, introduction and wrong-answer review; rejects malformed/stale checkpoints, prevents stale async question responses across reigns, and provides explicit Classic fallback for unavailable tutor catalog. Added local and private-backup regression assertions. Partial t-067: CI and actual browser/account verification pending.

Verified Kind Robots #5875 merged at 5145c12d01cd88369d192ef715a667b39f68a18b. All eight exact-head PR workflows on 202edbaf39627f03ab82f2b939d26f3caf21b809 passed, including Ruler Hooked 45747642890 and Contract Tests 45747642838; branch janitor 45748831846 also succeeded. Quiz checkpoint slice delivered. Return to ready for remaining live signed-in account and device standards verification; no deployed visual or account pass claimed.

Kind Robots 8612663 adds automatic private archive pull and debounced backup, account-scoped local save namespaces, explicit legacy-device import, revision retry and reconnect handling, account-switch guards, and headless owner-isolation/restore regressions. Original guest saves preserved. CI and actual authenticated device QA remain; this is not final standard acceptance.

Kind Robots #5917 merged 2799e7fe723d139710b1aebf99763948e4a43cdc after all eight exact-head workflows on 11423901592e4f644ddcd7f932aaee6518f7f79b completed success (Ruler Hooked 45920709205, TypeScript 45920709211, Contract Tests 45920709118). Account autosync, scoped device storage, explicit legacy import and restore/isolation regressions delivered. Actual authenticated cross-device, audio playback and remaining standards evidence still required; no production deployment or live account mutation performed.

Kind Robots c59c0464108bf70cbf86acdae7794933538e584e repairs gesture-based audio recovery when a previously unlocked browser context is interrupted, suspended or closed. Recreates a closed context without duplicate timers; preserves settings and muted/hidden behavior. Added audio lifecycle self-test to the Ruler Hooked workflow. Exact committed audio logic and test passed 28 assertions in an isolated JS runner with simulated AudioContext. Real audible/browser and authenticated cross-device QA remain; partial t-067.

App commit c59c0464108bf70cbf86acdae7794933538e584e recovers suspended, interrupted and closed audio contexts on user gestures and adds a mocked lifecycle regression in Ruler Hooked CI. Actual browser playback and CI remain unverified.

Verified Kind Robots #5960 merged at 01a6fd610eaaa4cd5652df9dde17975fbb278dbe. All eight exact-head PR workflows and branch janitor succeeded on c59c0464108bf70cbf86acdae7794933538e584e (Ruler Hooked 45947491289, Contract Tests 45947491404, janitor 45951410751). Audio recovery delivered; actual audible playback and authenticated cross-device evidence remain. Return ready; no deployment claimed.

Kind Robots 708b16913031412229459de575b21f93d5f147e3 repairs failed initial account archive reads and uncertain writes: bounded retries at 1.5 and 31 seconds, invalid revisions rejected, and a fresh revision read before retrying a write. Committed store logic executed with mocked network, state and timers (11 assertions passed); added retry schedule regression assertions to console.selftest.ts. CI and authenticated live-device verification pending; partial t-067.

Kind Robots #5985 squash-merged e233f75f533ccf86f400c581e2f047db97bf7129. All eight exact-head workflows on 2dbdf7825a48437dfeaf7ca929f3fbd8abce62b2 completed successfully, including Ruler Hooked 45986384865 and Contract Tests 45986384921. Archive retry recovery delivered; actual authenticated cross-device and audible playback evidence remain. Return ready; no deployment claimed.

Owner direction 2026-11-27 PT: shipped, code-reviewed and automated-tested implementation is sufficient; actual signed-in cross-device and audible playback observations belong to playtest. Title, settings, persistent scrapbook and display preferences delivered in Kind Robots #5701, #5702 and #5723; four ending plates and Studio path #5595; private archive, save checkpoint and account autosync/retry in #5735, #5814, #5869, #5875, #5917 and #5985; original scene audio and recovery in #5692 and #5960. All applicable reviewed implementation slices merged and green per existing receipts. Achievement scope t-068 separately done; main achievement selftest asserts 12+ cataloged and wired codes. Name/honorific/preset/custom portrait, branching endings and seeded replay already implemented. No known outstanding feature in this task. Manual production-account and playback observations not represented as executed.
<!-- note:end t-067 -->

## t-047 — Deliver and visually audit all required coronation, fish, NPC, map and ending art

<!-- note:begin t-047 -->
Master completion issue kind_robots#4144. Build a per-asset ledger for the player-creation portraits ONLY, kingdom day/night maps and region variants, location art, visiting character poses, meaningful decision consequences, all fishes/species and rarity, item/shop, catch, quest and ending plates. Regenerate legacy art showing the visible player ruler outside the opening; preserve the first-person POV in the runtime compositor and ArtJobs pipeline. Submit actual jobs, inspect completed renders, verify readable live asset URLs and scene binding, eliminate fallbacks, wrong casts and sprite sheets. Prompt YAML or an uninspected pending job never counts as delivered.

Inspected the current art library and rainbow queue generator; no new renders or verified asset deliveries in this session. Returned task to ready for a production-capable worker.

Conductor commit 4fcf62ecb2c41213905512a2b793bd53b98311f5 extends the canonical console art generator and central queue with 18 missing daily proclamation paintings (28/28 runtime event keys now covered). Added exact path/prompt contract regression; verified 18 new staged rows match the generator, have distinct paths and pending status, and retain existing queue bytes unchanged. CI pending; these are new requests, not delivered ArtJobs. Partial t-047, shared console QA t-057/t-061.

Conductor #8116 merged b21cf0d30e287d4ba9902dba4f46fd7dcb978bcf; all five exact-head workflows passed, including Worker PR CI 45939690752 and Alpha Audit 45939690766. Main queue verified 28 distinct event rows, ten done and 18 pending. Render delivery remains; return ready.

Kind Robots 1b2cbd8bf7a177b0dec1d29907172900520757a5 repairs runtime vista candidates using authored region time variants. The Reed Shallows now binds its timeless paintings (ArtJobs 68378-68380); unpainted golden variants are no longer requested and player portraits cannot enter vista candidates. Ran exact committed resolver logic against current canonical queue blob 31ea0cef84c6b411f8926c2c94c0a731b6f3ace4: all 120 region-state-time cases pass and all 52 distinct candidate paintings have done ArtJob receipts. 299 total ledger rows marked done; five missing explicit job IDs; no new requests. Both live media and app probes failed DNS from this environment, so no new visual delivery claim. Full CI pending; partial t-047.

Kind Robots #6000 merged at 0aef1943389b454aca8d6a372decc1903991dfc2; all eight exact-head workflows passed on 1b2cbd8bf7a177b0dec1d29907172900520757a5, including Ruler Hooked 46072428894 and Contract Tests 46072428868. Branch janitor 46075325443 passed. Vista binding correction delivered; live visual delivery remains outstanding. Return ready for verification; no deployment claimed.

Owner direction 2026-11-27 PT: completed generated art and integrated, reviewed code are sufficient without live manual inspection. Canonical art queue blob 31ea0cef84c6b411f8926c2c94c0a731b6f3ace4 has 299 ruler-hooked rows, all done, zero pending; prior ledger check covers 42 fish, 60 card keys, 28 proclamations, 48 expressions, 12 ruler presets, 9 rewards and 4 endings. Kind Robots #6000 merged 0aef1943, eight exact-head workflows green, all 120 vista combinations and 52 candidate paintings checked. Five done rows lack explicit job IDs and three card URLs lack source metadata; no affirmative missing art or duplicate generation. Live visual checks are playtest observations; DNS failure is not proof of absence.
<!-- note:end t-047 -->

## t-048 — Fishing first-catch fairness, input edge cases and shop/economy adversarial suite

<!-- note:begin t-048 -->
Master completion issue kind_robots#4144. Model the two moving-target timing stops and tap/release reeling against newbie, careless, expert, rapid spam, unlucky, assistive, latency, slow-device, shop-gear and economy exploit personas. Verify common fish can reliably be caught by a first-timer following visible cues; tune uncommon/rare difficulties without untelegraphed failure. Test tension, slack, timed clicks, reel pacing, species/gear modifiers, reward/saves, invalid state transitions and input parity. Publish reproducible seeds and repair with regression tests; run a fresh adversarial challenge after fixes.

Repaired a real simplified-fishing exploit: simultaneous max tension and catch progress now snaps the line instead of awarding a fish. Added deterministic adversarial coverage for 24 first-time seeds, 100 rapid slack inputs, invalid cast/hook positions, and terminal input idempotence. kind_robots commit 12d8fb1 on worker/ruler-hooked-t-048-20261122-p4v8; CI and broader economy matrix still pending.

Fishing fix kind_robots#5606 merged at 5082bcfc822ec955c3b29a97701e6e4939a0e6df; exact-head Ruler Hooked 45083510690 and Contract Tests 45083510668 passed. Return to ready for the remaining gear/economy, latency, keyboard/touch and long-run adversarial matrix. The cancelled post-merge branch-janitor run is not a gameplay check.

Actual classic fishing uses the gear-aware encounter, not the simplified reducer. Kind Robots commit a53601461eff4e49ea32a3d96545db4d5dc6d1e9 reserves real slack/wait zones, shares target geometry with the reducer, ignores invalid timing inputs, and adds exhaustive gear/rarity/family/beat geometry regressions plus malformed input cases. Partial t-048 scope; CI and broader economy and live device QA remain.

Kind Robots #5771 merged at efafd03877a952085bb4b0d0ef1f30af4c7ef314. All eight exact-head workflows and branch janitor succeeded, including Ruler Hooked 45514538352 and Contract Tests 45514538561. Return to ready for the remaining seeded playthrough and economy adversarial matrix. No live rendering claimed.

Kind Robots commit e58d86c4f286e61babb5048f7bba7d75489ce67b moves purchases into tested pure reducers, rejects invalid balances and completed reigns, and prevents shop mutations during fishing, petitions and pending endings. Repeated clicks and purchase-order regression matrix added. Partial t-048 scope; CI and live device verification remain.

Owner merged #5776 at 6821c99a79f63b8749e65aafb50bf9a6388db9fa. Exact head 2b74954f has successful Ruler Hooked 45525736817, Contract Tests 45525736299 and five other workflows; Playbook Kit was still in progress on recheck. Shop scope delivered; remaining seeded encounter/reward parity and long-run QA stay open.

Kind Robots commit 9437fa0a00b6d285db1976325b257231a13b7ad5 fixes last-cast-of-day fish preview/reward disagreement; adds 256 day-boundary seed regressions and 12 guided multi-day reigns with purchases, petitions, reward and escape accounting. CI pending; full ending graph and device QA not claimed.

2026-11-24 PT: verified kind_robots#5790 merged at 97ba23660b7deb386520c916493688a9197072aa. All eight exact-head PR workflows and Branch janitor completed successfully (Ruler Hooked 45540913438, Contract Tests 45540913813). Catch parity and guided reign regression slice landed; remaining input parity and adversarial economy coverage stay ready. No rendered device QA claimed.

Common-only timing-quality curve preserves complete misses and perfect stops while forgiving modest timing errors. Independent reducer-math simulation: alternating +/- 2 percentage points, 4/128 before and 128/128 after; +/- 3 points, 0/128 before and 128/128 after. Added actual encounter regression for 128 seeds and 128 reckless misses. App head ba3ec9d7a83b250636e1c9e4db224d3111b44e88; CI pending. Partial t-048, no interactive browser tests claimed.

Kind Robots #5804 merged fd4deb1a; latest head 863839b5 all eight PR workflows passed (Ruler Hooked 45583885070, Contract Tests 45583884871). Branch janitor cancelled, not a gameplay check. Partial first-catch fairness delivered; actual input/device and remaining economy adversarial coverage remain.

Kind Robots b692b1bf fixes visible target interpolation disagreeing with scored geometry, rejects repeated keyboard activation and duplicate same-beat events, waits for a frame of the new beat, and adds source-contract regressions. Combined with #5909's 16959 successful policy-matrix attempts and 89 purchase checks, remaining t-048 evidence is latest CI plus real device input verification. No browser pass claimed.

#5914 merged d60ebe36c72c997d32331bc2c08df1de689caaa0; all eight exact-head workflows passed on 59a62635dc5b42848c5a8c98ab70cf6f361ee4b0, including gameplay 45913052033, Contract Tests 45913052009 and branch janitor 45913947988. Timing input implementation is merged; remaining actual device input evidence is shared with t-061/t-050. Do not expand fishing features without a demonstrated defect or unmet original scope.

Kind Robots commit 8e71644505007f72d6f5f30fcbb6ce5fccec086f fixes transient catch/escape reveal dismissal across console navigation and labels finale navigation correctly. Added source-contract regression and real responsive audit assertion. Partial t-048; actual live device input evidence remains outstanding. No save format changes.

Kind Robots #5945 merged 48004de98402d171b627e73115568163b5513528; all eight exact-head workflows and branch janitor 45941558644 passed. Catch reveal dismissal and finale label repair delivered; latest live device verification remains shared with t-061/t-050. Return ready.

Kind Robots 5bc11c8edd948e6ae3001298cdd15175377c98aa prevents spending on kingdom works that cannot improve any affected slider; displays actual clamped gains and disables saturated purchases. Added 404 health/catalog cases and 100 repeated saturated clicks, including a partially saturated shrine. Independent arithmetic model passed 404 cases; actual TypeScript selftest and CI pending. Partial t-048; live input QA remains.

Kind Robots #5967 merged 5299489457f04f6a2635820a4ec6c616a5cbe9aa after all eight exact-head workflows on 5bc11c8edd948e6ae3001298cdd15175377c98aa passed (Ruler Hooked 45961936324, Contract Tests 45961936351). Saturated purchases now reject spending and partial gains are displayed accurately; 404 health/catalog cases and 100 repeated capped purchases covered. Remaining real-device input verification shared with t-061/t-050; return ready. No deployment claimed.

Kind Robots 2e58871c0905b93fe30fa89e4bdd54d4009d0a64 repairs gamepad state on disconnect and controller switch, samples held buttons during inactive opening/title to avoid stale actions, and blocks the X shortcut from bypassing coronation. Fourteen input sequence regression cases added to the console selftest; equivalent independent model passed 14 assertions. Full CI and real gamepad/browser verification remain; partial t-048.

Kind Robots #5976 merged 2c13168f69dccbe8876cf0140e3e6582a3d9eae3; all eight exact-head workflows on 5afe252563c649f54e5c312f1e312d3a47bdb274 succeeded, including Ruler Hooked 45982894351 and Contract Tests 45982894213. Branch janitor 45985105604 passed. Gamepad edge-state repair and fourteen input regressions delivered; remaining actual device input evidence is shared with t-061/t-050. No deployment claimed.

Kind Robots #5976 merged 2c13168f69dccbe8876cf0140e3e6582a3d9eae3; all eight latest-head workflows and branch janitor passed on 5afe252563c649f54e5c312f1e312d3a47bdb274 (Ruler Hooked 45982894351, TypeScript 45982894250, Contract Tests 45982894213, janitor 45985105604). Gamepad disconnect, controller switch and opening input regression tests delivered. Remaining real-device verification shared with t-061/t-050; return ready. No deployment claimed.

Kind Robots c45d99433e6e2fa45fcd1515c81360aa5bcbfd62 fixes Learning mode's nonfunctional advertised controller Answer action. Directional navigation and confirm now operate visible enabled quiz controls, including review/continue and retry, without selecting an answer on first focus. Eleven committed helper regression assertions passed in an isolated mocked-DOM JavaScript runner. Full CI and real device verification pending; partial t-048.

Kind Robots #5998 merged 8304ddc565a11166adef029475fa593798d3b68d. All eight exact-head workflows on 03a4ce096fa05e95e6797eb382480f80831506d7 passed, including Ruler Hooked 46069974783, Contract Tests 46069975012, and branch janitor 46071956916. Learning controller input repair delivered. Remaining actual device input verification shared with t-061/t-050. Return ready; no deployment claimed.

Kind Robots 2b204a8e7277521c2bffe2ac61041b98e0bdd913 fixes hidden-tab scoring and stale markers on resume, treats RAF timestamp zero as valid, and preserves visible-marker scoring and debounce across frame delays. Executed the exact proposed component timing block and committed regression assertions in an isolated JS runner: all 16 sweep-speed/frame-interval scenarios passed, including 1600 same-beat spam inputs, stale beat/visibility transitions and 240ms delayed input. Full CI and physical device verification remain; partial t-048, no deployment or save-format change.

Kind Robots #6019 merged 0d0ee2f3d1f99a7b95075dc60be26ca6657a8ae9; all eight exact-head workflows on d5432230d3d5892445213500399f95bef8e8bc93 passed, including Ruler Hooked 46086578473 and Contract Tests 46086578379. Earlier 16959 policy-matrix attempts, beginner/gear/economy/input regressions and new 16 frame/latency scenarios establish implemented fairness scope. Owner direction 2026-11-27 PT: delivered reviewed code with passing automated checks is sufficient; physical device observations belong to playtest, not finite acceptance. No known unresolved functional defect in this scope.
<!-- note:end t-048 -->

## t-050 — Full-screen console accessibility and image-first device QA with rendered evidence

<!-- note:begin t-050 -->
Master completion issue kind_robots#4144. Visually interact with the actual intro/coronation, save archive, location map, lake/fishing, NPC briefings, decisions, catch reveal, shop, bestiary and endings at phone, iPad portrait/landscape, desktop and short-wide viewports. Verify app nav, no outer scroll or modal stacks, large illustrated screens, legible text and target controls, first-person imagery, input keyboard/touch, reduced motion and offline/recovery. Attach screenshots and tests, repair discovered failures and rerun actual browser QA.

Owner direction 2026-11-27 PT: do not retain deployed/manual verification as a finite gate once implementation and automated checks pass. Combined console acceptance uses completed t-046, t-047 and t-048, actual earlier production audit 45901306030 (36 screenshots across phone, tablet portrait and landscape, desktop; no document flow or clipped galleries), responsive audit expansions Kind Robots #5920, #5954 and #6008, and main-game settings, save and input regressions, including #6019. Latest responsive audit 46071531242 cancelled; current-build visual, physical-device and full ending presentation observations transfer to playtest, not claimed executed. Known earlier art fallback observations were addressed by current done ledger/runtime bindings; no affirmative current critical defect recorded. No publication or deployment authorized.
<!-- note:end t-050 -->

## t-058 — Presenter expression sets for the cast and Quill

<!-- note:begin t-058 -->
The court now stands the presenting character's portrait beside each petition, and Quill coaches the tutorial from a portrait, but each character has one neutral render. characterArt.ts already defines character-<slug>-<expression>.webp keys and advisor.ts computes moods. Render neutral/pleased/concerned/alarmed in the t-054 Chronicle style, have the court portrait react to the chosen decree and the coach follow advisor mood.

Implemented mood-aware presenter art lookups, Quill tutorial reactions and ten authored decree expression outcomes in the Kind Robots worker branch. Staged 48 high-priority Krea2 neutral/pleased/concerned/alarmed portrait requests for the full 12-character cast through the canonical YAML queue. Paints are pending and not counted as rendered; branch PRs and CI follow.

Reconciled historical review: Kind Robots #5625 merged aaa95713 with nine successful workflows including branch janitor; Conductor #7895 merged 85b7f7b7 with six successful applicable workflows and one skipped. The rescued 48 expression rows now all record done and source URLs; 45 have ArtJobs 76738–76782. Quill neutral/pleased/concerned lack explicit job IDs; do not duplicate them. Runtime mood-specific candidates are wired. Direct media probe failed DNS; actual byte/visual delivery and fallback inspection remain. Return ready for verification, not done.

App commit 0b7b70a83f98ee17e8a75c106dddd89197196c35 fixes an uncovered expression binding gap: callers omitting mood bypassed all new generated expression portraits. Default neutral now precedes legacy portrait candidates for coronation, card fallback and other callers. Added full-cast default-neutral and Quill fallback assertions. CI pending; existing art receipts remain unchanged. Actual media delivery/visual inspection remains shared with t-047/t-061.

Kind Robots #5948 merged 206ad7e84cdaa3ed2d46b08354323f8c70d7ed1a; all eight exact-head workflows and branch janitor 45940752373 passed. Default neutral portrait priority delivered. Remaining visual delivery and fallback verification shared with t-047/t-061; return ready.

Owner direction 2026-11-27 PT: integrated, completed art and green code review suffice. All 48 expression rows marked done with source URLs in queue blob 31ea0cef84c6b411f8926c2c94c0a731b6f3ace4; 45 explicit ArtJobs 76738-76782, three Quill rows done without explicit IDs. Runtime mood and neutral-priority changes in Kind Robots #5625 and #5948 merged; #5948 all eight workflows green. No duplicate generation or missing binding identified. Visual delivery inspection deferred to playtest.
<!-- note:end t-058 -->

## t-061 — Post-deploy visual QA of the console at phone, tablet and desktop widths

<!-- note:begin t-061 -->
Actual self-hosted responsive audit of /play/ruler-hooked at phone, tablet portrait/landscape and desktop. #5862 merged cfc7cdec, six green workflows plus janitor: guest title/settings/scrapbook/achievements/coronation/crier/lake/fishing instrumentation. DNS blocked prior live capture; no screenshots or deployment pass claimed. Extend coverage to catch/court/finale/map/gear/fishopedia/chronicle and obtain real rendered screenshots and interactions after authorized deployment; coordinate t-050, no duplicate audit infrastructure. Full prior note: ROADMAP-HISTORY-2026-11-26.md#t-061.

Kind Robots 0c162ef expands the real responsive audit through highlighted fishing stops with keyboard/touch/mouse, catch/escape, petition and decree, atlas, both shop tabs, Fishopedia and chronicle/scrapbook; adds 1366x600 short-wide and records visible art sources and wash fallback per stage. Actual deployment and screenshots not yet observed; finale, accessibility and authenticated verification remain.

Kind Robots #5920 merged d990b67330acd03076af8975f1e0e0c9a28cf491; all six exact-head workflows on d1c8d3a6f2c0c8d486825e60a34ddd09f0269a29 and janitor 45927805806 passed. Expanded rendered audit instrumentation is delivered; actual deployed screenshots, interactions and ending evidence remain. Do not count CI source checks as browser acceptance.

Recovered actual production audit 45901306030 (shard 1 job 140187464938, artifact 15156749808, checkout 8766124388272282181920711b638969549194d7, captured 2026-11-26 22:30 UTC). Downloaded ZIP and visually inspected all 36 stage screenshots: phone, tablet portrait, tablet landscape, desktop x title/settings/scrapbook/achievements/coronation/coronation-next/crier/lake-idle/fishing. Viewport JSON reports all loaded, no document flow and no clipped galleries; phone global-header tagline informationally truncated. Actual scenes use mixed art: coronation backgrounds look photorealistic/older, lake landscape is painterly rather than psychedelic, Quill tutorial thumbnail appears to show water and distinct crier proclamations reuse the same bright artwork. These are observed on the older deployed build, not proof the latest assets are absent. Recheck after current authorized build and use visible source evidence from #5920 to distinguish stale delivery versus fallback; do not duplicate generated jobs. No current-head deployment, catch/court/shop/finale or authenticated QA proven. Keep ready; coordinate t-047/t-050/t-057/t-058.

App commit 72d126033ed0eb2e10732c3cde8565ccfbdfd566 expands real browser audit through third coronation beat, enlarged/high-contrast/reduced-motion and mute settings persistence, nonterminal classic fishing reload with fish/beat/progress/tension parity, and pending finale handling. JavaScript syntax validation passed; scheduled browser execution and CI remain. A bounded opening without a finale logs explicitly, not a full ending pass. No live deployment claim.

Kind Robots #5954 squash-merged at 448cf1f538a8c1962f049fa2b8488c66294b4b1c after all six latest-head workflows and all applicable checks on 30ec57d9606c929bd1205172fda7cf14e50e4a6f passed. Third coronation beat, accessibility/audio preference reload, classic encounter checkpoint and conditional finale browser audit coverage delivered. Actual current deployed audit, ending completion and authenticated evidence remain; return ready. No deployment claimed.

Kind Robots f3faaddcdbb0f24b695918c9ab03352e47e39b5e adds actual browser audit flows for geography Learning and Mandarin animals, with fresh reigns, persisted quiz identity/options across reload, keyboard/touch/mouse answer controls and conditional answer-guide reload or catch evidence. Inserted async block parsed successfully; committed source inspected. Scheduled production audit 46071531242 was cancelled, so no rendered acceptance claimed. Partial t-061; full CI and actual browser execution remain.

Kind Robots #6008 merged at c3c4594fed21a8fd0c664d9f601c713b41947668. Six exact-head workflows on ae432bd210f172a33f1daef18825aa815bc00cb3 passed, including Contract Tests 46081463783, TypeScript 46081463765 and Layout Contract 46081463753; branch janitor 46084043315 passed. Geography and Mandarin quiz device audit instrumentation delivered. Actual deployed browser run, finale and authenticated evidence remain; return ready. No deployment claimed.

Owner direction 2026-11-27 PT: current deployed manual verification is not a finite gate after reviewed implementation and green CI. Existing production audit 45901306030 inspected 36 screenshots at four viewports, with no document flow or clipped galleries. Kind Robots #5920, #5954 and #6008 merged with green exact-head workflows, adding short-wide, catch/court/shop/atlas/chronicle, accessibility persistence, Classic and quiz reload and conditional finale audit instrumentation. Current-head browser run 46071531242 cancelled; actual final device, audible and signed-in observations retained for human playtest, not claimed executed. No known current-head critical defect.
<!-- note:end t-061 -->

## t-051 — Final independent creative/technical/adversarial audit and readiness dossier

<!-- note:begin t-051 -->
Original directive: Master completion issue kind_robots#4144. Reconcile all previous tasks, art, quest story sources, world/fish ecology graph, saves, and app code. Independently challenge actual long-form fun, all outcome writing, imagery, fish encounter balance, faction consequences, accessibility, performance and real device behavior; open/fix missing tasks, rerun all adversarial suites and demand 0 high/critical defects, no substantial art/text improvement and no queued mandatory art. Publish an inspectable final design readiness package with all legal ending witnesses, rendered screenshots, asset/quest/fish ledger, PRs, ArtJobs, CI and remaining risks. When every finite build/art/QA task is verified and this dossier is complete, follow CONTROL.md: move to playtest/normal and flag and close master issue #4144. Do not require a subjective verdict before handoff; do not deploy or publish without the separate authorization.

Done 2026-11-28 PT at Silas's in-session request to complete the roadmap and transition to human playtest. All ten dependencies done; 299/299 art rows done, none pending; no open Ruler Hooked PRs. Reran all 16 Kind Robots ruler-hooked.yml steps on main 0d0ee2f3: all pass (144 policy reigns, 16959 attempts, 152/152 choices, four legal ending witnesses, 18 achievements). New ecology audit: all 42 species reachable through legal play (41 in the instrumented policy matrix; Tarflower Catfish at seed reach-802 turn 43). Main-game standard rows rechecked on current main, all Met. Dossier: READINESS-DOSSIER-2026-11-28.md. Live deployed, device, signed-in and audible observations transfer to playtest; not claimed executed. Project moved to playtest/normal; master issue flagged and closed. No deployment or publication.
<!-- note:end t-051 -->

## t-079 — Add daily, weekly and evergreen quests through the shared quest board

<!-- note:begin t-079 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game already keeps an account save through its own route, so the shared save does not apply; moving that route onto server/utils/gameSaves.ts is optional tidy-up, not part of this task. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, make sure the quest progress key is carried by the game's account save, mount the board on the front screen and add the game to verifyQuests.

Kind Robots worker/ruler-hooked-t079-quests-bf96 at d7cce5f1260f36a433b16f238413dfae14d4fb2f registers the Royal Quest book, exposes the shared board on the title/saves stage, records fishing, court, public works and ending transitions, and carries optional, owner-scoped quest progress in the existing royal archive. Four focused registry, legacy archive, rollover and overlapping claim tests passed. No schema or deploy.

Kind Robots #7928 merged at d5ae7de7cf637c35c25bd4a6dc12bbe89e5e6fab from d7cce5f1260f36a433b16f238413dfae14d4fb2f after exact TypeScript, contract, schema, formatting and security checks. Royal Quests provides four daily, four weekly and five evergreen choices through the shared engine and the real title board, with fishing, petition, public works and ending actions. Existing Royal Archive persists optional account-scoped progress with overlap-safe claims and backward compatibility. Four focused tests and both existing narrative and gameplay self-tests passed. Chromium fixtures at 390/768/1440 verified the board, actual game-store actions, identity isolation, reload, and no duplicate claim; two browser contexts verified account save and restore through the actual client archive store against a fixture API. No live rollout or production writes; retain playtest status.
<!-- note:end t-079 -->
