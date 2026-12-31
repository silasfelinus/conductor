# break-a-leg — task history archive

Full `note:` prose for completed break-a-leg tasks, moved out of `roadmap.yaml` so the
Kind Robots projection payload (`scripts/sync_kind_robots_projection.py`, hard limit
4,000,000 bytes) stays well clear of its ceiling. See conductor/t-158.

Each note below is the **verbatim** original — nothing is summarized or trimmed. The
`roadmap.yaml` task keeps its own first sentence plus a pointer here. The HTML comment
markers delimit each note exactly; `archive_done_task_notes.py --verify-only` re-extracts
every note and checks it byte-for-byte against what the roadmap recorded.

## t-008 — Add original sound cues to the live movement demo

<!-- note:begin t-008 -->
Exact Holodeck head 9137edce293eebd8490f0bd55d7bf01f461e758a adds five original, short non-musical stunt sounds at real accepted jump, ground reversal, wall contact, kick-off, and crash-pad landing edges. Guarded user-gesture Web Audio startup, volume and mute. Built Chromium measured nonzero mixed output for gameplay, exercised all five cues, and verified no initial, preview, muted or volume-zero output plus recovery. 71 Hidden Worlds tests, client typecheck and production build passed. No rollout, physical Quest test, assets or spend.

Holodeck #563 final reviewed head 2706c4a2495427589225596aa1b598769b3a5f74 adds a crash-only landing tolerance fix and a real wall-bounce-to-pad 90 Hz regression, which emits jump, wall contact and crash cues exactly once. All 72 Hidden Worlds tests, client typecheck and production build passed; reran the full new actual Web Audio Chromium integration on this version. No deployment, physical device test, or paid/protected audio.

Holodeck #563 merged at 2ae15d429bc32c16bc0540f8fda4126700934549 after bootstrap-tests, client-build and GitGuardian all passed exact head 2706c4a2495427589225596aa1b598769b3a5f74. Original non-musical procedural jump, reversal, wall contact, kick-off and crash-pad cues with mute and volume; 72 local tests, typecheck/build, measured Web Audio in the built browser, desktop and mobile-touch movement, initial/preview/mute/zero-volume silence and recovery. 90 Hz crash landing tolerance and once-only cue verified. No physical Quest run or deployment.
<!-- note:end t-008 -->
