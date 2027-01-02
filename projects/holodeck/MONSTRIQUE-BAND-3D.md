# Monstrique band in 3D: audit, rigs, moves and cost

holodeck t-184, 2027-01-02. Plan and price only: **no Meshy credit is approved by this page**, and
nothing has been generated, uploaded or published. Silas picked "3D band" on 2027-01-02 PT from a
list that described it as an audit and a costed plan.

Canon owners, which win over this page: Kind Robots `utils/monstrique/albumHistory.ts` and
`characterModels.ts`, and [CHARACTER-LOOKBOOK](../monstress-convention/CHARACTER-LOOKBOOK.md) and
[FRANCHISE-HISTORY](../monstress-convention/FRANCHISE-HISTORY.md).

## The short version

- Eleven performers. None has a 3D model in Kind Robots or Holodeck.
- The dances need no credits. `packages/choreography` in Holodeck drives the 24 bones that Meshy's
  default biped rig makes, so a Meshy-rigged performer can use it without retargeting.
- First step: **Siobhan and Draculina, 42 credits.** Whole band: **204 credits** at one try each.
- Redoing a performer costs 21 (15 for Albina) and is always asked for by name.

## Who was in the band

| Album | On stage | Dropped that year |
| --- | --- | --- |
| 1963 roadshow, before the albums | Albina "Allie Gator", founder, later erased (the sources read here name only her and Draculina as 1963 founders) | |
| 1964 Beach Hex | Draculina, Roxie Lupin, Laguna Brine, Cleo Pappatra | Francesca Stein |
| 1974 Velvet Crypt | Draculina, Roxie, Francesca, Cleo | Laguna |
| 1986 Night Creatures | Draculina, Roxie, Francesca, Dr. Vespa Vane | Cleo |
| 1994 Silver Bite | Roxie, Francesca, Vespa, Blobzo | Draculina |
| 2006 Back From the Grave | Draculina, Roxie, Blobzo, Cleo | Vespa |
| 2017 Blood Moon | Draculina, Roxie, "Laguna" (**Coral Pike**), Siobhan MacRae | Blobzo |
| 2024 Six Decades of Screams | Draculina, "Laguna" (**Coral Pike**), Cleo, Vixie Rae | Siobhan |

- **One licensed impersonator:** Coral Pike, a human in green paint and latex gills, billed as Laguna
  since 2017. `albumHistory.ts` prints the billed name "Laguna Brine" for 2017 and 2024. A lineup in
  Holodeck must put Coral on stage for those two years, never the real Laguna.
- **Replacements are their own people:** Siobhan is not Roxie, and Vixie is not Siobhan. Vixie mimes
  to Siobhan's vocals, so her mouth moves and her voice is not hers.
- Nyx Sable belongs to The Pack, not to a Monstrique lineup. She is outside this batch.
- Era changes are outfits on one body, not new models.

## What exists

| Performer | 2D picture | 2D rig and signature move | 3D | Missing before a mesh |
| --- | --- | --- | --- | --- |
| Draculina | yes | yes, queenly wave | none | straight front A-pose |
| Siobhan | yes, wolf-headed A-pose | yes, headbang | none | straight front A-pose |
| Roxie | **none in the game's cast folder**; only mature pin-up entries were found | none | none | first general-edition design, then A-pose |
| Laguna | yes | yes, hoses her gills | none | A-pose, robe open or knee length |
| Cleo | yes | yes, mummy reach | none | A-pose, skirt split so the legs show |
| Francesca | yes | yes, eureka | none | straight front A-pose, no tools in hand |
| Vespa | yes | yes, TV-host flourish | none | A-pose without wings |
| Blobzo | yes | yes, jiggle | none | nothing for Meshy, see below |
| Vixie | yes | none | none | A-pose without tail or cue card |
| Coral | yes | none | none | A-pose, gown split to the thigh, no mic |
| Albina | yes | yes, diva fling | none | A-pose, gown open over the legs |

The 2D rigs are cut-out pictures, so their parts cannot be reused in 3D. Their signature moves can:
they are the brief for the 3D versions. The existing A-pose paintings are three-quarter views, and
Meshy's rig check wants a model that faces the front with arms and legs clear of the body.

Checked: Kind Robots `public/holodeck/sets` and `public/monstress-convention`, Holodeck source, and
the Meshy mentions in Conductor. **Not checked:** the private catalog, the PC's storage and the Meshy
account, because this session has no access to them. Look there before the first paid call.

## Look, rig and instrument

Everybody is an adult, clothed, general edition. Skins, apparent age and silhouettes are canon.
Instruments marked * are proposals; the others come from the character sheets.

