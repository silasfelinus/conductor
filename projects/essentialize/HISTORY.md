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

## t-004 — One sound store and one game settings persistence path for the remaining games

<!-- note:begin t-004 -->
CLOSED 2026-12-19 as audited, nothing mechanical left (owner direction, Silas 2026-12-19). FINDING 2026-12-19: the remaining hand-written sound stores (tarot, rulerHooked and the like) and their settings persistence are small and differ per game; the exact-duplicate scan shows little left to fold here beyond what PR #7643 took. Expect tens of lines, not hundreds. PROGRESS 2026-12-18 (Kind Robots PR #7643): 16 Pinia stores shared one set of safe localStorage and JSON-parse helpers by copy; they now import stores/helpers/safeStorage.ts, net 349 lines, keys and stored shapes untouched. themeStore and butterflyStore keep their own (they differ). REMAINING: fold the remaining hand-written sound stores (slimeCitySound 345, checkmateChaosSound 149, spaceCouchSoundStore 129, tarotSoundStore 61, rulerHookedAudioStore 74) into stores/helpers/moodSoundStore.ts or one shared helper beside it, then the per-game settings stores and panels that re-implement read/parse/persist of preferences (e.g. checkmateChaosSettings, shiftingDesks preferences). Preserve every localStorage key and stored format; existing player preferences must load unchanged.
<!-- note:end t-004 -->

## t-007 — Shared game UI: settings panels, pause/help chrome and scrapbook/collection displays

<!-- note:begin t-007 -->
CLOSED 2026-12-19 as audited, nothing mechanical left (owner direction, Silas 2026-12-19). FINDING 2026-12-19: the settings panels are small and distinct; narrative-ingredient-picker and multi-picker share about 110 lines but look different on purpose, so merging them risks the per-game look the project rules protect. No mechanical fold found beyond PR #7641. PROGRESS 2026-12-18 (Kind Robots PR #7641): the Character and Reward Facet pickers and their two stores were twins; they are now components/facets/owner-facet-picker.vue and stores/helpers/ownerFacetStore.ts, net 368 lines, each kind keeping its own wording. REMAINING: one configurable settings panel and mixer (each game passes its sections), one scrapbook / unlockable-collection display over existing collection data, and shared pause/help chrome following the UI surface standards and the one-header console contract. Game themes and art stay per-game. Browser-verify each migrated game.
<!-- note:end t-007 -->

## t-009 — Board and arcade games on shared turn, selection, match-lifecycle, pause, score and restart helpers

<!-- note:begin t-009 -->
CLOSED 2026-12-19 as audited, nothing mechanical left (owner direction, Silas 2026-12-19). FINDING 2026-12-19: exact duplication across board and arcade games is thin; a min-50-token clone scan of the game areas finds about 18,000 duplicated lines spread over 1,429 small clones, with no large shared block left after the screenfx and ComfyUI work. The 3,000-line target for this milestone is not reachable by removing duplicates alone. PROGRESS 2026-12-18 (Kind Robots PR #7640): the five Every Villain Tactics origin lair files each carried the same 150-line stage builder; one builder in utils/everyVillainTactics/lairStage.ts now takes each origin's four lines of voice, net 590 lines, all 40 presets byte-identical. REMAINING: Board: Checkmate Chaos, Chessweeper, Every Villain Tactics, Slime City, Kind Solitaire and similar turn-based games. Arcade: utils/arcade and the arcade cabinet games. Extend existing helpers (stores/helpers/onlineGameMatch.ts, onlineMatchSession.ts, utils/arcade) before adding any. Mechanics and feel stay per game; prove rules equivalence on the pure logic.
<!-- note:end t-009 -->

## t-012 — Remeasure against the baseline and report the Essentialize result

<!-- note:begin t-012 -->
CLOSEOUT 2026-12-19 (run on owner direction, Silas 2026-12-19) at Kind Robots main 32582e1d against baseline 792cc0bd. Net lines eliminated by Essentialize PRs: 22,292 against the 15,000 ambition; 7,975 of that is consolidation of live plumbing and 14,317 is dead code, finished scripts and small helpers, so the figure is passed mainly by deletion of unused code. By milestone against target: m1 audio 516 of 1,000; m2 persistence 426 of 2,000; m3 shared UI 4,033 of 3,000; m4 narrative 723 of 4,000; m5 board and arcade 0 of 3,000; m6 tests, routes and dead code 16,594 of 2,000. Line counts (other work also landed on main in the window): production 1,633,113 to 1,627,468; scripts 60,323 to 51,701 (301 to 254 files); tests 25,565 to 25,761; config 1,219 unchanged. Areas: utils 901,971 to 900,919, components 334,763 to 332,899, server 184,685 to 182,770, stores 147,347 to 146,472, pages 59,844 to 59,898. Exact clones (min 70 tokens): 968 to 698; duplicated lines 20,515 to 11,854 (1.77% to 1.04%). ROOM LEFT, not scheduled: t-003 remaining sound engines; t-005 per-game account-save folds (need per-game decisions and stored-save proof); t-006 about 22 screen effects at roughly 50 lines each; t-008 memory-dungeon collision stores, 120 to 200 lines, touches save format; t-011 about 450 script-helper lines and the Stripe getter (human-reviewed change). These stay open as ready; no new tasks were added. INTERIM REMEASURE 2026-12-19 at Kind Robots main 6b8463ed (before PR #7658), baseline method: production code 1,633,113 to 1,626,142 lines; scripts 60,323 to 51,967 (301 to 251 files); tests 25,565 to 25,622; config unchanged at 1,219. By area: utils 901,971 to 900,611, components 334,763 to 332,503, server 184,685 to 182,156, stores 147,347 to 146,472, pages 59,844 to 59,890. Exact clones (min 70 tokens) 968 to 715; duplicated lines 20,515 to 12,196 (1.77% to 1.07%). The 15,000 net figure is passed mainly through dead-code removal; whether that satisfies a goal worded as duplicated plumbing is the owner's call. Re-run the BASELINE-2026-12-18.md method on current main, report per-bucket and per-area deltas, net lines eliminated per milestone against its target, the exact-clone delta, and whether the 15,000 net goal is met. Content deletions do not count. If the clone analysis showed more room, say so with numbers; do not add tasks without owner direction.
<!-- note:end t-012 -->
