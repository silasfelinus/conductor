# Portfolio Intent Audit — 2026-12-04 PT

A scheduled Conductor agent ran this review one day before the 12-05 deadline, after `select_role.py` reported `semantic_intent_review_due` (last report 12-02). It used no paid model API and did no device testing.

Sources read:
- `OVERSIGHT-AGENT.md`, the 12-02 audit and the generated evidence packet (`run_semantic_intent_review.py --force`, 30,000 chars).
- `CONTROL.md` (the Space Couch, Deepheart and Superfamous blocks), `project-overrides.yaml` and `projects/priority.yaml`.
- The roadmaps for save-the-plumber, kr-arcade, memory-dungeon, superfamous, game-of-captains, deepheart, playbook-kit, kind-oracle and the four lead projects' status.
- The 28 commits since 12-02 that touch direction files, including #8400, #8431, #8433, #8434 and #8436.
- `audit_roadmaps.py` (102 roadmaps, 0 errors), open Kind Robots PRs and their latest-head checks.

## Verified

- **Six projects are `active`:** save-the-plumber, kr-arcade, memory-dungeon, superfamous, game-of-captains (Space Couch) and deepheart. Since 12-02, villain-tactics was retired in favor of superfamous (#8400), rebel-button and playbook-kit were closed as `finished` on Silas's 12-04 instructions, and Space Couch and Deepheart reopened at normal priority for the owner-directed multiplayer expansion (#8436). Each change carries a dated owner quote in `project-overrides.yaml` or CONTROL, and none conflicts with a newer decision.
- **Playbook Kit's 11 ready tasks are intentional history.** The override says "its leftover adoption tasks stay as history, not pickup work", and `select_role.py` does not offer them. The audit reports them only as info.
- **The four lead projects are as recorded:** kind-pinball `finished` (35/35 done), zuzu-lair and zuzu-showdown `paused`, kr-arcade `active`. Their high positions in `priority.yaml` don't affect selection, because active projects are worked first.
- **Superfamous's goal matches the latest direction.** Its goal names the 20-minute sealed-bid game with CPU and async play. CONTROL carries the 12-03 owner quotes on character redesigns and the match table, and #8433 aligned the roadmap with the agent-owned playtest build.
- **Deepheart reuses the Space Couch foundation instead of building its own.** Deepheart t-020 and t-025 tell the worker to adopt game-of-captains t-050's interface and t-053's online service, not build a second one. Roadmaps can't express cross-project dependencies, so the note is what enforces this.
- **kind-oracle t-006 is a genuine block, not drift.** It waits on Silas approving a design in the Tarot studio.

## Corrected

- **12 Space Couch and Deepheart tasks were `blocked` but only waiting on dependencies.** #8436 and #8431 used `blocked` for game-of-captains t-049 and t-053–t-057 and deepheart t-022–t-027. `resolve_deps.py` only promotes `waiting` tasks, so these would never have become ready on their own. game-of-captains t-050 merged at 01:17 UTC (KR #6544), but t-053, the shared online match service and the critical path for both projects, stayed blocked. This PR sets all 12 to `waiting`, and `resolve_deps.py` then promoted t-053 to `ready`.
- **kr-arcade t-103 stayed in `review` after its PR merged.** KR #6532 merged at 6a529d67 (17 success, 1 skipped on head 66e4fae2). The note's own remaining items (roundabout and carousel, full pantry effects, uninterrupted clear) make the merge partial, so the task is back to `ready` with the receipt.
- **superfamous t-034 sat in `review` for 14 hours with nothing to review.** Its art-contract repair merged as conductor#8426 and all 16 event plates are rendered, but no curation or binding PR exists. The task is back to `ready` with the remaining steps listed.

## Still questionable

1. **KR #6551 (superfamous t-027) is red.** Component reachability fails on `components/superfamous/superfamous-city-board.vue`, which nothing mounts yet; the PR says it is "not yet mounted in Versus". The fix is to mount it or explicitly re-record the reachability baseline. The PR is in flight (last commit 01:02 UTC), so its worker is left to repair it.
2. **KR #6543 (kr-arcade t-120) is red** on the cabinet Chromium suite (Grand Delivery finale). A reviewer claimed the repair at 01:15 UTC.
3. **Four conductor branches are stranded but hold no unique work:** `claude/focused-johnson-fdkorm`, `claude/loving-gates-vaku64`, `claude/slime-city-redesign-art-autosubmit` and `worker/save-the-plumber-t033-boneyard-art-84f2b`. Each PR (#8356, #8413, #8385, #8411) was closed, and the content is already on main. #8385's single line would have duplicated an existing `auto_submit: true`. This session may push only to its own branch, so `branch-janitor.yml` can delete them.
4. **The Save the Plumber roadmap is still over the 150 KB per-file warning** (carried). Nothing is broken.
5. **The CONTROL line "Priority order this week" is stale** (carried). That is Silas's call and does not affect selection.

## Next review

2026-12-07 PT (three days).
