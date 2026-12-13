# Rainbow Butterflies: vibe pitch polish tracker

The "pick your vibe" Against Malaria pitches live at `/malaria/<slug>` on the Rainbow site
(`silasfelinus/rainbowbutterflies`, one component per vibe at `app/components/malaria/vibe-<slug>.vue`).
Silas (2026-12-12 UTC): work on these independently, and submit art, animation and sound requests to the studio.

This file is the hand-off for the "Rainbow vibe pitch polish" routine (every 3 hours). Each run: pick the next
vibe marked `next` below, deepen it in one scoped Rainbow PR, merge when checks pass (Silas's standing rule),
update its row and the log, and note any studio keeper that is ready to wire in. One or two vibes per run.

## Rules every vibe keeps

- Root `<main id="main-content" class="<slug>">`, `min-height:100dvh`, bottom padding at least 110px.
- Uses `useMalariaPitch()` facts only. No invented statistics, never "a net saves a life".
- Fundraiser link plus the visible fundraiser label, the AMF / never-handles-money note, AMI named as an AI.
- Interactive with real buttons (keyboard works), `prefers-reduced-motion` respected, random markup only in `onMounted`.
- Sound only after a click, through `useTinySynth()`; default sound off on calm vibes.
- No external assets until a studio keeper is reviewed and copied into the Rainbow repo.
- Ransom vibe: dark humor must collapse into kindness. Its contract test bans weapon and harm words.
- Checks: `npm run typecheck`, `npm run build`, `npx tsx utils/scripts/*.test.ts`, the route probe.

## Status (scores from the 2026-12-12 audit, 1 to 5)

| Vibe | Score | Status | Next code improvement | Studio request |
| --- | --- | --- | --- | --- |
| classic | 2 → 4 | done pass 1 (Rainbow PR 56) | wire hero art once a keeper exists | art: classic-hero, classic-bed-tile |
| ransom | 2 → 4 | done pass 1 (Rainbow PR 56) | wire pranksters art; second swat round | art: ransom-pranksters, ransom-butterfly-free; anim: butterfly flutter loop from the free keeper |
| noir | 3 → 4 | done pass 2 (Rainbow PR 63, merged) | wire backdrop art once reviewed | art: noir-backdrop (rendered) |
| medieval | 3 → 4 | done pass 2 (Rainbow PR 63, merged) | wire backdrop art once reviewed | art: medieval-backdrop (rendered) |
| sarcastic | 3 → 4 | done pass 3 (Rainbow PR 65) | optional: a sigh sound variety pass | none yet |
| maximalist | 3 → 4 | done pass 3 (Rainbow PR 65) | optional: chant sound at level 9 | none yet |
| sappy | 4 | done (PR 66) | dedication tag with copyable words; original lullaby music box | none yet |
| rude | 4 | done (PR 66) | keyword-matched roasts; excuses fall out in shredder strips | none yet |
| kawaii | 4 | done (PR 67) | Star Tap Bedtime in ULTRA form: tuck in six friends | none yet |
| punk | 4 | done (PR 67) | wall coverage meter; gig flyer payoff at 100% | none yet |
| minimalist | 4 | done (PR 68) | canopy line draws over the dot when complete | none yet |
| backrooms | 4 | done (PR 68) | six polite uncanny events while walking | none yet |
| pigeon | 4 | done (PR 69) | reply now answers the note first (cost, trust, kids, how, help, hello, coo) | none yet |
| telegraph | 4 | done (PR 69) | operator challenge: NET, SOS, AMI, with fact telegrams and a certificate | none yet |
| cyberpunk | 4 | done (PR 70) | trace meter; third miss traces you, shards re-encrypt, jack back in | none yet |
| artistic | 4 | done (PR 70) | placard written from the painting's colours, brushes and marks | none yet |
| documentary | 4 | done (PR 71) | sky darkens per sighting, stars and windows; synth crickets toggle | art: documentary-dusk (render not wired) |
| infomercial | 4 | done (PR 71) | TRY IT AT HOME: drag the net dome over the bed, BOINK | none yet |
| corporate | 4 | **next** | speaker notes that call bingo words | none yet |
| zen | 4 | **next** | synth chimes and draggable stones | art: zen-garden |
| quiz-show | 4 | queued | shuffle answer order each round | none yet |
| heartstrings | 5 | polish only | dawn coda after the story | none yet |
| cartoon | 5 | polish only | small game after the song | none yet |
| terminal | 5 | polish only | PLAY text adventure | none yet |
| sports | 5 | polish only | crowd waves and a best score | none yet |
| mission-control | 5 | polish only | net parachutes on the drop | none yet |

Seven vibes had no sound at the audit (classic, minimalist, terminal, artistic, documentary, zen, ransom);
classic and ransom now have optional synth sound.

## Open studio requests

- `art/VIBE-ART-BACKLOG-2026-12-12.yaml`, round `rainbow-butterflies-vibe-art-2026-12-12`: 10 Krea 2
  illustrations (ransom x3, classic x3, noir, medieval, documentary, zen). All 10 rendered (art ledger shows
  DONE, image ids 289128 to 289137) but none reviewed yet: the cloud sessions doing this polish can't reach
  Kind Robots to download the files. Review each at full size, record a keep or hold verdict in the YAML, then
  copy keepers into the Rainbow repo and wire them in. This needs a session with Kind Robots network access.
  Briefs: no text in images, no pastiche of real artworks or brands, no weapons, dignified people.
- Animation (after a keeper is reviewed): a WAN idle loop of the freed butterfly for ransom, and a slow net
  settling over the bed for classic. File these as an ANIM backlog with the keeper's `source_image_id`.
- Sound: the studio has no sound engine in the backlog format today, so sound stays in each page's tiny synth.
  If one appears, the first requests are a ransom sting that collapses into a kazoo, a sappy music box,
  documentary crickets at dusk, and zen chimes.

## Log

- 2026-12-12T02:50Z: pass 1. Audit of all 26 vibes; deepened classic (room of beds, quick amounts, tuck-in
  pop, optional sound) and ransom (kidnapper negotiation, moving mosquitoes, sting-to-kazoo sound); filed
  the first art round. Next: noir and medieval.
- 2026-12-12T06:40Z: pass 2 (run from the vibe task's thread, because the routine's own runs can't push).
  Noir gained a four-suspect line-up with alibis; medieval gained a net catapult game with wind (Rainbow PR 63,
  left open for merge because this was an unattended run). All 10 renders show DONE but couldn't be fetched
  for review here. Next: sarcastic and maximalist.
- 2026-12-12T06:34Z: Rainbow PR 63 and this tracker's pass 2 were merged after the coordinator relayed Silas's
  standing merge rule.
- 2026-12-12T09:40Z: pass 3 (unattended, so its PR is left open for a merge). Sarcastic gained an enthusiasm meter
  that cracks the memo at 100%; maximalist brings a new system online at each level, including a net ticker
  (Rainbow PR 65). Renders still unreviewed: Kind Robots hosts are blocked from these sessions. Next: sappy and rude.
- 2026-12-12T09:55Z: pass 4. Sappy gained a dedication tag (name stays on the page, words can be copied) and a
  music box playing an original lullaby; rude now matches typed excuses to fitting roasts and shows each excuse
  falling out of the shredder in strips (Rainbow PR 66). Polish PRs now merge on a green run without asking.
  Next: kawaii and punk.
- 2026-12-12T12:35Z: pass 5. Kawaii's ULTRA form gained Star Tap Bedtime (tap a star over each of six friends to
  shoo the mosquito and tuck them in); punk's wall gained a coverage meter and a gig flyer payoff when full
  (Rainbow PR 67). Silas restated in the vibe thread that green PRs always merge. Next: minimalist and backrooms.
- 2026-12-12T15:35Z: pass 6. Minimalist gained one quiet reveal (a single line draws a canopy over the dot);
  backrooms gained six polite uncanny events while walking (Rainbow PR 68). Next: pigeon and telegraph.
- 2026-12-12T18:45Z: pass 7. Pigeon's reply now answers what the reader wrote before the facts; telegraph gained a
  three-word operator challenge (NET, SOS, AMI) with letter cards and a certificate (Rainbow PR 69). Next: cyberpunk and artistic.
- 2026-12-12T21:40Z: pass 8. Cyberpunk gained a real failure state (trace meter, third miss re-encrypts the shards);
  artistic's placard is now written from what was painted (Rainbow PR 70). Next: documentary and infomercial.
- 2026-12-13T00:40Z: pass 9. Documentary's evening deepens per sighting with optional synth crickets; infomercial gained a
  drag-the-dome TRY IT AT HOME stage (Rainbow PR 71). Next: corporate and zen.
