from pathlib import Path
import sys

import pytest

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import text_benchmark_harness as h  # noqa: E402

FAST = h.Limits(poll_s=0.001, idle_wait_s=0.05, settle_wait_s=0.05,
                release_wait_s=0.05, trial_timeout_s=0.5)
TRIAL = h.Trial("mock", "qwen3:4b", "classify", "synthetic prompt")


def run(host, engine, limits=FAST):
    return h.run_trial(host, engine, TRIAL, limits, "test")


def kinds(host):
    return [event for event, _ in host.events]


def test_successful_trial_records_metrics_and_restores_art():
    host = h.MockHost()
    result = run(host, h.MockEngine(host, vram=3000))
    assert result.ok and result.release_verified and result.art_resumed
    assert result.peak_vram_used_mib == 3000
    assert result.output_tps == 50.0 and result.min_ram_free_mib == 10000
    assert result.vram_free_before_mib == 12288 and result.vram_free_after_mib == 12288
    assert kinds(host) == ["paused", "comfy_free", "resumed"]
    assert host.queue == {"paused": False, "note": None}


def test_existing_pause_is_never_shared_or_lifted():
    host = h.MockHost()
    host.queue = {"paused": True, "note": "kr-lora-train agent: training"}
    result = run(host, h.MockEngine(host))
    assert not result.ok and "another owner" in result.error
    assert host.events == [] and host.queue["note"].startswith("kr-lora-train")


def test_busy_comfy_times_out_without_free_and_resumes_art():
    host = h.MockHost(busy_polls=10**6)
    result = run(host, h.MockEngine(host))
    assert not result.ok and "did not finish" in result.error
    assert kinds(host) == ["paused", "resumed"]


def test_insufficient_headroom_aborts_before_generation():
    host = h.MockHost(ram_free=1000)
    engine = h.MockEngine(host)
    result = run(host, engine)
    assert not result.ok and "headroom" in result.error
    assert host.engine_vram == 0 and result.trial_s is None
    assert host.queue["paused"] is False


def test_generation_error_still_releases_and_resumes():
    host = h.MockHost()
    result = run(host, h.MockEngine(host, fail="model crashed"))
    assert not result.ok and "model crashed" in result.error
    assert result.release_verified and result.art_resumed


def test_fail_safe_timeout_is_recorded():
    host = h.MockHost()
    limits = h.Limits(poll_s=0.001, idle_wait_s=0.05, settle_wait_s=0.05,
                      release_wait_s=0.05, trial_timeout_s=0.05)
    result = run(host, h.MockEngine(host, delay=0.5), limits)
    assert result.timed_out and not result.ok and "fail-safe" in result.error
    assert result.release_verified


def test_unverified_release_keeps_art_paused_and_stops_series(tmp_path):
    host = h.MockHost()
    engine = h.MockEngine(host, sticky=True)
    trials = [TRIAL, h.Trial("mock", "qwen3:8b", "classify", "x")]
    results = h.run_series(host, lambda _: engine, trials, FAST, "test", lock_path=tmp_path / "lock")
    assert len(results) == 1
    assert not results[0].ok and "art left paused" in results[0].error
    assert host.queue == {"paused": True, "note": "kr-text-bench test"}
    assert not (tmp_path / "lock").exists()


def test_pause_replaced_by_another_owner_is_not_lifted():
    host = h.MockHost()

    class Hijack(h.MockEngine):
        def generate(self, trial):
            host.queue = {"paused": True, "note": "operator maintenance"}
            return super().generate(trial)
    result = run(host, Hijack(host))
    assert result.ok and result.release_verified and not result.art_resumed
    assert host.queue == {"paused": True, "note": "operator maintenance"}


def test_host_lock_is_exclusive_and_never_stolen(tmp_path):
    lock = tmp_path / "gpu.lock"
    with h.HostLock(lock):
        with pytest.raises(h.HandoffAborted):
            with h.HostLock(lock):
                pass
    assert not lock.exists()
    lock.write_text("stale")
    with pytest.raises(h.HandoffAborted):
        with h.HostLock(lock):
            pass
    assert lock.read_text() == "stale"


def test_ollama_adapter_metrics_and_keep_alive_zero():
    calls = []

    def request(url, body=None, timeout=30):
        calls.append((url, body))
        if url.endswith("/api/ps"):
            return {"models": []}
        if body.get("prompt") is None:
            return {}
        return {"load_duration": 2_000_000_000, "prompt_eval_count": 40,
                "prompt_eval_duration": 100_000_000, "eval_count": 64,
                "eval_duration": 1_000_000_000, "response": "ok"}
    engine = h.OllamaEngine(request=request)
    metrics = engine.generate(h.Trial("ollama", "qwen3:4b", "classify", "p", {"num_ctx": 4096}))
    assert metrics["load_s"] == 2.0 and metrics["prompt_tps"] == 400.0 and metrics["output_tps"] == 64.0
    assert calls[0][1]["keep_alive"] == 0 and calls[0][1]["stream"] is False
    engine.unload()
    assert calls[-1][1] == {"model": "qwen3:4b", "keep_alive": 0}
    assert engine.loaded() is False


def test_loopback_only():
    with pytest.raises(ValueError):
        h._loopback_json("http://ferngrotto.example:11434/api/ps")


def test_live_mode_is_hard_disabled(capsys):
    assert h.LIVE_EXECUTION_ENABLED is False
    assert h.main(["--live"]) == 2
    assert "disabled" in capsys.readouterr().err


def test_simulation_cli_runs_full_handoff(capsys):
    assert h.main(["--simulate"]) == 0
    assert '"release_verified": true' in capsys.readouterr().out


def test_nvidia_smi_parse_first_gpu():
    assert h.parse_nvidia_smi("10607, 1681\n") == (10607, 1681)


def test_live_host_uses_loopback_and_canonical_queue(monkeypatch):
    calls = []

    def request(url, body=None, timeout=30):
        calls.append((url, body))
        if url.endswith("/queue"):
            return {"queue_running": [["job"]], "queue_pending": []}
        if url.endswith("/api/ps"):
            return {"models": [{"name": "qwen3:4b"}]}
        return {}

    class Proc:
        stdout = "5009, 7279\n"
    host = h.LiveHost(request=request, run=lambda *a, **k: Proc())
    assert host.comfy_idle() is False
    host.comfy_free()
    assert calls[-1] == ("http://127.0.0.1:8188/free", {"unload_models": True, "free_memory": True})
    assert host.gpu_memory() == (5009, 7279)
    assert host.ollama_loaded() is True
    monkeypatch.delenv("KR_RELAY_TOKEN", raising=False)
    with pytest.raises(h.HandoffAborted):
        host.queue_state()


def test_live_host_treats_stopped_comfy_as_idle():
    def request(url, body=None, timeout=30):
        raise ConnectionRefusedError()
    host = h.LiveHost(request=request)
    assert host.comfy_idle() is True and host.ollama_loaded() is False
