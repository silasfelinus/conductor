# Memory Dungeon — playtest handoff, 2026-12-07 PT

**Atomic handoff:** KR #6788 merged at bfa5228473ab04c49049cda7dce3d4d477d761de after all eight pre-merge checks passed. This PR incorporates the session-owned final t-080 done event and the playtest/normal transition in one commit. The serialized writer verified the event applies, but could not commit the transient active/zero-open-task state (run 47926580136). No checks bypassed. This PR must pass the full lifecycle validator before merging.

## Intended game

- Route: existing `/play/memory`, retaining Classic Match.
- All twelve authored 64-site worlds (768 total), twelve linked dungeons, illustrated six-panel opening, thirty-two reachable core endings, authored decisions and cross-world consequences.
- Twelve collectible 30+2 decks (384 distinct faces), 24 playable Chronicle photographs, 64 unique Chronicle medals plus the separately seeded twenty account achievements. Fixed protagonist appearance and consequential prologue choice.
- Persistent expedition history, shared account saves and daily/weekly/evergreen quests, sound/music, volume, reading comfort, reduced motion, high contrast, accessible controls, reset and scrapbook.

## Verified implementation and acceptance

| Scope | Durable evidence |
|---|---|
| Economy | KR #6776, merge b15063b1e58a94864fa1703f325ff3491e3f11b7; ten exact-head workflows passed on 219f4b8f3bd73b631bb7966deea48e702079163a. Contract 47832902200 job 146676157838 reports 384 seeded routes, 24,576 decisions, 768 sites, 64 medals and 384 distinct gallery faces. Six permanent replay-validated Earth unlocks with optional enablement; older #4429/#4436/#4888 reward integrity. Current twelve-world authored economy, not the historical sixteen-realm equipment quotas. |
| Latest device and interruption acceptance | Browser run 47832902145 job 146676155848 success. 20 original Briar and 36 Dark Briar seeded runs, 55,673 actions, 4,190 reloads, zero softlocks or save drift. 3 Choking Works, 4 Earth packet, 12 combat, 4 realm-deck, 5 main-game, 10 Hoshimori atlas rendered cases passed. Spatial focus acceptance at 390×844, 768×1024, 844×390, 1440×900, 2560×1440 separately recorded in t-015. |
| Complete campaign and ending acceptance | #5405–5408 authored full game; #6605 24 photograph beats, 48 choice routes, three pickup orders, 28 static plates, 8 archived photographs hidden, 32 endings; #6689/#6759 paired Hoshimori routes, two dungeon entries and all three Furnace endings. |
| Main-game standard | #6760 reading pace and direct achievements; #6769 finished expedition history, ten exact-head workflows passed, merge a6b22671db76d3b825af564aecf7b004b62a789a. Shared saves/quests #6755; t-068 and t-081 done. |
| Full-batch art | Conductor #8535 merge edece0cfd6ef4ec36de9984bb7c59eed2e09d5b6, live audit 47844102016 job 146715153922: 3,087/3,087 rendered with matching ArtImage receipts and all 3,087 exact destinations delivered (image MIME/timestamp metadata). Earlier 752 render receipts, 777 early choices, four early photos, 34/34 original deck and backs verified in same audit; static exports and round-ledger art handled separately. |
| Separate art families | KR #6564 exported 28 original photo plates, 16 missing gallery plates and 8 sidequest plates; #6605 verifies static photo signatures; t-045 records 20 style proof ArtImages 260566–260586 and 48 gallery faces matching delivered full-batch destinations plus 16 static plates. #6766 ten combat plate bindings and seven permission-aware original receipt routes, all 13 checks green. The older path-only audit's missing photo/gallery receipt entries are not evidence of missing images at alternate runtime paths. |
| Final event-art status index | KR #6788: 1,855 distinct live-verified event destinations plus 89 previously verified paths, sorted 1,944-path manifest. Status-only index, not a runtime display gate. Merged bfa5228473ab04c49049cda7dce3d4d477d761de; all eight exact-head workflows passed, branch deleted. |

## Handoff observations (not build or approval gates)

- Production deployment, live signed-in account behavior, physical device use, and current visual/audio subjective observations were not executed in this connector session. Browser acceptance uses rendered components and fixtures for remote images, while full-batch media audit checked actual media destinations.
- The seven combat ArtImage fallback routes were exercised with fixtures; authorized live account delivery has not been observed. No publication of private art, no production account changes, no new generation.
- The 89 historical manifest paths were retained from the earlier verified index, not freshly ranged-GET probed. The full batch has independent fresh delivery evidence.
- Do not add obsolete e13–e16 procedural realms or claim historical 96 enemy / 128 gear / 64 permanent unlock quotas were delivered. The current authored twelve-world scope is the playtest target.
- Human testing comes next. Use `playtest_iteration: true` for actionable findings. Publication and deployment are separate explicit decisions.

After this atomic PR merges, verify playtest/normal, all 80 applicable tasks done, and flag/close KR #4136 through the established master-issue sync; verify canonical state and issue closure. Do not claim a live deployment.
