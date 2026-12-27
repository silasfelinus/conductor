# Pitch: Art tooltip says the gallery is free to browse
date: 2026-11-29
project-target: interface-vision
expansion-kind: front-door
delivery-status: shipped
status: archived

## Delivered change
/art header tooltip read "Create new art or browse your gallery", hiding that browsing is free; it now says browse robot-made art free, or sign in to make your own.

## Evidence
PR: https://github.com/silasfelinus/kind_robots/pull/6150
Checks: https://github.com/silasfelinus/kind_robots/actions/runs/46249301296
Verified: CI (Contract Tests run 46249301296, all checks green on the PR head) and locally: verifyFrontDoorPolish.test.ts section 12 pins it. Live result pending the next deploy.
Art: not-required
Merge: 43614229531abe38397e660f487d4be0d42cf009
Playable preview: https://kindrobots.org/art
Canonical roadmap: projects/interface-vision/roadmap.yaml task t-144

## Review after the work
Approve = keep, approve with changes = revise, pass = request a scoped, CI-verified rollback. Rejections never directly delete production data.

## Backlog disposition (2026-12-27 PT)
Closed as a historical delivered improvement, not a new proposal. Referenced implementation PR merged to main (43614229531abe38397e660f487d4be0d42cf009); original evidence retained. No duplicate implementation or rollback requested.
