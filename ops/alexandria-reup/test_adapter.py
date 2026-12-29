import contextlib
import io
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import adapter


class AdapterFixture(unittest.TestCase):
    kind = "kind-robots-adapter"
    rainbow = "rainbow-butterflies-adapter"
    commit = "a" * 40
    iid = "sha256:" + "b" * 64
    frozen = "ghcr.io/silasfelinus/kind_robots@" + iid

    def test_exact_templates_are_fixed_and_inspect_is_narrow(self):
        checkpoint = {"image": self.frozen, "commit": self.commit}
        with patch.object(Path, "is_file", autospec=True, return_value=True) as exists,              patch.object(adapter, "read_docker", return_value="/KindRobots cafepurr " + self.iid) as command,              patch.object(adapter, "image", return_value=(checkpoint, self.iid)),              contextlib.redirect_stdout(io.StringIO()) as receipt:
            self.assertEqual(adapter.adapter(self.kind, ["inspect"]), 0)
            self.assertEqual(json.loads(receipt.getvalue()), checkpoint)
        self.assertIn("my-kindrobots.xml", str(exists.call_args))
        self.assertNotIn(".Config.Env", str(command.call_args))
        self.assertEqual(adapter.SITES[self.rainbow][:2], ("rainbowbutterflies", "my-rainbowbutterflies.xml"))

    def test_unexpected_network_and_missing_template_fail(self):
        with patch.object(Path, "is_file", return_value=True),              patch.object(adapter, "read_docker", return_value="/KindRobots bridge " + self.iid):
            self.assertEqual(adapter.adapter(self.kind, ["inspect"]), 2)
        with patch.object(Path, "is_file", return_value=False), patch.object(adapter, "read_docker") as docker:
            self.assertEqual(adapter.adapter(self.kind, ["inspect"]), 2)
            docker.assert_not_called()

    def test_requires_enrolled_hook_before_deployment(self):
        with patch.object(adapter, "checked_file", side_effect=FileNotFoundError),              patch.object(adapter, "inspect") as inspect, patch.object(adapter.subprocess, "run") as start:
            self.assertEqual(adapter.adapter(self.kind, ["preflight"]), 2)
            self.assertEqual(adapter.adapter(self.kind, ["apply", self.frozen, self.commit]), 2)
            inspect.assert_not_called()
            start.assert_not_called()

    def test_cross_repo_mutable_tag_and_arguments_rejected(self):
        with patch.object(adapter.subprocess, "run") as start:
            self.assertEqual(adapter.adapter(self.rainbow, ["apply", self.frozen, self.commit]), 2)
            self.assertEqual(adapter.adapter(self.kind, ["apply", "ghcr.io/silasfelinus/kind_robots:latest", self.commit]), 2)
            self.assertEqual(adapter.adapter(self.kind, ["apply", self.frozen, self.commit, "--unsafe"]), 2)
            start.assert_not_called()

    def test_exact_matches_before_local_hook(self):
        with patch.object(adapter, "checked_file", return_value=Path("/verified/hook")),              patch.object(adapter, "inspect"),              patch.object(adapter, "image", return_value=({"image": self.frozen, "commit": self.commit}, self.iid)),              patch.object(adapter.subprocess, "run") as start:
            self.assertEqual(adapter.adapter(self.kind, ["rollback", self.frozen, self.commit]), 0)
            self.assertEqual(start.call_args.args[0], [str(Path("/verified/hook")), "rollback", self.frozen, self.commit])
