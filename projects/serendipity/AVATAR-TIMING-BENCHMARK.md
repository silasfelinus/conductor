# Avatar timing baseline (t-052)

Offline receipt analysis only. This does not install models, use the GPU,
generate speech or claim that a host can sustain interactive animation.

Run `python ops/home-server/avatar_timing_benchmark.py <receipt.json>`.
Record separate receipts for each engine/quality tier on Ferngrotto, using
the same synthetic dialogue and approved original motion assets. A receipt
contains `source` (synthetic or host) and `turns` (5 cold and 20 warm
minimum). Each turn has a unique id, mode, firstAudioMs (audible output
relative to turn start), peakVramMiB, and frames. Each frame records
shownMs (relative to the same monotonic turn clock), audioPositionMs
(actual playback position), and mouthPositionMs (the audio timeline
position represented by the displayed mouth). Measure the synchronized
frame sequence after audio starts; do not substitute request dispatch,
decode completion or planned frame timestamps for actual presentation.
Record every presented frame over a representative uninterrupted turn.

Metrics are separated by cold/warm mode: median and nearest-rank p95
first audio and first synchronized frame, worst per-turn sustained average
fps, minimum capture duration, maximum inter-frame gap, worst per-turn p95
inter-frame gap, pooled median and p95 absolute skew, and peak VRAM.
Timing target: both p95 latencies below 3000 ms, minimum 24 fps, at least
1000 ms of measured frame presentation in every turn, no gap over 100 ms,
median skew <=100 ms, p95 <=200 ms. The capture duration and gap limits
are conservative baseline safeguards, not hardware performance claims. A synthetic pass cannot count as host evidence. A host label
is supplied by the collector, not authenticated by this analyzer; verify
the provenance independently. Timing success alone never commissions
a runtime. Identity/quality review, independent dropped-frame accounting,
interruption recovery, GPU lease release, license and coexistence with
speech/text must still be verified on the actual host.

Test without a GPU:
`python -m unittest discover -s ops/home-server -p test_avatar_timing_benchmark.py`.

## Collecting a host receipt from the Serendipity stage

Kind Robots #7688 drives the companion stage from the voice that actually
plays: Kokoro call audio is turned into viseme timing from its samples and
followed on the Web Audio clock; device voices follow word boundary events
and are only an estimate. Admins see "Lip-sync timing (admin)" under the
Serendipity settings. Each spoken turn's first sentence is recorded. After at
least 5 cold turns (first reply after the voice loads; reload the page for each
one) and 20 warm turns, press Copy receipt on the Kokoro row, save it as
`receipt.json`, and run the analyzer below. Device-voice receipts are marked
`synthetic` and never count as host evidence. The browser cannot read GPU
memory, so `peakVramMiB` is 0 with `peakVramMeasured: false`; read VRAM from
`nvidia-smi` during the same run. Skew includes one rendered frame of display
delay but not compositor or monitor delay.

```powershell
cd D:\code\conductor
git pull
python ops\home-server\avatar_timing_benchmark.py $env:USERPROFILE\Downloads\receipt.json
```

## Installed engine inventory

`ops/home-server/lipsync_engine_inventory.py` lists custom nodes and model
files whose names match MuseTalk, LivePortrait, Wav2Lip, SadTalker,
EchoMimic, Hallo, LatentSync, FantasyTalking, Sonic, WAN or VACE, with sizes
and the first line of any license file. It reads names only, never opens
weights, never starts ComfyUI or the GPU and installs nothing.

```powershell
cd D:\code\conductor
git pull
python ops\home-server\lipsync_engine_inventory.py D:\comfy\comfy-fast --models \\192.168.7.172\pc\ai\models
```

Test without a host:
`python -m unittest discover -s ops/home-server -p test_lipsync_engine_inventory.py`.
