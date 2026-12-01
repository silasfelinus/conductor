# Kind Tarot: main-game standard acceptance (t-017, refreshed for the t-020 handoff)

This audits `/play/tarot` against [docs/agents/main-game-standard.md](../../../docs/agents/main-game-standard.md).
The first audit was 2026-11-29 UTC; this refresh uses main and production evidence from 2026-12-01 UTC.

Each row carries one status and one owner. A status counts only verified evidence, so queued art is not "Met".
Live task state lives in [roadmap.yaml](../roadmap.yaml), and the human pass is [PLAYTEST-CHECKLIST.md](../PLAYTEST-CHECKLIST.md).

Kind Tarot is a daily tarot reader rather than a run-based story, so rows 1, 5 and 6 are adapted; each says how.

| # | Requirement | Status | Evidence | Owner / next action |
| --- | --- | --- | --- | --- |
| 1 | Title screen (adapted: a landing view) | Met | The painted parlor hero (ArtImage 283289) fills the reader while the deck shuffles. Every view opens under its own painted header (283291-283297), with the generated star title mark (#6261, #6282). | none |
| 2 | Settings menu | Met | Music and sound on/off and volume, text size, reveal speed, reduced motion, high contrast, painted scene art, reader choice, account sync, and a reset that asks to confirm. Settings persist and were verified on production at three widths (#6003, #6044, #6124, #6261). | Audible device check → playtest |
| 3 | Save and load | Met | Autosaves locally, with account sync in `ArcadeCabinetSave` slug `kind-tarot` (#6044). The writeLocal recursion was fixed in #6124, which a test pins. | Two-browser signed-in restore → playtest |
| 4 | Achievements, 12 or more | Met | 12 `tarot-studio-*` rows are seeded in production and awarded in code. All 12 badges are rendered and attached (ArtImages 281456-281467) and shown in the Achievements view. | A live award and its dedupe → playtest |
| 5 | Scrapbook (adapted) | Met | The collectibles scrapbook shows 100 cards and 12 backs, with art 112/112 linked. The reading journal keeps finished readings with their cards, reader and date (t-021). | none |
| 6 | Multiple endings with painted plates (adapted) | Adapted | There are no story endings. Outcomes vary across three spreads × three readers × 78 cards, with 396 bespoke major passages per reader. The painted equivalents are the three reader portraits (281794, 281796, 281798) and three finished 78-card decks. | none |
| 7 | Customizable characters | Met | Multiple birth profiles drive the horoscope and natal chart. There are three reader personalities. | none |
| 8 | Replay hooks, at least three | Met | Seeded daily readings, three reader voices, three decks, daily rewards and packs with streaks, unlockable card backs, and charts for several people. | none |
| 9 | Art-first single-screen console | Met | `kr-panes` console with painted headers that hide under 620px tall. All tabs fit at 390 (#6268). At 390x844, 768x1024, 1440x900 and 1280x600 there is no horizontal scroll and the layout contract is green. | none |
| 10 | Original generated art AND icons | Met | Three approved public 78-card decks with backs: 237 images serve to signed-out visitors. Portraits, hero, headers, badges and collectible art are generated. The Moonbeam, free-pack, streak, sealed-pack and star icons are generated (art/UI-ICONS-1.yaml, #6282, with the reward amounts in #6290). Suit glyphs remain only as the no-art fallback, and the chart wheel keeps standard astrological glyphs by design. | none |
| 11 | Sound and music | Met | Original WebAudio chime palette and ambient loop, with separate volumes and a gesture unlock. | Audible device check → playtest |
| 12 | Complete testing | Met | `test:tarot-reader`, `test:oracle-engine`, `test:tarot-studio`, `test:collectibles` and the layout contract all pass. The t-009 production axe-core and Playwright pass covered 9 views × 4 sizes and 3 decks × 3 readers. The only finding is the shell-wide `page-has-heading-one`, which belongs to the shell. | Screen-reader listening → playtest |

## Summary

- Met: 11 rows. Adapted: 1 (endings).
- No finite agent-owned work remains. Signed-in, audible and physical-device observations transfer to [PLAYTEST-CHECKLIST.md](../PLAYTEST-CHECKLIST.md).
- Silas's verdict is t-020. Public promotion and any print or giftshop work are separate decisions.
