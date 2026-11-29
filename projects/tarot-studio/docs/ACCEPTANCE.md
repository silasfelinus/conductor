# Kind Tarot: main-game standard acceptance (t-017)

This audits `/play/tarot` against [docs/agents/main-game-standard.md](../../../docs/agents/main-game-standard.md), using main and production evidence as of 2026-11-29 UTC. Each row carries one status and one owner. Status counts only verified evidence, so queued art is not "Met". Live task state lives in [roadmap.yaml](../roadmap.yaml).

Kind Tarot is a daily tarot reader rather than a run-based story, so rows 1, 5, 6 and 8 are adapted, and each says how.

| # | Requirement | Status | Evidence | Owner / next finite action |
| --- | --- | --- | --- | --- |
| 1 | Title screen (adapted: a landing view) | Partial | The reader opens on Readings with view tabs, Settings and Achievements one tap away. There is no painted landing or hero screen. | t-018: generated hero/landing art and a first-visit welcome on the Readings view |
| 2 | Settings menu | Met | `tarot-settings-panel.vue`: music and sound on/off and volume, text size, reveal speed (reading speed), reduced motion, high contrast, reader choice, account sync, reset progress with a confirm step. Persists via `TarotSettings` (kind_robots#6003, #6044, #6124). | t-012: a signed-in audio/device observation transfers to the playtest |
| 3 | Save and load | Partial | Autosaves locally. Account-backed sync is in `ArcadeCabinetSave` slug `kind-tarot` with `version: 1` (#6044). A recursion in `writeLocal` stopped account pushes until #6124 (merged 2026-11-29). | t-012: confirm on the deployed #6124 build that a profile change pushes (`accountStatus` reaches "synced"); a two-browser restore transfers to the playtest |
| 4 | Achievements, 12 or more | Partial | 12 `tarot-studio-*` Achievement rows are seeded in production and awarded in code; `game-achievement-strip` is shown. The 12 badge ArtJobs were queued, but no render receipts are recorded yet. | t-013 badge receipts and binding (t-018); a live award transfers to the playtest |
| 5 | Scrapbook (adapted) | Partial | The collectibles scrapbook shows locked silhouettes and "X of N found" across 100 cards and 12 backs (t-015, art 112/112, t-016). The run-page equivalent, a record of past readings, does not exist. | **t-021** (new): a reading journal that keeps finished readings with their cards, reader and date, inside the scrapbook |
| 6 | Multiple endings with painted plates (adapted) | Adapted | There are no story endings. The varied outcomes are three spreads × three readers × 78 cards, with 396 bespoke major passages per reader. The painted equivalents are the three reader portraits (`art/READERS-1.yaml`) and the finished decks. | t-019 portraits wired in t-018; deck art t-004 |
| 7 | Customizable characters | Met | Multiple birth profiles (name, date, time, city) drive the horoscope and natal chart. Reader personality choice (#6124). | none |
| 8 | Replay hooks, at least three | Met | Seeded daily readings, three reader voices, daily rewards and packs with streaks, unlockable card backs, charts for several people. | none |
| 9 | Art-first single-screen console | Partial | `kr-panes` console layout with a card stage beside the reading at 390, 768 and 1440 (layout-contract green; production checks 2026-11-28). Card faces are still placeholders until the decks render. | t-004 deck art; t-018 |
| 10 | Original generated art AND icons | Missing | Collectible art is generated and linked (112/112). Deck faces fall back to a CSS gradient. Thematic glyph and emoji stand-ins remain: suit glyphs and the back star in `tarot-card-face.vue`, the moon on the chart pane, the ✦ title mark, and the 🎟 and 🔥 counters and ✦ marks in `kr-collectible-board.vue`/`kr-collectible-card.vue`. Functional marks (✓, ↺, ↗) can stay. | t-018: generated icon set and finished decks; t-004 |
| 11 | Sound and music | Met | Original WebAudio chime palette and an ambient loop (`utils/tarot/sound.ts`, no downloaded audio), separate volumes, gesture unlock, persisted. | an audible device check transfers to the playtest |
| 12 | Complete testing | Partial | Covered by tests: `test:tarot-reader` (engine, tones, charts, saves, store guard), `test:oracle-engine`, `test:tarot-studio`, `test:collectibles`, layout contract. axe passes (#6071, #6076). | t-009 once t-018 and t-019 land |

## Summary

- **Met:** settings, characters, replay hooks, sound.
- **Adapted:** endings.
- **Partial:** landing, saves, achievements badge art, scrapbook journal, console art, testing.
- **Missing:** original art and icons everywhere.

The remaining finite work sits in t-004 (deck art), t-018 (full art interface and icons), t-019 (minor-arcana tones and portraits), the new t-021 (reading journal) and t-009 (acceptance QA). Signed-in and device observations agents can't collect transfer to the t-020 playtest.
