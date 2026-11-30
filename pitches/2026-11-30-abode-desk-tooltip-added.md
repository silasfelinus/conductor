# Pitch: Abode request desk gets a tooltip
date: 2026-11-30
project-target: interface-vision
expansion-kind: front-door
delivery-status: in-progress
status: awaiting-silas

## Delivered change
/abode-desk had no header tooltip; it now says ask for a new Bespoke Abode piece, style or feature, and requests go straight to the roadmap.

## Evidence
PR: https://github.com/silasfelinus/kind_robots/pull/6218
Checks: https://github.com/silasfelinus/kind_robots/actions/runs/46397089662
Verified: verifyFrontDoorPolish.test.ts section 13 pins it and passes locally with Prettier; PR checks rerunning on head fdcd60f.
Art: not-required
Playable preview: https://kindrobots.org/abode-desk
Canonical roadmap: projects/interface-vision/roadmap.yaml task t-151
Next step: Merge kind_robots#6218 once its checks are green (the scheduled session was not permitted to merge), then mark shipped with the merge SHA.

## Review after the work
Approve = keep, approve with changes = revise, pass = request a scoped, CI-verified rollback. Rejections never directly delete production data.
