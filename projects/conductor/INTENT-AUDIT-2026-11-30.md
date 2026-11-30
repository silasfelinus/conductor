# Portfolio Intent Audit — 2026-11-30 PT

A scheduled Conductor agent ran this review one day before the 12-01 deadline, after `select_role.py` assigned `roadmap-intent-auditor` (upcoming). It used no paid model API and did no device testing.

Sources read:
- `OVERSIGHT-AGENT.md` and the 2026-11-28 audit.
- `projects/priority.yaml`, `project-overrides.yaml` and the Save the Plumber and Rainbow roadmaps.
- Commits on main since 11-28 00:00 PT, `audit_roadmaps.py`, `check_pr_merged_drift.py`, `check_roadmap_note_size.py`, `archive_done_task_notes.py --all` and `session_sweep.py --max-lines 3`.
- Open Conductor PRs (only #8235, which an active worker owns and whose CI was still running).

## Verified

- **Rainbow graduated as Silas directed.** On 11-28 PT Silas said in session: "get us to the end of our roadmap tasks so we can close rainbow ... and be ready for human playtests". Rainbow is now `playtest` in `project-overrides.yaml`. `priority.yaml` moved it into the playtest band, and `READINESS-DOSSIER-2026-11-28.md` backs the move.
- **Both carried Rainbow fixes are resolved.** t-044 and t-013 are now `done`, so Needs-action items 1 and 2 from 11-28 are closed.
- **Save the Plumber is the only project left in the 2026-10-21 focus tier, and its roadmap matches the latest direction.** The goal and `notes_from_silas` still describe the 10-22 Gen-2 benchmark: SMB3/SMW-class worlds, persistent maps and saves, and animation. #8195 (11-28) split the remaining Gen-2 campaign into course-sized tasks (t-031..t-095). That makes the work easier to pick up without changing scope.
- **Save the Plumber work is moving through the new split.** Stages 2-1, 2-2, 2-3, 3-c and 4-c were claimed, reviewed or reconciled between 11-29 and 11-30. A calm-motion slice for t-012 merged (kind_robots#6190).
- **No priority or CONTROL edit has landed since 11-28.** The deterministic audit reports 0 errors across 100 roadmaps.

## Corrected

Nothing. `archive_done_task_notes.py --all` archived 0 bytes because every `done` note is already archived. There was no bookkeeping drift that was clear enough to fix.

## Still questionable

1. **Projection headroom is shrinking.** The payload is 84.0% (3,358,896 of 4,000,000 bytes), up from 80.0% on 11-28. Roadmap text grows by roughly 40–50 KB a day net, and archiving done notes no longer helps. The growth is now in the notes of live `ready` and `review` tasks; the largest are Save the Plumber t-021 (18.5 KB), Every Villain Tactics t-009 (14.8 KB) and Comet City t-031 (13.4 KB). At this rate the 4 MB limit arrives around mid-December. The fix needs its own Conductor task, and either approach works:
   - extend the archiver to move older note paragraphs of live tasks into `HISTORY.md` and leave a pointer (the t-104 pattern), or
   - stop sending note bodies in the projection.
2. **Tasks stay in `review` after their slices merge (carried).** `check_pr_merged_drift.py` flags kr-arcade t-164 and Save the Plumber t-027. Both are multi-slice umbrella tasks that were updated in the last two days. They are correctly unfinished, but they sit in `review` between slices instead of `ready`. Five more candidates could not be checked because the PortOS repo returned 403 to the repo-scoped lookup.
3. **The CONTROL line "Priority order this week" is stale (carried).** That is Silas's call and does not affect task selection.

## Next review

2026-12-03 PT (three days).
