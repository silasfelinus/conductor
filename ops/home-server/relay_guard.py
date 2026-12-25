"""Two guards for the relay process itself. No network, GPU or engine control.

sole_relay(): one relay per agent on this box. Two copies share a worker id, so
each poll by one ends the leases of the other, and every reply being written is
lost. PM2 can end up running extra copies (2026-12-22).

LoopWatch: PM2 restarts a process that exits, not one that hangs. A loop that
stops moving outside a render exits, so PM2 starts a fresh one.
"""

from contextlib import contextmanager
import faulthandler
import os
import re
import sys
import threading
import time

from gpu_lease import GpuLease, default_lease_path

RELAY_WAIT_S = 5
STALL_DEFAULT_S = 1800  # above a cold load, a longest text job and its delivery


def relay_lock(agent_id, path=None):
    name = re.sub(r"[^A-Za-z0-9._-]", "-", agent_id)[:60] or "relay"
    path = path or default_lease_path().with_name(f"relay-{name}.lock")
    return GpuLease(f"{agent_id} relay process", path=path)


def sole_relay(agent_id, log, *, lock=None, sleep=time.sleep):
    """Wait until this is the only relay, then keep the lock until exit.

    Returns the held lock, or None when the lock file cannot be used at all: a
    broken guard must not stop the relay."""
    lock = lock or relay_lock(agent_id)
    told = False
    while True:
        try:
            if lock.try_acquire("relay process"):
                if told:
                    log("the other relay is gone; taking over")
                return lock
        except OSError as error:
            log(f"relay guard unavailable ({type(error).__name__}); continuing without it")
            return None
        if not told:
            holder = lock.holder() or {}
            log(f"another relay for {agent_id} already runs (pid {holder.get('pid', 'unknown')}); "
                "waiting, so the two do not cancel each other's replies")
            told = True
        sleep(RELAY_WAIT_S)


def stall_limit_from_env(env=None):
    env = os.environ if env is None else env
    try:
        value = int(str(env.get("KR_RELAY_STALL_SECONDS", "")).strip() or STALL_DEFAULT_S)
    except ValueError:
        value = STALL_DEFAULT_S
    return 0 if value <= 0 else max(value, STALL_DEFAULT_S)


class LoopWatch:
    """Never fires during a render: `working()` suspends it, because renders
    have their own timeouts and must not be cut off."""

    def __init__(self, log, limit_s=None, *, interval_s=30, clock=time.monotonic,
                 leave=os._exit, dump=None):
        self.limit_s = stall_limit_from_env() if limit_s is None else limit_s
        self.log, self.interval_s, self.clock = log, interval_s, clock
        self.leave = leave
        self.dump = dump or (lambda: faulthandler.dump_traceback(file=sys.stderr))
        self.busy = 0
        self.moved_at = self.checked_at = clock()

    def beat(self):
        self.moved_at = self.clock()

    @contextmanager
    def working(self):
        self.busy += 1
        try:
            yield
        finally:
            self.busy -= 1
            self.beat()

    def check(self):
        instant = self.clock()
        slept = instant - self.checked_at > self.interval_s * 4
        self.checked_at = instant
        if slept:  # the computer was asleep, not the loop
            self.moved_at = instant
        if not self.limit_s or self.busy or instant - self.moved_at < self.limit_s:
            return False
        self.log(f"relay loop has not moved for {instant - self.moved_at:.0f}s outside a render; "
                 "exiting so PM2 starts a fresh relay")
        try:
            self.dump()
        except Exception:  # noqa: BLE001 - diagnostics only
            pass
        self.leave(70)
        return True

    def start(self):
        if not self.limit_s:
            return None
        pause = threading.Event()

        def loop():
            while not pause.wait(self.interval_s):
                self.check()

        thread = threading.Thread(target=loop, name="relay-loop-watch", daemon=True)
        thread.start()
        return thread
