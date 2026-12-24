# kind-band — task history archive

Full `note:` prose for completed kind-band tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-009 — Nam Edition: mastered acted voice pack and complete narrative

<!-- note:begin t-009 -->
Holodeck commits no audio: it loads the pack from authorized storage by the same route t-008 uses. Audible judgement of the acting is a playtest observation, not a gate. See kind_robots#7788.
Delivered 2026-12-22 by kind_robots#7793 and holodeck#314: 111 lines, 143 takes, three Kokoro-82M (Apache 2.0) voices; manifest in kind_robots scripts/kind-band- voices/record.json. Files verified by checksum on the live site. Not done: nobody has listened yet, no headset or phone run, and the mix was not re-measured against the longer acts. To retake a line: edit direction.mjs, render, pack, copy voice-pack.ts to holodeck.
<!-- note:end t-009 -->

## t-010 — Nam Edition: Carnegie Hall, from backstage to the bare bulb

<!-- note:begin t-010 -->
Narrowed 2026-12-22 from all five sets: the others are t-014, t-015 and t-016, effects t-017 and pictures t-018. Meshes go through the ArtJob mesh lane (holodeck t-015 budgets), nothing generated is committed to Holodeck, and pieces with no usable mesh yet may be better code-built geometry with real materials. See kind_robots#7788.
Done 2026-12-22 PT: kind_robots#7794 (files and browser) and holodeck#312 (headset and tools/nam-set). How a set loads, for t-014 to t-017: holodeck tools/nam-set/README.md. Checked: every hall- file decodes and is bound in both runtimes; each of 33 files refused in turn falls back as intended; before and after pictures in both. Browser hall about 171k triangles and 104 draw calls; headset 145k and 25 meshes, finale 150k. NOT measured: 60 fps on a real phone and 72 fps on a Quest 2, so t-012 has to. Meshes are code-built in Blender, not from the ArtJob lane, which was stalling that day. The falling gold paper, the triangle's cloth and its case stay with t-017; the show has to call the hall's cues (t-013).
<!-- note:end t-010 -->

## t-013 — Nam Edition: prelude, interludes, epilogue and one cue timeline in the shared core

<!-- note:begin t-013 -->
The foundation for t-009's new lines, t-011's checkpoints and t-017's cuts. Touches show.ts, friend.ts, words.ts and night.ts; t-008 owns the sound and music files at the same time, so agree the landmark table with it and keep out of those files. Line words live in the script; copy, do not rewrite.
Done in kind_robots#7795 and holodeck#315: prelude, five interludes, bow and epilogue on one cue timeline (scenes.ts, show.ts, cues.ts, flashes.ts, talk.ts) hung on landmarks.ts. A simulated night runs 14:02, or 14:07 to 14:15 with the recorded voices. Hall cues (t-010) are called by show.hall. Not checked: a real phone, a headset, the pace by ear (t-012).
<!-- note:end t-013 -->

## t-019 — Nam Edition: real stakes, a noise meter, a glow that builds and six endings

<!-- note:begin t-019 -->
Overrides the first version of bible rule 3 (he cannot fail). Checkpoints, practice, volumes, achievements and saves stay with t-011, effect assets with t-017.
Delivered 2026-12-22 PT by kind_robots#7798 and holodeck#316, with bible section 6a in conductor#9271. Checked: rules tests for silent to perfect nights, both kinds of stop, all six endings and the flash limit; browser screens at three sizes; the microphone in headless Chromium with a made-up sound file (talking warns, silence does not, a refusal plays on); the headset code on a flat page. Not checked: anything by ear, a real room with speakers, a phone, a headset, how hard it feels. t-011 decides whether nam-not-a- sound and nam-row-f count when acts can stop.
<!-- note:end t-019 -->

## t-020 — Band Stage: the owner's real drums, keyboard and ukulele, lined up, played and scored

Owner direction 2026-12-23.

- **Layout (holodeck#317):** a mesh-pad kit with hi-hat, crash, ride, kick tower and pedals, all 88 keys and a concert ukulele, at real sizes. Each part moves by hand or by the centimetre; saved per account. Lining up touches the real instrument and moves the player: seven pads the first time, three after, two keys for the keyboard. Tracked hands are drawn once the controllers are down.
- **Real input and play along (holodeck#320):** TD-17 and MX88 notes over Web MIDI, on the headset's own browser where it allows or through `/gear.html` on a computer and the room service's `/band/live`. The song's own parts fall onto pads and keys, three levels, three speeds, the shared Kind Band scoring. The ukulele is listened to: strums and chords, by microphone or jack. This covers a first piece of t-120 (chord and onset detection for the ukulele); the tuner, the single-note instruments and the measured benchmarks there are still open.
- **Training beside Score (holodeck#325):** the part goes round until it is stopped, with no points, and says early, late or on the beat.
- **No cable needed, and drums that map themselves (holodeck#326):** Silas, 2026-12-23: "it should be identifying the rhythm correctly just on motion (hand or otherwise)", and could the headset look at the real kit and adjust by itself. Strokes are told from tracked hands and the sticks in them (`packages/band/motion.ts`), and Line up is now playing round the real kit: where the sticks land becomes the layout. The browser gives a page no camera pictures on his Quest 2, so the kit is found from the sticks and not by looking; Meta offers camera access on Quest 3 and 3S only. Feet are not tracked: without a cable the kick is shown and counts neither way. Simulated hands score 95 to 99% in time, and 20 of 20 simulated kits are mapped with the worst pad about 5 cm off; how well a Quest 2 follows fast real sticks is not known yet.
- **Drum rhythms to learn (holodeck#363):** Silas, 2026-12-23: "the drum songs to say when the foot beats happen, we just won't score them. But this should function as best as possible for training drum rhythms". The kick is a labelled bar, a thump and a light on its pad, and never counts. Twelve standard beats from a first beat to funk, played to the player first, a speed that builds up on the bar line, one thing to mend after each round, and a chart of two bars with a mark where each hit landed. Simulated players only.
- **Checked:** unit and room-service suites, CI browser smoke with a pretend kit and microphone, simulated players finishing every part on time and 120 ms late, synthesised strums in every key with room noise, off-screen pictures.
- **Not checked by a person:** any real instrument, controller and hand-tracking accuracy on real pads, delay and frame rate on Quest 2, whether the Quest browser offers MIDI.
- **Known limit:** the ride's real size and the exact places of the pads are read by eye; tracing the kit corrects the places, and size is on the Adjust board.

## t-018 — Nam Edition: title, posters, programme, newspapers and badges

<!-- note:begin t-018 -->
2026-12-22 PT: 74 drawn, 39 kept, reasons in projects/kind-band/art/NAM-ROUND-1.yaml. Title, posters, programme cover, six newspapers and the record sleeve are bound in the browser; the Holodeck boards read the same files (silasfelinus/holodeck#309). Left for t-011: public/kind-band/nam/badges/nam-*.webp, public/kind-band/nam/icons/*.webp and programme-spread.webp, which no screen shows yet. Checked by drawing the screens at four sizes, not in a browser, on a phone or in a headset.
<!-- note:end t-018 -->
