"""Mesh bridge tests: no production queue or GPU needed."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops" / "home-server"))
import relay_mesh_executor as mesh  # noqa: E402
from relay_subprocess import background_creation_flags

IMAGE = b"\x89PNG\r\n\x1a\nfixture"
JOB = {
    "id": 77, "attempts": 2, "engine": "COMFY", "status": "RUNNING",
    "payload": {"media": "mesh-3d", "mesh3d": {
        "schemaVersion": 1, "profile": "mv-turbo", "referenceArtImageId": 19,
        "seed": 42,
    }},
}


class MeshBridgeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.checkout = self.root / "checkout"
        self.input_root = self.root / "input"
        self.journal = self.root / "journal"
        self.output = self.root / "output"
        for directory in (self.checkout, self.input_root, self.journal, self.output):
            directory.mkdir()
        (self.checkout / "tools").mkdir()
        (self.checkout / "tools" / "mesh-executor.mjs").write_text("// fixture")
        self.reference = self.stage()
        self.calls = []

    def stage(self, job=JOB, image_id=19, raw=IMAGE):
        return mesh.stage_reference(
            job, art_image_id=image_id, raw=raw, input_root=self.input_root
        )

    def bridge(self, run, url="http://127.0.0.1:8188"):
        return mesh.MeshExecutor(
            checkout=self.checkout, input_root=self.input_root,
            journal_root=self.journal, output_root=self.output,
            comfy_url=url, run=run,
        )

    def fake_run(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        packet = json.loads(kwargs["input"])
        request = packet["request"]
        if packet["operation"] == "submit":
            result = {"schemaVersion": 1, "promptId": "p-1",
                      "plan": {**request, "outputKind": "geometry-only"}}
        else:
            result = {"status": "pending", "promptId": "p-1"}
        return subprocess.CompletedProcess(argv, 0, json.dumps(result), "")

    def test_stage_is_immutable_and_source_bound(self):
        self.assertEqual(self.stage(), self.reference)
        self.assertIn(hashlib.sha256(IMAGE).hexdigest(), self.reference)
        self.assertEqual((self.input_root / self.reference).read_bytes(), IMAGE)
        with self.assertRaises(ValueError):
            self.stage(image_id=20)
        with self.assertRaises(ValueError):
            self.stage(raw=b"bad")
        (self.input_root / self.reference).write_bytes(b"bad")
        with self.assertRaises(ValueError):
            self.stage()

    def test_bridge_uses_lease_and_fixed_driver_without_secrets(self):
        bridge = self.bridge(self.fake_run)
        with self.assertRaises(ValueError):
            bridge.invoke("submit", JOB, self.reference, lease_held=False)
        self.assertFalse(self.calls)
        with mock.patch.dict(os.environ, {"KR_RELAY_TOKEN": "test-only", "NODE_OPTIONS": "test"}):
            self.assertEqual(bridge.invoke("submit", JOB, self.reference,
                                           lease_held=True)["promptId"], "p-1")
            self.assertEqual(bridge.invoke("poll", JOB, self.reference,
                                           lease_held=True)["status"], "pending")
        for argv, kwargs in self.calls:
            self.assertEqual(argv[:3], ["node", "--input-type=module", "-e"])
            self.assertFalse(kwargs["shell"])
            self.assertEqual(kwargs["creationflags"], background_creation_flags())
            self.assertNotIn("KR_RELAY_TOKEN", kwargs["env"])
            self.assertNotIn("NODE_OPTIONS", kwargs["env"])
            self.assertEqual(json.loads(kwargs["input"])["request"]["jobId"],
                             "artjob-77-attempt-2")

    def test_windows_bridge_uses_no_console_flag(self):
        self.assertEqual(background_creation_flags("nt"), 0x08000000)
        self.assertEqual(background_creation_flags("posix"), 0)
        with mock.patch.object(mesh, "background_creation_flags", return_value=0x08000000):
            self.bridge(self.fake_run).invoke("submit", JOB, self.reference, lease_held=True)
        self.assertEqual(self.calls[0][1]["creationflags"], 0x08000000)
        self.assertEqual(self.calls[0][1]["stdout"], subprocess.PIPE)
        self.assertEqual(self.calls[0][1]["stderr"], subprocess.PIPE)

    def test_native_exit_is_logged_without_raw_stderr(self):
        run = mock.Mock(return_value=subprocess.CompletedProcess(
            [], 3221226505, "", "private path or token\nMESH_ERROR:reference-not-listed\n"
        ))
        with self.assertRaises(mesh.MeshNativeExit) as caught:
            self.bridge(run).invoke("submit", JOB, self.reference, lease_held=True)
        message = str(caught.exception)
        self.assertIn("0xc0000409", message)
        self.assertIn("reference-not-listed", message)
        self.assertNotIn("private path", message)

    def test_reference_timeout_category_preserved(self):
        run = mock.Mock(return_value=subprocess.CompletedProcess(
            [], 1, "", "private detail\nMESH_ERROR:reference-timeout\n"
        ))
        with self.assertRaises(mesh.MeshReconciliationRequired) as caught:
            self.bridge(run).invoke("submit", JOB, self.reference, lease_held=True)
        self.assertIn("category=reference-timeout", str(caught.exception))
        self.assertNotIn("private detail", str(caught.exception))

    def test_untrusted_job_paths_and_ambiguous_execution_fail_closed(self):
        bridge = self.bridge(self.fake_run)
        with self.assertRaises(ValueError):
            bridge.invoke("submit", JOB, "../ref.png", lease_held=True)
        with self.assertRaises(ValueError):
            self.bridge(self.fake_run, "http://example.com")
        self.assertFalse(self.calls)
        bad = {**JOB, "payload": {**JOB["payload"], "workflow": {}}}
        with self.assertRaises(ValueError):
            self.stage(job=bad)
        timed_out = mock.Mock(side_effect=subprocess.TimeoutExpired("node", 90))
        with self.assertRaises(mesh.MeshReconciliationRequired):
            self.bridge(timed_out).invoke("submit", JOB, self.reference, lease_held=True)
        self.assertEqual(timed_out.call_count, 1)
        malformed = mock.Mock(return_value=subprocess.CompletedProcess([], 0, "{}", ""))
        with self.assertRaises(mesh.MeshReconciliationRequired):
            self.bridge(malformed).invoke("poll", JOB, self.reference, lease_held=True)


if __name__ == "__main__":
    unittest.main()
