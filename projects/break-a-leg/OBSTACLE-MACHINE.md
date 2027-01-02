# Break a Leg: The Incredible Obstacle Machine

Silas asked for this expansion on 2027-01-01 PT: turn the obstacle course into a modular, playable Rube Goldberg machine. Part circus stunt show, part marble run, part human-sized hamster habitat. Debbie can run it herself, or surrender to the machinery and become an extremely reluctant pinball.

This is the design and the full obstacle catalog. [roadmap.yaml](roadmap.yaml) owns status and order. [OBSTACLE-ACT-PITCHES.md](OBSTACLE-ACT-PITCHES.md) stays open for loose ideas.

Items marked **Silas** come from that request. Items marked **new** were added by Claude as answers to "more ideas"; Silas has not picked among them.

**Timing (Silas, 2027-01-01 PT):** the main game does not wait for the machine. These tasks are a follow-on and never hold up the main game's playtest (t-011).

## Rules for every piece

1. **Reusable, never hardcoded.** A piece works in any course, in the editor, in a seeded layout and in AR. A course is data that places pieces.
2. **One shared contract (t-150).** Every piece declares entry and exit connection points, dimensions, activation trigger, speed, direction, timing, physics limits, cosmetic effects and a reset state. Add fields to the contract, not special cases to a course.
3. **Say what it will do before it does it.** Shape, motion and sound show the cause and the effect. Never color alone.
4. **A miss is a joke and a route.** Every piece has a funny failure, a safe exit and a quick retry. Nothing can trap Debbie.
5. **Cosmetic by default.** Coatings change how she looks, never mass, friction, hitbox, timing or score. A specialized course may switch on a labeled gameplay modifier.
6. **The player stays still.** Seated player, stable headset view. Ride and follow cameras belong to flat play and the in-world wall screen. In AR the real room stays visible.
7. **Original designs only.** No look-alikes of commercial toys, games or pinball tables.

## First playable piece: The Reluctant Pinball

One fixed run, playable from the Movement Studio before the editor, the showcases or final art exist. Simple shapes are fine.

> Debbie climbs into the clear ball → rolls down a transparent tube → **picks a fork** → lands on a small pinball deck with bumpers, two flippers and one target → the target opens the car wash → brushes, soap, rinse, blow dryer → she pops out clean, with enormous hair.

| Step | Task | Can start |
| --- | --- | --- |
| Shared piece contract | t-150 | Now |
| Sticky, soapy, wet, dry look | t-154 | Now |
| Clear ball and tubes | t-151 | After t-150 |
| Pinball deck | t-152 | After t-150 |
| Circus car wash | t-162 | After t-150 and t-154 |
| The joined-up run | t-163 | After the three pieces |

## Four ways to play

| Mode | What the player does | Task |
| --- | --- | --- |
| Acrobat | Controls Debbie directly and performs tricks | t-156 |
| Hamster Ball | Rolls her through physics-driven courses | t-151, then t-156 |
| Marble Run | Builds a machine, releases Debbie and watches | t-156 |
| Director | Fires individual mechanisms, picks cameras, slows time, replays stunts | t-158 |

## Catalog: the first 40

Silas's target is 40 reusable types. These are the 26 pitched obstacles, 10 set pieces named in the pitched courses, and 4 new ones.

### Silas's 26 obstacles

