# bespoke-abode — task history archive

Full `note:` prose for completed bespoke-abode tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Write the design brief and the asset pipeline plan

<!-- note:begin t-001 -->
DESIGN-BRIEF.md (screens, six launch themes, decorating model, sharing and judging, Request Desk, quests, achievements, AAA presentation) and ASSET-PIPELINE.md (fixed iso camera, auto cut-out/anchor/dye-mask, two-render facings with mirroring, runtime dye shader, S/M/L and 3-slice stretch, textured room shell, Kontext theme re-skins, code-driven animation, optional image-to-3D escalation). Pilot art ledgers art/PILOT-ROUND-1.yaml (items) and art/PILOT-ROUND-1-TEXTURES.yaml (room-shell textures) queued with auto_submit.
<!-- note:end t-001 -->

## t-003 — Asset pilot: choose the house isometric lane and lock the item prompt block

<!-- note:begin t-003 -->
art/PILOT-ROUND-1.yaml renders the same 12 items, two per launch theme, and art/PILOT-ROUND-1-TEXTURES.yaml six wallpaper/floor textures, each in krea2 and Z-Image. When renders land: compare iso angle consistency, clean neutral background (cut-out quality), dyeable flat colour regions and theme readability at thumbnail size; record ArtImage ids and the chosen lane and prompt block in ASSET-PIPELINE.md section 1. Queue a Kontext back-view check on the two directional winners. Done when one lane and prompt block are fixed with evidence.
2026-11-29 PT done. All 36 pilot cells rendered (ArtImages 281945-281980). House lanes: Z-Image for items (larger, crisper, more consistent iso angle), krea2 for flat textures (Z-Image's steel floor failed). One exception: the cloud lamp keeps krea2 because of a glow halo. Verdict and prompt notes are in ASSET-PIPELINE.md, "Pilot verdict"; each subject records keep_lane and asset. rembg isnet-general-use cut out all 12 kept items cleanly; scripts/export_bespoke_abode_art.py reproduces the shipped files exactly.
<!-- note:end t-003 -->

## t-004 — Console shell: animated front page, settings and screen router at /admin/bespoke-abode

<!-- note:begin t-004 -->
Impressive designed front end first (AGENTS.md): one-screen console shell with an animated isometric diorama front page (Continue, New Home, Contests, Gallery, Quests, Achievements, Settings), slide/flip transitions, settings sheet (volumes, mute, reduced motion, colour-blind-safe UI, grid snap, double-confirmed reset), admin-gated preview route. Use pilot art when delivered, otherwise ArtImage placeholders, never SVG game art. Verify 390x844, 768x1024 and 1440x900 with no overflow.
2026-11-29 PT done in kind_robots#6164. /admin/bespoke-abode admin tab and console-fixed page. The animated front page cycles a live showcase room per style behind Continue / New Home / Load Home / Settings. Art-led style picker. Settings sheet: master/music/effects, mute, reduced motion, grid, colour-blind-safe placement markers, double-confirmed erase. Procedural per-style music and effects. All art is generated: pilot items and textures, no SVG. Verified in real Chromium at 1440x900, 768x1024 and 390x844: title -> new home -> place -> dye/turn -> save -> reload -> continue, no page errors or overflow. Full vue-tsc, ESLint, layout contract and nav/route contract tests pass. Achievements, Contests, Gallery and Quests entries on the front page come with their own tasks (t-010 to t-013).
<!-- note:end t-004 -->

## t-005 — Isometric designer engine: room shell, grid, placement, facings, sizes, lighting, undo

<!-- note:begin t-005 -->
2026-11-29 PT done across kind_robots #6164, #6179 and #6185. Delivered: Canvas 2D isometric engine with textured shell, footprint depth sort, floor/surface/wall/rug layers (wall pieces on both back walls at 3 heights, tabletop pieces carried with their table), four facings for pieces with a back render (two mirrored facings otherwise), S/M/L sizes, 3-slice stretch up to 4 tiles, Flip view mirroring the room across its back diagonal (stands in for rotation; only the two back walls are drawn, so no cut-away is needed), day/dusk/night grading with lamp pools, place/move/dye animation, undo/redo, autosave. Unit tests in utils/scripts/verifyBespokeAbode.test.ts.
<!-- note:end t-005 -->

## t-006 — Asset post-process: cut-out, anchor, dye masks and item manifest

<!-- note:begin t-006 -->
2026-11-29 PT done in conductor #8216 and #8230. scripts/export_bespoke_abode_art.py: rembg isnet-general-use cut-out, alpha trim, 512 px cap, RGB dye masks by hue family (R main, G trim, B accent; k-means split materials by lightness and was replaced), icons/ assets at 256 px, and --manifest writing kind_robots utils/bespokeAbode/catalogManifest.ts from ledger abode metadata (fit by mount, mask, back view via abode.back_of, reward gate). The game anchors sprites bottom-centre on the footprint. Tests: tests/test_export_bespoke_abode_art.py (10).
<!-- note:end t-006 -->

## t-007 — Dye system: luminance-preserving shader, palettes, gradients and the item inspector

<!-- note:begin t-007 -->
2026-11-29 PT done in kind_robots #6179 and #6185. Luminance-preserving per-pixel recolour per mask channel (main, trim, accent) with solid, metal, neon, ombre and rainbow modes; dyes are data with packs unlocked in the Boutique (metal, neon, gradient). Inspector: channel tabs, dye, size, turn, stretch length, copy, remove, Flip view. Layering is automatic by mount; a per-piece lock was not built (not needed by any current flow).
<!-- note:end t-007 -->

## t-009 — Catalog drawer, homes with multiple rooms and account-backed saves

<!-- note:begin t-009 -->
2026-11-29 PT done in kind_robots #6164 and #6179. Catalog drawer with style tabs, search and favourites; homes of up to 4 rooms (add, rename, remove, switch) with a home panel; 3 local slots plus account-backed ArcadeCabinetSave (bespoke-abode) with revisioned PUT and 409 conflict handling, 256 KB cap and server-side parseAbodeSave; v1 saves migrate. A deployed cross-device round trip is a playtest observation.
<!-- note:end t-009 -->

## t-011 — Themed contests and judging

<!-- note:begin t-011 -->
2026-11-29 PT done in kind_robots #6185. Weekly themed contest with 12 briefs and brief rules, room entry, blind pairwise voting with Elo (K 24, 300 votes a day), last-week winners hall, podium count for achievements, and gold/silver/bronze trophies unlocked as placeable pieces (art queued in art/UI-ICONS-AND-TROPHIES.yaml). Star categories and the optional Kind Robots AI judge critiques were not built; they stay optional backlog, not playtest blockers.
<!-- note:end t-011 -->

## t-015 — Request Desk for admin and superkate, auto-feeding the roadmap

<!-- note:begin t-015 -->
2026-11-29 PT done in kind_robots #6179 and conductor #8230. Request Desk gated server-side (admin role, superkate user id, username or email) filing AGENT Todos with kind prefixes; status shows on roadmap once a Roadmap: or Ledger: line is appended. Superkate reaches it from the projects tab (/abode-desk). Worker protocol: projects/bespoke-abode/REQUEST-DESK.md; item asks go to art/ITEM-REQUESTS.yaml.
<!-- note:end t-015 -->

## t-008 — Launch catalog: six themed item sets, room-shell textures and screen art

<!-- note:begin t-008 -->
Ledgers per theme (haunted/goth, evil villain, opulent, kawaii, conventional, treehouse): about 40 archetype items each with directional back views via Kontext, 6-10 seamless textures each, screen backgrounds, contest/quest/achievement art. Conventional set first, then Kontext re-skins per ASSET-PIPELINE.md section 7. Target 240 base items and 1,200+ placeable variants. Wire delivered items through t-006.
2026-11-29 PT queued: art/CATALOG-ROUND-1-ITEMS.yaml (191 isometric floor and tabletop pieces, Z-Image), -WALL.yaml (30 flat wall pieces, krea2), -RUGS.yaml (18 top-down rugs, krea2) and -TEXTURES.yaml (12 more wall and floor textures, krea2), auto_submit at priority 100. Each subject carries keep_lane, asset and abode game metadata (mount floor/surface/wall/rug, footprint, category, symmetry, glow, surface height) so the export script and game manifest come from the ledger. With the 12 pilot pieces and 6 textures that makes 216 pieces and 18 textures. Remaining: export and wire the delivered renders; back views for directional pieces via Kontext once fronts land.
2026-11-29 PT: the 251 catalog renders are submitted (ArtJob ids in the ledgers) and PENDING on the GPU queue; art/UI-ICONS-AND-TROPHIES.yaml (14 icons, 3 trophies) is queued too. Remaining: once renders land, run scripts/export_bespoke_abode_art.py projects/bespoke-abode/art/*.yaml --kind-robots ../kind_robots --manifest and ship the art in a kind_robots PR, then queue Kontext back views for directional pieces.
2026-11-30 PT: shipped in kind_robots #6204, #6216, #6233, #6243 and #6254. That covers 242 pieces with dye masks (including 3 contest trophies), 18 rugs, 18 textures, 14 UI icons and 37 Kontext back views. Eleven weak back renders are left out through abode.skip, so those pieces mirror their front. 242 pieces x S/M/L x six palettes per channel clears the 1,200+ placeable-variant target. Textures were three per theme against the 6-10 this task asks for, so art/CATALOG-ROUND-2-TEXTURES.yaml queues 24 more (two wall and two floor per theme, ArtJobs 79764-79787). Remaining: export those with --manifest, check them for seams and ship; then t-016 hands off.
2026-12-01 PT done. kind_robots #6263 adds 22 round-2 textures (cobweb plaster and pastel tatami left out through abode.skip for tiling seams). Every style now has six or seven room-shell textures, 40 in all with the pilot set. The catalog ships 242 pieces with dye masks, 18 rugs, 14 UI icons, 3 trophies and 37 back views, every one generated.
<!-- note:end t-008 -->

## t-016 — Main-game standard audit, accessibility and device QA

<!-- note:begin t-016 -->
Audit against docs/agents/main-game-standard.md, Playwright at 390x844, 768x1024 and 1440x900, no overflow or page errors, keyboard and touch placement, reduced motion, colour-blind-safe UI, save round trip. Then playtest handoff.
2026-11-29 PT: standard audit drafted in projects/bespoke-abode/STANDARD-AUDIT.md. Every row is met or not applicable except generated art (row 10), which waits on t-008 renders. Playwright at 390x844, 768x1024 and 1440x900 (including Larger text and high contrast) shows no overflow or page errors.
2026-12-01 PT done; playtest handoff. Every row of STANDARD-AUDIT.md is Met or Not applicable. After the last art shipped, the 29-check npm run test:bespoke-abode passes, and the Playwright harness at 390x844 (touch), 768x1024 (touch) and 1440x900 shows no document overflow, no art 404s and no page errors. That run covered a furnished room with back views and new textures, a save to a slot, and the Quests, Settings and Collection sheets. Live-only observations (cross-device account restore, audible music, badge awards on a deployed build) move to PLAYTEST-CHECKLIST.md. Public release stays behind t-017.
<!-- note:end t-016 -->

## t-017 — Public route and external sharing release

<!-- note:begin t-017 -->
FOR SILAS: public Play route, nav/highlights and public gallery/contest exposure need explicit release approval. Gate re-checked 2026-11-29: set waiting because t-016 is not done; the publish approval still applies once it is released.
2026-12-01 PT: t-016 is done and the game is in playtest at /admin/bespoke-abode (PLAYTEST-CHECKLIST.md). Parked here for Silas's publish decision: whether and when to open a public Play route, nav highlight and public gallery/contest exposure.
APPROVED by Silas in session 2026-12-01 PT: "Public release!" Public Play release is approved. Released at /play/bespoke-abode (kind_robots #6265) as an Arcade channel tab, with a home highlight card, a share card and painted front art (art/FRONT-ART.yaml); /admin/bespoke-abode redirects there. Gallery, visits, likes and contests were already signed-in community features and are now reachable from the public page. The Request Desk stays admin and superkate only.
<!-- note:end t-017 -->

## t-018 — Add daily, weekly and evergreen quests through the shared quest board

<!-- note:begin t-018 -->
Silas, 2026-12-01 PT: "I would like each game to share save load, and have daily weekly and evergreen quests. Non-arcade games..." (the message ended there). Not a handoff blocker: it rides as playtest iteration. Shared layer shipped in kind_robots#6361: quest books register in kind_robots utils/quests/registry.ts, games report metrics through stores/questStore.ts `record`, and `<kr-quest-board game="<slug>">` shows today, this week and any time with claimable quest stars. Days and weeks reset at midnight Pacific, weeks on Monday. Prom of Doom and Every Villain Tactics are the reference adoptions. This game already keeps an account save through its own route, so the shared save does not apply; moving that route onto server/utils/gameSaves.ts is optional tidy-up, not part of this task. Quests: write a book of at least four daily, four weekly and five evergreen quests in the game's own voice, report each metric from a real player action exactly once, make sure the quest progress key is carried by the game's account save, mount the board on the front screen and add the game to verifyQuests. Bespoke Abode already has its own daily and weekly quests (utils/bespokeAbode/progress.ts); it is missing evergreen goals. Keep its coins and streak as they are and add the standing goals, either in its own progress model or as a registered book.
Worker merged kind_robots#7180 (squash 077f3306) after every latest-head check on 9e105561 completed green: nine evergreen goals (never reset, measured from lifetime tallies, claim once) beside the existing daily and weekly quests, carried by the account save with legacy saves loading empty, shown as a third Quests-sheet block. Coins and streak unchanged. verifyBespokeAbode 30/30 including the new evergreen check. Full scope.
<!-- note:end t-018 -->
