# Pitch: Abode request desk gets a tooltip
date: 2026-11-30
project-target: interface-vision
expansion-kind: front-door
delivery-status: shipped
status: archived

## Delivered change
/abode-desk had no header tooltip; it now says ask for a new Bespoke Abode piece, style or feature, and requests go straight to the roadmap.

## Evidence
PR: https://github.com/silasfelinus/kind_robots/pull/6218
Checks: https://github.com/silasfelinus/kind_robots/actions/runs/46397089662
Verified: CI (Contract Tests run 46397089662, all checks green on the PR head fdcd60f) and locally: verifyFrontDoorPolish.test.ts section 13 pins it. Live result pending the next deploy.
Art: not-required
Playable preview: https://kindrobots.org/abode-desk
Canonical roadmap: projects/interface-vision/roadmap.yaml task t-151
Merge: ab089d07a340450fcfd20513ab361b7ffc7d361c

## Review after the work
Approve = keep, approve with changes = revise, pass = request a scoped, CI-verified rollback. Rejections never directly delete production data.

## Backlog disposition (2026-12-27 PT)
Closed as a historical delivered improvement, not a new proposal. Referenced implementation PR merged to main (ab089d07a340450fcfd20513ab361b7ffc7d361c); original evidence retained. No duplicate implementation or rollback requested.
