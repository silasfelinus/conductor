# WizBattle: The Mutation Mayhem Update

Silas's design, sent 2026-12-23 PT, in his words. It is the direction for everything after the first
matches. [Where each part lives on the roadmap](#where-each-part-lives) and
[how it meets what was already decided](#how-it-meets-what-was-already-decided) come after it, and are
Claude's.

The three pillars are his: **Mutation Laboratory** (experiment), **Mutation Rumble** (compete) and
**Behemoth** (a different cross-platform social VR experience). "The rest can expand around them
indefinitely."

---

I think WizBattle should become a competitive mutation sandbox disguised as a first-person shooter. By the
end of a match, combatants should barely resemble the creatures, or be carrying the weapons, they started with.

The secret sauce is allowing upgrades to interact in ridiculous, occasionally game-breaking-looking ways,
while giving opponents equally ridiculous abilities to counter them.

Being eliminated shouldn't just be a setback. It should be an opportunity to become something considerably
more dangerous and substantially less normal.

## 1. New game modes

**Behemoth.** One enormous VR-controlled mutant fights a team of smaller desktop, tablet or VR players. Tear
up scenery, swat enemies, throw environmental objects and evolve into increasingly absurd forms. The smaller
players have their own mutation trees and can climb, disable and sabotage the giant.

**Mutation Rumble.** The flagship competitive mode. Every defeat grants another mutation. No hard reset
between rounds. The final fight should resemble an entirely different game from the opening fight.

**Patient Zero.** One player begins infected. Eliminated survivors join the mutant team. The infection unlocks
increasingly bizarre abilities as the match progresses.

**Hot Potato Apocalypse.** Carry a radioactive artifact to accumulate points. Unfortunately, the artifact
mutates you continuously, and holding it too long produces increasingly catastrophic side effects.

**The Floor Is Something.** The environment changes every round. The floor becomes lava, bouncy gelatin, a
rising toxic ocean, a conveyor belt or a sentient organism.

**God Complex.** One player controls battlefield infrastructure from a strategic overhead view. Their
teammates fight on the ground while the opposing team attempts to destroy their control station.

**Oops! All Mutations.** Everyone begins with several randomly selected mutations. New effects arrive at
configurable intervals. No guarantees of balance. This is the party mode.

## 2. Behemoth: a flagship asymmetric VR experience

This could be one of Holodeck's genuinely distinctive multiplayer experiences, because the players' different
hardware becomes part of the game design.

The Behemoth (VR):

- Physically swat projectiles out of the air.
- Grab rooftop machinery and throw it.
- Charge energy blasts between your hands.
- Stomp to produce shockwaves.
- Catch smaller opponents and fling them.
- Grow additional eyes, tentacles and mechanical appendages.
- Pick up unfortunate cars as improvised boxing gloves.

The Resistance (tablet, desktop or VR):

- Grapple onto the Behemoth.
- Deploy traps and automated turrets.
- Target vulnerable mutation nodes.
- Launch drones to scout its blind spots.
- Use jetpacks to attack from above.
- Enter buildings and tunnels inaccessible to the giant.
- Coordinate complementary mutant abilities.

The Behemoth should experience visible physical transformations during the match. Imagine a gigantic
frog-legged, three-eyed slime creature with mechanical wings and shoulder-mounted bubble cannons.

I'd support 1v2, 1v4 and 1v8 matches, with bots filling empty slots and different balancing profiles for each
team size.

Also consider Behemoth Tag, where defeating the giant transfers its power to the player who landed the final
blow.

## 3. The mutation catalogue

Mutations should affect far more than weapon statistics. They should fundamentally change how a player
experiences the battlefield.

### Movement mutations

| Mutation | Effect |
| --- | --- |
| Rocket Butt | Jetpack propulsion with explosive exhaust that damages enemies. |
| Frog Legs | Charge enormous jumps and bounce off enemies, floors and walls. |
| Burrow | Disappear underground and emerge elsewhere, leaving a visible trail opponents can intercept. |
| Ceiling Goblin | Walk along walls and ceilings. Ideal for ambushes. |
| Grapple Tongue | Pull yourself toward buildings or drag enemies toward you. |
| Blink | Short-range teleportation that leaves an explosive afterimage. |
| Pogo Skeleton | Continuous bouncing, with charged ground impacts. |
| Liquid Lunch | Flatten into a puddle and squeeze through small openings. |
| Personal Gravity | Change which surface your character treats as the ground. |
| Ricochet Body | Launch yourself like a pinball. |
| Roll Model | Transform into a giant rolling ball. |
| Boogie Shoes | Increasing movement speed while continuously moving, but difficulty stopping. |
| Elastic Arms | Swing between buildings and grab distant pickups. |
| Afterburner | Build up speed before becoming a living projectile. |

### Reality-bending mutations

| Mutation | Effect |
| --- | --- |
| Astral Administration | Leave your motionless, vulnerable body and control abilities from an overhead tactical view of the entire battlefield. |
| Out of Body Experience | Possess a deployed drone while your body remains behind. |
| Identity Theft | Temporarily disguise yourself as another combatant or a piece of scenery. |
| Parallel Parking | Generate autonomous duplicates that run in different directions. |
| Schrödinger's Slime | Randomly become intangible when attacked, subject to cooldown. |
| Time Share | Rewind your own position and recent health, without rewinding other players. |
| Pocket Dimension | Create two connected portals other players and projectiles can travel through. |
| Body Swap | Exchange positions with a targeted opponent. |
| Bad Reception | Produce false radar contacts and decoy footsteps. |
| Personal Black Hole | Pull loose objects and nearby projectiles toward yourself. |
| Puppet Master | Remotely control an abandoned turret or environmental machine. |

Astral Administration is especially promising. The tactical view should let you deploy mines, redirect drones,
ping opponents, remotely detonate traps and place certain spells anywhere within your effective range. Your
body remains exactly where you left it. An opponent who discovers you gets a very easy target.

### Defensive and bodily mutations

| Mutation | Effect |
| --- | --- |
| Big Head Energy | Bigger head, stronger psychic abilities, unfortunate hitbox. |
| Porcupine | Damage opponents who collide with you. |
| Molting | Leave behind a convincing empty shell when taking heavy damage. |
| Revenge Baby | Upon defeat, release a tiny aggressive clone. |
| Emergency Balloon | Inflate into a floating creature when critically damaged. |
| Rubber Bones | Absorb impacts and rebound. |
| Absorbent Personality | Store incoming projectiles and discharge them later. |
| Living Landmine | Remain stationary to charge a radial explosion. |
| Regeneration Station | Root yourself to the ground to heal rapidly. |
| Many Hands | Gain additional visible arms that operate auxiliary weapons. |
| Hivemind | Deploy miniature copies of yourself. |
| Growing Pains | Increase in physical size with every successful elimination. |

## 4. Guns that become completely unreasonable

Instead of creating hundreds of separate weapons, build a modular projectile modification system. Every weapon
consists of combinable properties. Keep ammunition behavior, targeting, effects and physical movement
independently composable.

| Upgrade category | Possible effects |
| --- | --- |
| Trajectory | Bouncing, spiraling, boomerang, homing, orbiting |
| Multiplication | Splitting, shotgun, fragmentation, branching |
| Payload | Fire, frost, acid, electricity, gravity, slime |
| Impact | Knockback, teleportation, explosions, temporary blindness |
| Persistence | Sticky mines, lingering clouds, autonomous projectiles |
| Transformation | Turn missed shots into traps, drones or temporary platforms |
| Altered physics | Growing bullets, miniature black holes, slow bubbles, floating projectiles |

Example builds:

- **The Pinball Wizard:** Ricochet x3, projectile growth, impact explosion. Shots bounce around a room, grow
  larger with each rebound and eventually explode. A player could deliberately shoot into the next room and
  cause chaos without entering.
- **The Pollinator:** Homing, splitting, drone spawning. Bullets divide into seeking insects. Missed
  projectiles transform into tiny hovering attack drones.
- **The Space Janitor:** Gravity well, boomerang, knockback. Projectiles collect loose objects and return them
  toward the shooter, dragging unsuspecting enemies along with them.
- **The Terraformer:** Sticky slime, growth, platform creation. Cover the battlefield in expanding gelatinous
  platforms that change its accessibility.

The guns themselves should become visually more elaborate. Attach new barrels, organic growths, antennas,
blinking eyes, energy coils, ammunition chambers and other physical components as their capabilities evolve.

I want players to eventually be carrying something that looks like it was designed by a committee of drunken
alien scientists.

## 5. Mutations that interact with each other

This is where the replayability really comes from.

| Combination | Emergent ability |
| --- | --- |
| Frog legs + explosive landing | Living artillery |
| Jetpack + mines | Aerial bomber |
| Burrow + turret spawning | Underground ambush engineer |
| Elastic body + ricochet weapon | Mobile pinball machine |
| Portal creation + laser | Impossible-angle attacks |
| Hivemind + healing aura | Mobile mutant hospital |
| Grapple tongue + black hole | Extremely inconvenient enemy relocation |
| Astral Administration + drones | Remote battlefield commander |
| Personal gravity + sticky mines | Ceiling-based trap specialist |
| Cloning + explosive death | An army of disposable nuisances |
| Giant body + regeneration | Miniature Behemoth |
| Puddle transformation + electricity | Living electrified hazard |

Give particularly unusual combinations recognizable names, but discover them organically through gameplay
rather than locking players into predefined character classes.

## 6. Mutate the battlefield too

Slime City should be more than a setting. Its infrastructure should participate in the chaos.

- Breakable walls that reveal shortcuts.
- Fire hydrants that launch players into the air.
- Subway tunnels for underground travel.
- Elevators that become traps.
- Rooftop gardens filled with hazardous mutant plants.
- Traffic intersections with unpredictable vehicles.
- Sewers that provide alternative routes.
- Vending machines dispensing temporary mutations.
- Garbage chutes that transport players between floors.
- Teleporting public toilets.
- Giant ventilation fans that interact with airborne players.
- Windows, billboards and balconies that can become firing positions.

### Round modifiers

Occasionally, offer a vote between three global changes to the rules of the next round.

| Modifier | Effect |
| --- | --- |
| Moon Day | Low gravity |
| Everybody Is Sticky | Wall adhesion |
| Unlicensed Construction | Randomly rearranged passages |
| Oops! All Bouncy | Every projectile ricochets |
| Rush Hour | Hazardous city traffic |
| Clone Appreciation Day | Everyone receives a temporary duplicate |
| Shrinkflation | All combatants become miniature |
| The Big Stretch | Players grow throughout the round |
| Nobody Can Sit Still | Standing still accumulates unstable energy |
| Acid Rain | Outdoor areas become temporarily dangerous |
| Oops! All Portals | Random paired portals appear |
| Kaiju Weather Advisory | An independently controlled giant creature enters the arena |

Ranked matches could restrict the modifier pool, while private matches embrace absolute nonsense.

## 7. Device-specific gameplay and fullscreen

An active battle should take over the entire available display by default. WizBattle needs a dedicated gameplay
presentation, not a game embedded inside the normal Holodeck interface.

**Desktop**

- Full-viewport rendering and mouse pointer lock.
- Keyboard and mouse or gamepad.
- Adjustable FOV, sensitivity and keybindings.
- Minimal HUD, crosshair, health, cooldowns and minimap.

**Tablet and phone**

- Landscape-first presentation with responsive touch controls.
- Configurable button placement and size.
- Gyroscopic aiming option and limited aim assistance.
- Gamepad support.
- Dedicated buttons for mutations, independent of primary firing.

**VR**

- Immersive WebXR presentation.
- Independent hand tracking and weapon aiming.
- Wrist-mounted health and mutation indicators.
- Physically interactive weapon and gadget controls.
- No desktop-style interface floating in front of the player's face.

**VR-specific enhancements.** Make mutations physically expressive.

- Aim two weapons in different directions.
- Catch returning projectiles.
- Physically toss mines and grenades.
- Activate a magical shield with your off hand.
- Charge certain attacks by bringing your hands together.
- Operate a miniature tactical battlefield projection.
- Peer around corners and manipulate environmental objects.

All essential gestures should have accessible button-based alternatives. Offer seated play, snap turning,
smooth turning, reduced camera motion and comfort options for bouncing, falling and altered gravity.

**Cross-platform fairness**

- Use the same authoritative simulation for all devices.
- Balance abilities by their effects, rather than requiring identical physical inputs.
- Prevent unlimited VR reach, unnatural movement speeds or other device-specific exploits.
- Offer mixed-device, VR-only and conventional-control matchmaking.
- Allow third-person and overhead perspectives in suitable casual modes, without granting unintended visibility
  advantages in competitive matches.

And absolutely no messenger button, website navigation, Holodeck tablet or unrelated interface overlay during
active combat. Restore them when the battle ends or the player intentionally pauses.

## 8. Mutation drafting and progression

Keep elimination-based upgrades as the foundation.

After defeat:

- Offer three random mutations.
- Occasionally offer a rarer mutation.
- Allow the player to improve an existing mutation instead of acquiring a new one.
- Clearly preview interactions with their existing build.
- Immediately show how their character or weapon will physically transform.

Add configurable private match rules:

- Number of starting mutations.
- Mutations granted per defeat.
- Mutations granted per round.
- Draft size.
- Allowed mutation categories.
- Duplicate stacking.
- Maximum mutation count.
- Random mutation assignment.
- Global round modifiers.
- Bot difficulty and personality.
- Friendly fire.
- First to 5, 10, 20 or endless rounds.

Persistent unlockables should remain cosmetic, as originally intended. Different mutation skins, projectile
designs, weapon components, victory animations, costumes, titles, slime colors and character voices are
excellent rewards.

## 9. More small features with big entertainment value

- **Mutation Laboratory:** A sandbox room with infinite upgrades, target dummies and instant resets. Let players
  experiment with absurd builds without waiting for a match.
- **Build codes:** Share favorite mutation combinations with friends.
- **Mutant CCTV:** Watch another match through scattered security cameras.
- **Death replays:** See precisely what ridiculous chain reaction eliminated you.
- **Post-match awards:** Most property damage, longest flight, most embarrassing death, most effective missed shot.
- **Bot personalities:** Coward, kamikaze, sniper, trap enthusiast, chaos goblin and mad scientist.
- **Public menace meter:** Rewards environmental chaos with attention from Slime City's automated security
  systems in selected modes.
- **Serendipity and Sabrina commentary:** Optional arena announcers reacting to strange mutations, improbable
  victories and catastrophic failures.
- **Mad Science Daily:** A seeded daily challenge with identical randomized starting conditions and a leaderboard.
- **Hall of Mutants:** Save and admire the spectacularly unfortunate creatures you've become during past matches.

## 10. Recommended implementation roadmap

| Priority | Deliverable |
| --- | --- |
| P0 | Device-aware fullscreen combat, VR comfort settings, responsive touch controls, bot and cross-platform multiplayer verification |
| P0 | Composable mutation and projectile engine, including stacking and visible transformations |
| P1 | Movement mutations: jetpack, frog legs, burrow, grapple, blink |
| P1 | Astral Administration, drones, clones, portals and deployment abilities |
| P1 | Mutation Laboratory and configurable private matches |
| P1 | Behemoth asymmetric multiplayer |
| P2 | Interactive and destructible Slime City arenas |
| P2 | Patient Zero, Hot Potato Apocalypse, God Complex and other game modes |
| P2 | Global round modifiers and mutation synergies |
| P3 | Daily challenges, replays, cosmetic collection, progression and dynamic announcers |

Engineering should explicitly account for projectile limits, recursion limits, spawned entities, physics costs,
network synchronization and performance on the Quest 2. Those safeguards need to exist without making the
individual effects feel underwhelming.

The upgrade system should be data-driven so agents can introduce new mutations without having to overhaul the
entire combat engine every time.

My strongest recommendation: Make the Mutation Laboratory, Mutation Rumble and Behemoth the three pillars of
WizBattle. One is for experimentation, one is for competitive play, and one provides a genuinely different
cross-platform social VR experience.

The rest can expand around them indefinitely.

---

*(Left out of the copy: one line saying his own lookup had not found the current game, and two stray numbers at
the end. Lists are laid out as tables where he had a name and an effect.)*

## Where each part lives

| His section | Roadmap |
| --- | --- |
| 1. Modes | Mutation Rumble t-021, Behemoth t-022 and t-023, Patient Zero, Hot Potato Apocalypse, The Floor Is Something and Oops! All Mutations t-031, God Complex t-032 |
| 2. Behemoth | first playable t-022; evolution, trees, 1v8 and Behemoth Tag t-023 |
| 3. Catalogue | first five movement t-024, the rest t-027; Astral Administration, drones, clones, portals, Puppet Master t-025; the other reality-bending ones and all defensive and bodily ones t-028 |
| 4. Guns | the engine and the four builds t-018 |
| 5. Interactions | in the task that brings each pair; all twelve named and complete in t-030 |
| 6. Battlefield | arenas t-029 (new layouts t-010), round modifiers t-030 |
| 7. Devices | screen, touch, gamepad, headset comfort t-004; third person t-036; physical mutations t-026; fairness and matchmaking t-019 |
| 8. Drafting | drafts and private rules t-021; cosmetics t-012 |
| 9. Small features | Laboratory and build codes t-020; CCTV, replays, awards t-033; daily and hall t-034; bots, menace meter, commentary t-035 |
| 10. Priorities | P0: t-004, t-018, t-019. P1: t-020 to t-026 (t-027 and t-028 finish the catalogue). P2: t-029 to t-032. P3: t-033 to t-035, with t-012 to t-014 |

## How it meets what was already decided

- **Who gets a mutation.** "Every defeat grants another mutation" and his rule of 2026-12-23 are the same rule: a
  round has one survivor, everybody else picks one of three, the survivor gets nothing.
- **Powers that pay on defeat.** Of Volatile he said "a nonpick, why waste a power that only fires if I've lost?"
  Revenge Baby, and cloning with explosive death, are his ideas and stay. They need a reason to be picked while
  their owner is still up (t-028).
- **Names already in the game.** Frog Legs and Afterburner exist with smaller effects; his replace them. Growth
  Spurt grows per hit, his Growing Pains per elimination.
- **Comfort.** The brief says no body change may tilt, shake or force the headset's view. Personal Gravity, Ceiling
  Goblin, Roll Model and Pogo Skeleton need a comfortable way to be all of what they are, and he asks for those
  options himself (section 7).
- **Out in the open.** Rooftops, traffic and buildings want arenas above ground. The only one so far, The
  Undergloop, is a sewer maze with a ceiling.
