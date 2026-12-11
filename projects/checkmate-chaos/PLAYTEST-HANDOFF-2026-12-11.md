# Checkmate Chaos: private playtest handoff, 2026-12-11

The finite agent build is complete. This is playtest readiness, not a subjective fun verdict or public launch. Entry: https://kindrobots.org/admin/checkmate-chaos (administrator-only). Master issue: silasfelinus/kind_robots#6555.

## Acceptance evidence

| Standard / scope | Delivered and verified evidence |
| --- | --- |
| Launcher, settings, tutorial, optional pin | Private image-led launcher, eight mode entries, role-filtered dashboard pin, illustrated tutorial and settings; four viewport browser matrix, KR #6859, #6881, #7130 and #7144. |
| Chess and cards | Classic, Chess960, Constructed, Shared; private draft, 160 original card definitions, 320 color/card execution witnesses; engine run 48714591151 and final PR engine check 149822752520. |
| CPU, local, live, async | Four full CPU matches, local private handoffs and terminal reload, independent two-context friend matches in all four formats, revision races, reconnect and lost replies, draw/checkmate/resign/rematch; KR #7104, #7120, #7144 online check 149822869609. |
| Stories, puzzles, replay | 12 puzzles, nine full authored battle simulations, six story routes, three worlds and six solo victory branches; final PR six solo checks and prior engine evidence. |
| Account saves and preferences | Versioned shared CAS saves, fresh-device restoration, account/guest isolation, local replay, campaign/puzzle and run journals; #6960, #6984, #6993 and final browser check 149822759130. Settings include four board palettes, glyph/letter/painted pieces, coordinates, larger pieces, persisted music and effects toggles with 0–100 volume sliders, three text sizes, and reset progress with a confirmation step that never touches the server-owned collection, coins, achievements or quests (KR #7151, post-graduation audit). |
| Collection, rewards, scrapbook | Starter ownership and owned deck validation, rarity odds, duplicate sales, 21 authoritative achievements with original badges: 12 collection/deck awards plus 9 gameplay awards (first chapter, three campaign victories, both pacts of one world, first puzzle, all 12 puzzles, solo-run victory, bold-route victory). Daily/weekly/evergreen quests now include puzzle, chapter and run-battle play quests alongside collection quests. Solo wins are credited only after the server replays the journal and matches every CPU reply (KR #7151). Card/skin/story/run scrapbook. Actual isolated-service transaction recovery and claims passed #7130. |
| Art and audio | Final production audit 48746112156 passed 224/224 actual image sources, including 215 required original plates, nine reused original sources, exact workspace dimensions, and decoded embedded corrected rook; artifact 16501765993. Six original WAVs verified and integrated; six distinct synthesized turn cues (capture, check, card, victory, defeat, draw) added in KR #7151. Gameplay award badges reuse existing commissioned encounter/ending plates, with no new renders. Optional alternate render 82491 is not required. |
| Review / accessibility | Admin card and general feedback, stable IDs, deduplicated Conductor Todo receipts; four viewport sizes (390x844, 844x390, 768x1024, 1440x900), keyboard focus, contrast and handoff concealment. Automated Chromium evidence, not physical device testing. |
| Placement and project | Existing canonical admin placement and role guards remain; no public Play registration or visibility change. Projection run 48746702105 reported 105 existing projects updated, zero created, commit-stamped source. Post-handoff sync and master issue close are handled by existing workflows. |

Genre-specific personalization is board/piece style and deck composition, with no custom avatar. Main-game standard row 7 (customizable characters) is an owner call for a chess game; it is optional playtest feedback, not a build task. Reduced motion and reading speed are not applicable: the game has no animations or timed text. No production-account transaction or direct human device/audio verdict was inferred from fixture tests. The full current art is independently live-decoded; the corrected rook's actual embedded bytes and runtime binding passed CI. No fresh deployment or publication is authorized by this handoff.

## Optional human playtest checklist

- Play Classic and Chess960 locally and against CPU; check board rotation and terminal replay.
- Try Constructed and Shared with a friend: invite, private handoff, live turns, leave/rejoin, rematch.
- Complete a story and solo run; inspect card choices, ending art, reward pacing and difficulty.
- Buy an earned-coin booster, inspect new/duplicate labels and sell a duplicate; check awards and quests.
- Change skin and audio, save/resume on another device, and use Card review for concrete feedback.

Future fixes should be bounded playtest iterations. Do not add the checklist as a finite build task. No public release, additional paid generation, or promotional distribution.

## Post-graduation audit (2026-12-11)

An independent re-check of every applicable main-game standard row against the merged code found three rows that the final reconciliation had waived or missed. These are the settings (row 2: volume, text size, reset), achievements (row 4: all collection-only, with no story, skill or completion awards) and sound cues (row 11: one move click for every event). Solo CPU play also earned no persistent rewards. All three were fixed in KR #7151 and recorded as t-027. They were original requirements, not playtest iteration. The remaining rows were verified as met from the evidence above.
