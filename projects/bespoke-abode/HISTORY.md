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
