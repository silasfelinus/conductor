"""The hand-run check: one relay left, and an honest reply/picture timing."""
import subprocess
import sys
import threading
import time
from pathlib import Path
import urllib.error

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import reply_check as rc
from relay_text_executor import GpuUsed


class FakeBox:
    def __init__(self, relays=(1,), leftovers=(), busy=0, pictures=(), history=None, ram=20000):
        self.now, self.running, self.leftovers = 0.0, list(relays), set(leftovers)
        self.busy, self.pictures, self.ram = busy, list(pictures), ram
        self.saved, self.calls, self.stopped = history or {}, [], False
        self.lock = threading.Lock()

    def clock(self):
        return self.now

    def sleep(self, seconds):
        with self.lock:
            self.now += seconds
        time.sleep(0.001)  # let the picture watcher run

    def relays(self):
        return list(self.running)

    def pm2(self, action):
        self.calls.append(action)
        if action == "stop":
            self.stopped = True
            self.running = [p for p in self.running if p in self.leftovers]
        else:
            self.stopped = False
            self.running.append(99)
        return True

    def kill(self, pid):
        self.calls.append(f"kill {pid}")
        self.running.remove(pid)
        if not self.stopped:
            self.running.append(pid + 1000)  # PM2 starts it again

    def queued(self):
        self.busy -= 1
        return self.busy >= 0

    def drawing(self):
        for name, start, end in self.pictures:
            if start <= self.now < end:
                return name
        return None

    def history(self):
        return self.saved

    def ram_free_mib(self):
        return self.ram

    def readiness(self):
        self.calls.append("readiness")


def entry(seconds, seed=1, text="a cat", steps=20, ok=True):
    graph = {"1": {"class_type": "KSampler", "inputs": {"seed": seed, "steps": steps, "model": ["2", 0]}},
             "2": {"class_type": "Load", "inputs": {"ckpt_name": "a.safetensors"}},
             "3": {"class_type": "Text", "inputs": {"text": text}}}
    messages = [["execution_start", {"timestamp": 1000}]]
    if ok:
        messages.append(["execution_success", {"timestamp": 1000 + seconds * 1000}])
    return {"prompt": [0, "id", graph, {}, []], "status": {"messages": messages}}


def executor(box, seconds=10, error=None):
    def make(log, cpu_threads):
        assert cpu_threads >= 2  # always processor only

        def run(job, checkpoint):
            box.sleep(seconds)
            if error:
                raise error
            log("text latency: job=1 attempt=1 phase=cold_load ms=4000 residency=cold")
            log("text latency: job=1 attempt=1 phase=executor_first_content ms=6000 residency=cold")
            log("text latency: job=1 attempt=1 phase=generation_complete ms=10000 residency=cold")
            return {"usage": {"promptTokens": 700, "completionTokens": 80}}
        return run
    return make


def test_one_relay_is_left_alone():
    box, said = FakeBox(), []
    assert rc.one_relay(box, said.append)
    assert box.calls == [] and "nothing to clean up" in said[0]


def test_leftover_is_stopped_only_while_pm2_has_the_app_off():
    box, said = FakeBox(relays=(7, 8), leftovers=(7,)), []
    assert rc.one_relay(box, said.append)
    assert box.calls == ["stop", "kill 7", "restart"]
    assert box.running == [99]


def test_waits_for_a_gap_and_gives_up_without_touching_anything():
    box = FakeBox(relays=(7, 8), busy=5)
    assert rc.one_relay(box, lambda _: None)
    assert box.now >= 5
    box = FakeBox(relays=(7, 8), busy=10_000)
    assert not rc.one_relay(box, lambda _: None, wait_s=30)
    assert box.calls == []


def test_an_uncountable_relay_is_never_touched():
    box = FakeBox()
    box.relays = lambda: (_ for _ in ()).throw(subprocess.TimeoutExpired("powershell", 60))
    assert not rc.one_relay(box, lambda _: None)
    assert box.calls == []


