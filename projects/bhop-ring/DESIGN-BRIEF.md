# Bhop Ring: Design Brief

Started 2026-12-23 from Ronin's concept.

## The idea

You start at the edge of a giant circle and have to get to the middle with fast
bunny-hop movement. When you reach the middle, you pick one of three enemies,
and it spawns next round.

The hook is that every danger in the ring is one you chose.

## How a round works

1. You stand at the edge, facing the light in the middle.
2. You hop and air-strafe to build speed while enemies try to stop you.
3. Reaching the light clears the round and scores it.
4. You draft one of three enemies. It joins the next round and every one after.

5. After every second round you also draft one of three assists, for the rest
   of the run.

One hit ends the run. Every round opens at a run, and nothing can hit you in the
first second. The ring grows from 400 to 700 metres in radius, and the goal in the middle is
12 metres in radius.

The game is third person: the camera follows behind the runner. Walls never move
it; one in the way turns see-through. Models are clean shapes with one clear
feature each, and no eyes.

## Movement

Hopping in a straight line gives no extra speed. Turning smoothly in the air
while strafing the same way does. Touching the ground for long loses it.
Easy strafe does the A and D keys for you, is on by default on touch screens,
and scores 75%.

## Enemies

| Enemy | Threat | What it does |
| --- | --- | --- |
| Sweeper | 1 | Rolls around on a fixed track; too tall to hop |
| Glue Slug | 1 | Leaves glue that halves your speed if you land in it |
| Lobber | 1 | Throws orbs where you are heading |
| Mine Layer | 1 | Wanders and drops mines |
| Boulder | 1 | Rolls out from the middle, straight at you |
| Laser Fence | 1 | A tall laser that blinks on and off |
| Dust Hound | 2 | Chases you, turns badly |
| Spinner | 2 | Sweeps a low beam around the middle; hop it |
| Stomper | 2 | Slams out a ring; hop it |
| Wall Builder | 2 | Raises walls in front of you |
| Gatekeeper | 2 | Puts a turning wall with four gaps around the middle |
| Ram | 2 | Lines you up, then charges in a straight line |
| Sky Ray | 2 | Hunts you in the air; cannot reach the ground |
| Swarm | 2 | Nine little biters that spread out |
| Mole | 3 | Tunnels under you and bursts out |
| Shy One | 3 | Rushes you only when you look away |
| Magnet | 3 | Drags you toward it |
| Storm Cloud | 3 | Marks a spot ahead of you, then strikes it with lightning |

Threat 3 enemies are offered from round 3. An enemy already in the run is a
quarter as likely to be offered, and less again each time it is picked. Walls stop the player and never hurt.
They also stop hounds, stompers, the Shy One and thrown orbs. However many
builders are drafted, walls rise at least 1.3 seconds apart.

## Assists

| Assist | What it does |
| --- | --- |
| Jump Pads | Land on one to fly over walls |
| Jump Orbs | Scattered all over the sky; bounce between them without landing |
| Speed Strips | Shove you up and toward the middle |
| Freeze Flakes | Freeze every enemy for three seconds |
| Warp Doors | Go in the far door, come out near the middle |

Everything that helps is green.

## Where it lives

- Game: `/play/bhop-ring`. Rules in kind_robots `utils/bhopRing/`.
- Workshop: `/admin/bhop-ring`, for admin and family accounts, linked from the
  game page. Builds test rounds and sends notes to Conductor.

## Ronin's decisions, 2026-12-23

- **Title:** Bhop Ring is the real name.
- **Drafted enemies pile up** for the whole run.
- **One hit ends the run.** No hearts.
- **Solo game.** No friend challenges. The leaderboard stays.
- **Look:** a really basic white circle with a blue background. Neon and ice
  stay as options in Settings.
- **Third person**, on a bigger map.
- **More creative enemies,** like walls that stop the player.
- **An assist pick every other round,** like jump pads or jump orbs.
- **Faster and higher:** quick to gain speed, big launches, and a map to match.
- **Models:** simple, but not plain blocks. Ronin tried those and found them too
  basic.
- **No eyes** on enemies or assists. Ronin likes the runner as it is.
- **Jump orbs** are scattered at random in the sky, close enough to chain.
- **Sound:** soft and layered, not retro.
- **Enemies already in the run** turn up less often on the cards.
