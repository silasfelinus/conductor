# essentialize — task history archive

Full `note:` prose for completed essentialize tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-001 — Record the baseline and exact-clone report at a fixed commit

<!-- note:begin t-001 -->
Done 2026-12-18 PT: BASELINE-2026-12-18.md measured kind_robots@792cc0bd in a clean worktree. cloc production 1,633,113 code lines (5,249 files), tests 25,565, scripts 60,323, config 1,219, docs 11,788. jscpd (min 70 tokens): 968 exact clones, 20,515 duplicated lines (1.77%); hotspots components/screenfx 7,295, server/api/comfy 6,207, utils/scripts 2,695. Finding: duplication is mostly structural (same shape, renamed identifiers), which token-clone tools under-count, so each phase pairs the clone report with side-by-side reading. Reproduction steps are in the file.
<!-- note:end t-001 -->

## t-002 — Move Every Villain, Prom of Doom and MONSTRIQUE onto one shared mood-score engine and sound store

<!-- note:begin t-002 -->
Kind Robots utils/moodScoreSound.ts (shared WebAudio plumbing: buses, mix parsing, clock, visibility, voices; ChordLoopSound for chord/lead/bass/kick scores) and stores/helpers/moodSoundStore.ts (one mix/unlock/mood/persistence store factory). Every Villain and Prom of Doom become ChordLoopSound configurations; MONSTRIQUE keeps its rain bed, brushes and walking bass as a subclass. Themes, cue notes, voicing and localStorage keys unchanged. Old-vs-new equivalence harness: identical voices, waveforms, frequencies and levels for every mood and cue. Net -516 lines. Kind Robots PR #7627 merged 2026-12-18 as fed5c25f (head c92c8adf; TypeScript, Contract verifiers, Changed-file Prettier and verify all green).
<!-- note:end t-002 -->

## t-010 — Consolidate the duplicated ComfyUI generation route bodies

<!-- note:begin t-010 -->
DONE 2026-12-18 (Kind Robots PRs #7635 and #7636): server/utils/comfyClient.ts is the one direct ComfyUI client (server check, base URL, proxy headers, POST /prompt, /history poll, /view, upload) for seven relay routes and the smoke client, and ltx/text2Video + ltx/image2Video share one handler (ltx/utils/textToVideoRoute.ts). Net 2,277 lines eliminated; server/api/comfy exact clones 47 -> 24 before the LTX merge. Proven by an old-vs-new scripted-fetch harness (8/8 identical requests, results and errors) and a line diff of the LTX handler against both originals; no live ComfyUI render was possible from the cloud session. LEFT ALONE on purpose: sdxl/generate keeps its own prompt/history/view functions (they throw plain Error and always send the token header); kontext/generate and kontext/utils/workflow.ts build different graphs under the same function name; comfy/utils/resolveComfyUrl.ts has its own URL cleanup. The remaining clones are workflow graph literals that differ by model. Original scope: second-largest exact-clone hotspot at baseline: 6,207 duplicated lines across server/api/comfy/** (ltx/text2Video, ltx/image2Video, kontext/kombine, kontext/generate, characterSheet, sdxl, flux, hunyuan3d) plus helpers re-implemented inline instead of server/utils. Move the shared request validation, workflow submission and ArtJob bookkeeping into server/utils; routes keep their own workflow graphs. ArtJob route contracts and receipts must stay the same.
<!-- note:end t-010 -->
