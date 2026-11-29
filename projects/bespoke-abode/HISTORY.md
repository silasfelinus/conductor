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
