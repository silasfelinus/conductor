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
