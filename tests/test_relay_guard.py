"""The relay's own guards: one process per agent, and a hung loop restarts."""
import subprocess
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parents[1] / "ops/home-server"
sys.path.insert(0, str(HOME))
import relay_guard as guard


def test_second_relay_waits_until_the_first_process_is_gone(tmp_path):
    path = tmp_path / "relay.lock"
    code = (f"import sys; sys.path.insert(0, {str(HOME)!r})\n"
            "import relay_guard as g\n"
            f"lock = g.sole_relay('box', print, lock=g.relay_lock('box', {str(path)!r}))\n"
            "print('held', flush=True); sys.stdin.read()")
    first = subprocess.Popen([sys.executable, "-c", code], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, text=True)
    try:
        assert first.stdout.readline().strip() == "held"
        lines, waits = [], []

        def sleep(_seconds):
            waits.append(1)
            if len(waits) == 3:
                first.kill()  # a crash, not a clean exit
                first.wait()

        lock = guard.sole_relay("box", lines.append,
                                lock=guard.relay_lock("box", path), sleep=sleep)
        assert lock.held and len(waits) >= 3
        assert f"pid {first.pid}" in lines[0] and len(lines) == 2
        lock.release()
    finally:
        first.kill()
        first.wait()


def test_unusable_lock_file_never_stops_the_relay(tmp_path):
    blocker = tmp_path / "file"
    blocker.write_text("x", encoding="utf-8")
    lines = []
    assert guard.sole_relay("box", lines.append,
                            lock=guard.relay_lock("box", blocker / "relay.lock")) is None
    assert "continuing" in lines[0]


def test_agent_ids_become_separate_safe_file_names(monkeypatch, tmp_path):
    monkeypatch.setenv("KR_GPU_LEASE_FILE", str(tmp_path / "gpu.lease"))
    one, two = guard.relay_lock("box/one"), guard.relay_lock("box-two")
    assert one.path.parent == tmp_path and one.path != two.path
    assert one.path.name == "relay-box-one.lock"


class Watch:
    def __init__(self, limit_s=1800):
        self.t, self.codes, self.lines, self.dumps = 0.0, [], [], []
        self.watch = guard.LoopWatch(
            self.lines.append, limit_s, clock=lambda: self.t,
            leave=self.codes.append, dump=lambda: self.dumps.append(1))

    def run(self, seconds, step=30):
        for _ in range(int(seconds / step)):
            self.t += step
            self.watch.check()


def test_hung_loop_exits_so_pm2_restarts_it():
    rig = Watch()
    rig.run(1770)
    assert not rig.codes
    rig.run(60)
    assert rig.codes[0] == 70 and rig.dumps and "not moved" in rig.lines[0]


def test_moving_loop_and_long_render_are_left_alone():
    rig = Watch()
    for _ in range(10):
        rig.run(1200)
        rig.watch.beat()
    with rig.watch.working():
        rig.run(4 * 3600)
    rig.run(1200)
    assert not rig.codes


def test_computer_sleep_is_not_a_hang():
    rig = Watch()
    rig.run(600)
    rig.t += 5 * 3600
    rig.watch.check()
    assert not rig.codes


def test_limit_can_be_turned_off_but_not_set_dangerously_low():
    assert guard.stall_limit_from_env({}) == 1800
    assert guard.stall_limit_from_env({"KR_RELAY_STALL_SECONDS": "60"}) == 1800
    assert guard.stall_limit_from_env({"KR_RELAY_STALL_SECONDS": "0"}) == 0
    rig = Watch(limit_s=0)
    rig.run(9000)
    assert not rig.codes and rig.watch.start() is None
