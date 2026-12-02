# MONSTRIQUE production playtest handoff, 2026-12-02

Task t-013 (verified MONSTRIQUE production playtest handoff). Session 20261202T0745Z-t013-handoff.
Kind Robots base: origin/main 89aeb697. Production: kindrobots.org on 94931060, which is an ancestor of
origin/main with no difference in any MONSTRIQUE path (`utils/monstressConvention`, `utils/monstrique`,
`components/monstress-convention`, `components/monstrique`, `components/monstrexx`, the public store, the play
page, `server/api/monstrique`, `server/utils/staticAssetCache.ts`, `public/monstress-convention`, the navigation
middleware). It includes every MONSTRIQUE merge through kind_robots#6367 and Silas's admin-only change in #6296.

## Verdict

Ready for human playtesting. No bug was found, so this task has no kind_robots PR. Every finite build, art, text
and QA task is done (t-030 quests is `playtest_iteration`). The project moves to `playtest` / `normal` and master
issue kind_robots#4874 is flagged `[FLAGGED FOR HUMAN TESTING]` and closed as completed.

**Access stays exactly as Silas set it (#6296):** admin-only, with the `adult` navigation permission (logged in, no
CHILD role), off the sitemap, link preview "in private preview". The t-013 note's "do not re-gate the general Play
route (#4903)" is superseded by that later decision. This handoff does not widen access. It does not publish,
promote, market or change the home page. Human playtesting, creative signoff, public release and broader
mature-content publishing are all still separate approvals.

## Production, read-only (GET/HEAD, no credentials, no writes)

| Check | Result |
| --- | --- |
| `GET /api/version` | `commit 9493106025a3…`, environment production |
| `/api/monstrique/audience` (guest) | 200 `{"audience":"general"}`, `Cache-Control: private, no-store`, `Vary: Authorization` |
| `/api/monstrique/splash` (guest) | 200 `{"splash":null}` (no mature splash), `private, no-store`, `Vary: Authorization` |
| `/api/monstrique/cutscene-panels` (guest) | 200 `{"panels":{}}` (no mature panels), `private, no-store`, `Vary: Authorization` |
| `/api/monstrique/account-save` (guest) | 401, `private, no-store`, `Vary: Authorization` |
| `/api/monstrique/bible` (guest) | 401, `private, no-store` (no `Vary`, see follow-ups) |
| `/play/monstrique` as a guest in a real browser | Redirects to `/login?redirect=/play/monstrique`, no game screen. The SSR HTML has no story text (title, "in private preview" description, no Draculina/Violet/Room 205) |
| Static art, 16 sampled URLs | All 200 `image/webp` with real RIFF/WEBP bytes and `Cache-Control: public, max-age=604800, stale-while-revalidate=86400`: rooms convention-center (151,682 B, ArtImage 284151 per ROOM_BACKDROPS), city-map, motel-exterior, odette-room, mansion-crypt, brine-bottoms, next-stage; portraits albina-neutral, blobzo-neutral; UI avatar-iris, avatar-norb, verbs look/ask, evidence alibi-tape; cast albina; ending five-knives |

The logged-in arc was **not** run against production: no agent can sign in there as an admin. t-011's seven-step
device checklist, which Silas ran on production ("Checks passed."), covers the signed-in security path. The arc
below ran locally on code identical to production's.

## Local verification at origin/main 89aeb697

Finite QA suite, run once:

- All 36 `verifyMonstrique*`, `verifyMonstress*` and `verifyMonstrexx*` scripts pass. Security ran with a
  placeholder DATABASE_URL. Two scripts first failed only because a fresh worktree has no `.nuxt` aliases; once the
  dev server generated them they passed.
- `npm run test:achievement-catalog`, `test:playbook-kit` and `test:layout-contract` pass.
- `vue-tsc --noEmit` reports only the 2 known `astronomy-engine` errors.

The complete Chapter 1 to 6 arc in both editions comes from the engine solvers. `verifyMonstriquePlaythrough` plays
one continuous completionist case per edition, reloading after every step. The scores match canon:

- mature: 205 / 64 / 74 / 94 / 104 / 114
- general: 194 / 60 / 70 / 90 / 100 / 114

All five finale endings are open, and with romance off the mature edition still reaches 205. Saves stay version 3,
and general cases stay general-safe. `verifyMonstriqueNoFail` and `verifyMonstriqueFairPlay` find no failure state,
no softlock and no missable required clue. The Chapter 2 to 4 tests prove Draculina and the Countess stay
spoiler-free before the finale. An independent replay of the same solver in this session reached the same
canonical scores in both editions.

Browser smoke test. Playwright against a local dev server with a mocked adult ADMIN, general edition, at 390x844,
768x1024 and 1440x900, deviceScaleFactor 1:

- Each run plays the whole Chapter 1 to 6 case (578 operations) through the real page. Steps go through the
  page's public store; the New Game button, the cold-open skip and the five Continue-chapter buttons are real taps.
  The case matches the solver's state signature after every step.
- Every chapter ends at the full ending with canon score (194 / 60 / 70 / 90 / 100 / 114), and the saved case is
  version 3 and restores. The ending plates (five-knives … miss-somebody) load.
- `countess-unmasked` is absent until Chapter 6 and present at its ending.
- Reload on the Chapter 6 ending card, then the front page's Continue button, resumes exactly.
- Chapter 1 motel exterior: painted backdrop 280905, 16 of 16 stage images painted and loaded, no vector fallback,
  no horizontal scroll.
- Convention center: painted backdrop 284151, 14 of 14 painted images loaded, no fallback. The other SVG elements
  on stage are the cut-out rig wrappers, which hold painted `<image>` parts.
- No page errors and no mature vocabulary on the general-edition stage.
- The edition badge reads "General edition". The mature edition's full arc rests on the solver tests above, by
  design of this pass.

Access, with the client given a hostile "mature" audience reply:

| Account | Result |
| --- | --- |
| CHILD | Sent to `/?access=denied`, no game screen, no MONSTRIQUE links |
| CHILD+ADMIN | Sent to `/?access=denied`, no game screen, no MONSTRIQUE links |
| Plain USER | Sent to `/?access=denied`, no game screen, no MONSTRIQUE links |
| Guest | Sent to `/login` |
| Mature-off admin | General edition only |

`verifyMonstressPreviewAccess` and `verifyMonstriqueNavVisibility` assert the same server-side.

Screenshots (kept in the worker's scratchpad, not committed):

- 1440 title front page, painted, General edition badge
- Chapter 1 motel exterior at 390, 768 and 1440: the painted motel at night with the stage HUD
- The Chapter 6 "Little Miss Somebody" ending card over its painted plate at 390, 768 and 1440
- The CHILD+ADMIN refusal at 390, on the home page with `access=denied`

The per-room, per-width hotspot and caption sweep was not repeated: t-012 (#6356) and its polish (#6367) covered
every room at three widths a few hours earlier, on the same code.

## KNOWN PLAYTEST FOLLOW-UPS

These are open. They are not done and they do not block the handoff. Any fix rides as `playtest_iteration`.

1. **t-030 quests.** Daily, weekly and evergreen quests through the shared quest board. Ready, `playtest_iteration`.
2. ~~**Caption dock over low pins at desktop.**~~ Fixed by kind_robots#6367 (deployed): while a line is docked, low
   pins lift above the caption (ResizeObserver ceiling in `monstress-convention-scene.vue`); its Playwright sweep
   found 0 overlaps in every room at 390/768/1440. Listed from the older playthrough report in error.
3. **Client-side route guard flash.** On a slow dev-server load, a guest briefly sees the general-edition title
   shell (about 8 s here) before the client-side redirect to `/login`. Production redirected before the shell
   showed. The APIs refuse or return general-only data either way. This is a visibility gate by design (#6296), not
   a server lockdown.
4. **`/api/monstrique/bible` omits `Vary: Authorization`.** It is `private, no-store` and returns 401 to a guest, so
   nothing can cache it. Adding the header would only be for consistency with the other routes.
5. ~~**Settings "Dashboard icon" pin is 32px tall at phone width.**~~ Fixed by kind_robots#6367 (deployed):
   `game-header-pin.vue` has `min-h-11` (measured 168x44 at 390). Only the iframe games' plain-DOM pin
   (`public/game-header-pin-frame.js`) is separate and unchanged.
6. **Mature-edition browser pass.** This session drove only the general edition in the browser. The mature full
   arc rests on the engine solvers and t-012's 1440/390 mature runs. The first human playtest should include a
   mature-on adult admin account.

## Gates still standing

- ~~Human playtesting and Silas's subjective verdict~~ / ~~Public release~~ / ~~Any move off admin-only~~:
  Silas, 2026-12-02 PT, after this handoff: "We should be public and ready to go, great job". Asked to scope
  it, he chose **everyone, listed under Play, no promotion**. kind_robots#6390 reopens the public Play route
  (general edition for every viewer; mature stays signed-in adult + opt-in, never CHILD; the Admin Studio stays
  admin-only).
- Marketing and home-page promotion (Silas chose "just playable": no feature, announcement or marketing copy)
- Broader mature-content publishing
