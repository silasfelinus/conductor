# Holodeck Residents

Debbie Danger is the first interactive resident, not a separate game. She lives directly in the cat-room launch hub. Reuse the existing Debbie asset, rig and motion from [Break a Leg!](../break-a-leg/DESIGN-BRIEF.md); do not make a parallel version of her. The hub can use its own virtual movement boundary or a small square for stationary or unset mode. The fallback square guides Debbie, not the player, and does not represent room geometry or replace headset safety features.

Debbie starts autonomous: a few short walks and turns, pauses with finished idle animations, and an occasional existing cartwheel or roll when there is room. Prefer clear paths and an easy idle over sophisticated pathfinding. Both Holodeck tablets show the same **Residents** page. **Control Debbie** hands the same character over immediately; unchecking it returns her to autonomy without a reset. Closing the page alone does not fight the player's input; leaving the hub/session releases control and a new session starts autonomous.

The [Spatial Twin roadmap](../spatial-twin/roadmap.yaml) owns saved hub entry and private room setup (t-026/t-027); use that integration point and do not create another room or force the hub default from this project. Break a Leg! owns tricks, courses, scoring, the circus show and game progression. This project has no standalone front page or public navigation. Later residents should reuse the same basic contract; no pet economy, care meters, runtime model calls, new assets requiring paid generation, or deployment in this scope.

Room geometry and resident saves stay owner-scoped. Tests use synthetic data, and a real Quest test must be reported separately from browser simulation.
