# superfamous — task history archive

Full `note:` prose for completed superfamous tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-029 — Write the plans for sound, music, achievements, quests, Legacy and the NPC draw deck

<!-- note:begin t-029 -->
Done 2026-12-03 PT: projects/superfamous/FRONT-END-PLAN.md. Owner-directed 2026-12-03 PT. FRONT-END-PLAN.md: the screen map and what each placeholder becomes; a sound and music plan (cues for placing tokens, reveals, showdowns and headlines, a title theme, rights-safe sourcing); the achievement list; daily, weekly and evergreen quests with cosmetic rewards only; the Legacy mode outline; and how the NPC draw deck is built, drawn and shown.
<!-- note:end t-029 -->

## t-026 — Build the Superfamous front end and wire it into Kind Robots navigation

<!-- note:begin t-026 -->
In review 2026-12-03 PT: built in kind_robots pull request 6477 (open, not merged, not deployed). Owner-directed 2026-12-03 PT, not gated by t-010. An illustrated title screen at its own route with Play, Versus, Legacy, NPC Deck, Scrapbook, Achievements, Daily Quests and Settings, each a real screen or an honest placeholder. Link it from Play, the navigation and the highlights menu, and remove Prom of Doom and Villain Tactics from those menus while leaving their routes, code and saves in place. A working settings menu through the shared registries. An admin link visible only to admins.

Front-end route, menu links, settings and explicit placeholders on main; retired links hidden and historical routes preserved. Contract run 47246915085 shard 4 passed; PR 6477 reports desktop and phone-width browser coverage. Art delivery remains t-027.
<!-- note:end t-026 -->

## t-028 — Build the admin NPC deck console

<!-- note:begin t-028 -->
The admin deck console is in review 2026-12-03 PT: built in kind_robots pull request 6477 (open, not merged, not deployed). Owner-directed 2026-12-03 PT. Reached from the admin link on the front end. Shows the 48-character NPC deck with existing art and each character's effect per role (Sidekick, Love Interest, Nemesis, Nemesis's Partner, Team, Grand Villain). Silas can edit a role's power idea, ask for an art revamp with notes, and submit; submissions reach Conductor as review notes. Repurpose the Villain Tactics editorial review work where it exists. Admin access only.

Admin NPC deck, role text, review submission and access checks landed in PR 6477. Main contract checks 48 identities, six roles, review payload, admin route and API auth; shard 4 passed. Interactive authenticated admin browser/production QA not independently verified; retain under full QA.
<!-- note:end t-028 -->

## t-030 — Lay the front end out as a profile page with Top Friends as the role slots

<!-- note:begin t-030 -->
Owner direction 2026-12-03 PT (late afternoon): a filled role in the preview can be reinforced once and shows a Reinforced badge; NPC profiles show the base effect and the reinforced bonus. Owner correction 2026-12-03 PT (afternoon): the list is a look only. The preview now refuses to move anyone between roles or overwrite a taken role. Owner-directed 2026-12-03 PT, not gated by t-010. In review: built in kind_robots pull request 6477 (open, not merged, not deployed). The title screen is a profile page (link strip, profile block, details table, blurbs, Top Friends, friend comments). Top 4 is the Standard cast: Sidekick, Love Interest, Nemesis and the Grand Villain, who is in everyone's list. Top 8 adds the Nemesis's Partner and a three-person Super Team for Legacy. Each NPC has a profile with a contact box for adding them to a role; the choice is saved on the device. Inspiration only: no MySpace name, logo or copied assets. Not yet seen in a browser by an agent: CI typecheck and contracts are the only verification so far.

Profile layout, fixed Top Friends roles and reinforcement preview on main via PR 6477. Contract tests assert unique fixed roles, Top 4/8, no overwrite, saved profile and role reinforcement; shard 4 passed. Prior developer saw desktop profile; match layout work remains t-007.
<!-- note:end t-030 -->