| # | Piece | Debbie does → the room does | Miss | Task |
| --- | --- | --- | --- | --- |
| 1 | Human pinball machine | Launches → bumpers, flippers and targets bat her about | Drains to a soft return lane | t-152 |
| 2 | Hamster wheel | Runs to build speed → the exit launches her | Goes round with the wheel, flops out | t-164 |
| 3 | Transparent hamster tubes | Crawls, slides, tumbles → branches lead to different exits | Slides back to the last fork | t-151 |
| 4 | Spiral marble chute | Rides the clear ball → the spiral gathers speed | Ball settles at a mid-level exit | t-164 |
| 5 | Giant mousetrap | Nudges the cheese → the spring plate launches | Trap closes on an empty hat | t-166 |
| 6 | Mechanical boxing gloves | Times a pass → a glove punches her to the next platform | Spun in place, dizzy | t-166 |
| 7 | Rotating barrel tunnel | Runs against the turn → stays level | Tumbles through, exits backward | t-153 |
| 8 | Conveyor labyrinth | Picks junctions → belts change direction | Delivered back to the start belt | t-153 |
| 9 | Giant washing machine | Climbs in → spin cycle, then a spectacular ejection | Comes out on the delicate cycle, slowly | t-168 |
| 10 | Circus car wash | Rides or runs through → brushes, bubbles, jets, dryers | Stuck for one extra brush pass | t-162 |
| 11 | Bubble elevator | Steps in → the bubble floats up; pop it to get off | Early pop, short drop to a pad | t-169 |
| 12 | Giant pachinko board | Steers between pegs → lands in a scoring pocket | Lowest pocket still has an exit | t-165 |
| 13 | Gravity funnel | Enters the rim → spirals, then drops through the center | Slow lap, same drop | t-164 |
| 14 | Mechanical flower | Lands on open petals → they close and launch | Folded up, politely spat out | t-166 |
| 15 | Accordion corridor | Times the squeeze → walls breathe in and out with a wheeze | Gently bounced back a fold | t-153 |
| 16 | Giant gumball machine | Rolls among the gumballs → the crank turns the works | Dispensed with the wrong color | t-165 |
| 17 | Pendulum gauntlet | Dodges or rides → padded weights swing | Swept to the side lane | t-167 |
| 18 | Domino bridge | Sprints → tiles fall behind her and trip the next piece | Rides the last tile down | t-167 |
| 19 | Giant cuckoo clock | Climbs gears and weights → on the hour, the bird launches her | Cuckooed into the net | t-167 |
| 20 | Popcorn machine | Hops kernels → heat builds and pops throw her up | Buried to the neck, wriggles out | t-165 |
| 21 | Vacuum tubes | Steps under the hood → whisked to a far exit | Hat goes first, she follows | t-164 |
| 22 | Rotating room | Keeps her feet → furniture becomes floor, wall and ceiling | Slides into the armchair | t-168 |
| 23 | Giant zipper | Rides the pull → the scenery unzips into a new route | Zip jams halfway, hop down | t-168 |
| 24 | Rat-powered catapult | Sits in the spoon → the Rat-a-Tats argue, then fire | Launches the rats instead | t-166 |
| 25 | Reverse waterfall | Dives in → the current carries her up to the aerial pieces | Falls out the side into the pool | t-169 |
| 26 | Giant toilet | Takes the optional shortcut → whooshed through silly plumbing, clean water only | Comes up in the wrong bathroom | t-169 |

### Silas's 10 course set pieces

| # | Piece | From | Use | Task |
| --- | --- | --- | --- | --- |
| 27 | Seesaw | Hamster Hotel | Weight on one end lifts the other | t-171 |
| 28 | Giant water bottle | Hamster Hotel | Nudge the ball tip for a rinse drip | t-171 |
| 29 | Mud pit | Debbie Wash | Wade, hop the stones, or belly-flop | t-171 |
| 30 | Slime tank | Debbie Wash | Slow sink, big stretchy exit | t-171 |
| 31 | Giant towel rollers | Debbie Wash | Squeezed and dried between two rollers | t-171 |
| 32 | Mixing bowl | Recipe for Disaster | Run the rim to spin up, fly off the lip | t-170 |
| 33 | Eggbeaters | Recipe for Disaster | Cross between turning blades with soft edges | t-170 |
| 34 | Rolling pins | Recipe for Disaster | Log-run across, or be rolled along | t-170 |
| 35 | Jelly trampoline | Recipe for Disaster | Wobble decides the bounce direction | t-170 |
| 36 | Custard swimming pool | Recipe for Disaster | Run fast to stay on top, stop and sink | t-170 |

