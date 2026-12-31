# hidden-worlds — task history archive

Full `note:` prose for completed hidden-worlds tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-002 — One room model from planes, furniture boxes and the scan mesh

<!-- note:begin t-002 -->
Brief section 5. Can start now, with no headset and no AR entry. No real room data in Git.

Pure normalized bounded planes, yaw-oriented furniture boxes and optional indexed scan triangles, shared World trace/under contracts, spatial broad-phase, seeded metadata and five invented fixtures. Six new focused tests and all 18 Hidden Worlds tests passed, strict scoped TypeScript passed. No headset or real room data.

Holodeck #543 merged at 764f3ec4c921791e4fa47d92e96415f21e8557e3; exact head 1d2dc704ea631584b31eaf1be3e1dd8129c02bef passed bootstrap-tests and client-build. Shared seeded finite surfaces, yaw-oriented boxes, bounded indexed scan, trace/under, five invented fixtures and six room regressions met the pure package scope. 18/18 local tests and scoped strict typecheck passed. No deployment or physical headset test.
<!-- note:end t-002 -->

## t-061 — Plunger Pop: seated virtual target toy foundation

<!-- note:begin t-061 -->
Silas requested this first-playtest toy on 2026-12-31 PT; use a single wall confirmed by the player, preserve the system boundary and keep the player stationary. Existing AR integration still follows t-004, t-007 and the Holodeck tablet entry in #538.

Exact Holodeck head 94134c258019985ad4c672ea79d17b8ad00dd62f: original seated virtual Plunger Pop controller and opt-in finite collision identities. Six new tests (63 Hidden Worlds tests total) and scoped strict TypeScript passed. A target scores once, consumes target and plunger, and spawns away; confirmed real walls and explicit virtual panel hits stay distinct, cap 20 includes flying and stuck shots, drop/tracking loss clean up. No renderer, asset publication, passthrough, live headset proof, or rollout.

Holodeck #560 merged at 79ac51d691ba99b87fc253a26916d8fc518e5d28; exact reviewed 94134c258019985ad4c672ea79d17b8ad00dd62f passed bootstrap-tests, client-build and GitGuardian. 63 focused tests, scoped strict TS and 31 identical repeat runs with simultaneous shots passed. A real wall requires explicit confirmation; no synthetic wall is presented as physical. Completion is controller only. Live or emulated headset interaction, renderer, private prop integration, audio cues and rollout have not been verified; follow gated Hidden Worlds t-004 and t-007 for AR integration.
<!-- note:end t-061 -->
