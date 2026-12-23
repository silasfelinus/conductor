# Dream Studio: human playtest handoff, 2026-12-23

The final roadmap is done (25 of 27 tasks done, the walkable landscape task t-022 cancelled by Silas on 2026-12-19, and final acceptance t-016 checked live). This handoff says the Studio is ready for human playtesting again. It is not a creative verdict and not a launch decision.

- **Where:** kindrobots.org → Projects → Dream Studio (`/daily-dream-studio`; admins also have `/admin/daily-dream-studio`). Create, Pitches and Art Sets need the Family role or admin. 3D runs are admin-only.
- **Master issue:** silasfelinus/kind_robots#7096, closed with this handoff.
- **Live build at handoff:** kindrobots.org `/api/version` reported `c170d2f3fe8d5fd7e0d7457b64e7a6277cbfc9f7` on 2026-12-23 05:05Z.
- **Full evidence:** `HISTORY.md#t-016`.

## Acceptance check (live, kindrobots.org, 2026-12-19 to 12-23)

| Owner's check | Live evidence |
| --- | --- |
| Programmable recipes and multi-preset batches | One batch of five presets with 1, 3, 3, 5 and 2 pitches became requests 5-9. Editing a saved preset after submitting did not change its submitted request. |
| Pitch selection, resource creation and checkpoint-specific art | Requests 1-3 delivered art on three different models, with a per-output override (t-019). Pitch retry kept the rolls; repeat submits did not duplicate. |
| Character sheets and 3D asset generation | Sheets: runs 3 and 4 delivered 2/2 views; run 10 cancelled cleanly at 1/2. 3D: a model from an existing character (job 84971, 1.6 MB GLB, Blender validated) was drawn in Holodeck admin and added to the 3D catalog as "Threshold"; a model from a reward object (job 84983, 1.4 MB GLB, Blender validated) delivered. |
| Privacy, permissions and duplicate prevention | Signed out, Studio requests, private characters and private art were all refused. The four-account checks from t-012/t-013 stand. 3D queueing is admin-only. |
| Desktop, tablet and mobile | All five views fit one screen at 1440, 768 and 500 px wide after the Art Sets fix (kind_robots#7692). |

## Not verified by agents

- **3D model from an approved pitch.** The pitch was made into a character and its reference picture rendered, but all three model attempts stalled at the hand-off of that picture to ComfyUI on the PC, and the run has no retries left. The same hand-off worked for the other two models after the relay fixes, so a new "Characters in 3D" run from approved pitches is the first thing to try.
- **Pitches for the batch requests (5-9).** They wait for the Conductor text agent, which needs `KR_API_TOKEN`; this session had none.
- **Phones narrower than 500 px and real devices.** The browser tool cannot go below 500 px, and only automated Chromium was used.
- **The new object model on screen.** The cloud browser cannot draw 3D; job 84983 has not been looked at or catalogued yet.

## Known issues (not fixed, reported)

- The character-sheet source picker, and its random choice, can offer characters that the run then refuses to start (400 "owned character reference is unavailable or changed"). It fails safely; the picker should only offer usable characters.
- Once, a video render (job 84484) timed out while a 3D job ran and was retried automatically. Cause not confirmed.

## Optional human playtest checklist

- Open `/admin/holodeck` on your own computer, look at the newest model (job 84983) and add it to the 3D catalog if you like it.
- Prepare one "Characters in 3D" run from approved pitches and watch it through to a model.
- Submit a small batch of two presets and pick pitches once they arrive.
- Make a two-view character sheet of one of your own characters.
- Check Create, Pitches and Art Sets on your phone.

Future fixes are bounded `playtest_iteration` tasks. This handoff does not authorize public release, new paid generation or promotion.
