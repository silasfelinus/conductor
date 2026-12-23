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
