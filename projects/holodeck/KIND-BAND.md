# Kind Band heroes: design brief (m14, t-125 to t-131)

Silas, 2026-12-21 PT (Kind Band channel). His topic for the project: a playable and programmable
collection of instruments, mix and match, able to play in a group, with training and a Guitar
Hero / Rock Band style points mode. Personal and family use for now.

His direction for the first slice, verbatim: "It Should also have a play front end where it can be
experienced 2d via the play link. So strongly desire that we have visuals that rival your expected
aaa console video game experience. Desired first playable slice for modes should include our demo:
triangle hero, which allows the user to 2d or vr play a triangle or cowbell (really love this idea,
so silly). Obviously need don't fear the reaper. Additions are Spoons Hero and Harmonica Hero.
Focus on single player for now,"

## What it is

One hero game core with two front ends:

- **Flat:** `/play/kind-band` on Kind Robots (three.js).
- **VR:** the Band Stage in Holodeck (Babylon.js), beside the instruments built in holodeck/t-111.

The instruments, live band, programming, song library and family band stay with their own tasks
(t-111, t-113 to t-124). This milestone owns the hero games and the flat front end. It does
not start a second beat engine, scoring engine or song store.

## Shared core

`packages/hero/` in Holodeck is the source; Kind Robots carries the same files in
`utils/kindBand/hero/`. No renderer imports. It holds the scoring engine (the sax and accordion
trainers use it too), instrument definitions, charts, original and public-domain songs as note
data, the Web Audio synthesiser and the beat finder for a player's own recording. A new instrument
is one definition: lanes, strike sounds, controls and how charts map to it.

## Tone

The joke is total sincerity. The triangle is treated as the greatest instrument ever made, by a
house that sold out for it. Nobody winks. Cowbell gets the same reverence with more sweat, and spoons
are played by a chef who left the kitchen for this.

Nam Edition (2026-12-21) laughs with Herman, never at the war. Owner's rules: "no murder", "respectfully
explore one persons journey", "Zero human models. Only village, foliage, etc.", and the obvious
public-domain thunder. The comedy is a man who has to ting and a friend who needs him not to.
Its full production plan is the [production bible](../kind-band/NAM-EDITION-BIBLE.md) and [script](../kind-band/NAM-EDITION-SCRIPT.md)
(kind-band milestone m9).

## Look

A gilded opera house taken over by an arena rock crew: velvet, brass, haze, moving beams, a
monumental hanging triangle, a glossy black note runway, a full house that loses its mind. One
fixed camera with small reactions to the music; it never chases (his pinball feedback,
2026-10-10). Honest PBR materials, bloom held for real light sources, 60 fps on a mid phone with a
lower tier.

## Music and rights

- Shipped songs are original or public-domain compositions, arranged here and synthesised in the
  browser. No audio files are committed.
- "(Don't Fear) The Reaper" is under copyright. No audio, lyrics, transcription or soundalike goes
  in a repository or on the site. The player opens their own copy; the beat is found on their
  device and the file never leaves it.

## Art to queue when he says so

Painted opera-house backdrop, song cover art, instrument portraits, achievement badges, and a new
link preview and home picture that show the spoons beside the triangle. The slice
runs without them.
