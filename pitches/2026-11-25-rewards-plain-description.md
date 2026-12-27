# Pitch: Rewards drops the AI-worlds jargon
date: 2026-11-25
project-target: interface-vision
expansion-kind: front-door
delivery-status: shipped
status: archived

## Delivered change
The /rewards page described "prompts that twist the rules of our AI storytelling worlds"; it now says community-made items, powers and story twists that change a story.

## Evidence
PR: https://github.com/silasfelinus/kind_robots/pull/5811
Checks: https://github.com/silasfelinus/kind_robots/actions/runs/45580005566
Verified: CI (Contract Tests run 45580005566, all 12 checks green on the PR head) and locally: verifyFrontDoorPolish.test.ts section 8 pins it. Live result pending the next deploy.
Art: not-required
Merge: 7bf856576937e6fd62194bac3fe8bfad1e482c4c
Playable preview: https://kindrobots.org/rewards
Canonical roadmap: projects/interface-vision/roadmap.yaml task t-145

## Review after the work
Approve = keep, approve with changes = revise, pass = request a scoped, CI-verified rollback. Rejections never directly delete production data.

## Backlog disposition (2026-12-27 PT)
Closed as a historical delivered improvement, not a new proposal. Referenced implementation PR merged to main (7bf856576937e6fd62194bac3fe8bfad1e482c4c); original evidence retained. No duplicate implementation or rollback requested.