| Performer | Stage outfit | Rig | Instrument |
| --- | --- | --- | --- |
| Draculina | high-collared black coat, fitted dress, gloves, blood-red brooch, red lips | Meshy biped | lead vocal, stand mic* |
| Roxie | motorcycle jacket, capri pants, throat scarf, 1960s bouffant | Meshy biped, jaw by hand | electric guitar* |
| Siobhan | ripped band tee, tartan kilt, studded collar, platform boots | Meshy biped, jaw by hand | hand mic |
| Francesca | lab coat over a purple cocktail dress, goggles, beehive with lightning | Meshy biped | synth she built* |
| Cleo | linen couture gown, gold collar, headdress | Meshy biped | hand percussion* |
| Vespa | chrome 1980s power suit, shoulder pads | Meshy biped, two wing bones added | keytar* |
| Laguna | 1974 gold sequins cut down to a house robe, tank top; present day, in her fifties, pregnant | Meshy biped, jaw and gill bones added | acoustic guitar |
| Coral | gold sequin gown, long green gloves, bob wig, latex gills | Meshy biped | chrome mic |
| Vixie | pink sequin jacket, pleated skirt, white knee boots, two buns | Meshy biped, four tail bones and a jaw added | headset mic |
| Blobzo | heart sunglasses, choker | made by hand: biped names above the waist, puddle bones below | drums* |
| Albina | satin gown, stole, pearls, rhinestone crown, white scales, pink eyes | made by hand: biped names plus five tail bones and a jaw | stand mic* |

**Why two are made by hand.** Meshy says rigging is unsuitable for "assets that are neither humanoid
nor four-legged animals" and for humanoids "with an unclear limb and body structure". Blobzo's legs
run into a puddle. Albina is a crocodilian with a huge tail and a floor-length gown. Keeping the
shared bone names on both still gives them every shared arm and head move.

**Blobzo costs nothing.** She is see-through goo with bubbles inside, which a painted Meshy texture
cannot show. She gets an original sculpt in Blender with a real translucent material. If it fails by
eye, a 15-credit Meshy mesh is asked for by name.

**Wings, tails, jaws and gills** are modelled apart and added to the rig in Blender for no credits.
Leaving them off the reference also keeps the limbs clear for the rig check.

## Stage moves

Measured on 2027-01-02 by running Holodeck's `DanceRig` in Node against the shipped models: it reads
Serendipity, Sabrina and both studio bases, with hips at 0.94 to 1.02 m. All 16 leg moves and 21 arm
moves were then sampled on Serendipity for foot spread and knee lift. This shows that the bones fit.
It does not show how fur, skirts or coats deform, which needs the real models.

### Shared by the band, no credits

| Who | Leg moves that suit the costume |
| --- | --- |
| Roxie, Siobhan, Vixie, Vespa (legs free) | all 16 |
| Draculina, Francesca (coat and knee-length dress) | 11: knee-bounce, hip-sway, slow-circle, hip-hits, the-twist, pony, heel-digs, rock-step, jazz-box, strut, deep-dip |
| Cleo, Coral, Laguna (long gown or robe) | 5: knee-bounce, hip-sway, slow-circle, hip-hits, heel-digs |
| Blobzo, Albina | their own: a wobble that travels up the puddle, and a slow weight shift with the tail as a counterweight |

- All 21 arm moves are open to everybody, minus any that a held instrument blocks.
- Cut for the coats and dresses: ankles more than 0.50 m apart or one knee more than 0.15 m higher.
  Cut for the gowns: more than 0.42 m or 0.04 m.
- Tempo, bars, builds and drops already come from `packages/resonance`, so the band follows any song.
- **Four loops to author once:** sing at a stand mic, sing with a hand mic, strum a guitar or keytar,
  and play standing keys. Drums need a fifth, for Blobzo. The existing `held` option already keeps a
  hand on a fixed point: a right hand stayed on a stand mic with no measurable drift through all 21
  arm moves, on all four models.
- Idle, listen and speak: start from the sisters' clips, then give each woman her own stance.

### Hers alone

| Performer | How she moves | Signature, from her 2D rig or her sheet |
| --- | --- | --- |
| Draculina | still and exact, snaps between poses, tiny bounce | queenly little wave, then a look over the collar |
| Roxie | wide, heavy, swaggering | windmill guitar and a belly laugh (new) |
| Siobhan | biggest bounce in the band | headbang with a fist in the air |
| Francesca | quick, impatient, leans into the keys | eureka: one finger up as the lightning flickers |
| Cleo | slowest of all, hardly leaves her spot | mummy reach that ends as a royal dismissal |
| Vespa | twitchy and precise, head first | TV-host flourish with a wing buzz |
| Laguna | slow sway, weight low, never jumps | hoses her gills between verses |
| Coral | textbook showgirl, slightly late, glances at the wings | glove sweep, then re-sticks a gill (new) |
| Vixie | every mark hit a little too stiffly | peace-sign idol pose, tail gives her nerves away (new) |
| Blobzo | squash and stretch | jiggle that runs to the top and pops a bubble |
| Albina | operatic, arms wide, tail slow | diva fling to the back row |

