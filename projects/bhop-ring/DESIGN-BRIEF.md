# Bhop Ring: Design Brief

Started 2026-12-23 from Ronin's concept. "Bhop Ring" is a working title.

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

You have three hearts. Every fourth round gives one back. The ring grows from
85 to 150 metres in radius.

## Movement

Hopping in a straight line gives no extra speed. Turning smoothly in the air
while strafing the same way does. Touching the ground for long loses it.
Easy strafe does the A and D keys for you, is on by default on touch screens,
and scores 75%.

## Enemies in the first version

| Enemy | Threat | What it does |
| --- | --- | --- |
| Sweeper | 1 | Rolls around on a fixed track; too tall to hop |
| Lobber | 1 | Throws orbs where you are heading |
| Mine Layer | 1 | Wanders and drops mines |
| Dust Hound | 2 | Chases you, turns badly |
| Spinner | 2 | Sweeps a low beam around the middle; hop it |
| Stomper | 2 | Slams out a ring; hop it |
| Shy One | 3 | Rushes you only when you look away |
| Magnet | 3 | Drags you toward it |

Threat 3 enemies are offered from round 3.

## Where it lives

- Game: `/play/bhop-ring`. Rules in kind_robots `utils/bhopRing/`.
- Workshop: `/admin/bhop-ring`, for admin and family accounts, linked from the
  game page. Builds test rounds and sends notes to Conductor.

## Open questions

These were agent choices, easy to change:

- **Title.** Is it Bhop Ring?
- **Do drafted enemies stay all run?** Today they pile up. The other reading of
  the concept is that each pick lasts one round.
- **Hits.** Today three hearts; it could be one hit and out.
- **Solo or with friends?** The main-game standard expects friend challenges
  unless Silas approves a solo-only game.
- **Look.** Desert dusk, with midnight neon and frozen aurora as options.