## t-031 — Starter pick and three-form preview on the profile

<!-- note:begin t-031 -->
Seen in a browser 2026-12-03 PT: an agent saw the profile page render at 1280 px with the starter box and the Top 4 list; the pick on the profile was not clicked through. Owner direction 2026-12-03 PT (afternoon): each form names its level of power, and other characters' powers show as open to grab. Owner-directed 2026-12-03 PT, not gated by t-010. In review: built in kind_robots pull request 6477 (open, not merged, not deployed). The profile deals a hand of three powers and two affinities; picking one of each makes the player that character, with their signature power at level 1 and draft starting attributes. A three-form strip previews Nobody, Rising Star and Superfamous by alignment using existing portraits; second-form portraits are marked as needed. Stat goals and attribute numbers are drafts until the simulation sets them. Not yet seen in a browser by an agent.

Starter and three-form profile preview on main via PR 6477. Contract checks nonoverlapping candidate hands across 200 seeds and form power counts. Form pilot artwork remains t-032; real level 2/3 power rules remain t-003/t-004/t-011.
<!-- note:end t-031 -->

## t-001 — Verify the reuse audit against Kind Robots main and pick the experiment set

<!-- note:begin t-001 -->
REUSE-AUDIT.md was built from the 2026-12-02 Villain Tactics audit without re-reading code. Verify each retain, adapt and archive row against current Kind Robots main and replace descriptions with real IDs and paths. Choose the experiment content by ID: 12 NPCs, about 24 powers from specialPowers.json, about 24 opportunity cards from patrols, night cases and mission offers, 3 grand villains from the eight masterminds. List queued Villain Tactics art jobs, keep renders that fit Superfamous cards and stop only work with no use here. Delete nothing.

Verified current source paths and explicit experiment IDs, recorded old art receipt inventory, corrected independent antagonist casting. Audit PR pending; no live queue or delivery claim.

Conductor #8424 merged; 21 successful and 2 skipped latest-head checks verified. Canonical REUSE-AUDIT.md contains the exact source paths and experiment IDs (12 NPCs, 24 signatures, 24 encounters, 3 independent boss candidates). All 203 predecessor ledger receipts are DONE; no recorded queued jobs to cancel. Live queue and final URL verification unavailable here and remain with the art delivery tasks; no cancellation or deletion performed.
<!-- note:end t-001 -->

## t-002 — Design review checkpoint superseded by full-build direction

<!-- note:begin t-002 -->
FOR SILAS: soft checkpoint, nothing is blocked on it. DESIGN-BRIEF.md answers the draft's fifteen questions and lists seven recommendations under "Decisions for Silas" (three relationship slots in Standard, scoring by deeds, the villain taking first place if unstopped, ties going to the villain, 48 villains over six scheme archetypes, the dimensional painted style, and the missing concept images). Each stands unless you redirect it; the experiment starts meanwhile.
Closed as superseded, not as a subjective design verdict: owner explicitly directs agents to proceed through full build without final-version confirmation (2026-12-04 PT).
<!-- note:end t-002 -->

## t-020 — Lock the art direction with a small style test

<!-- note:begin t-020 -->
A short test, not a catalogue: board, one opportunity card, one NPC card in each role, tokens and the SUPERFAMOUS hillside skyline, starting from the dimensional painted style on the Krea 2 lane. Painterly human heroes, Art Deco, restrained metal, no gacha gloss. Silas picks the look before any production round is queued.
Latest owner direction: agent selects a coherent editable visual baseline from the existing art pilot; no subjective approval required. Record the choice and proceed with reversible rendering.

