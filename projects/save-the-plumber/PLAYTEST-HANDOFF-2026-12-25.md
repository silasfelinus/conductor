# Save the Plumber: playtest handoff, 2026-12-25

The finite build is complete and verified. This is playtest readiness, not a verdict that it is fun and not a public launch. Master issue: silasfelinus/kind_robots#4873. Evidence for each check is in [HISTORY.md](HISTORY.md) under t-095, t-023 and t-013.

## Start the playtest

Open https://kindrobots.org/play/save-the-plumber, choose New Game, pick an empty file, pick a heroine and name her. Signed in, the save follows the account; signed out, it stays in that browser. Keyboard: arrows or WASD, Space to jump, Shift to run, E for the wrench, F for the special, Enter for start, P to pause. Controllers and touch controls work too.

## What is in it

- Eight worlds, the secret Upstream Sky, 61 courses and 4 chapels, eight castles and their bosses.
- 13 secret exits, 61 Golden Gears, 61 Wild Pearls, three endings, Downstream mode and a hidden closing page.
- Eight heroines, seven powers, Gurgle, shops, modifiers unlocked by Gears, time trials with leaderboards, Endless, the level maker, achievements, quests and the scrapbook.

## Measured

| Run | Courses | Time | Deaths |
| --- | --- | --- | --- |
| New file to the credits, normal road | 55 | 8,739.45 s (2 h 25 min 39 s) | 0 |
| Worlds 5 to 8, normal road | 27 | 4,126.04 s | 0 |
| 5-2's secret, the sky, then Worlds 5 to 8 in Downstream | 32 | 4,720.60 s | 0 |
| Upstream Sky, sky-1 to sky-6 | 6 | 777.13 s | 0 |

A script made these runs with real presses, so they are the fastest clean pace. No person has finished the game yet, so its first-clear time and true difficulty are what this playtest will show. In a test pilot with some late jumps the hardest main-road courses were 4-2 Cottongear Coaster, the World 3 castle, the World 4 castle and 3-3.

## Fixed during the final checks

- kind_robots#7868: after some secrets the map had no press for a road, which cut off Worlds 1 and 2 from 2-4 and the main road at 3-3.
- 2026-12-27: the Ballast Boots and the Bellows have painted pictures in place of the words IRON and GLIDE (t-109, kind_robots#7913 and #7914).
- kind_robots#7869: the save lost or misfiled some Gears and Pearls, so 100% and the best ending could not be reached. Old saves carry over.

## Look at these first

- How long a first clear takes, and where a person gets stuck.
- 8-3's shaft and the coaster in 4-2, the two places a script needed the most care.
- Physical phones, tablets and controllers. Only emulated ones were used.
- A signed-in time trial, an account save on a second device, and an account save of a made course.

## Known and left as they are

- On phones and tablets the close and full-screen buttons cover the start of the course name.
- A world's no-deaths achievement counts within one sitting; a reload between courses starts its count again.
- The title page still counts the original 32 stages, not all 61 courses.
- There is no Leave course choice inside a course. Refreshing the page returns to the map.
- Enemies, and heroine poses whose clips failed review, stay painted stills, as Silas chose.

## Still separate decisions

Players' published courses stay hidden until PLUMBER_COURSES_PUBLIC is switched on. Public Play registration, Arcade placement, publication and creative signoff are Silas's own later calls. Later fixes are bounded `playtest_iteration` tasks.
