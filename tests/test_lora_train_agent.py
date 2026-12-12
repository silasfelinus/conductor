"""kr-lora-train: the pure pieces of the LoRA Studio training agent.

The agent turns a LoRA Studio request (settings already clamped by kind_robots
utils/loraTraining.ts) into a kohya sd-scripts command on the render box. These
tests pin the parts that went wrong in the hand-run Zuzu trainings
(projects/comic-creator/docs/lora-training.md): an absolute image_dir, a U-Net
only SDXL run on 12 GB, and progress that reaches the site.
"""
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "ops" / "home-server"))

import lora_train_agent as agent  # noqa: E402


def training(**overrides):
    base = {
        "id": 7,
        "trigger": "skkate",
        "version": 1,
        "outputName": "skkate_v1",
        "classWord": "woman",
        "kind": "CHARACTER",
        "architecture": "SDXL",
        "baseModel": "Illustrious/arthemyWesternArt_v30.safetensors",
        "settings": {
            "epochs": 10,
            "repeats": 10,
            "networkDim": 16,
            "networkAlpha": 8,
            "learningRate": 0.0001,
            "textEncoderLearningRate": 0,
            "resolution": 1024,
            "batchSize": 1,
            "optimizer": "AdamW8bit",
            "lrScheduler": "cosine",
            "saveEveryNEpochs": 2,
            "flipAugment": False,
            "shuffleCaption": False,
            "keepTokens": 1,
            "noiseOffset": 0,
            "minSnrGamma": 5,
            "seed": 42,
        },
        "images": [{"file": f"{n}.png", "caption": "skkate, woman", "url": f"/x/{n}"} for n in range(17)],
    }
    base.update(overrides)
    return base


class TrainingWindowTest(unittest.TestCase):
    def test_empty_window_is_any_time(self):
        self.assertTrue(agent.within_hours("", 13))

    def test_window_wraps_midnight(self):
        self.assertTrue(agent.within_hours("22-7", 23))
        self.assertTrue(agent.within_hours("22-7", 3))
        self.assertFalse(agent.within_hours("22-7", 12))

    def test_daytime_window(self):
        self.assertTrue(agent.within_hours("9-17", 9))
        self.assertFalse(agent.within_hours("9-17", 17))


class DatasetTest(unittest.TestCase):
    def test_subset_folder_follows_kohya_repeats_naming(self):
        self.assertEqual(agent.subset_dir_name(training()), "10_skkate woman")

    def test_dataset_toml_uses_absolute_image_dir(self):
        toml = agent.dataset_toml(training(), "D:/ai/lora-train/7-skkate_v1/img/10_skkate woman")
        self.assertIn("image_dir = 'D:/ai/lora-train/7-skkate_v1/img/10_skkate woman'", toml)
        self.assertIn("num_repeats = 10", toml)
        self.assertIn("flip_aug = false", toml)
        self.assertIn("enable_bucket = true", toml)

    def test_steps_match_the_zuzu_sets(self):
        self.assertEqual(agent.total_steps(training()), 1700)


class CommandTest(unittest.TestCase):
    def test_sdxl_trains_unet_only_with_cached_text_encoder(self):
        cmd = agent.train_command(training(), "base.safetensors", "dataset.toml", "out", sd_scripts="D:/ai/sd-scripts")
        self.assertIn("sdxl_train_network.py", cmd)
        self.assertIn("--network_train_unet_only", cmd)
        self.assertIn("--cache_text_encoder_outputs", cmd)
        self.assertIn("--gradient_checkpointing", cmd)
        self.assertEqual(cmd[cmd.index("--output_name") + 1], "skkate_v1")
        self.assertEqual(cmd[cmd.index("--network_dim") + 1], "16")
        self.assertEqual(cmd[cmd.index("--lr_warmup_steps") + 1], "85")
        self.assertNotIn("--text_encoder_lr", cmd)

    def test_text_encoder_learning_rate_turns_on_text_encoder_training(self):
        settings = dict(training()["settings"], textEncoderLearningRate=0.00005)
        cmd = agent.train_command(training(architecture="SD15", settings=settings), "b", "d", "o")
        self.assertIn("train_network.py", cmd)
        self.assertIn("--text_encoder_lr", cmd)
        self.assertNotIn("--network_train_unet_only", cmd)

    def test_flux_refuses_without_text_encoders(self):
        original = (agent.FLUX_CLIP_L, agent.FLUX_T5XXL, agent.FLUX_AE)
        agent.FLUX_CLIP_L = agent.FLUX_T5XXL = agent.FLUX_AE = ""
        try:
            with self.assertRaises(agent.TrainingError):
                agent.train_command(training(architecture="FLUX"), "b", "d", "o")
        finally:
            agent.FLUX_CLIP_L, agent.FLUX_T5XXL, agent.FLUX_AE = original

    def test_flux_uses_fp8_and_block_swap_for_12gb(self):
        original = (agent.FLUX_CLIP_L, agent.FLUX_T5XXL, agent.FLUX_AE)
        agent.FLUX_CLIP_L, agent.FLUX_T5XXL, agent.FLUX_AE = "clip_l", "t5", "ae"
        try:
            cmd = agent.train_command(training(architecture="FLUX"), "flux1-dev.safetensors", "d", "o")
        finally:
            agent.FLUX_CLIP_L, agent.FLUX_T5XXL, agent.FLUX_AE = original
        self.assertIn("flux_train_network.py", cmd)
        self.assertIn("networks.lora_flux", cmd)
        self.assertIn("--fp8_base", cmd)
        self.assertIn("--blocks_to_swap", cmd)


