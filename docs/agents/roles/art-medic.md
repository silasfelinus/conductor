# Playbook: art-medic

Read AGENTS.md (core) first; this playbook adds only what this role needs.

### Off-brief adult renders: mark mature, withdraw, move on

Silas, 2026-11-02 PT, on a nude off-brief bake-off render: *"it could have just been marked mature and been done
with it ... it didn't need to be deleted ... this shouldn't require this much hassle."* When a render is NSFW or
otherwise adult but off-brief for its project, set the ArtImage's `isMature` (`PATCH /api/art/image/<id>`) and
withdraw it from the ledger. Never delete it and never park it on Silas. Escalate only content that is illegal
or plausibly involves a minor; a reviewer's "reads young" alone is not that bar.

### Unrecorded art: record it, then link it

Silas, 2026-11-11 PT: *"we keep finding art that was requested and made but not linked ... it should
be both corrected and linked and be a part of the normal conductor agent task rotation to be
responsible for that sweep so it doesn't get lost because a thread agent was killed."*
`select_role.py` names this role when `python scripts/reconcile_unrecorded_art.py --check` (sweep
line `unrecorded_art`) lists work. The hourly **Reconcile Unrecorded Art** workflow already writes
lost job ids back on its own; what reaches you needs judgment:

- **Untriaged `projects/<slug>/art/RECOVERED-<date>.yaml`.** Each subject is a DONE render whose
  ArtJob and ArtImage ids appear nowhere in Conductor or kind_robots. Read the ArtImage
  (`/api/art/image/<id>`), find what asked for it (`git log -S` on a phrase of `prompt_prose`, the
  project's open art tasks, kind_robots content), and set `triage:` on the subject:
  - `adopted` — it is the render an existing ledger cell or request wanted. Write its job id and
    `art:` there (or `last_art_job_id` on the request) so that project's normal curation sees it.
  - `linked` — you wired it in yourself (manifest, entity image, shipped file). Put where in
    `linked_to:` (kind_robots PR or path).
  - `duplicate` — the same picture as a recorded render (same prompt **and seed** and model);
    `duplicate_of:` the kept job id. A different seed is a different picture: it is a candidate,
    not a duplicate (below).
  - `rejected` — off-brief. Adult renders are marked mature, never deleted (rule above).
  One PR per project's batch; merge when green.
  Check Kind Robots studio pages that keep job ids in the database first (Monstrique series bible:
  `GET /api/monstrique/bible` galleries). The stray scan skips those (`STUDIO_GALLERIES` in
  `reconcile_unrecorded_art.py`); add a new page there when one turns up. Studios whose job rows
  sit behind admin-only APIs are skipped by request-key prefix instead (`STUDIO_REQUEST_KEY_PREFIXES`;
  Tarot Studio's `tarot-art:<id>`).
- **Report older than 6h.** The workflow stopped: open its last run, fix it (workflow-medic rules).
- **Lookup unavailable for 48h.** kind_robots#5031 (`POST /api/art/queue/lookup`) is not live.
  Check the deploy; until it is, run with `--backfill-days 3` by hand.
- **Ambiguous cells.** Two lanes of one ledger share a prompt, so the backfill cannot tell their
  jobs apart. Match them by lane checkpoint in the job payload and write the ids by hand.

**Several renders of one image are candidates, not mistakes.** Silas, 2026-11-11 PT: *"we should
support having multiple art sources for art. They should be manageable from a back end, so that the
admin interfaces can choose a better choice. If the art is actually duplicated (same seed), they can
be deleted."* `scripts/sync_art_candidates.py` (hourly, in the same workflow) registers every DONE
ledger render, and daily every unrecorded re-render matched by prompt, as a candidate for its slot
in Kind Robots (`/admin/art-slots`; the slot is the subject's `asset:`). Choosing is an admin's
call there. The daily run moves only true duplicates (same prompt, seed, checkpoint, sampler, steps,
cfg) to the Recycle Bin, keeping the chosen copy and every id this repo or kind_robots references.
Never delete other renders to tidy up.

Recover by hand at any time (a session that knows it was cut off, or a report from Silas):
`python scripts/reconcile_unrecorded_art.py --apply --report ops/unrecorded-art.yaml
--backfill-days 3 --strays-days 2`, then commit the touched ledgers, `projects/art-prompts.yaml` and
the report. Never re-submit a cell to "fix" a missing id: the render already exists.

### Chosen renders: deliver them

Silas, 2026-12-04 PT, on finding `/admin/art-slots`: *"is this still useful and being tracked? Will
my clicking these things do something?"* It mostly did not: candidates went to Kind Robots and no
choice came back. He then said: *"Yes on the conductor step that reads my choices."*
`scripts/sync_art_choices.py` (hourly, in the Reconcile Unrecorded Art workflow) reads every chosen
slot back and writes `ops/art-choices.yaml`: the renders a person approved that their game does not
show yet, by project. `select_role.py` names this role when
`python scripts/sync_art_choices.py --check` (sweep line `art_choices`) lists work.

Each entry has the `slot`, the chosen `art_image_id` and `art_job_id`, the ledger cell or request it
came from (`source`) and a `kind`:

- **`swap`**: kind_robots still names another render of the slot. `wired` gives that render's id
  and the file and line. Replace it with the chosen id there (a manifest, a receipt map, a job
  map; use `art_job_id` where the file holds jobs). If the game also ships a file for the slot,
  re-export it from the chosen ArtImage. Update a test that pins the old id in the same PR. The
  entry clears itself on the next run once main names the chosen render in that file.
- **`request`**: the slot belongs to a `requests:` row of `projects/art-prompts.yaml` (`request`)
  that records another job (`recorded_job`). Edit that row in place: `last_art_job_id` to the
  entry's `art_job_id`, `status: pending`, `force: true`. The next Auto Art Generate run adopts the
  chosen render into the request's `image_path` without rendering anything
  (`consume_art_requests.py`). The entry clears when the row records the chosen job.
- **`deliver`**: kind_robots names no render of the slot, so the game takes the file by its key
  (media host, `public/<game>/`) or never wired it. Write the chosen ArtImage to the slot's
  runtime path the way that game's exporter does. `export_round_art.py` picks a subject's first
  finished lane, not the chosen one, so pass the id yourself:
  `fit(load_image(<art_image_id>), 1344).save(target(kind_robots, prefix, asset), "WEBP", quality=82, method=6)`
  with `load_image` from `export_shifting_lands_cards.py` and the rest from `export_round_art.py`.
  HEAD-check a media-host path afterwards. Nothing in kind_robots can prove this delivery, so
  record a receipt in `ops/art-choices-delivered/<project>.yaml`, one row per slot:
  `<slot>: {art_image_id: <id>, where: <kind_robots PR or media path>}`. A receipt stops counting
  when the slot's choice changes.

One PR per project's batch in each repo; merge when green. Rules that keep this honest:

- **A person's choice outranks an agent's pick.** Never re-select or re-wire a slot away from an
  approved choice. If the chosen render is off-brief, say so on the project's task and leave the
  choice alone; Silas re-chooses in Art Slots.
- **Only a person's choices are delivered.** One click on the Art Slots page, in Review or Browse,
  selects a render and approves it together (Silas, 2026-12-04 PT: *"one choice, one decision,
  that's all that's needed"*; kind_robots#6553). The sync counts and skips selections no person
  made (the candidate sync's own default for a request's recorded job, an agent's API selection),
  slots a newer render put back in the review queue, and choices whose render was recycled. They
  are in the report's `totals`, not in `pending`, and Kind Robots keeps those slots in Silas's
  review queue. **Never approve for him:** an agent never sends `approve` to the select route and
  never marks a candidate liked.
- **Do not hand-edit `ops/art-choices.yaml`.** If an entry is wrong (a `swap` whose `wired` line is
  a changelog or a history list, not live wiring), a receipt settles it.
- **Report older than 6h** or **endpoint unavailable for 48h** (`GET /api/art/slots/choices`,
  kind_robots#6540): fix the workflow or check the deploy, as for unrecorded art.

### If you're fixing a failed art queue

`select_role.py` recommended `art-medic`: `ops/art-queue-health.yaml` lists art
queue failures an agent can fix. Auto Art Generate writes that file at the end of
every run (`scripts/art_queue_health.py record`) from its own step logs. The
workflow's green check means nothing here: both consume steps are
`continue-on-error`, and on 2026-10-07 the job was green while all 28 submissions
were prompt-contract 422s and twelve projects' art sat `pending` for days. Silas,
2026-10-07: Conductor agents should work on fixing failed ArtJob queues.

`python scripts/art_queue_health.py check` lists what is actionable. Each entry
has a `source` (`project-art` = `images:` in `projects/art-prompts.yaml`,
`requests` = its `requests:`, `kr-failed-jobs` = a FAILED Kind Robots ArtJob), a
`target`, a `kind`, and the date it was `first_seen`. Fix by kind:

- **`contract-rejected`** (kind_robots' prompt contract refused the prompt: 422 at
  enqueue). The `rules` field names the rule; the server's own wording is in
  `detail`. A rejected prompt never heals on its own.
  1. Rewrite the prompt in `projects/art-prompts.yaml`. For negation rules
     (`text-exclusion-pile`, `people-negation`, layout exclusions) start from
     `repair()` in `scripts/repair_negation_art_prompts.py`, then read the result:
     it can garble a sentence or add an "unpeopled" clause to a picture that has a
     hand in it. State the wanted result, never the unwanted noun ("every surface
     bare and unmarked", "one continuous scene"). `format-vocabulary` ("comic
     page", "poster", "trading card") needs a hand rewrite that describes the
     subject and the aspect ratio. Change only the `prompt` field. Edit the text in
     place, because a `yaml.safe_dump` round trip reformats the whole file.
     A project image that is already pending also has a copy in
     `projects/art-generate.yaml`, which the consumer actually submits and the queue
     refresh preserves verbatim: change that copy too, or the old prompt keeps 422ing
     (`tests/test_project_art_prompts_contract.py` fails until they match).
  2. **Fix the producer, not just the row.** Find what wrote the prompt
     (`git log -S` on a distinctive phrase; `source:` on a request) and fix it so
     the next one is clean. On 2026-10-07 every project from
     `scripts/intake.py` was rejected because its templates ended in "no text";
     fixing the 24 rows without the template would have re-broken the next intake.
     If the producer is in kind_robots (`server/utils/artPromptContract.ts`,
     the missing-image reporter, `artAssetSuggest.ts`), open the PR there.
  3. Before pushing, run `python scripts/check_art_prompts_live_contract.py` (needs a
     kind_robots checkout beside this repo). It runs the real `artPromptContract.ts` under
     Node over every active row, so it catches the non-negation rules (`frame-noun`,
     `art-direction-jargon`, `format-vocabulary`) the Python test cannot. Run it after
     authoring hand-written `requests:` rows, too.
  4. Add a test that the producer's output passes `violations()` from
     `scripts/repair_negation_art_prompts.py`. That function mirrors only the negation rules. The
     server stays the authority, so do not copy its regexes into this repo.
- **`adopt-failed`** (the request's `last_art_job_id` points at a DONE ArtJob
  whose ArtImage has no data and 404s). Every run re-fails the same adoption and
  never resubmits. Delete that request's `last_art_job_id` line so the next run
  renders it again. Fix the prompt first if it is also contract-rejected.
- **`kr-job-failed`** (a FAILED Kind Robots ArtJob that
  `repair_failed_kindrobots_artjobs.py` has no known repair for). Read its `detail`.
  - **Contract rule:** fix the stored prompt the job came from, then requeue. Use the
    entity's art prompt through the API, as `repair_negation_art_prompts.py --apply`
    does. Fix its producer too, usually in kind_robots.
  - **Render-host fault:** use `scripts/drain_failed_art_backlog.py`, which
    canaries before it drains.
  - **Already replaced:** a later round re-rendered the work. List the id in
    `ops/superseded-art-jobs.yaml` with the replacement, and clear it in Kind Robots
    (`POST /api/art/queue/cancel-failed` with `jobIds` and a `reason`). The yaml alone hides it
    from art-queue-health but leaves it FAILED on Silas's admin queue page.
  - **Recurring class:** a whole class of payload faults the repair script should
    always handle goes into `repair_failed_kindrobots_artjobs.py` as a new repair
    reason.
- **`timeout` / `error`** become actionable only after persisting
  `--persist-days` (default 2). A single timeout is a busy render box. A persisting
  one usually means the box is down (`ops/home-server/RENDER-BOX-STATUS`,
  `render-box-watchdog.yml`) or the job is wedged (`scripts/recheck_render_queue.py`).
  Box hardware or credentials are Silas's to fix. Record that as `needs-human`
  with the evidence rather than retrying.

Verify before you call it done. Do not hand-edit `ops/art-queue-health.yaml`.
After your fix merges, dispatch Auto Art Generate (`workflow_dispatch`) or wait
for its next run, then confirm the entries are gone from the file it commits
and the images actually landed (status `done`, or `ADOPTED`/`DONE` in the run
log). An entry that comes back means the fix did not reach the real cause.

Batch the work: one PR may fix every entry that shares a cause. Merge it when
green, per CLAUDE.md. If a cause is outside this repo and you cannot fix it
from this session, open or update a roadmap task in the owning project (a
kind_robots ArtJob producer goes under `projects/kind-robots/`) with the
failing targets and rule, so the next session starts from your diagnosis.