### 4 new ones in the first 40

| # | Piece | Debbie does → the room does | Miss | Task |
| --- | --- | --- | --- | --- |
| 37 | **The Copy Machine** | Runs across the glass → it prints a paper Debbie who repeats her last few seconds and can hold down a switch | Paper jam: the copy moonwalks | t-174 |
| 38 | **The Big Metronome** | Slides the weight up or down → every machine linked to it speeds up or slows down | It only ticks; the beat stays as it was | t-174 |
| 39 | **The Flattener** | Stands under the press → pops out paper-thin, slips under doors and rides fan drafts, until a bicycle pump re-inflates her | Only her hat is flattened | t-175 |
| 40 | **The Sneeze Cannon** | Drags a feather under a giant clown nose → the sneeze builds, then launches her | A tiny, damp sneeze | t-175 |

Flat Debbie is a short, clearly shown movement state owned by piece 39. It is not a coating, so rule 5 doesn't change.

## More obstacle ideas, not commitments (new)

Nothing below is a task or holds up a release. Promote one only when Silas picks it.

| Piece | The gag | Miss |
| --- | --- | --- |
| Toast Launcher | Ride the slice down. The browning dial sets the delay and the height | Burnt toast, sooty Debbie |
| Dead Letter Office | The label she stands on is the address. She is boxed, stamped and delivered to that exit | Returned to sender |
| Piano Seesaw | Rats drop a piano on the far end. Jump on the beat for extra height | The piano lands in tune; she doesn't |
| Curling Rink of Peels | She slides on a banana peel while rats with brooms sweep the lane to steer her | Gentle spin into the snack table |
| Whoopee Cushion Canyon | Tuned cushions. Hop them in order to play a tune and open the gate | A long, sad deflation to the lower path |
| Clothesline Express | Pegged to a moving line, she swings to unclip over the right basket | Delivered in someone's long johns |
| Helmet Magnet | A crane lifts her by the scuffed helmet. Flip the polarity to let go | The crane keeps the helmet, briefly |
| Jack-in-the-Box Hotel | Each crank plays a tune and the lid pops on the last note | She pops early, wearing the lid |
| Gum Slingshot | Walk backward with gum on her boots, then let go | Boots stay, Debbie goes |
| Slinky Stairs | Ride the top coil as a giant spring walks downstairs | Threaded through the middle |
| Revolving Door of Regret | Exit speed picks the exit. One lap too many and she's dizzy | Shares a compartment with a rat |
| Possum Counterweight | Louder applause sends more possums onto the scale, lifting her platform | One possum turns up, eating a sandwich |
| Midnight's Shelf | Lure the cat with a light dot and she bats props off the shelf, each one a trigger | Midnight knocks off the wrong thing and stares |
| Vending Machine | Punch a code. The corkscrew drops the next prop or vehicle for the route | Stuck on the coil; bump the glass |
| Dunk Tank of Consequences | Rats throw balls at the target. Staying put rinses her, dodging keeps the route dry | Dunked |
| Snow Globe Stage | AR: lift a miniature course in your hands and tilt it to roll her along | Shake it and everybody gets glitter |

The five earlier pitches (Split-Gate Hamster Run, Tea-Tray Switchback, Pinball Stagehands, Laundry Day Relay, Wind-Up Carousel) also stay open in OBSTACLE-ACT-PITCHES.md.

## Effects Debbie wears

