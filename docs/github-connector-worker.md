# GitHub Connector Worker Protocol

This runbook is for Worker sessions that have the connected GitHub tools but do not have a local checkout, shell, `gh`, or Python runtime.

The absence of local execution is not a reason to skip Conductor bookkeeping. The connector can safely read long files in pages, perform compare-and-swap file updates with blob SHAs, create branches and commits, inspect Actions, and merge pull requests.

## Source-of-truth contract

Read [`SOURCE_OF_TRUTH.md`](../SOURCE_OF_TRUTH.md) before changing project data across Conductor and Kind Robots.

- Conductor owns lifecycle, priority, roadmaps, tasks, milestones, claims, human gates, pitches, and coordination history.
- Kind Robots owns Project presentation fields, UI placement, artwork, user state, and runtime/application data.
- Kind Robots reads coordination from a commit-stamped database projection. Never patch projected task state directly.
- Kind Robots human actions are commands into Conductor. Verify the task event or pitch write, then verify the committed Conductor result, then verify the projection sync.
- Do not add new `liveUrl`, `channelKey`, `tabKey`, or `repoUrl` presentation values to `project-overrides.yaml`. Existing values are temporary bootstrap fallbacks only.

When diagnosing disagreement, use the source commit SHA carried by the projection. Repair the event or projection pipeline instead of making matching edits in both repositories.

## Read long files without truncation

A default `fetch_file` response may be abbreviated for display. That does not mean the file is unavailable.

1. Fetch the file repeatedly with explicit `start_line` and `end_line` ranges.
2. Continue until the final returned range is shorter than the requested page.
3. Concatenate the returned file content exactly in line order.
4. Keep the blob SHA returned by GitHub.
5. Never write a replacement assembled from an abbreviated response.

When updating an existing file, pass the exact current blob SHA to `update_file`. A SHA conflict means the file moved: re-fetch current state and reconsider the mutation. Never force or overwrite newer content.

## Claims are session-aware task events

A claim must reserve the task immediately and identify the exact session. `task-events` claim operations are session-aware: a `claim` event **requires** a non-empty, collision-resistant `session`, and the processor preserves the same atomic `ALREADY_CLAIMED` invariant as `scripts/claim_task.py`.

For a connector-native claim, create a small unique event file directly on Conductor `main`:

```yaml
version: 1
project: ai-art-academy
task: t-010
operation: claim
owner: worker
session: 2026-07-25T100000Z-ai-art-academy-t-010-a1b2
updated: '2026-07-25T10:00:00Z'
```

On a successful claim the processor sets `status: claimed`, `owner`, `claimed_by: <session>`, `claimed_at`, and `updated`. Two concurrent claims are resolved deterministically:

- A repeat claim from the **same** `owner` **and** `session` is a true no-op (idempotent replay), so retrying is safe.
- A claim from a **different** session against an already-claimed task loses the race: the processor consumes the losing event as `ALREADY_CLAIMED` with **zero** roadmap mutation, rather than leaving it as a poison event. Re-fetch the roadmap; if it does not name your session, rotate to the next `ready` task.

After creating a claim event, follow the "After creating an event" checklist below (inspect the Actions run, re-fetch, and verify the task names your session) before starting implementation.

### Direct compare-and-swap alternative

If you prefer not to wait for the task-event processor, you can still claim with a direct compare-and-swap roadmap update:

1. Page-fetch the complete current `projects/<project>/roadmap.yaml` from `main`.
2. Confirm the task is still eligible under `AGENTS.md`, including stale-claim rules.
3. Change only the selected task fields:
   - `status: claimed`
   - `owner: worker`
   - `claimed_by: <collision-resistant session id>`
   - `claimed_at: <ISO timestamp>`
   - `updated: <same ISO timestamp>`
4. Preserve unrelated bytes and YAML block formatting.
5. Update `main` with the roadmap blob SHA.
6. Treat a SHA conflict or changed task state as `ALREADY_CLAIMED`.
7. Re-fetch and verify that the task names this session before implementing.

This is the connector equivalent of `scripts/claim_task.py`: the safety property is the fresh eligibility check plus compare-and-swap write, not the presence of a local Python process.

## Later task transitions use `task-events`

For `review`, `done`, `ready`, `rearm`, `needs-human`, or `blocked`, create a small unique YAML file directly on Conductor `main`:

