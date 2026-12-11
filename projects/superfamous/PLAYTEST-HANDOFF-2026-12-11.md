# Superfamous playtest handoff, 2026-12-11

Task t-025 (graduate Superfamous to playtest and close the master issue). Kind Robots base: origin/main `b58054e3`.

## Verdict

Ready for human playtesting. All 34 finite roadmap tasks are done and every milestone is closed. The project moves to `playtest` / `normal`. Master issue [kind_robots#6475](https://github.com/silasfelinus/kind_robots/issues/6475) is flagged `[FLAGGED FOR HUMAN TESTING]` and closed as completed. Closing it means the agent build is finished. It is not a human verdict, and it does not authorize release, deployment or promotion.

## What was re-checked for this handoff

The full acceptance matrix is the t-024 record: [#6475 comment 7614786594](https://github.com/silasfelinus/kind_robots/issues/6475#issuecomment-7614786594). For graduation, these points were checked again independently:

- **Roadmap.** t-001 to t-034 are done except t-025, which this handoff closes. m1 to m5 and m7 were already done. `scripts/playtest_readiness.py` reports no errors, and `sync_playtest_master_issues.py --check` lists Superfamous as READY.
- **Code on main.** KR #6477, #6491, #6956, #6995, #7002, #7010, #7050, #7062, #7124, #7129 and #7138 are merged. No Superfamous pull request is open in Kind Robots or Conductor.
- **CI evidence.** City Versus browser run 48736759025, Contract Tests 48736758930 and the live raster audit 48686813770 all concluded `success`.
- **Standard features in the source.** 12 achievements are in `utils/achievements/catalog/main/superfamous.ts`. The game is registered in the shared quest book, save registry and chat rooms (The Last Call). Admin character review posts to Todos (`server/api/superfamous/admin-review.post.ts`). Online turns create site notifications (`server/utils/superfamousOnlineService.ts`).
- **Local capture.** Kind Robots main ran under `nuxt dev` in headless Chromium. The launcher, Versus setup and a live City Versus bid round rendered at 1280×800 and 390×844. With a signed-in art loader, all 125 board, card, token and portrait requests delivered real art.

## Human playtest checklist

Start at kindrobots.org/play/superfamous. Guests can play City Versus with full art; sign in for online challenges, account saves, quests and achievements.

1. **Launcher.** Versus, Legacy, Settings, Quests, Achievements and Scrapbook all open, and Title returns to the launcher.
2. **City Versus vs CPU.** Set up 3 seats (you plus 2 CPU) on Normal, pick an identity and play all 8 rounds to the finale. Questions: Is it about 20 minutes? Do the sealed bids feel tense? Do you understand why you won or lost?
3. **Pass-and-play.** Play 2 or 4 seats with 2 or more people on one device. The "Pass to player" curtain should hide each player's bid.
4. **Online challenge.** With a second account, send a friend challenge, play a few rounds from two devices, reload in the middle of a match, then request a rematch. Check that a turn notification arrives.
5. **Legacy.** Start a career and get through Act 1 and into Act 2. Reload. Finish a career if time allows and check which ending plate appears.
6. **Settings during play.** Change music and sound volume, text size, comic pacing, reduced motion, high contrast and the three table skins. Reload and confirm they stuck. Try a mode reset and its confirmation.
7. **Progress.** Check that quests tick, achievements award with badge art, and a finished run adds a dossier to the Scrapbook. Then check that the same progress appears on a second device.
8. **Admin (Silas).** Open the NPC deck console from the launcher, leave a note on one character, and check that it reaches Conductor Todos.
9. **Taste notes.** Note character voice, art you want redone, the pacing of the comic reveals, and anything that reads as a web app rather than a game table.

## Nonblocking observations carried into playtest

- **Guest art (resolved 2026-12-11).** Board art used to load only for signed-in players. Silas, 2026-12-11 PT: "Guests should be able to play, so yes, they should be able to see cards. They can be public, it's fine". [kind_robots#7155](https://github.com/silasfelinus/kind_robots/pull/7155) now serves the game's 173 registry images to guests, provided they are active and non-mature. Gallery visibility (`isPublic`) is unchanged.
- **Not exercised by agents:** physical touch devices, a signed-in production deployment, audible speaker playback, live multi-user production sessions and subjective fun or match length. Browser timings were scripted.
- **Known balance residuals** (SIM-REPORT.md, 744,000 recorded simulation games): Easy CPU is weak, the gap between Normal and Hard is modest, style, attribute and form attainment fall outside some targets, and two-seat games have less conflict. Normal meets 6 of 8 targets. Grand Villain wins are now nonzero at every seat count.
- **Legacy coverage.** Browser tests reach Act 2 and a reload. The full branching endings are covered by engine and replay contracts.

## Promotional image (draft, not shared)

`promo/superfamous-promo-1080x1350.webp` is built from the editable `promo/promo-1080x1350.html` and rendered with `promo/render-promo.mjs`. It uses the generated launcher splash (ArtImage 285735) and the City Versus capture described above. Feature claims are limited to what the build verifiably has. Publishing, sharing or public promotion needs Silas's separate authorization.
