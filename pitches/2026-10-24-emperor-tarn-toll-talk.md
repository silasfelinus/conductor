# Pitch: Emperor of Dust: Tarn second talk, The Toll Nobody Wrote Down
date: 2026-10-24
project-target: emperor-of-dust
expansion-kind: encounter
delivery-status: shipped
status: archived

## Delivered change
Adds hidden-wanderer talk tarn-2 with two costly choices, each leaving its own flag and a remembered epilogue variant.

## Evidence
PR: https://github.com/silasfelinus/kind_robots/pull/4114
Checks: https://github.com/silasfelinus/kind_robots/actions/runs/40079534871
Verified: All 19 check runs on the final head passed incl. Contract shards 1-4, Seeded dispatch contract, TypeScript and Changed-file Prettier; secret-talks test extended to play the tarn-1, tarn-2, epilogue chain. Merged is not deployed.
Art: not-required
Merge: 28822875a9ff7ee4633624841ef25b35699387bd

## Review after the work
Approve = keep, approve with changes = revise, pass = request a scoped, CI-verified rollback. Rejections never directly delete production data.

## Backlog disposition (2026-12-27 PT)
Closed as a historical delivered improvement, not a new proposal. Referenced implementation PR merged to main (28822875a9ff7ee4633624841ef25b35699387bd); original evidence retained. No duplicate implementation or rollback requested.
