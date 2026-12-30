import json
import unittest
from pathlib import Path
from unittest.mock import patch

import dispatch


class Tests(unittest.TestCase):
    root = Path("/test")
    site = "rainbow-butterflies"
    prefix = "ghcr.io/silasfelinus/rainbowbutterflies@sha256:"
    old = {"image": prefix + "a" * 64, "commit": "a" * 40}
    new = {"image": prefix + "b" * 64, "commit": "b" * 40}

    def drive(self, fail=False, rollback_fail=False, moved=False):
        memory = dict(self.old)
        called = []

        def command(args, timeout):
            called.append(tuple(args[1:]))
            self.assertLessEqual(timeout, 180)
            if args[1] == "inspect":
                return json.dumps(memory)
            if args[1] == "apply":
                self.assertEqual(args[2:], [self.new["image"], self.new["commit"]])
                memory.update(self.new)
                if fail:
                    raise ValueError("do not return this to client")
            if args[1] == "rollback":
                self.assertEqual(args[2:], [self.old["image"], self.old["commit"]])
                if not rollback_fail:
                    memory.update(self.old)
            return ""

        with patch.object(dispatch, "checked_file", side_effect=lambda p, **_: p),              patch.object(dispatch, "published", side_effect=[self.new["commit"], "c" * 40 if moved else self.new["commit"]]),              patch.object(dispatch, "image_ref", return_value=self.new["image"]),              patch.object(dispatch, "healthy", return_value=True),              patch.object(dispatch, "command", side_effect=command):
            result = dispatch.run_site(self.site, self.root)
        return result, called

    def test_uses_exact_immutable_image(self):
        answer, called = self.drive()
        self.assertEqual(answer["status"], "updated")
        self.assertEqual([x[0] for x in called], ["preflight", "inspect", "apply", "inspect"])

    def test_failed_apply_rolls_back_exact_checkpoint(self):
        answer, called = self.drive(fail=True)
        self.assertEqual(answer["status"], "rolled-back")
        self.assertEqual([x[0] for x in called], ["preflight", "inspect", "apply", "rollback", "inspect"])

    def test_unverified_rollback_is_labeled_failure(self):
        answer, _ = self.drive(fail=True, rollback_fail=True)
        self.assertEqual(answer["status"], "recovery-unverified")

    def test_changed_main_rejects_mutation(self):
        answer, called = self.drive(moved=True)
        self.assertEqual(answer["status"], "blocked")
        self.assertEqual([x[0] for x in called], ["preflight", "inspect"])

    def test_missing_adapter_means_no_public_or_docker_calls(self):
        with patch.object(dispatch, "checked_file", side_effect=FileNotFoundError), patch.object(dispatch, "get") as get, patch.object(dispatch,"command") as command:
            self.assertEqual(dispatch.run_site(self.site, self.root)["status"], "blocked")
            get.assert_not_called()
            command.assert_not_called()

    def test_no_push_pr_is_not_a_publication(self):
        sha = "a" * 40
        with patch.object(dispatch, "get", side_effect=[{"sha": sha}, {"workflow_runs": [{"head_branch": "main", "conclusion": "success", "event": "pull_request", "head_sha": sha}]}]):
            with self.assertRaises(ValueError):
                dispatch.published("rainbowbutterflies")