Selected editable visual baseline per the latest CONTROL.md direction: Krea 2 dimensional painted Art Deco, violet-and-gold skyline and camera flashes, sculpted anatomical silhouettes (including nonhuman characters), textured fabric, warm rim light and restrained brass/enamel on matte midnight/charcoal felt. Use the wide continuous skyline plate with the hillside SUPERFAMOUS sign (285582; unlettered alternate 285735), felt board 285899, illustrated opportunity example Night Patrol 285902, NPC face/back 285927/285928 with Sidekick/Love/Nemesis role pieces 285917/285918/285919 and role draw plates 285717/285718/285580, and reference-backed Backdraft medallion 286167. Backdraft four-form pilot 285731-285734 is the evolution composition baseline: ordinary person, homemade rising costume, distinct heroic/villainous final silhouettes. Preserve facial anatomy and palette within an identity; never bake game text, stats or status into art. Card backs are symmetrical Art Deco and distinct by deck; readable dynamic labels and accessible contrast stay in UI. Avoid glossy gacha effects, generic masked-human silhouettes, unrelated decorative UI, and mass redundant renders.
Evidence: checked DONE render IDs against FRONT-END-ROUND-1, PROTOTYPE-UI-ROUND-1, PROTOTYPE-CARD-KIT-ROUND-1, PROTOTYPE-TOKENS-ROUND-1, EVENT-DECK-ROUND-1 and EVOLUTION-PILOT-ROUND-1; current Kind Robots art.ts and boardArt.ts bind the splash, board, locations and role icons. Existing pilot renderings satisfy the small style-test/decision scope; no subjective approval or additional render requested. This is a direction selection based on verified receipts and authored visual specifications, not pixel-level curation: authenticated image retrieval unavailable here (no KR_API_TOKEN, DNS failure). Final delivered image quality, complete card/token/form bindings, identity consistency and actual device QA remain explicitly t-021/t-027/t-032/t-034/t-024. No deployment or public release implied.
<!-- note:end t-020 -->

## t-016 — Headlines, comic narration and the final dossier

<!-- note:begin t-016 -->
Deterministic headlines from recorded events during play and a closing dossier: identity, attributes, powers, alignment, cast, support, deeds and failures, Renown and placement. Optional generated narration and an optional generated portrait are built from the game log only and may not add an accomplishment that did not happen. The dossier is a souvenir with no effect on later games.

Kind Robots worker/superfamous-t-016-9d2f6c commit ee43c532: deterministic round editions from resolved results, final art-led dossiers with placement, stats, active powers, relationships, retained gear, deeds and missed appearances; full-match assertions and replay compatibility. Optional generated narration/portrait, device QA and further editorial treatment remain. Return ready after green merge if remaining scope is required.

KR #6668 merged, head b130f058. Deterministic news and dossiers landed. Remaining editorial/device QA; optional generated narration/portrait deferred. Return ready, not done.

Completion audit: Kind Robots #6668 merged 0a6b6ccd69d5ee3bad654035128641667fa16c7e with all eight exact-head workflows and branch janitor green; #6686 merged 161e2ddaedf7188c3d2e632cedd240c53f0cfd6b with all eight workflows and janitor green, preserving and exercising the same news/dossier contracts. Inspected current main cityNews.ts, city-versus component and verifySuperfamousCityGame.test.ts. Each of eight rounds creates a deterministic edition of actual resolved results, threats removed and destruction. Displayed headlines distinguish tied, missed, won but blocked, ordinary and clearance outcomes. Final dossier is derived from the finished match, with identity, form, alignment, attributes, active powers, cast, retained gear, deeds/failures, contribution, Renown and ranking including the villain-first offset. It is display-only, not a progression modifier. Integrated tests run 20 seeds at each of 2/3/4 seats twice, checking edition/result/clearance agreement, no early dossier, ranking and immutable public history. Journal replay is covered by the green city-save contract. Optional generated narration and generated portrait are deliberately omitted for this baseline; the existing identity portrait and deterministic narration meet required scope. General device/visual QA remains explicitly t-024, not a blocker to closing this functionality task. No public deployment or live screen verification claimed.
<!-- note:end t-016 -->
