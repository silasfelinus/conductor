# Break a Leg: obstacle-act idea list (partial)

This is an open pitch list, not a production slate or a change to the first Cat Room Playground release. Keep adding pitches. A useful submission says **what Debbie does → what the room does → how the player reads the result → what a miss does**, plus a compact version if the route needs a large set. Bring odd one-room gags as well as elaborate acts. Post the next candidates in the project discussion or add them here; ideas do not create roadmap tasks on their own.

**Update (2027-01-01 PT):** Silas asked for the obstacle machine as roadmap work. The full catalog, the first playable run and its tasks (t-150 to t-182) are in [OBSTACLE-MACHINE.md](OBSTACLE-MACHINE.md). The lead pitch below is now that work; the other pitches here stay uncommitted ideas.

## Lead pitch: Debbie in the works

An oversized transparent hamster ball and a marble-run/Rube Goldberg maze. The player steers Debbie through short rolling channels, decides which gate to open with their weight, then watches that choice make something downstream happen. Start with a fixed run that can be rehearsed: roll onto a marked lever → see the split gate swing → take a short slide → tumble gently into a virtual ball pit → exit under the rinse curtain. A freestanding driver can use the same chain without the ball or a wall; keep at least one steerable bypass. Make the chain readable through shape, motion and optional cues, not color alone. No automatic camera takeover in a headset.

### Reusable modules, not required in every run

- A low mat is the common stage datum; bridges, channels and triggers may be freestanding or attach to explicitly authored virtual wall mounts. Compact mode shortens or removes optional modules instead of shrinking Debbie or squeezing the route. No inference that a virtual wall is a real support.
- Slides, bounded ball pits with easy exits, full-character-scale cartoon wash tunnels with soft-looking hanging flaps, and slime/mud gates. Optional unicycle ramp uses the existing unicycle lane when ready; it cannot gate a basic run.
- A small shared visual-only state: `clean → sticky → wet → dry`. Slime or mud makes the costume visibly sticky. A wash tunnel, pool water, or actual goldfish-bowl **water** contact rinses it to wet; the bowl exterior and mere proximity do not. Wetness dries over time. Keep the finish visual: no mass, friction, traction, hitbox, timing, movement or scoring changes. Reset clears stale effects, including after a failed handoff or leaving the act.
- Author one fixed scenic layout and reproducible seeded variations with a compact route and optional branches. The same seed and available pieces should give the same result; it should not require the Cat Room coordinates or depend on replacing that release.

### Acceptance for the existing work lanes

Use current placement rules (t-071), generator and reachability (t-072/t-073), integration (t-074), mixed apparatus (t-096) and QA (t-101), not parallel task IDs. The pieces themselves now belong to t-150 to t-182; the lanes named here still own placement, generation, mixed courses and QA. Use existing water (t-018), bowl sequence (t-142) and optional unicycle (t-061/t-093) interfaces only when available.

1. Drive the fixed route in flat play and with supported XR inputs; demonstrate a choice, visible chained handoffs, retry and a safe walk-back or exit. Report simulated XR separately from hardware.
2. Run seeded small and obstructed fixtures: clear start, transfers and exits; predictable colliders consistent with the visible cause/effect; reject disconnected or overlapping layouts. Optional wall modules require an authored virtual mount. Keep the base path when unavailable.
3. Fail at an early trigger and a late transfer. Fast reset puts Debbie, gates, loose balls and cosmetics in known states; no unusable chute, stuck input, orphan effect, or score carryover.
4. Test the same sticky-to-wet and drying behavior at the rinse, pool and bowl water; verify bowl shell/dry floor do not clear it and movement/physics are unchanged. Bound animated balls, particles and controller/camera load and compare a compact route on headset-class settings.

## More pitches to build the list, not commitments

- **Split-Gate Hamster Run:** a transparent rolling ball can hit only one gate per lap. The player can switch between the hamster-ball fork and a marble chute trigger; the inside path sends a giant marker to the finish first, and the outside path lowers its ramp. Debbie has to switch routes on a quick second lap.
- **Tea-Tray Switchback:** Debbie runs across three see-saw trays carrying oversized marbles. Where she lands on the seesaw decides which bridge opens, but leaning too far dumps the marble into a visible catch pocket and opens a shorter recovery lane.
- **Pinball Stagehands:** oversized cartoon side flippers mostly move the *track*, not Debbie. Time a trigger to rotate a section toward a stunt pad or spin it toward a slower floor route. As a separate optional setup, a virtual flipper can send Debbie to either of two clearly marked crash pads. An accessible floor return remains open after a miss.
- **Laundry Day Relay:** flaps temporarily hide silhouettes of low obstacles. Choose a brush tunnel that rinses you in a noisy shortcut or a dry bypass, then surface next to the pool on common ground.
- **Wind-Up Carousel:** a turning drum swaps entrances to three small acts. One ride raises a balance plank, a second pulls a curtain aside, and a third intentionally does nothing but reveal a tiny possum applauding. Every choice keeps a floor escape.

Add pitches that can make the player laugh even on a failed run. More candidates are explicitly welcome.