def test_relay_is_started_again_when_the_clean_up_breaks():
    box = FakeBox(relays=(7, 8), leftovers=(7,))
    box.kill = lambda pid: (_ for _ in ()).throw(OSError("denied"))
    rc.one_relay(box, lambda _: None)
    assert box.calls == ["stop", "restart"]


def test_same_kind_ignores_words_and_seeds_but_not_steps():
    assert rc.picture_kind(entry(5)) == rc.picture_kind(entry(9, seed=2, text="a dog"))
    assert rc.picture_kind(entry(5)) != rc.picture_kind(entry(5, steps=30))
    history = {"now": entry(30), "a": entry(20, seed=3), "b": entry(22, seed=4),
               "failed": entry(1, ok=False), "other": entry(90, steps=50), "tested": entry(99)}
    assert rc.compare_picture(history, "now", {"now", "tested"}) == (30, [20, 22])


def test_measures_a_reply_against_the_picture(monkeypatch):
    monkeypatch.setattr(rc, "WATCH_S", 0.0005)
    box = FakeBox(pictures=[("now", 5, 40)], history={"now": entry(35), "a": entry(30)})
    said = []
    rc.measure(box, said.append, rounds=1, make_executor=executor(box))
    text = "\n".join(said)
    assert "first word at 6.0s, finished at 10.0s (700 tokens read, 80 written)" in text
    assert "both ran together for 10.0s" in text
    assert "took 35.0s; 1 of the same kind without a reply took 30.0s" in text


@pytest.mark.parametrize("box, words", [
    (FakeBox(), "no picture came along"),
    (FakeBox(pictures=[("now", 0, 50)], ram=9000), "not enough free memory"),
])
def test_does_not_answer_without_a_picture_or_memory(box, words):
    said = []
    rc.measure(box, said.append, wait_s=20, make_executor=lambda **_: pytest.fail("ran"))
    assert words in said[-1]


def test_a_gpu_load_is_reported_and_ends_the_measurement():
    box = FakeBox(pictures=[("now", 0, 50), ("next", 51, 90)], history={"now": entry(50)})
    said = []
    rc.measure(box, said.append, make_executor=executor(box, error=GpuUsed("gpu")))
    assert any("asked for graphics memory" in line for line in said)
    assert not any("MEASURING 2" in line for line in said)


def test_always_ends_with_the_chat_check():
    box, said = FakeBox(), []
    assert rc.main(["--wait-minutes", "1"], box=box, say=said.append) == 0
    assert box.calls == ["readiness"] and said[-1].startswith("FINISHED")


def test_file_names_do_not_count_as_a_relay():
    import re
    assert re.search(rc.RELAY, "python.exe relay_media_agent.py")
    assert not re.search(rc.RELAY, "python.exe reply_check.py")
    assert not re.search(rc.RELAY, "python.exe relay_download_agent.py")


def test_a_slow_comfyui_is_busy_and_a_refused_one_is_off():
    slow, off = FakeBox(), FakeBox()
    slow.queued = lambda: (_ for _ in ()).throw(TimeoutError())
    off.queued = lambda: (_ for _ in ()).throw(urllib.error.URLError(ConnectionRefusedError()))
    assert not rc.wait_for_gap(slow, 10)
    assert rc.wait_for_gap(off, 10)


def test_real_calls_are_shaped_for_windows(monkeypatch):
    seen = []

    def run(args, **options):
        seen.append(args)
        return subprocess.CompletedProcess(args, 0, stdout="35832\r\n26724\r\n")
    monkeypatch.setattr(rc.shutil, "which", lambda name: "C:/npm/" + name)
    box = rc.Box(request=lambda url, timeout: {"queue_running": [[0, "abc", {}, {}, []]]}, run=run)
    assert box.relays() == [35832, 26724]
    assert box.pm2("stop") and seen[-1] == ["C:/npm/pm2.cmd", "stop", "kr-relay"]
    assert box.drawing() == "abc" and box.queued()
    assert "--update-env" not in str(seen)
