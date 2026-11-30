# Pitch: Academy tooltip says what it teaches
date: 2026-11-30
project-target: interface-vision
expansion-kind: front-door
delivery-status: in-progress
status: awaiting-silas

## Delivered change
/academy header tooltip joked "The masters would approve. Probably."; it now says art-history lessons from Egyptian tombs to the 1920s, then remix your own image in any style.

## Evidence
PR: https://github.com/silasfelinus/kind_robots/pull/6218
Checks: https://github.com/silasfelinus/kind_robots/actions/runs/46397089662
Verified: verifyFrontDoorPolish.test.ts section 13 pins it and passes locally with Prettier; PR checks rerunning on head fdcd60f.
Art: not-required
Playable preview: https://kindrobots.org/academy
Canonical roadmap: projects/interface-vision/roadmap.yaml task t-105
Next step: Merge kind_robots#6218 once its checks are green (the scheduled session was not permitted to merge), then mark shipped with the merge SHA.

## Review after the work
Approve = keep, approve with changes = revise, pass = request a scoped, CI-verified rollback. Rejections never directly delete production data.
