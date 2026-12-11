# Kind Radio: human playtest handoff, 2026-12-11

The finite agent roadmap is complete. This is playtest readiness, not a subjective listening verdict or a public launch decision. Where to find it: the radio icon in the kindrobots.org header, on every page. Master issue: silasfelinus/kind_robots#6846.

## Goal check

| Original goal (roadmap `goal`, Silas 2026-12-08 PT) | Verified evidence |
| --- | --- |
| Global header radio on kindrobots.org | Header dial beside the account hub (KR #6848). Opens and fits inside the viewport at 390, 768, 1440 and 1920 px on production (live browser run, this closeout). |
| Starts on each page's family station | Checked on production signed out: `/` KIND FM; `/play/monstrique` WMON Seven Decades of Screams; `/play/zuzu-ghost-trail`, `/play/zuzu-showdown` and `/play/arcade?game=zuzu-ghost-trail` KDST Dust Devil; `/play/arcade` WKRA Quarter Pocket; `/play/save-the-plumber` WCLG Clog Radio; `/play/rainbow-bullet-hell-space-princess` Prism Barrage FM; `/play/game-of-captains` Radio Free Couch; `/play/superfamous` FAME FM. Route-to-family contract tests cover the rest, including the admin-only Checkmate Chaos and the account-gated Slime City routes. |
| Remembered or pinned choice; swap anywhere | Pinning the Spotify station on `/` carried it to a Zuzu page; unpinning restored the Zuzu family's own station (production). Per-family memory and pin contract tests. A station from another family plays from the home page. |
| 31 stations in ten families | 30 generated stations plus the free Spotify embed. Delivery audit 48636650041 passed all 30 stations: 268 songs, 188 broadcasts, 60 anonymous downloads. Every station meets 8 songs, 4 segments and 3 or more programme formats. |
| Original ACE-Step songs and voiced programmes | Media run 48771380101 decoded one real song and one real broadcast per generated station in Chromium (60 of 60), plus all 41 station and world paintings (41 of 41). |
| Free Spotify playlist embed only | `kind-spotify` loads `open.spotify.com/embed/playlist/…` on production. The Spotify API, per-family playlists and account connect were cancelled by Silas (t-008, t-009). |
| Signed-out visitors can listen | Real detached audio playback signed out at four viewports, with pause holding the clock and resume advancing it (revised live check, KR #7166; Kind Radio Live Browser run 48780173340 green on main). |
| Slime City CHIPTUNES apart from OFF | Separate, mutually exclusive choices, checked in a browser at 390 and 1440 px on the merged code (local server, after the first-visit tutorial offer and welcome reveal). Production gates `/play/slime-city` behind an account, so a signed-out visitor goes to `/login` first; the live check records that gate. Slime City now uses the shared player (KR #6901), and its old tuning migrates once (KR #6892). |
| Verified on phone, tablet and desktop | Automated Chromium at 390x844, 768x1024, 1440x900 and 1920x1080. No physical devices were used. |

## Adversarial QA (t-017)

| Case | Result |
| --- | --- |
| Rapid switching across six families | Exactly one audio engine playing, on the last pick (production). |
| Navigation while playing | Client navigation from `/` to `/play/arcade` kept the same clock advancing (production). |
| Storage disabled | **Defect found and fixed.** With site storage blocked, every page rendered the 500 Lost & Found Room, because `@vite-pwa/nuxt`'s client plugin and `userHelper.ts` read `localStorage` without a guard. KR #7166 adds a first-running in-memory fallback. Verified on production build cc09a7dc: with storage blocked there is no error page and no page errors, and KIND FM plays at 390 and 1440 px. |
| Three failed tracks, sign-out mid-song | Covered by the player's contract tests (failed-track skip limit, signed-out playback). Not driven live: production has no failing track to inject. |
| iPhone Safari unlock, Media Session lock-screen controls | Not checked on a physical device. Moved to the checklist below. |

## Optional human playtest checklist

- Listen on a real phone: start a station, lock the screen, and use the lock-screen controls. On iPhone Safari, check that the first tap starts audio.
- Sign in and open Slime City: try CHIPTUNES, OFF, mute and effects. Leave and come back to check your station is remembered.
- Spend some time on each family's stations. Flag any song, host voice or programme that misses the tone, using the Kind Radio studio or a Todo.
- Optional design feedback, not blocking: station names, hosts, and the "Bell Town" reading (DESIGN-BRIEF.md open question 3).

Future fixes are bounded playtest iterations, not finite build tasks. No public release, new paid generation or promotion is authorized by this handoff.
