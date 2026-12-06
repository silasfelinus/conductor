# Art and audio delivery inventory

## Original requests

Round one (Conductor #8478) is merged. On 2026-12-05 PT the ledgers recorded
160 card-face ArtJobs and 21 ending/interface ArtJobs; nine card renders
were DONE, with 172 other ArtJobs PENDING. This is a historical receipt,
not a live delivery count. Do not duplicate these jobs.

Round two adds 15 encounter plates keyed exactly to authored campaign
encounter IDs, six provisional narrative character portraits, twelve
achievement medallions and a distinct project portrait. The twelve badge
IDs are proposed art keys for t-018, not an assertion that achievements
are already awarded. The project portrait is for the workspace card;
derive its 512x768 variant from the original. Derive the workspace
256x256 icon from round one's icon, and 1280x720 hero/highlight from the
splash; record original ArtImage IDs for each derived variant. Do not
overwrite Chessweeper assets.

Use the three original Chessweeper board/piece/world sets recorded in
REUSE-AUDIT.md. Check actual atlas alignment, dark/light contrast and
asset delivery during t-020. Rarity frames and text labels should be
rendered as accessible interface styles, with the same individual
portrait for each owned copy. The newly authored art ledger is a request
source, not proof of rendering or attachment.

## Audio: original scores already in the repository

The existing Kind Robots public/chessweeper/music/manifest.json records
six original deterministic compositions, generated from the hand-authored
arrangements in utils/chessweeper/renderOriginalScores.mjs. All six WAV
files were confirmed present in the repository on 2026-12-05 PT.

| Theme | Stage loop | Finale loop | BPM |
| --- | --- | --- | --- |
| Sugarbomb Kingdom | /chessweeper/music/sugar-stage.wav | /chessweeper/music/sugar-finale.wav | 126 |
| Ashen Checkmate | /chessweeper/music/ashen-stage.wav | /chessweeper/music/ashen-finale.wav | 76 |
| Jackpot Apocalypse | /chessweeper/music/jackpot-stage.wav | /chessweeper/music/jackpot-finale.wav | 134 |

Reuse these original compositions read-only. No external audio license or
paid generation is needed. The files are looping mono 22050 Hz, 16-bit PCM.
Use a game-specific audio controller, not Chessweeper's DOM/window event
bindings. Reuse the documented synthesized cues as appropriate: move,
capture, victory, defeat, achievement; add short original synthesized
tones for card select, play, discard, effect expiry, check, invalid move,
pack opening and turn handoff. Cue playback follows committed state rather
than rejected previews. Settings include independent music/effect volumes,
mute, user-gesture activation, pause on hidden tab and disposal on leaving
the game. No audio starts before user interaction.

Runtime audio integration, actual media-path delivery, image/atlas review,
game settings and full device validation belong to t-020/t-017/t-021.
No deployment or publication is requested.
