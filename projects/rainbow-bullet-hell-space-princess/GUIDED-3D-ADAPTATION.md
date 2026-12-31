# Guided 3D adaptation of Rainbow Space Princess

**Task:** rainbow-bullet-hell-space-princess/t-070  
**Implements next:** t-071 vertical slice, then t-072 campaign  
**Machine spec:** [guided3dRoute.json](guided3dRoute.json)  
**Audit:** [GUIDED-3D-AUDIT.md](GUIDED-3D-AUDIT.md)  
**Owner direction:** [VR-REVIVAL.md](VR-REVIVAL.md)  
**3D / VR assets:** [GUIDED-3D-ASSETS.md](GUIDED-3D-ASSETS.md)

The existing 2D cabinet stays the campaign of record. Guided 3D is a second flight mode with the same identity, plot and bosses, not a replacement.

## Preserve

- Maribel, Azure, Solenne, Vivi, cat copilots Biscuit/Comet/Butter/Glitch, C.A.T.S., Lilt-7.
- Sea-creature liberation and the Motherland colonization turn. No DOGS.
- Eight Acts, four detours, nine established bosses, rescue flags, medals, hangar.
- Flat local 1–4 co-op on the 2D cabinet. Guided 3D flat may later seat co-op; t-071 ships one complete giant boss first.
- No online multiplayer. No public Play change. No deployment.

2D saves keep `rainbow-bullet-hell-space-princess` / `-s2` / `-s3`. Guided 3D uses `rainbow-bullet-hell-space-princess-guided3d` so a 3D retry cannot rewind a 2D flight.

## Guided flight

- Fixed 60 Hz spline. The ship rides the rail; the player aims independently of heading.
- Weapons: tap fire, charge, and intercept of telegraphed shots. Pilot kits stay recognizable: Petal Spray / Rose Needle, Prism Thread, Halo drones, Spark Lances.
- Decision points are flown currents, matching the 2D forks and Act V high/low allegiance. Co-op majority still chooses; a tie stays loyal.
- Comfort: speed limit, horizon stabilize, seated and standing, reduced flashes, non-color cues, optional telegraphed dodge and shield. No forced room-scale motion.
- Flat input: mouse, keyboard, gamepad, touch, with aim assist. VR uses dual-controller aim when a headset is present; desktop remains complete without one.
- Checkpoints at Act start, authored section and boss. Continue rewinds the guided clock the way `resumeTick` rewinds 2D.

## Paths

Each 2D node keeps its thesis, rewritten as a rail:

| Node | Guided thesis | Rescue / branch |
| --- | --- | --- |
| S01 Pinkwake | Gentle S-curve shoal; teach independent aim | Station collar |
| S02 Moonjelly | Bell-tower rings around the rail | Nemi → X1 |
| X1 Kelp Nebula | Optional kelp tunnel | Five Choir pods |
| S03 Trench | Safe winding current vs vault gauntlet | Salvage optional |
| S04 Rosefin | Accelerating convoy rails | Courier → X2 |
| X2 Coral Comet | Offset cadet rails | Four trainers |
| S05 Wreckyard | Moving wreck cover; depot or armory | Memorial allegiance |
| S06 Crown Reef | Coral arches; relay or cache | Relay → X3 |
| X3 Lighthouse | Vertical lamp ring | Six lamps |
| S07 Glass Current | Mirrored canyon; outlined real threats | Navigator or clean flight → X4 |
| X4 Mirror Shoal | Still-water skill rail | No-hit medal |
| S08 Palace | Captive armada climb | Break collars |
| S09 Finale | Crown or flagship, then escape rail | Restore / evacuate / sever |

Detours still reconnect. No Act is skipped. Allegiance still happens after B05.

## Giant bosses

Keep each boss's 2D move sheet, scaled up. Three phases, telegraphed weakpoints, a rescue outcome, no animal cruelty. Health bars are secondary to readable play.

| Boss | Giant reimagining | Rescue |
| --- | --- | --- |
| Pearl Seahorse | Coil fills the vista; fans become depth-aimed volleys | Free the pearl pod |
| Aurelia Array | Orbiting bell segments and pulsed rings | Free the colony |
| Clawburst | Locked 3D rail shot and armored claws | Extract the socket pilot |
| Delphion | Twin interceptors crossing the rail | Sever the coupling |
| Sawtooth Regent | Lane charge through wreck cover | Disable, recover crew |
| Lantern Ray | Wing-shadow lanes and removable nurseries | Liberate the nursery |
| Glass Eel | Outlined core among harmless afterimages | Free the eel |
| Prism Leviathan | Tidal wall with one gap; four spire locks | Break collars |
| Eclipse Crown | Spokes or flagship lances, then shrinking escape gaps | Allegiance chooses the target |

t-071 implements S01 + B01 only: guided path, independent aim, charge, intercept, comfort, collar rescue, retry/checkpoint. Later Acts wait for t-072.

## Replay

Sortie any cleared guided node, fly the other allegiance road, and chase medals. Guided medals may mirror 2D goals without writing 2D slot memory. Hangar upgrades stay a 2D/account concern until t-073 applies the main-game standard to the new mode.

## Out of scope here

Art-tournament scoring (t-069), playable 3D combat (t-071), full giant campaign (t-072), device QA (t-073), Holodeck shell/return (Holodeck t-181), publication. The 3D generation roster lives in [GUIDED-3D-ASSETS.md](GUIDED-3D-ASSETS.md); this outline does not enqueue meshes.
