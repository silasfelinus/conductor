"""Serendipity t-027 speech window: art handoff, release and audio metrics."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import comfy_speech_benchmark as speech
import speech_benchmark_window as window
import text_benchmark_harness as h


def test_simulated_window_pauses_renders_and_restores(tmp_path):
    host, report = window.simulate(lock_dir=tmp_path)
    assert report.error is None and report.stopped_early is None
    kinds = [t["kind"] for t in report.trials if t["model"] == "0.6B"]
    assert kinds == ["cold", "warm-0", "warm-0", "warm-0", "warm-0", "unload"]
    assert all(t["ok"] and t["first_audio_s"] is None for t in report.trials)
    assert [c["release_verified"] for c in report.cycles] == [True, True]
    events = [e[0] for e in host.events]
    assert events[0] == "paused" and "live_comfy_stopped" in events
    assert events[-1] == "resumed" and report.art_resumed
    summary = window.summarize(report)
    assert summary["1.7B"]["warm_reply_median_s"] == 1.2
    assert summary["native-sapi"]["reply_median_s"] == 0.3


def test_seeds_are_distinct_and_only_last_render_unloads():
    seeds = []
    for cycle in range(2):
        for size in window.SIZES:
            plan = window.trial_plan(size, cycle, 2)
            seeds += [row[3] for row in plan]
            assert [row[4] for row in plan] == [True] * (len(plan) - 1) + [False]
    assert len(seeds) == len(set(seeds))


def test_node_that_never_releases_is_recorded_process_exit_still_verified(tmp_path):
    host = window._SimHost()
    engine = window._SimEngine(host, tmp_path, sticky=True)
    fast = h.Limits(poll_s=0.01, idle_wait_s=1, settle_wait_s=1, release_wait_s=0.05, trial_timeout_s=5)
    report = window.run_window(host, engine, "t", "test", sizes=("0.6B",), cycles=1, limits=fast,
                               lock_path=tmp_path / "lock", recovery_wait_s=0, sleep=lambda _: None)
    assert report.cycles[0]["node_release_verified"] is False
    assert report.cycles[0]["release_verified"] is True
    assert report.art_resumed


def test_vram_kept_after_process_exit_leaves_art_paused(tmp_path):
    class Stuck(window._SimHost):
        def stop_bench(self):
            self.bench_up = False
            return True

    host = Stuck()
    engine = window._SimEngine(host, tmp_path, sticky=True)
    fast = h.Limits(poll_s=0.01, idle_wait_s=1, settle_wait_s=1, release_wait_s=0.05, trial_timeout_s=5)
    report = window.run_window(host, engine, "t", "test", sizes=("1.7B",), cycles=1, limits=fast,
                               lock_path=tmp_path / "lock", recovery_wait_s=0, sleep=lambda _: None)
    assert report.release_failed
    assert "art left paused" in report.stopped_early
    assert not report.art_resumed
    assert host.queue["paused"] is True


def test_refuses_a_foreign_art_pause(tmp_path):
    host = window._SimHost()
    host.queue = {"paused": True, "note": "lora-train someone"}
    engine = window._SimEngine(host, tmp_path)
    report = window.run_window(host, engine, "t", "test", lock_path=tmp_path / "lock",
                               limits=h.Limits(poll_s=0.01), recovery_wait_s=0, sleep=lambda _: None)
    assert "already paused" in report.stopped_early
    assert report.trials == [] and host.queue["note"] == "lora-train someone"


def test_audio_durations():
    assert window.flac_duration(window._flac_bytes(2.5)) == pytest.approx(2.5)
    wav = (b"RIFF" + (36 + 8000).to_bytes(4, "little") + b"WAVE" + b"fmt " + (16).to_bytes(4, "little")
           + (1).to_bytes(2, "little") + (1).to_bytes(2, "little") + (8000).to_bytes(4, "little")
           + (16000).to_bytes(4, "little") + (2).to_bytes(2, "little") + (16).to_bytes(2, "little")
           + b"data" + (8000).to_bytes(4, "little") + b"\x00" * 8000)
    assert window.wav_duration(wav) == pytest.approx(0.5)
    with pytest.raises(ValueError):
        window.flac_duration(b"ID3" + b"\x00" * 60)


def test_engine_reads_saved_audio_and_rejects_escaping_paths(tmp_path):
    (tmp_path / "serendipity-bench").mkdir()
    (tmp_path / "serendipity-bench" / "a.flac").write_bytes(window._flac_bytes(4.0))
    clock = iter([0.0, 0.5, 2.0, 2.0])
    history = {"p": {"status": {"completed": True, "status_str": "success"},
                     "outputs": {"2": {"audio": [{"filename": "a.flac", "subfolder": "serendipity-bench",
                                                  "type": "output"}]}}}}

    def request(url, body=None, timeout=30):
        return {"prompt_id": "p", "node_errors": {}} if url.endswith("/prompt") else history

    engine = window.SpeechEngine(window._SimHost(), request=request, output_root=tmp_path,
                                 clock=lambda: next(clock), sleep=lambda _: None)
    metrics = engine.render(speech.workflow("0.6B", "reply", "Ryan"))
    assert metrics["full_render_s"] == 2.0 and metrics["audio_duration_s"] == 4.0
    assert metrics["real_time_factor"] == 0.5 and metrics["first_audio_s"] is None
    history["p"]["outputs"]["2"]["audio"][0]["subfolder"] = ".."
    clock = iter([0.0, 0.5, 2.0, 2.0])
    with pytest.raises(ValueError):
        engine.render(speech.workflow("0.6B", "reply", "Ryan"))


def test_extra_model_paths_only_for_snapshots_outside_the_speech_root():
    inside = window.ROOT / "models/TTS/Qwen3-TTS/Qwen3-TTS-12Hz-0.6B-CustomVoice"
    outside = Path("D:/comfy/comfy-fast/models/TTS/Qwen3-TTS/Qwen3-TTS-12Hz-1.7B-CustomVoice")
    assert window.extra_paths_yaml({"0.6B": inside}) == ""
    text = window.extra_paths_yaml({"0.6B": inside, "1.7B": outside})
    assert "base_path: D:/comfy/comfy-fast" in text and "tts: models/TTS" in text


def test_live_mode_refuses_without_authorization(monkeypatch):
    monkeypatch.setattr(window.sys, "platform", "win32")
    assert window.main(["--live"]) == 2


def test_stop_bench_kills_the_launcher_tree_and_waits_for_the_port(monkeypatch, tmp_path):
    calls, ports = [], iter([True, True, False, False])

    class Proc:
        pid = 4242
        done = False

        def poll(self):
            return 0 if self.done else None

        def wait(self, timeout=None):
            self.done = True

    host = window.SpeechHost.__new__(window.SpeechHost)
    host.bench = Proc()
    monkeypatch.setattr(window.subprocess, "run", lambda cmd, **k: calls.append(cmd))
    monkeypatch.setattr(window.tbw, "port_open", lambda port: next(ports))
    assert host.stop_bench(clock=lambda: 0, sleep=lambda _: None) is True
    assert calls == [["taskkill", "/F", "/T", "/PID", "4242"]]


def test_model_folder_check_stops_before_art_is_paused(tmp_path, monkeypatch):
    good = tmp_path / "good"
    good.mkdir()
    (good / "config.json").write_text("{}")
    (good / "model.safetensors").write_bytes(b"x")
    window.check_model_dirs([good])
    with pytest.raises(h.HandoffAborted, match="no model.safetensors"):
        (tmp_path / "half").mkdir()
        (tmp_path / "half" / "config.json").write_text("{}")
        window.check_model_dirs([tmp_path / "half"])

    def denied(path):
        raise PermissionError(13, "Access is denied")
    monkeypatch.setattr(window.os, "listdir", denied)
    with pytest.raises(h.HandoffAborted, match="icacls"):
        window.check_model_dirs([good])


def test_stray_comfyui_on_8188_stops_the_window_and_is_named(monkeypatch):
    host = window.SpeechHost.__new__(window.SpeechHost)
    monkeypatch.setattr(window.tbw.WindowHost, "stop_live_comfy", lambda self: None)
    monkeypatch.setattr(window.tbw, "port_open", lambda port: port == 8188)
    monkeypatch.setattr(window, "listening_pid", lambda port: "12148")
    t = iter(range(0, 1000, 10))
    with pytest.raises(h.HandoffAborted, match="PID 12148"):
        host.stop_live_comfy(clock=lambda: next(t), sleep=lambda _: None)


def test_listening_pid_reads_netstat():
    class Done:
        stdout = ("  TCP    0.0.0.0:8187    0.0.0.0:0    LISTENING    1\n"
                  "  TCP    127.0.0.1:8188  0.0.0.0:0    LISTENING    12148\n")
    assert window.listening_pid(8188, run=lambda *a, **k: Done()) == "12148"
    assert window.listening_pid(9999, run=lambda *a, **k: Done()) is None