class BaseModelTest(unittest.TestCase):
    def test_sdxl_base_resolves_under_checkpoints(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "checkpoints" / "Illustrious" / "arthemyWesternArt_v30.safetensors"
            path.parent.mkdir(parents=True)
            path.write_bytes(b"x")
            self.assertEqual(agent.resolve_base_model(training(), root), path)

    def test_flux_base_resolves_under_diffusion_models(self):
        resolved = agent.resolve_base_model(training(architecture="FLUX", baseModel="flux1-dev.safetensors"), "/m")
        self.assertEqual(resolved.as_posix(), "/m/diffusion_models/flux1-dev.safetensors")

    def test_traversal_is_refused(self):
        with self.assertRaises(agent.TrainingError):
            agent.resolve_base_model(training(baseModel="../../secrets.safetensors"), "/m")


class ProgressTest(unittest.TestCase):
    def test_tqdm_step_line(self):
        state = {}
        moved = agent.parse_progress(
            "steps:  12%|\u2588\u258f        | 204/1700 [07:08<52:20,  2.10s/it, avr_loss=0.0912]", state
        )
        self.assertTrue(moved)
        self.assertEqual((state["step"], state["totalSteps"]), (204, 1700))
        self.assertAlmostEqual(state["secondsPerStep"], 2.10)
        self.assertAlmostEqual(state["loss"], 0.0912)

    def test_fast_steps_report_seconds_per_step(self):
        state = {}
        agent.parse_progress("steps:  50%|#####     | 50/100 [00:20<00:20,  2.50it/s, avr_loss=0.1]", state)
        self.assertAlmostEqual(state["secondsPerStep"], 0.4)

    def test_epoch_line(self):
        state = {}
        agent.parse_progress("epoch 3/10", state)
        self.assertEqual((state["epoch"], state["totalEpochs"]), (3, 10))

    def test_zero_step_line_does_not_crash(self):
        state = {}
        self.assertFalse(agent.parse_progress("steps:   0%|          | 0/1700 [00:00<?, ?it/s]", state))


class ImportResultTest(unittest.TestCase):
    def test_matches_by_hash_first(self):
        result = {"resources": [{"id": 1, "hash": "aaa"}, {"id": 2, "hash": "bbb"}]}
        self.assertEqual(agent.resource_id_from_import(result, "bbb", "skkate_v1"), 2)

    def test_falls_back_to_output_name(self):
        result = {"resources": [{"id": 1, "localPath": "SDXL/SFW/other.safetensors"}, {"id": 3, "localPath": "Illustrious/SFW/skkate_v1.safetensors"}]}
        self.assertEqual(agent.resource_id_from_import(result, None, "skkate_v1"), 3)

    def test_ambiguous_result_returns_none(self):
        result = {"resources": [{"id": 1}, {"id": 2}]}
        self.assertIsNone(agent.resource_id_from_import(result, None, "skkate_v1"))


if __name__ == "__main__":
    unittest.main()


class SharedGpuLeaseTests(unittest.TestCase):
    """t-017: the trainer also takes the host-wide lease that fences TextJob
    batches (Ollama), which the ComfyUI idle check cannot see."""

    class Reporter:
        cancelled = False

        def phase(self, *args):
            pass

        def post(self):
            pass

    def setUp(self):
        import os
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "gpu.lease"
        self.saved = {name: getattr(agent, name) for name in
                      ("queue_control", "set_queue_paused", "comfy_idle", "comfy_json", "pm2")}
        agent.queue_control = lambda: {"paused": False}
        agent.set_queue_paused = lambda paused, note=None: None
        agent.comfy_idle = lambda: True
        agent.comfy_json = lambda *a, **k: None
        agent.pm2 = lambda *a: None
        self.saved_sleep = agent.time.sleep
        agent.time.sleep = lambda s: None
        self.saved_env = os.environ.get("KR_GPU_LEASE_FILE")
        os.environ["KR_GPU_LEASE_FILE"] = str(self.path)

    def tearDown(self):
        import os
        for name, value in self.saved.items():
            setattr(agent, name, value)
        agent.time.sleep = self.saved_sleep
        if self.saved_env is None:
            os.environ.pop("KR_GPU_LEASE_FILE", None)
        else:
            os.environ["KR_GPU_LEASE_FILE"] = self.saved_env
        self.tmp.cleanup()

    def test_training_holds_and_returns_the_shared_lease(self):
        from gpu_lease import GpuLease
        with agent.GpuLease(training(), self.Reporter()):
            self.assertFalse(GpuLease("relay", self.path).try_acquire("text batch"))
        probe = GpuLease("relay", self.path)
        self.assertTrue(probe.try_acquire("text batch"))
        probe.release()

    def test_lease_held_by_a_text_batch_is_a_retryable_wait(self):
        from gpu_lease import GpuLease
        relay_lease = GpuLease("ferngrotto relay", self.path)
        self.assertTrue(relay_lease.try_acquire("text batch qwen3:4b"))
        import types
        import gpu_lease
        ticks = iter(range(0, 10_000, 10))
        fast = types.SimpleNamespace(GpuLease=lambda owner: gpu_lease.GpuLease(
            owner, clock=lambda: next(ticks), sleep=lambda s: None))
        saved, saved_module = agent.IDLE_WAIT_MINUTES, agent.shared_gpu_lease
        agent.IDLE_WAIT_MINUTES = 1
        agent.shared_gpu_lease = fast
        try:
            with self.assertRaises(agent.TrainingError) as caught:
                with agent.GpuLease(training(), self.Reporter()):
                    pass
            self.assertIn("ferngrotto relay", str(caught.exception))
            self.assertTrue(caught.exception.retryable)
        finally:
            agent.IDLE_WAIT_MINUTES = saved
            agent.shared_gpu_lease = saved_module
            relay_lease.release()
