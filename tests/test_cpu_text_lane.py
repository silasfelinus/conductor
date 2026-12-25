"""Chat on the CPU while a picture is drawn: never the GPU, never in the way."""
import json
import sys
import threading
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cpu_text_lane as lane_module
import gpu_scheduler as gs
from relay_text_executor import GpuUsed, OllamaExecutor
from test_gpu_scheduler import jobs, make
from test_relay_text_executor import Client, JOB, reply, row, stream

CHAT = {**JOB, "request": {**JOB["request"], "format": "text"}}


def lane(**overrides):
    calls, logs = [], []

    def run_job(**kwargs):
        calls.append(kwargs)
        return overrides.get("outcome", "done")

    options = dict(worker_id="box-text-cpu", post=None, executor=None,
                   inventory=lambda: ["qwen3:8b"], supported=lambda: True,
                   free_ram_mib=lambda: 20000, log=logs.append, run_job=run_job)
    options.update({k: v for k, v in overrides.items() if k != "outcome"})
    return lane_module.CpuTextLane(**options), calls, logs


def test_off_by_default():
    assert lane_module.build_from_env(worker_id="w", post=None, inventory=None, supported=None,
                                      host=None, policy=None, log=print, env={}) is None


def test_answers_only_chat_and_only_while_a_picture_is_drawn():
    cpu, calls, _ = lane()
    assert cpu.tick() is None
    with cpu.drawing():
        assert cpu.tick() == "done"
    assert cpu.tick() is None
    assert len(calls) == 1
    assert calls[0]["min_priority"] == 80 and calls[0]["worker_id"] == "box-text-cpu"


@pytest.mark.parametrize("overrides", [
    {"free_ram_mib": lambda: 9000}, {"supported": lambda: False}, {"inventory": lambda: []}])
def test_does_not_claim_without_memory_site_support_or_models(overrides):
    cpu, calls, _ = lane(**overrides)
    with cpu.drawing():
        assert cpu.tick() is None
    assert not calls


def test_failures_leave_the_remaining_tries_to_the_gpu():
    cpu, calls, logs = lane(outcome="failed")
    for _ in range(4):
        with cpu.drawing():
            cpu.tick()
            cpu.tick()
    assert len(calls) == 2 and cpu.stopped and "off" in logs[-1]


def cpu_ollama(size_vram):
    resident = {"models": [{"name": "qwen", "size_vram": size_vram}]}
    return Client([reply({"models": []}), reply({"done": True}), reply(resident),
                   *([stream(row("hi", True))] if size_vram == 0 else []),
                   reply({"done": True}), reply({"models": []})])


def test_cpu_answer_asks_for_no_gpu_layers_and_proves_it():
    client = cpu_ollama(0)
    assert OllamaExecutor(client, cpu_threads=5)(CHAT, lambda **_: None)["text"] == "hi"
    load, chat = (json.loads(client.requests[i][0].data) for i in (1, 3))
    for body in (load, chat):
        assert body["options"]["num_gpu"] == 0 and body["options"]["num_thread"] == 5
    assert load["options"]["num_ctx"] == chat["options"]["num_ctx"]  # no second load
    assert client.requests[3][1] == 180


def test_model_that_took_gpu_memory_is_unloaded_before_it_answers():
    client = cpu_ollama(400_000_000)
    with pytest.raises(GpuUsed):
        OllamaExecutor(client, cpu_threads=5)(CHAT, lambda **_: None)
    paths = [req.full_url.rsplit("/", 1)[1] for req, _ in client.requests]
    assert "chat" not in paths
    assert json.loads(client.requests[3][0].data)["keep_alive"] == 0


def test_gpu_batch_waits_for_the_reply_in_hand(tmp_path):
    sched, api, clock, _ = make(tmp_path, jobs(1, priority=100))
    started, finish = threading.Event(), threading.Event()

    def slow(**_kwargs):
        started.set()
        finish.wait(5)
        return "done"

    sched.cpu_lane, _, _ = lane(run_job=slow)
    with sched.drawing():
        worker = threading.Thread(target=sched.cpu_lane.tick)
        worker.start()
        assert started.wait(5)
    assert sched.turn(art_idle=False) == "hold"
    assert "claim" not in api.calls
    finish.set()
    worker.join(5)
    clock.t += 5
    assert sched.turn(art_idle=False) == "text"


def test_site_must_say_it_filters_by_priority():
    assert gs.parse_summary({"paused": False, "groups": []}, []).min_priority_claims is False
    assert gs.parse_summary({"paused": False, "groups": [], "minPriorityClaims": True},
                            []).min_priority_claims is True
