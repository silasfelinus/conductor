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