`rearm` and `ready` are NOT interchangeable: the processor rejects `rearm` with a hard
error (`rearm requires recurring: true`) unless the target task's roadmap entry has
`recurring: true` (e.g. a `dream-cycle`/`autonomous: true` project's standing sweep).
For any other task returning to `ready` after partial work — the normal case for a
one-off software/content/proposal task that isn't finished yet — use `operation: ready`
instead; it sets `status: ready`, clears `owner`, and appends your `note`, without the
recurring check. Filing `rearm` against a non-recurring task leaves the event stuck
failing in `task-events/` every processor run until someone notices and fixes it by
hand (interface-vision/t-065, 2026-08-03).

```yaml
version: 1
project: ai-art-academy
task: t-010
operation: rearm
updated: '2026-07-25T10:00:00Z'
note: >-
  Merged the scoped front-end accessibility pass and verified the resulting main branch.
```

Use a collision-resistant path such as:

```text
task-events/2026-07-25T100000Z-ai-art-academy-t-010-rearm-a1b2.yaml
```

Rules:

- Quote free-form scalar text or use a YAML block scalar. An unquoted `: ` can make the event invalid.
- Include `soft_gate`, `owner`, `note`, or `learning` only when applicable.
- On `needs-human`, include `gate_reason` (one of the [human-gates](agents/human-gates.md) categories, e.g. `irreversible`, `publish`, `creative-approval`) so `check_gate_legitimacy.py` does not flag the gate `NO_GATE_BASIS`. It is rejected on other operations.
- An event may include `approved_by_human: true` or `approved_by_human: false` on any
  operation to record Silas's decision on a `gate_human: true` task — the connector-only
  equivalent of `scripts/set_task_field.py <project> <task-id> approved_by_human true`.
  Only set this when Silas has explicitly cleared (or rejected) the gate in the *current*
  session per CONTROL.md's "Human gate clearance rule" — never on your own initiative.
- Optionally include your `session` on `review`/`done`/etc. events. When present, the processor verifies it matches the task's live `claimed_by` and consumes the event as `ALREADY_CLAIMED` (no mutation) if a different session now owns the task — so a session that lost the claim cannot later close the winner's task. Omitting `session` keeps the legacy sessionless behavior.
- Do not use `force: true` without explicit approval for that override.
- Do not assume creation means application.

The `Process task events` workflow reads the full roadmap in its checkout, applies a targeted text patch, validates the result, resolves dependencies, commits to `main`, and removes consumed events. The workflow is serialized and retries one clean non-fast-forward race without force-pushing.

After creating an event:

1. Inspect the associated Actions run.
2. Re-fetch the roadmap and verify the expected task state.
3. If the workflow fails, inspect job logs.
4. Repair or delete only the current session's malformed or stale event using its current blob SHA.
5. Never leave a poison event blocking the shared queue.
6. When the change affects Kind Robots, inspect the `Sync Kind Robots projection` workflow and verify the projected source commit SHA.

## TALKBACK and learning closeout

Append only actionable unresolved critique, challenges, escalation or material patterns to TALKBACK, by page-fetching the complete current file and preserving all existing entries with the exact blob SHA. A routine successful close needs its PR/receipt and learning outcome, not another TALKBACK entry. Never use completed-task feedback as a source of future work; see [completion lifecycle](agents/completion-lifecycle.md).

Prefer the task event's `learning` payload for `done` and `blocked` outcomes so the processor appends `LEARNING.yaml` safely.

## Pull requests and merge

Implementation work still follows the normal flow:

1. Create `worker/<project>-<task-id>-<session>` from the post-claim `main` commit.
2. Implement a focused change in the correct repository.
3. Queue and verify `review` before opening the implementation PR.
4. Inspect the complete diff and latest-head CI; subscribe to completed PR activity if
   supported. Queued checks or a GitHub `mergeable` flag are not green.
5. After `review` is verified and a PR is open, the task is handed off. While CI
   runs, atomically claim and implement another **independent** `ready` task; never
   hold two actively claimed tasks or edit another worker's claim. See
   [continuous production pipeline](agents/continuous-production-pipeline.md).
6. On completed CI, fix failures on the original branch or merge only reversible,
   scoped, fully green, non-gated work using its expected head SHA.
7. After merge, queue and verify `done` only for completed scope; otherwise
   `ready` for partial nonrecurring tasks, or `rearm` for truly recurring work.
8. Confirm Conductor projection sync where required.
9. Confirm no stale claim, event, review PR, or orphan branch remains.

### Formatting without a local runner

Prettier fix-up rounds are the most common reason a first PR goes red: in
kind_robots, 43% of merged PRs from 2026-09-15 to 11-14 carried Prettier
fix-up commits, and ten needed ten or more. To get it right first time:

- Write Prettier-shaped code: wrap at 80 columns the way Prettier does (about
  40% of past fixes), trailing commas in every multi-line array/object/argument
  list (about 30%), single quotes unless the string contains `'` (then double
  quotes, never `\'`), no semicolons. Those cover roughly three quarters of all
  past fix-up hunks.
- Push every file of a change in **one** `push_files` commit, not one commit per
  file. Each commit queues the whole PR check suite again.
- In kind_robots, a red `Changed-file Prettier` check on a same-repository PR is
  repaired by its `Push Prettier autofix` job, which commits the exact patch and
  re-dispatches the checks. The same patch carries the mechanical ESLint
  ratchet fixes (Vue attribute order, import placement and duplicates,
  `prefer-const`, unused imports); other new ESLint problems appear as
  annotations on that check and still need a hand fix. **Do not hand-apply the printed patch.** Wait for
  the `style: autoformat changed files (Prettier)` commit, then re-read any file
  before editing it again (its blob SHA changed). Apply the printed patch
  yourself only for `.github/workflows/` files, and then apply the whole patch in
  one commit.

## Invalid stopping reasons

These are not valid reasons to perform no work:

- the default file response was truncated;
- no local shell or Python runtime was available;
- the roadmap was too long for one display response;
- the task transition required changing a large roadmap;
- a tiny event file had not yet been verified.

Use paginated reads, exact-SHA writes, the task-event processor, Actions evidence, and the projection workflow instead.