| Effect | What it does | Task |
| --- | --- | --- |
| Mud | Builds up on clothes and skin | t-154 |
| Slime | Colorful, dripping coat | t-154 |
| Soap | Foam that fades | t-154 |
| Water | Clears dirt and slime; wet hair and clothes | t-154 |
| Blow dryer | Clears wetness, with absurd hair | t-154 |
| Flour cannon | Powdered white | t-172 |
| Glitter shower | Sparkles until washed | t-172 |
| Feather storm | Sticks only to wet or sticky areas | t-172 |
| Rainbow paint | Each obstacle adds its own color | t-172 |
| Static electricity | Hair on end | t-172 |
| Soot | Cartoon-black after an explosive gag | t-172 |
| Confetti | Brief celebration | t-172 |

Order of layers, bottom to top: paint, mud or slime, powder (flour, soot, glitter), feathers, soap. Water clears everything except static. The dryer clears wetness and triggers static. Reset clears all of it. A reduced-effects setting keeps the state readable with fewer particles.

New, not commitments: **passport stamps** (each machine stamps her costume, so the final bow shows everywhere she went), **jam footprints** that draw her route, **bubblegum strands**, **lint and lost socks** after the washing machine, and a **souvenir photo** of her final mess.

## Six showcase courses

| Course | Built mostly from | Finale | Task |
| --- | --- | --- | --- |
| The Human Hamster Hotel | 2, 3, 4, 7, 27, 28 | Checkout by wheel launch | t-176 |
| The Improbability Factory | 5, 8, 18, 19, 37, 38 | One push sets off everything, to ring a tiny bell | t-177 |
| The Deluxe Debbie Wash | 9, 10, 29, 30, 31 | The hair reveal | t-178 |
| Pinball Acrobat | 1, 12, 16 | Multiball: clear balls of rats join her on the table | t-179 |
| Rat-a-tat Engineering | 6, 17, 24 and visibly wrong repairs | The "safety inspection" | t-180 |
| Recipe for Disaster | 20, 32 to 36, flour cannon | She is the cherry on top | t-181 |

New course ideas, not commitments:

- **Lost in the Mail:** a parcel's journey through the Dead Letter Office, vacuum tubes and conveyors.
- **Night Shift with Midnight:** everyone has gone home and the cat runs the machine.
- **The One-Debbie Band:** every piece is an instrument, so a clean run plays a whole original tune.
- **The Understudies:** a puzzle course where paper Debbies must hold the doors for the real one.

## Construction kit

- **Editor (t-156):** snap points, place, rotate, resize, undo and test runs, on the existing shared editor (t-097).
- **Chain reactions (t-161):** a piece's finish can trigger another piece. Runs repeat exactly, and loops are limited so a machine always settles.
- **Scoring (t-158):** variety, chained obstacles, timing and style, on the existing score engine (t-047, t-048).
- **Saving and sharing (t-182):** save, load, duplicate and share machines through the existing saves and sharing (t-026, t-075, t-076).
- **Mixed reality (t-159):** room-aware placement and tabletop courses. Hidden Worlds still owns room capture and alignment.

New build challenges, not commitments:

- **One Piece Missing:** a broken machine and one part. Put it in the right place.
- **Longest Way to Ring a Bell:** score the most linked steps for the simplest result.
- **Five-Piece Special:** everyone gets the same five pieces today.
- **Heckler:** a second player has three buttons and bad intentions.

## Where each work package went

| Silas's package | Tasks |
| --- | --- |
| Obstacle framework | t-150 |
| Mechanical collection | t-153, t-166, t-167, t-168, t-174, t-175 |
| Hamster collection | t-151, t-164, t-171 |
| Pinball collection | t-152, t-165 |
| Environmental effects | t-154, t-162, t-169, t-172 |
| Character reactions | t-173 |
| Chain reactions | t-161 |
| Course editor | t-156 |
| Scoring | t-158 |
| Themed courses | t-157, t-170, t-176 to t-181 |
| Director tools | t-158 |
| Persistence | t-182 |
| Mixed reality | t-159 |
| Performance and QA | t-160 |
| Art for all of it | t-155 |

Art uses approved, already paid-for sources. Any Meshy or other paid generation needs Silas's approval first.
