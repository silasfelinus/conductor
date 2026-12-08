# kind-radio — task history archive

Full `note:` prose for completed kind-radio tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-003 — Global header dial: station registry, route families, remembered and pinned defaults, Spotify station

<!-- note:begin t-003 -->
kind_robots: utils/kindRadio/ (registry of 31 stations in 10 families, route-to-family tuning, per-family memory, pin everywhere, Spotify helpers), stores/kindRadioStore.ts, the header dial components/kind-radio/kind-radio-dial.vue beside the account hub, GET /api/kind-radio/tune (signed-in, finished entries for registry stations) and GET /api/kind-radio/spotify (embed card, Web API name and cover only when SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET are present). The Slime City in-game dial claims the airwaves while mounted. Contract test utils/scripts/verifyKindRadio.test.ts in Contract Tests. Done when merged with green checks.

Kind Robots #6848 merged as 87d9c3b4a56e07bb895cd29d298b1d449d8a97a3 after all sixteen final-head PR workflows passed. The global header dial, game-family stations, pinned defaults and Spotify integration landed.
<!-- note:end t-003 -->

## t-018 — Owner follow-up: free Spotify embed only, signed-out listening, chiptunes apart from off

<!-- note:begin t-018 -->
Silas 2026-12-08 PT follow-up (verbatim in notes_from_silas). Removes the Spotify Web API card route, opens the tune feeds and entry audio to signed-out listeners (on-air entries only, songs streamed through the server), and splits Slime City CHIPTUNES from OFF in the radio panel and quick settings. Also makes every ACE-Step song public ("Songs should all be public"): enqueue default, song request builders, and a data-only migration for existing song files. Done when kind_robots#6856 merges with green checks.

Kind Robots #6856 merged at 8b624ca14815e2dfddb004925509588c74a8ba07 after all 17 exact-head PR workflows passed. The change includes the free Spotify embed, signed-out radio, public song visibility migration and separate Chiptunes and Off settings.
<!-- note:end t-018 -->

## t-007 — Station art for all 31 stations and the ten family worlds

<!-- note:begin t-007 -->
Silas 2026-12-08 PT on the dial screenshot: "Don't know why it's so hard to get an art first design, these radio stations and worlds need images." Ledger art/STATION-ART-ROUND-1.yaml queued 41 public krea2 renders (ArtJobs 81954-81994): a square painting per station and a wide world banner per family. kind_robots#6871 makes the dial art-first and binds them by ArtJob id (utils/kindRadio/art.ts, public GET /api/kind-radio/art), so each painting shows when it lands. Done when #6871 merges and every render is DONE and loads from /api/art/images/<id>/file; re-roll any take that paints text or drifts off-brief by pointing its key at a new job. #6871 merged and all 46 renders are DONE. Re-rolls 81995-81999 (KSLM, Purr FM, Losers' Lounge, Bell Town, Swap Meet) are cleaner; kind_robots#6874 binds them. Seven more re-rolls queued (82000-82006: Bell Town again, Quarter Pocket, Attract Mode, Draft Day and the Slime City, Arcade and Superfamous worlds, where "World banner art" made the model paint the word WORLD); bind those once DONE, then done. #6874 merged. All seven re-rolls DONE and clean; kind_robots#6875 binds them, which completes every station and world. #6875 merged 2026-12-08: done.
<!-- note:end t-007 -->
