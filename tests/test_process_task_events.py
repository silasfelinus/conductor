import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path

import yaml


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "process_task_events.py"
SPEC = importlib.util.spec_from_file_location("process_task_events", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(MODULE)


class TaskEventProcessorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "projects" / "demo").mkdir(parents=True)
        (self.root / "task-events").mkdir()
        (self.root / "scripts").mkdir()
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(
                {
                    "project": "demo",
                    "kind": "software",
                    "tasks": [
                        {"id": "t-001", "title": "First", "status": "ready"},
                        {
                            "id": "t-002",
                            "title": "Second",
                            "status": "waiting",
                            "depends_on": "t-001",
                        },
                        {
                            "id": "t-003",
                            "title": "Recurring",
                            "status": "claimed",
                            "owner": "worker",
                            "recurring": True,
                            "claimed_by": "sess-stale",
                            "claimed_at": "2026-07-01T00:00:00Z",
                        },
                        {
                            "id": "t-004",
                            "title": "Recurring with a lane counter",
                            "status": "review",
                            "owner": "worker",
                            "recurring": True,
                            "continuous_improvement": {
                                "last_lane": 2,
                                "next_lane": 3,
                                "last_run": "2026-08-01T00:00:00Z",
                                "last_pr": "silasfelinus/conductor#1",
                            },
                        },
                    ],
                },
                sort_keys=False,
            ),
            encoding="utf-8",
        )
        (self.root / "LEARNING.yaml").write_text("records: []\n", encoding="utf-8")
        MODULE.ROOT = self.root
        MODULE.EVENT_DIR = self.root / "task-events"

    def tearDown(self):
        self.temp.cleanup()

    def write_event(self, name, content):
        path = self.root / "task-events" / name
        path.write_text(yaml.safe_dump(content, sort_keys=False), encoding="utf-8")
        return path

    def roadmap(self):
        return yaml.safe_load(
            (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        )

    def test_claim_consumes_event_and_sets_owner(self):
        event = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )

        result = MODULE.process(event, dry_run=False)

        task = self.roadmap()["tasks"][0]
        self.assertEqual(result, "demo/t-001: claim")
        self.assertEqual(task["status"], "claimed")
        self.assertEqual(task["owner"], "worker")
        self.assertEqual(task["claimed_by"], "sess-A")
        self.assertIn("claimed_at", task)
        self.assertFalse(event.exists())

    def _add_done_task(self, lifecycle):
        path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        data["tasks"].append({"id": "t-005", "title": "Shipped", "status": "done"})
        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        (self.root / "project-overrides.yaml").write_text(
            yaml.safe_dump({"overrides": [{"slug": "demo", "status": lifecycle}]}),
            encoding="utf-8",
        )
        return self.write_event(
            "reopen.yaml",
            {"version": 1, "project": "demo", "task": "t-005", "operation": "ready", "session": "s"},
        )

    def test_playtest_reopen_marks_playtest_iteration(self):
        event = self._add_done_task("playtest")
        self.assertEqual(MODULE.process(event, dry_run=False), "demo/t-005: ready")
        task = self.roadmap()["tasks"][-1]
        self.assertEqual(task["status"], "ready")
        self.assertIs(task["playtest_iteration"], True)

    def test_active_reopen_does_not_mark_playtest_iteration(self):
        event = self._add_done_task("active")
        MODULE.process(event, dry_run=False)
        task = self.roadmap()["tasks"][-1]
        self.assertEqual(task["status"], "ready")
        self.assertNotIn("playtest_iteration", task)

    def _single_open_task_project(self, lifecycle):
        path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        data["tasks"] = [
            {"id": "t-001", "title": "Shipped", "status": "done"},
            {"id": "t-002", "title": "Last open", "status": "ready"},
        ]
        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        (self.root / "project-overrides.yaml").write_text(
            yaml.safe_dump({"overrides": [{"slug": "demo", "status": lifecycle}]}),
            encoding="utf-8",
        )
        return self.write_event(
            "done.yaml",
            {"version": 1, "project": "demo", "task": "t-002", "operation": "done"},
        )

    def test_done_that_empties_active_project_is_held_without_writing(self):
        event = self._single_open_task_project("active")
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "HELD demo/t-002"):
            MODULE.process(event, dry_run=False)
        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertEqual(before, after)
        self.assertTrue(event.exists())

    def test_held_event_fails_once_then_warns_until_it_can_apply(self):
        event = self._single_open_task_project("active")
        with self.assertRaisesRegex(ValueError, "HELD demo/t-002"):
            MODULE.process(event, dry_run=False)
        self.assertRegex(
            MODULE.process(event, dry_run=False), r"^::warning::STILL HELD since .*demo/t-002"
        )
        self.assertTrue(event.exists())
        self.assertEqual(self.roadmap()["tasks"][-1]["status"], "ready")

        (self.root / "project-overrides.yaml").write_text(
            yaml.safe_dump({"overrides": [{"slug": "demo", "status": "playtest"}]}),
            encoding="utf-8",
        )
        self.assertEqual(MODULE.process(event, dry_run=False), "demo/t-002: done")
        self.assertFalse(event.exists())

    def test_held_event_that_cannot_be_marked_is_left_intact_and_keeps_failing(self):
        event = self._single_open_task_project("active")
        flow = "{version: 1, project: demo, task: t-002, operation: done}\n"
        event.write_text(flow, encoding="utf-8")
        for _ in range(2):
            with self.assertRaisesRegex(ValueError, "HELD demo/t-002"):
                MODULE.process(event, dry_run=False)
        self.assertEqual(event.read_text(encoding="utf-8"), flow)

    def test_held_event_does_not_block_unrelated_events(self):
        held = self._single_open_task_project("active")
        (self.root / "projects" / "other").mkdir()
        (self.root / "projects" / "other" / "roadmap.yaml").write_text(
            yaml.safe_dump(
                {"project": "other", "tasks": [{"id": "t-001", "title": "x", "status": "ready"}]},
                sort_keys=False,
            ),
            encoding="utf-8",
        )
        claim = self.write_event(
            "zz-claim.yaml",
            {"version": 1, "project": "other", "task": "t-001", "operation": "claim", "session": "s"},
        )
        original_resolver = MODULE.run_resolver
        MODULE.run_resolver = lambda dry_run: None
        try:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                argv = sys.argv
                sys.argv = ["process_task_events.py"]
                try:
                    code = MODULE.main()
                finally:
                    sys.argv = argv
        finally:
            MODULE.run_resolver = original_resolver
        self.assertEqual(code, 1)
        self.assertIn("HELD demo/t-002", err.getvalue())
        self.assertTrue(held.exists())
        self.assertFalse(claim.exists())
        other = yaml.safe_load((self.root / "projects" / "other" / "roadmap.yaml").read_text(encoding="utf-8"))
        self.assertEqual(other["tasks"][0]["status"], "claimed")

    def test_done_that_empties_non_active_project_applies(self):
        event = self._single_open_task_project("playtest")
        self.assertEqual(MODULE.process(event, dry_run=False), "demo/t-002: done")
        self.assertEqual(self.roadmap()["tasks"][-1]["status"], "done")

    def test_done_with_other_open_tasks_in_active_project_applies(self):
        event = self._single_open_task_project("active")
        path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        data["tasks"].append({"id": "t-003", "title": "Still open", "status": "waiting"})
        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        self.assertEqual(MODULE.process(event, dry_run=False), "demo/t-002: done")

    def test_claim_requires_session_field(self):
        # conductor/#1036: a claim with no session can't be told apart from a rival
        # concurrent claim, so the processor refuses it (surfaced for diagnosis).
        event = self.write_event(
            "sessionless-claim.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "claim"},
        )

        with self.assertRaisesRegex(ValueError, "session"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())
        self.assertEqual(self.roadmap()["tasks"][0]["status"], "ready")

    def test_done_appends_learning_once(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        payload = {
            "version": 1,
            "project": "demo",
            "task": "t-001",
            "operation": "done",
            "learning": {
                "kind": "software",
                "stakes": "reversible",
                "lesson": "Small event files avoid whole-roadmap connector rewrites.",
            },
        }

        MODULE.process(self.write_event("done.yaml", payload), dry_run=False)
        MODULE.process(self.write_event("done-again.yaml", payload), dry_run=False)

        task = self.roadmap()["tasks"][0]
        ledger = yaml.safe_load((self.root / "LEARNING.yaml").read_text(encoding="utf-8"))
        self.assertEqual(task["status"], "done")
        self.assertNotIn("owner", task)
        self.assertEqual(len(ledger["records"]), 1)

    def test_learning_lesson_with_colon_space_round_trips(self):
        """conductor/t-063: a lesson containing an embedded ': ' (e.g. a
        parenthetical like '(confirmed here: 9 minutes later)') must come back
        out of write_learning_record's yaml.safe_dump quoted/escaped so the
        committed file stays valid YAML -- LEARNING.yaml line 3164 broke
        test_committed_ledger_schema_conformance on every PR because that exact
        pattern was hand-appended as an unquoted plain scalar instead of going
        through this writer."""
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        tricky_lesson = (
            "Compare against the branch's latest run of ANY status (confirmed "
            "here: 9 minutes later), not just the latest completed one."
        )
        payload = {
            "version": 1,
            "project": "demo",
            "task": "t-001",
            "operation": "done",
            "learning": {
                "kind": "software",
                "stakes": "reversible",
                "lesson": tricky_lesson,
            },
        }

        MODULE.process(self.write_event("done-colon.yaml", payload), dry_run=False)

        ledger_text = (self.root / "LEARNING.yaml").read_text(encoding="utf-8")
        ledger = yaml.safe_load(ledger_text)  # raises yaml.scanner.ScannerError if malformed
        self.assertEqual(ledger["records"][0]["lesson"], tricky_lesson)

    def test_bare_string_learning_is_coerced_not_rejected(self):
        # conductor/t-097: task-events/README.md's documented workflow is a direct
        # push to main, so validate_task_events.py's PR-time gate never runs for the
        # normal case -- a bare string `learning:` (the exact "learning: >-" folded
        # scalar shape hit at least 5 times in a week: interface-vision/t-065, t-073,
        # t-061, t-034) used to hard-fail the whole processor run instead of landing.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        roadmap["tasks"][0]["stakes"] = "reversible"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "string-learning.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "learning": "Small event files avoid whole-roadmap connector rewrites.",
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertEqual(result, "demo/t-001: done")
        self.assertFalse(event.exists())
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "done")
        ledger = yaml.safe_load((self.root / "LEARNING.yaml").read_text(encoding="utf-8"))
        record = ledger["records"][0]
        self.assertEqual(
            record["lesson"], "Small event files avoid whole-roadmap connector rewrites."
        )
        # Inferred from the demo roadmap's project-level kind and the task's own
        # stakes field, set above.
        self.assertEqual(record["kind"], "software")
        self.assertEqual(record["stakes"], "reversible")

    def test_bare_string_learning_with_invalid_kind_stakes_falls_back(self):
        # kindrobots-unraid/t-006 (2026-08-09): a project-level roadmap `kind` outside
        # the three learning-ledger kinds (e.g. "infrastructure") and a task `stakes`
        # outside the three valid values (e.g. "high", conflated with `priority: high`)
        # both used to fall through to `None`, which passes prepare_learning's own
        # required-fields check but violates
        # test_backfill_learning.test_committed_ledger_schema_conformance's "kind/stakes
        # are always a valid enum value" invariant -- redding the Python test suite on
        # `main`. Mirror backfill_learning.py's own precedent
        # (test_invalid_kind_stakes_fall_back): default to "software"/"reversible"
        # instead of null.
        roadmap = self.roadmap()
        roadmap["kind"] = "infrastructure"
        roadmap["tasks"][0]["status"] = "review"
        roadmap["tasks"][0]["stakes"] = "high"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "string-learning-invalid.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "learning": "Package for Unraid without baking secrets into the image.",
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertEqual(result, "demo/t-001: done")
        ledger = yaml.safe_load((self.root / "LEARNING.yaml").read_text(encoding="utf-8"))
        record = ledger["records"][0]
        self.assertEqual(record["kind"], "software")
        self.assertEqual(record["stakes"], "reversible")

    def test_mapping_learning_with_invalid_kind_and_date_is_normalized(self):
        # 2026-11-22 PT: a mapping payload with `kind: creative` and an unquoted
        # YAML date reached LEARNING.yaml and redded the schema-conformance test.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.root / "task-events" / "mapping-learning-invalid.yaml"
        event.write_text(
            "version: 1\nproject: demo\ntask: t-001\noperation: done\n"
            "learning:\n  date: 2026-11-22\n  kind: creative\n  stakes: huge\n"
            "  lesson: Normalize enum fields on every writer path.\n",
            encoding="utf-8",
        )

        result = MODULE.process(event, dry_run=False)

        self.assertEqual(result, "demo/t-001: done")
        ledger = yaml.safe_load((self.root / "LEARNING.yaml").read_text(encoding="utf-8"))
        record = ledger["records"][0]
        self.assertEqual(record["kind"], "software")
        self.assertEqual(record["stakes"], "reversible")
        self.assertEqual(record["date"], "2026-11-22")

    def test_blank_string_learning_is_rejected(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "blank-string-learning.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "learning": "   ",
            },
        )

        with self.assertRaisesRegex(ValueError, "non-empty string"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_rearm_requires_recurring_task(self):
        event = self.write_event(
            "bad-rearm.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "rearm"},
        )

        with self.assertRaisesRegex(ValueError, "recurring"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_rearm_clears_owner(self):
        event = self.write_event(
            "rearm.yaml",
            {"version": 1, "project": "demo", "task": "t-003", "operation": "rearm"},
        )

        MODULE.process(event, dry_run=False)

        task = self.roadmap()["tasks"][2]
        self.assertEqual(task["status"], "ready")
        self.assertNotIn("owner", task)

    def test_rearm_clears_claimed_by_and_claimed_at(self):
        # ai-art-academy/t-046: a rearm event previously left claimed_by/claimed_at
        # stale from the prior claim all the way through the next full cycle,
        # unlike every other rearm-to-ready convention in this codebase.
        event = self.write_event(
            "rearm-claim-fields.yaml",
            {"version": 1, "project": "demo", "task": "t-003", "operation": "rearm"},
        )

        MODULE.process(event, dry_run=False)

        task = self.roadmap()["tasks"][2]
        self.assertEqual(task["status"], "ready")
        self.assertNotIn("claimed_by", task)
        self.assertNotIn("claimed_at", task)

    def test_rearm_with_continuous_improvement_fields_bumps_counter(self):
        # conductor/t-103: a rearm event that names the lane just completed and its
        # merged PR should advance the nested continuous_improvement mapping the
        # same way scripts/bump_continuous_improvement.py's manual CLI does.
        event = self.write_event(
            "rearm-ci.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-004",
                "operation": "rearm",
                "continuous_improvement_lane": 4,
                "continuous_improvement_pr": "silasfelinus/conductor#1834",
            },
        )

        MODULE.process(event, dry_run=False)

        task = self.roadmap()["tasks"][3]
        self.assertEqual(task["status"], "ready")
        mapping = task["continuous_improvement"]
        self.assertEqual(mapping["last_lane"], 4)
        self.assertEqual(mapping["next_lane"], 1)
        self.assertEqual(mapping["last_pr"], "silasfelinus/conductor#1834")
        self.assertNotEqual(mapping["last_run"], "2026-08-01T00:00:00Z")

    def test_continuous_improvement_lane_without_pr_is_rejected(self):
        event = self.write_event(
            "ci-lane-only.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-004",
                "operation": "rearm",
                "continuous_improvement_lane": 4,
            },
        )

        with self.assertRaisesRegex(ValueError, "supplied together"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())
        task = self.roadmap()["tasks"][3]
        self.assertEqual(task["continuous_improvement"]["last_lane"], 2)

    def test_continuous_improvement_pr_without_lane_is_rejected(self):
        event = self.write_event(
            "ci-pr-only.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-004",
                "operation": "rearm",
                "continuous_improvement_pr": "silasfelinus/conductor#1834",
            },
        )

        with self.assertRaisesRegex(ValueError, "supplied together"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_continuous_improvement_lane_out_of_range_is_rejected(self):
        event = self.write_event(
            "ci-lane-bad.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-004",
                "operation": "rearm",
                "continuous_improvement_lane": 5,
                "continuous_improvement_pr": "silasfelinus/conductor#1834",
            },
        )

        with self.assertRaisesRegex(ValueError, "1-4"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_continuous_improvement_pr_bad_format_is_rejected(self):
        event = self.write_event(
            "ci-pr-bad.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-004",
                "operation": "rearm",
                "continuous_improvement_lane": 4,
                "continuous_improvement_pr": "not-a-pr-reference",
            },
        )

        with self.assertRaisesRegex(ValueError, "owner/repo#number"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_continuous_improvement_fields_require_existing_mapping(self):
        # t-003 has recurring: True but no continuous_improvement mapping -- a task
        # that has never adopted the convention should fail loudly, not silently
        # invent a mapping with no history behind it.
        event = self.write_event(
            "ci-no-mapping.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-003",
                "operation": "rearm",
                "continuous_improvement_lane": 1,
                "continuous_improvement_pr": "silasfelinus/conductor#1834",
            },
        )

        with self.assertRaisesRegex(Exception, "continuous_improvement"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_event_without_continuous_improvement_fields_leaves_mapping_untouched(self):
        event = self.write_event(
            "rearm-no-ci.yaml",
            {"version": 1, "project": "demo", "task": "t-004", "operation": "rearm"},
        )

        MODULE.process(event, dry_run=False)

        task = self.roadmap()["tasks"][3]
        self.assertEqual(task["status"], "ready")
        self.assertEqual(task["continuous_improvement"]["last_lane"], 2)
        self.assertEqual(task["continuous_improvement"]["last_pr"], "silasfelinus/conductor#1")

    def test_claim_rejects_non_ready_without_force(self):
        event = self.write_event(
            "bad-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-002",
                "operation": "claim",
                "session": "sess-A",
            },
        )

        with self.assertRaisesRegex(ValueError, "requires status ready"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())

    def test_claim_event_leaves_unrelated_roadmap_bytes_untouched(self):
        # Regression for conductor/challenge-center t-020: a one-task claim used to
        # reserialize the whole file via yaml.safe_dump (escaped Unicode, reformatted
        # quote/block styles, hundreds of unrelated changed lines).
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        event = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )

        MODULE.process(event, dry_run=False)

        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        def tail_from_t002(text):
            lines = text.splitlines()
            start = next(i for i, line in enumerate(lines) if line.strip() == "- id: t-002")
            return lines[start:]

        # t-001 gained lines (new owner/updated fields), but t-002/t-003 -- entirely
        # unrelated tasks -- must be byte-identical regardless of where they now sit.
        self.assertEqual(tail_from_t002(after), tail_from_t002(before))

    def test_note_unicode_survives_process_unescaped(self):
        event = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(event, dry_run=False)
        done_event = self.write_event(
            "done.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "note": "Closed — verified the → path end to end.",
            },
        )

        MODULE.process(done_event, dry_run=False)

        text = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertIn("—", text)
        self.assertIn("→", text)
        self.assertNotIn("\\u2014", text)
        self.assertNotIn("\\u2192", text)

    def test_multiline_note_is_appended_as_literal_block_not_flattened(self):
        claim = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(claim, dry_run=False)
        done_event = self.write_event(
            "done.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "note": "Paragraph one.\n\nParagraph two.",
            },
        )

        MODULE.process(done_event, dry_run=False)

        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["note"], "Paragraph one.\n\nParagraph two.")
        text = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertIn("note: |-", text)

    def test_invalid_learning_payload_leaves_roadmap_and_event_untouched(self):
        # Atomicity: a bad `learning` block must not leave an already-applied,
        # now-unrepeatable status transition stranded with its event undeleted.
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        event = self.write_event(
            "bad-learning.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                # Missing required "lesson" field.
                "learning": {"kind": "software", "stakes": "reversible"},
            },
        )

        with self.assertRaisesRegex(ValueError, "missing required fields"):
            MODULE.process(event, dry_run=False)

        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertEqual(before, after)
        self.assertTrue(event.exists())
        ledger = yaml.safe_load((self.root / "LEARNING.yaml").read_text(encoding="utf-8"))
        self.assertEqual(ledger["records"], [])

    def test_repeat_claim_same_session_is_a_true_noop_zero_diff(self):
        first = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(first, dry_run=False)
        after_first = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        second = self.write_event(
            "claim-again.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "owner": "worker",
                "session": "sess-A",
            },
        )
        result = MODULE.process(second, dry_run=False)

        after_second = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertEqual(result, "demo/t-001: claim")
        self.assertEqual(after_first, after_second)
        self.assertFalse(second.exists())

    def test_different_session_claim_collides_and_is_consumed_without_mutation(self):
        # conductor/#1036: the crux. A second session claiming a task the first
        # session already holds must NOT collapse into an owner-level no-op --
        # that would let two rival Worker sessions both believe they own it. The
        # losing claim is consumed as ALREADY_CLAIMED with zero roadmap mutation.
        first = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(first, dry_run=False)
        after_first = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        second = self.write_event(
            "rival-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-B",
            },
        )
        result = MODULE.process(second, dry_run=False)

        after_second = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertIn("ALREADY_CLAIMED", result)
        # Winner (sess-A) still owns it; the losing claim changed nothing.
        self.assertEqual(after_first, after_second)
        self.assertEqual(self.roadmap()["tasks"][0]["claimed_by"], "sess-A")
        # Losing event is consumed (not a poison event), so the shared queue stays clean.
        self.assertFalse(second.exists())

    def test_claim_on_stale_claimed_task_replaces_it_without_force(self):
        # conductor/t-173: compute_transition_ops() must agree with
        # roadmap_claims.claim_is_stale() -- the same TTL rule next_ready_task.py and
        # claim_task.py already use to treat an abandoned claim as pickable again --
        # instead of blindly treating any `status: claimed` task as an unconditional
        # collision. Fixture t-003 is already `claimed` by sess-stale with a
        # claimed_at from 2026-07, far past CLAIM_TTL_MINUTES.
        event = self.write_event(
            "reclaim-stale.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-003",
                "operation": "claim",
                "session": "sess-fresh",
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertNotIn("ALREADY_CLAIMED", result)
        task = next(t for t in self.roadmap()["tasks"] if t["id"] == "t-003")
        self.assertEqual(task["status"], "claimed")
        self.assertEqual(task["claimed_by"], "sess-fresh")
        self.assertFalse(event.exists())

    def test_claim_on_fresh_claimed_task_still_collides_without_force(self):
        # Sibling of the stale case above: a claim still within CLAIM_TTL_MINUTES
        # must keep colliding exactly as before -- only staleness, not mere
        # `status: claimed`, opens the door to a replacement claim.
        fresh_claim = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(fresh_claim, dry_run=False)

        rival = self.write_event(
            "rival-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-B",
            },
        )
        result = MODULE.process(rival, dry_run=False)

        self.assertIn("ALREADY_CLAIMED", result)
        self.assertEqual(self.roadmap()["tasks"][0]["claimed_by"], "sess-A")

    def test_collision_dry_run_leaves_losing_event_in_place(self):
        first = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(first, dry_run=False)

        second = self.write_event(
            "rival-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-B",
            },
        )
        result = MODULE.process(second, dry_run=True)

        self.assertIn("ALREADY_CLAIMED", result)
        self.assertTrue(second.exists())

    def test_later_done_from_non_owning_session_is_rejected_as_collision(self):
        # "later review/done event ownership checks": a session that lost the claim
        # must not be able to flip the winner's task to done just by queueing a
        # session-tagged done event.
        claim = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(claim, dry_run=False)
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        intruder_done = self.write_event(
            "done.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "session": "sess-B",
            },
        )
        result = MODULE.process(intruder_done, dry_run=False)

        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertIn("ALREADY_CLAIMED", result)
        self.assertEqual(before, after)
        self.assertEqual(self.roadmap()["tasks"][0]["status"], "claimed")
        self.assertFalse(intruder_done.exists())

    def test_needs_human_from_new_session_applies_when_task_is_ready_with_leftover_claimed_by(self):
        # Regression: a `ready` task carrying a stale claimed_by must not swallow a new
        # session's soft-gate event as ALREADY_CLAIMED.
        roadmap_path = self.root / "projects" / "demo" / "roadmap.yaml"
        text = roadmap_path.read_text(encoding="utf-8")
        roadmap_path.write_text(
            text.replace("  status: ready\n", "  status: ready\n  claimed_by: old-session\n", 1),
            encoding="utf-8",
        )
        event = self.write_event(
            "gate.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "needs-human",
                "session": "sess-new",
                "soft_gate": True,
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertNotIn("ALREADY_CLAIMED", result)
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "needs-human")
        self.assertIs(task["soft_gate"], True)

    def test_needs_human_records_gate_reason(self):
        event = self.write_event(
            "gate-reason.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "needs-human",
                "session": "sess-gate",
                "gate_reason": "Irreversible",
            },
        )

        MODULE.process(event, dry_run=False)

        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "needs-human")
        self.assertEqual(task["gate_reason"], "irreversible")

    def test_needs_human_rejects_unknown_gate_reason(self):
        event = self.write_event(
            "gate-bad.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "needs-human",
                "session": "sess-gate",
                "gate_reason": "waiting-on-ci",
            },
        )
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        with self.assertRaises(ValueError):
            MODULE.process(event, dry_run=False)

        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertEqual(before, after)

    def test_later_done_from_owning_session_applies(self):
        claim = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(claim, dry_run=False)

        owner_done = self.write_event(
            "done.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "session": "sess-A",
            },
        )
        result = MODULE.process(owner_done, dry_run=False)

        self.assertNotIn("ALREADY_CLAIMED", result)
        self.assertEqual(self.roadmap()["tasks"][0]["status"], "done")

    def test_later_done_from_non_owning_session_is_rejected_even_when_claim_is_stale(self):
        # conductor/t-175: verify_event_ownership() deliberately does NOT consult
        # claim_is_stale() the way the claim branch does (t-173) -- a stale
        # claimed_by must still block a review/done event from a *different*
        # session, because that session might be about to silently overwrite a
        # third session's in-progress reclaim. The safe on-ramp for a session that
        # wants to take over stale work is to submit its own `claim` event first
        # (which t-173 already lets succeed over a stale claim), not to have its
        # done/review event bypass ownership directly. Fixture t-003 is already
        # `claimed` by sess-stale with a claimed_at far past CLAIM_TTL_MINUTES.
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        intruder_done = self.write_event(
            "done.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-003",
                "operation": "done",
                "session": "sess-fresh",
            },
        )
        result = MODULE.process(intruder_done, dry_run=False)

        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertIn("ALREADY_CLAIMED", result)
        self.assertEqual(before, after)
        task = next(t for t in self.roadmap()["tasks"] if t["id"] == "t-003")
        self.assertEqual(task["status"], "claimed")
        self.assertEqual(task["claimed_by"], "sess-stale")
        self.assertFalse(intruder_done.exists())

    def test_sessionless_done_still_applies_backward_compatible(self):
        # Legacy path: a done event with no session skips the ownership check and
        # applies as before, so existing sessionless workflows keep working.
        claim = self.write_event(
            "claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        MODULE.process(claim, dry_run=False)

        legacy_done = self.write_event(
            "done.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "done"},
        )
        MODULE.process(legacy_done, dry_run=False)

        self.assertEqual(self.roadmap()["tasks"][0]["status"], "done")

    def test_stale_event_is_skipped_and_does_not_revert_newer_claim(self):
        # conductor/t-067: a queued "review" event generated at 07:20 sat unapplied
        # for an hour behind a malformed sibling file. In the meantime the same
        # (recurring) task cycled through another claim at 08:18. Applying the old
        # event once it finally parsed must not silently revert that newer claim.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["owner"] = "worker"
        roadmap["tasks"][0]["claimed_by"] = "claude-newer-session"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T08:18:20Z"
        roadmap["tasks"][0]["updated"] = "2026-07-19T08:18:20Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        before = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")

        stale_event = self.write_event(
            "stale-review.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "review",
                "updated": "2026-07-19T07:20:00Z",
                "note": "Roadmap-accuracy lane: stale by the time it applied.",
            },
        )

        result = MODULE.process(stale_event, dry_run=False)

        after = (self.root / "projects" / "demo" / "roadmap.yaml").read_text(encoding="utf-8")
        self.assertIn("STALE", result)
        self.assertEqual(before, after)
        self.assertFalse(stale_event.exists())
        # The note payload is preserved for hand-reapplication, not deleted.
        preserved = self.root / "task-events" / "failed" / "stale-review.yaml"
        self.assertTrue(preserved.exists())
        self.assertIn("STALE", (preserved.parent / "stale-review.yaml.error.txt").read_text(encoding="utf-8"))

    def test_stale_event_without_payload_is_deleted(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T08:18:20Z"
        roadmap["tasks"][0]["updated"] = "2026-07-19T08:18:20Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        stale_event = self.write_event(
            "stale-plain.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "review",
                "updated": "2026-07-19T07:20:00Z",
            },
        )

        MODULE.process(stale_event, dry_run=False)

        self.assertFalse(stale_event.exists())
        self.assertFalse((self.root / "task-events" / "failed").exists())

    def test_stale_event_with_learning_payload_warns_on_stderr(self):
        # conductor/t-086: a stale event carrying a note/learning payload used to
        # vanish with no trace beyond the terse STALE skip line. A session should
        # not have to catch this by chance via a well-timed git fetch.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T08:18:20Z"
        roadmap["tasks"][0]["updated"] = "2026-07-19T08:18:20Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )

        stale_event = self.write_event(
            "stale-review-with-note.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "review",
                "updated": "2026-07-19T07:20:00Z",
                "note": "Would have been lost silently.",
            },
        )

        captured = io.StringIO()
        with contextlib.redirect_stderr(captured):
            result = MODULE.process(stale_event, dry_run=False)

        self.assertIn("STALE", result)
        stderr_output = captured.getvalue()
        self.assertIn("WARNING", stderr_output)
        self.assertIn("demo/t-001", stderr_output)
        self.assertFalse(stale_event.exists())

    def test_stale_event_without_learning_payload_is_silent_on_stderr(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T08:18:20Z"
        roadmap["tasks"][0]["updated"] = "2026-07-19T08:18:20Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )

        stale_event = self.write_event(
            "stale-review-no-note.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "review",
                "updated": "2026-07-19T07:20:00Z",
            },
        )

        captured = io.StringIO()
        with contextlib.redirect_stderr(captured):
            result = MODULE.process(stale_event, dry_run=False)

        self.assertIn("STALE", result)
        self.assertEqual(captured.getvalue(), "")

    def test_stale_event_dry_run_leaves_event_file_in_place(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T08:18:20Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )

        stale_event = self.write_event(
            "stale-review.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "review",
                "updated": "2026-07-19T07:20:00Z",
            },
        )

        result = MODULE.process(stale_event, dry_run=True)

        self.assertIn("STALE", result)
        self.assertTrue(stale_event.exists())

    def test_event_without_updated_timestamp_is_never_flagged_stale(self):
        # No reference timestamp on the event means there's nothing to compare
        # against -- fall through to normal processing rather than guessing.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["owner"] = "worker"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T08:18:20Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )

        event = self.write_event(
            "no-timestamp-done.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "done"},
        )

        result = MODULE.process(event, dry_run=False)

        self.assertNotIn("STALE", result)
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "done")

    def test_event_newer_than_task_state_applies_normally(self):
        # The ordinary flow: a session claims a task, then later queues a "done"
        # event with a fresher timestamp than the claim. Not stale.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "claimed"
        roadmap["tasks"][0]["owner"] = "worker"
        roadmap["tasks"][0]["claimed_at"] = "2026-07-19T07:00:00Z"
        roadmap["tasks"][0]["updated"] = "2026-07-19T07:00:00Z"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )

        event = self.write_event(
            "later-done.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "updated": "2026-07-19T07:20:00Z",
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertNotIn("STALE", result)
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "done")

    # --- conductor/t-112: don't apply `done` on an unconfirmed PR merge --------

    def test_extract_pr_references_reads_structured_field(self):
        event = {"verify_pr": "silasfelinus/kind_robots#1718"}
        self.assertEqual(
            MODULE.extract_pr_references(event), [("silasfelinus/kind_robots", 1718)]
        )

    def test_extract_pr_references_reads_note_shorthand(self):
        event = {"note": "Merged via kind_robots#1718, closes the loop."}
        self.assertEqual(
            MODULE.extract_pr_references(event), [("silasfelinus/kind_robots", 1718)]
        )

    def test_extract_pr_references_does_not_match_bare_pr_prose(self):
        # "PR #1718" with no repo prefix is deliberately not matched -- guessing
        # which repo from free text risks false positives on unrelated numbers.
        event = {"note": "Merged Kind Robots PR #1718 and confirmed production."}
        self.assertEqual(MODULE.extract_pr_references(event), [])

    def test_extract_pr_references_dedupes_structured_and_note(self):
        event = {
            "verify_pr": "silasfelinus/kind_robots#1718",
            "note": "See kind_robots#1718 for detail.",
        }
        self.assertEqual(
            MODULE.extract_pr_references(event), [("silasfelinus/kind_robots", 1718)]
        )

    def test_extract_pr_references_rejects_malformed_verify_pr(self):
        with self.assertRaisesRegex(ValueError, "owner/repo#number"):
            MODULE.extract_pr_references({"verify_pr": "not-a-pr-reference"})

    def test_done_with_unmerged_verify_pr_is_parked_needs_human(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "done-unmerged.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "verify_pr": "silasfelinus/kind_robots#1718",
                "note": "Merged Kind Robots PR #1718 and confirmed production.",
                "learning": {
                    "kind": "software",
                    "stakes": "reversible",
                    "lesson": "Should never be recorded -- the merge hadn't happened.",
                },
            },
        )

        original = MODULE.check_pr_merged
        MODULE.check_pr_merged = lambda repo, number: False
        try:
            result = MODULE.process(event, dry_run=False)
        finally:
            MODULE.check_pr_merged = original

        self.assertIn("parked from done", result)
        self.assertFalse(event.exists())
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "needs-human")
        self.assertTrue(task["soft_gate"])
        self.assertIn("AUTO-PARKED", task["note"])
        self.assertIn("silasfelinus/kind_robots#1718", task["note"])
        ledger = yaml.safe_load((self.root / "LEARNING.yaml").read_text(encoding="utf-8"))
        self.assertEqual(ledger["records"], [])

    def test_needs_human_note_claiming_missing_handoff_doc_is_held(self):
        # conductor/t-187: a needs-human note claiming a handoff doc was
        # "preserved" at a path that isn't actually in this commit/tree must not
        # land on the roadmap -- the event stays queued for a later run instead.
        event = self.write_event(
            "needs-human-missing-handoff.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "needs-human",
                "soft_gate": True,
                "note": "Preserved a handoff at projects/demo/docs/t-001-handoff.md.",
            },
        )

        with self.assertRaisesRegex(ValueError, "handoff doc"):
            MODULE.process(event, dry_run=False)

        self.assertTrue(event.exists())
        self.assertEqual(self.roadmap()["tasks"][0]["status"], "ready")

    def test_needs_human_note_with_handoff_doc_present_applies_normally(self):
        (self.root / "projects" / "demo" / "docs").mkdir(parents=True)
        (self.root / "projects" / "demo" / "docs" / "t-001-handoff.md").write_text(
            "# handoff\n", encoding="utf-8"
        )
        event = self.write_event(
            "needs-human-present-handoff.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "needs-human",
                "soft_gate": True,
                "note": "Preserved a handoff at projects/demo/docs/t-001-handoff.md.",
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertEqual(result, "demo/t-001: needs-human")
        self.assertFalse(event.exists())
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "needs-human")
        self.assertTrue(task["soft_gate"])

    def test_needs_human_note_without_handoff_reference_is_unaffected(self):
        event = self.write_event(
            "needs-human-no-handoff.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "needs-human",
                "soft_gate": True,
                "note": "Stuck on an unclear architectural direction, no handoff doc involved.",
            },
        )

        result = MODULE.process(event, dry_run=False)

        self.assertEqual(result, "demo/t-001: needs-human")
        self.assertFalse(event.exists())

    def test_done_with_merged_verify_pr_applies_normally(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "done-merged.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "verify_pr": "silasfelinus/kind_robots#1718",
                "note": "Merged Kind Robots PR #1718 and confirmed production.",
            },
        )

        original = MODULE.check_pr_merged
        MODULE.check_pr_merged = lambda repo, number: True
        try:
            result = MODULE.process(event, dry_run=False)
        finally:
            MODULE.check_pr_merged = original

        self.assertEqual(result, "demo/t-001: done")
        self.assertFalse(event.exists())
        self.assertEqual(self.roadmap()["tasks"][0]["status"], "done")

    def test_done_without_pr_reference_never_calls_check_pr_merged(self):
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "done-no-pr.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "done"},
        )

        def explode(repo, number):
            raise AssertionError("check_pr_merged must not be called with no PR reference")

        original = MODULE.check_pr_merged
        MODULE.check_pr_merged = explode
        try:
            result = MODULE.process(event, dry_run=False)
        finally:
            MODULE.check_pr_merged = original

        self.assertEqual(result, "demo/t-001: done")

    def test_done_verify_pr_network_failure_leaves_event_queued(self):
        # Unverifiable must never be treated as either merged or unmerged -- raise
        # and leave the event queued for diagnosis/retry, same as any other
        # unresolvable event.
        roadmap = self.roadmap()
        roadmap["tasks"][0]["status"] = "review"
        (self.root / "projects" / "demo" / "roadmap.yaml").write_text(
            yaml.safe_dump(roadmap, sort_keys=False), encoding="utf-8"
        )
        event = self.write_event(
            "done-network-error.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "done",
                "verify_pr": "silasfelinus/kind_robots#1718",
            },
        )

        def explode(repo, number):
            raise RuntimeError("could not reach GitHub API")

        original = MODULE.check_pr_merged
        MODULE.check_pr_merged = explode
        try:
            with self.assertRaisesRegex(RuntimeError, "could not reach"):
                MODULE.process(event, dry_run=False)
        finally:
            MODULE.check_pr_merged = original

        self.assertTrue(event.exists())
        self.assertEqual(self.roadmap()["tasks"][0]["status"], "review")

    def test_unsupported_operation_is_quarantined_not_left_stuck(self):
        # conductor/t-127: an event whose operation the processor has never
        # supported can never become valid by retrying -- it must be moved out
        # of the active queue, not left to fail this same job forever.
        path = self.write_event(
            "bad-op.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "note"},
        )
        result = MODULE.process(path, dry_run=False)
        self.assertIn("QUARANTINED", result)
        self.assertFalse(path.exists())
        target = self.root / "task-events" / "failed" / "bad-op.yaml"
        self.assertTrue(target.exists())
        error_note = target.parent / "bad-op.yaml.error.txt"
        self.assertIn("unsupported operation", error_note.read_text(encoding="utf-8"))
        # The active queue no longer sees it, so a later run won't re-fail on it.
        self.assertNotIn(path, MODULE.event_files())
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "ready", "malformed event must not mutate the roadmap")

    def test_invalid_yaml_is_quarantined(self):
        path = self.root / "task-events" / "broken.yaml"
        path.write_text("project: [unterminated", encoding="utf-8")
        result = MODULE.process(path, dry_run=False)
        self.assertIn("QUARANTINED", result)
        self.assertFalse(path.exists())
        self.assertTrue((self.root / "task-events" / "failed" / "broken.yaml").exists())

    def test_unknown_project_is_quarantined(self):
        path = self.write_event(
            "bad-project.yaml",
            {"version": 1, "project": "nonexistent-project", "task": "t-001", "operation": "claim"},
        )
        result = MODULE.process(path, dry_run=False)
        self.assertIn("QUARANTINED", result)
        self.assertTrue((self.root / "task-events" / "failed" / "bad-project.yaml").exists())

    def test_quarantine_dry_run_leaves_event_in_place(self):
        path = self.write_event(
            "bad-op.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "note"},
        )
        result = MODULE.process(path, dry_run=True)
        self.assertIn("WOULD QUARANTINE", result)
        self.assertTrue(path.exists())
        self.assertFalse((self.root / "task-events" / "failed").exists())

    def test_live_state_failure_is_not_quarantined(self):
        # "claim requires status ready" is a live-state failure -- it can become
        # valid later (e.g. once the task rearm/rejects back to ready) and must
        # stay in the active queue, unlike a structurally malformed event.
        path = self.write_event(
            "not-ready.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-002",  # status: waiting in setUp, not claimed/ready
                "operation": "claim",
                "session": "sess-new",
            },
        )
        with self.assertRaises(ValueError):
            MODULE.process(path, dry_run=False)
        self.assertTrue(path.exists(), "live-state failures stay queued for retry")
        self.assertFalse((self.root / "task-events" / "failed").exists())

    def _set_task_status(self, task_id, status, extra=""):
        roadmap_path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(roadmap_path.read_text(encoding="utf-8"))
        for task in data["tasks"]:
            if task["id"] == task_id:
                task["status"] = status
                if extra:
                    task[extra] = True
        roadmap_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        return roadmap_path

    def test_claim_on_closed_non_recurring_task_is_consumed_without_mutation(self):
        # A done/cancelled non-recurring task never returns to ready, so the claim
        # can never apply: consume it instead of failing every later run.
        for status in ("done", "cancelled"):
            with self.subTest(status=status):
                roadmap_path = self._set_task_status("t-001", status)
                before = roadmap_path.read_text(encoding="utf-8")
                path = self.write_event(
                    f"late-claim-{status}.yaml",
                    {
                        "version": 1,
                        "project": "demo",
                        "task": "t-001",
                        "operation": "claim",
                        "session": "sess-late",
                    },
                )
                result = MODULE.process(path, dry_run=False)
                self.assertIn("TASK_CLOSED", result)
                self.assertEqual(before, roadmap_path.read_text(encoding="utf-8"))
                self.assertFalse(path.exists())

    def test_late_claim_by_session_that_already_advanced_task_is_consumed(self):
        roadmap_path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(roadmap_path.read_text(encoding="utf-8"))
        for task in data["tasks"]:
            if task["id"] == "t-001":
                task["status"] = "review"
                task["claimed_by"] = "sess-own"
        roadmap_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        before = roadmap_path.read_text(encoding="utf-8")
        path = self.write_event(
            "late-own-claim.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "claim", "session": "sess-own"},
        )
        result = MODULE.process(path, dry_run=False)
        self.assertIn("ALREADY_ADVANCED", result)
        self.assertEqual(before, roadmap_path.read_text(encoding="utf-8"))
        self.assertFalse(path.exists())

    def test_claim_by_other_session_on_review_task_stays_queued(self):
        roadmap_path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(roadmap_path.read_text(encoding="utf-8"))
        for task in data["tasks"]:
            if task["id"] == "t-001":
                task["status"] = "review"
                task["claimed_by"] = "sess-own"
        roadmap_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        path = self.write_event(
            "other-claim.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "claim", "session": "sess-other"},
        )
        with self.assertRaises(ValueError):
            MODULE.process(path, dry_run=False)
        self.assertTrue(path.exists())

    def test_expired_claim_on_review_task_is_consumed(self):
        roadmap_path = self.root / "projects" / "demo" / "roadmap.yaml"
        data = yaml.safe_load(roadmap_path.read_text(encoding="utf-8"))
        for task in data["tasks"]:
            if task["id"] == "t-001":
                task["status"] = "review"
                task["updated"] = "2020-01-01T00:00:00Z"
        roadmap_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
        before = roadmap_path.read_text(encoding="utf-8")
        path = self.write_event(
            "expired-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-old",
                "updated": "2020-01-01T00:01:00Z",
            },
        )
        result = MODULE.process(path, dry_run=False)
        self.assertIn("EXPIRED_CLAIM", result)
        self.assertEqual(before, roadmap_path.read_text(encoding="utf-8"))
        self.assertFalse(path.exists())

    def test_claim_on_done_recurring_task_stays_queued(self):
        # A recurring task rearms back to ready, so its claim can still become valid.
        self._set_task_status("t-001", "done", extra="recurring")
        path = self.write_event(
            "early-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-early",
            },
        )
        with self.assertRaises(ValueError):
            MODULE.process(path, dry_run=False)
        self.assertTrue(path.exists())

    def test_main_reports_error_and_continues_after_quarantining(self):
        bad = self.write_event(
            "bad-op.yaml",
            {"version": 1, "project": "demo", "task": "t-001", "operation": "note"},
        )
        good = self.write_event(
            "good-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        original_resolver = MODULE.run_resolver
        original_argv = sys.argv
        MODULE.run_resolver = lambda dry_run: None
        sys.argv = ["process_task_events.py"]
        try:
            exit_code = MODULE.main()
        finally:
            MODULE.run_resolver = original_resolver
            sys.argv = original_argv

        self.assertEqual(exit_code, 1, "the run that quarantines still fails visibly once")
        self.assertFalse(bad.exists())
        self.assertTrue((self.root / "task-events" / "failed" / "bad-op.yaml").exists())
        self.assertFalse(good.exists(), "a sibling valid event still applies in the same run")

    def test_main_applies_valid_events_even_when_an_earlier_one_fails(self):
        # "bad-claim" sorts before "good-claim" alphabetically, reproducing the
        # queue-head-of-line-blocking bug: a single unresolvable event must not
        # prevent later, valid events in the same batch from being applied.
        bad = self.write_event(
            "bad-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-002",
                "operation": "claim",
                "session": "sess-A",
            },
        )
        good = self.write_event(
            "good-claim.yaml",
            {
                "version": 1,
                "project": "demo",
                "task": "t-001",
                "operation": "claim",
                "session": "sess-A",
            },
        )

        original_resolver = MODULE.run_resolver
        original_argv = sys.argv
        MODULE.run_resolver = lambda dry_run: None
        sys.argv = ["process_task_events.py"]
        try:
            exit_code = MODULE.main()
        finally:
            MODULE.run_resolver = original_resolver
            sys.argv = original_argv

        self.assertEqual(exit_code, 1)
        self.assertTrue(bad.exists(), "unresolvable event stays for diagnosis")
        self.assertFalse(good.exists(), "valid event must still be consumed")
        task = self.roadmap()["tasks"][0]
        self.assertEqual(task["status"], "claimed")
        self.assertEqual(task["owner"], "worker")


if __name__ == "__main__":
    unittest.main()