Each "how she moves" becomes one `Touch` record (hold, spring, bounce, hips, step) and a list of
liked moves. That is how the sisters already differ.

### Instrument attachment

The default Meshy rig has hands without fingers, so grips are modelled into the instrument pose.

| Point | Bone | Used by |
| --- | --- | --- |
| mic grip | `RightHand` | Siobhan, Coral |
| stand mic | floor, right hand through `held` | Draculina, Albina |
| strap | `Spine`, left hand on the neck through `held` | Roxie, Laguna, Vespa |
| keys | floor, both hands through `held` | Francesca |
| sticks | `LeftHand`, `RightHand` | Blobzo |
| headset | `Head` | Vixie |

Reuse the Band Stage's drums, keys, synth, ukulele and mic stand where they fit. Kind Band owns
instruments and songs; this task owns only who holds them and how.

### Faces

Meshy gives no mouth, lid or brow shapes. `tools/face-kit.py` opens a human mouth and adds visemes
and blinks offline: use it for Draculina, Francesca, Cleo and Coral. It has not been tried on a
muzzle. Roxie, Siobhan, Vixie, Laguna and Albina get a jaw bone and three mouth shapes by hand.
Vespa's compound eyes never close; her antennae and mandibles act instead.

## Budget on a Quest 2

- 15,000 triangles at most near, then 7,500 and 3,000. One material and one 1024 px texture each.
- A quartet is 60,000 triangles at its nearest, inside the 150,000 a room should stay under.
- 24 shared bones plus 8 at most. Performers past 16 m hold still, as the sisters do.
- Two lighter copies are cut locally from the same points, so the weights stay right. No paid remesh.
- These are targets. No headset has run a band member.

## What Meshy costs

Read on 2027-01-02 from Meshy's own pages: [pricing](https://docs.meshy.ai/en/api/pricing),
[rigging](https://docs.meshy.ai/en/api/rigging) and
[rig check](https://docs.meshy.ai/en/api/rigging-check).

| Step | Credits |
| --- | ---: |
| Image to 3D, Smart Topology T2 or T2.5, with 2K or 4K texture | 15 |
| Rig check | 1 |
| Biped rig, walk and run included | 5 |
| **One performer, meshed and rigged** | **21** |
| The same on the standard Meshy 7.5 model (30) | 36 |
| Library animation, each | 3, none planned |

21 matches what was really paid: four household avatars cost 84 credits on 2026-12-29
([PRIVATE-AVATAR-PACK](PRIVATE-AVATAR-PACK.md)). Smart Topology comes out light enough for the
headset. It takes one picture, so the back is Meshy's guess; that is what a redo is for.

| Order | Performers | Credits, one try | If every one is redone once |
| --- | --- | ---: | ---: |
| **1** | **Siobhan, Draculina** | **42** | 42 more |
| 2 | Roxie, Vixie, Francesca, Vespa | 84 | 84 more |
| 3 | Cleo, Coral, Laguna | 63 | 63 more |
| 4 | Albina, mesh only | 15 | 15 more |
| 4 | Blobzo, sculpted at home | 0 | 0 |
| | **Whole band** | **204** | **204 more, 408 in all** |

- Meshy refunds tasks that fail. It does not refund a finished model that looks wrong.
- Stop after the rig check if it says no: that try costs 16, not 21.
- The last balance on record was 1,126 on 2026-12-29. Read it again before spending.

**Why Siobhan and Draculina first.** Together they settle the two open questions. Siobhan has the
clearest limbs and the picture closest to ready, and she shows whether a wolf head survives the rig.
Draculina is the star, a human face, and shows whether a coat does. They shared the 2017 stage, so
they can perform together at once. Roxie is on as many albums, but has to be designed first.

## Order of work

Free, and not waiting for credits:

1. Front A-pose references for Siobhan and Draculina, checked against their sheets before Silas sees them.
2. Let `packages/choreography` hold any number of dancers. Today `Slug`, `Troupe` and every move's
   `likes` know only the two sisters.
3. The shared mic, guitar and keys loops, tried on the sisters.
4. Roxie's general-edition design, then the other references.
5. Blobzo's sculpt and rig.

Then, each on Silas's yes: wave 1, look at both in the headset budget, wave 2, and so on.

Uploading a reference to Meshy is part of that yes. Keep task IDs, costs and files in private
storage and out of Git.

## Open for Silas

1. The 42 credits for Siobhan and Draculina.
2. Which Laguna performs. This plan uses her present-day self with the porch guitar. The other canon
   look is her 1974 glamour. It matters only at wave 3.
