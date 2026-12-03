# Portfolio Intent Audit — 2026-12-02 PT

A scheduled Conductor agent ran this review on the due date, after `select_role.py` reported `semantic_intent_review_due` (last report 11-30). It used no paid model API and did no device testing.

Sources read:
- `OVERSIGHT-AGENT.md` and the 2026-11-30 audit.
- `CONTROL.md` (the global block and the Villain Tactics block), `project-overrides.yaml` and `projects/priority.yaml`.
- The Villain Tactics, Slime City and Save the Plumber roadmaps.
- Every commit on main since 11-30 00:00 PT (55, two of them touching direction files: #8374 and #8376).
- `audit_roadmaps.py`, `check_pr_merged_drift.py`, `check_roadmap_note_size.py`, `select_role.py` and `ops/art-queue-health.yaml`.

## Verified

- **Six projects are `active`:** save-the-plumber, kr-arcade, memory-dungeon, playbook-kit, rebel-button and villain-tactics. The other lifecycle counts are finished 28, playtest 18, paused 17, retired 17 and continuous 15. No lifecycle or priority edit since 11-30 conflicts with a newer human decision.
- **Silas's 12-03 PT Villain Tactics direction landed in every place agents read (#8374).** He said it is "a bidding game", wants style A ("ADimensional painter"), and wants evolved cards to be "the same card with better or different stats, same art". That wording is verbatim in CONTROL, `notes_from_silas` and `DESIGN-BRIEF.md`. t-080's art budget now says "one painting per card design (not per level)", so the earlier three-paintings-per-card scope (1,440 stage slots) no longer drives art spend. The goal line still says "three-evolution", which stays accurate because evolution remains, now as a stat change.
- **Silas's 12-03 PT correction on master issues is applied (#8376).** The rule from #8372 that reopened the issue of every project with open tasks was reverted. Only Slime City carries `keep_master_issue_open`, scoped to t-084, t-086, t-090 and t-092, all four still `ready`.
- **The deterministic audit is clean:** 101 roadmaps, 0 errors.
- **The review-state candidates are live work, not drift.** kr-arcade t-125 has open kind_robots#6434. Save the Plumber t-021 and t-025 were reconciled within the last hour after slice merges (#6425 and others), with the remaining World 1 courses named in the notes.

## Corrected

- **Projection headroom (the carried item 1 from 11-30, conductor/t-222).** The payload had reached 87.6% (3,502,804 of 4,000,000 bytes) and was growing about 45 KB a day, so it was on course to stop the Kind Robots board sync within about ten days. conductor#8377 makes the projection send only the roadmap fields Kind Robots parses and caps notes on non-gated tasks at 1,000 characters. That brings the payload to 2,620,657 bytes (65.5%). I checked it with Kind Robots' own `parseRoadmapYaml` on all 101 roadmaps: nothing it reads changes except the 181 trimmed notes.
- **The art-queue failure flag is stale and needs no action.** The Slime City `frame-noun` rejection was reworded in #8375 after the last health snapshot, and all four cells now have job ids. The next Auto Art run drops the entry.

## Still questionable

1. **The Save the Plumber roadmap file is 187,661 bytes,** over the 150 KB per-file warning. The projection now caps its long notes, so this no longer threatens the sync, but the in-repo notes on t-021 and t-025 keep growing with every slice receipt. When those umbrellas next close a slice, older receipts can move to `HISTORY.md` using the t-104 pattern. No task is filed because nothing is broken.
2. **The PortOS repo still returns 403 to `check_pr_merged_drift.py`** (carried). Four candidates could not be checked automatically. I checked them by hand above.
3. **kind_robots branch `claude/youthful-faraday-srjl2d` is stranded.** Its PR #6318 was closed as superseded by #6321 on 12-01. This session's credentials could not delete the ref, so `branch-janitor.yml` with `force_delete_branches` can remove it.
4. **The CONTROL line "Priority order this week" is stale** (carried). That is Silas's call and does not affect task selection.

## Next review

2026-12-05 PT (three days).
