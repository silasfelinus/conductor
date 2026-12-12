"""Host-wide exclusive GPU lease shared by every local GPU consumer (t-017).

One lock file, one owner at a time: the art relay (per art job, only when the
shared scheduler is enabled), the TextJob scheduler (per bounded text batch),
the LoRA trainer (per training) and the exclusive benchmark window. The lock is
an OS byte-range lock (msvcrt on Windows, flock on POSIX), so a crashed holder
releases it with its process; nobody ever needs to steal a stale lease. A
sidecar JSON names the current holder for diagnostics only; the OS lock is the
truth and a stale sidecar is ignored.

No network, secrets or engine control here.
"""

from contextlib import contextmanager
import json
import os
from pathlib import Path
import time

if os.name == "nt":  # pragma: no cover - exercised on Ferngrotto
    import msvcrt
else:
    import fcntl


def default_lease_path():
    configured = os.environ.get("KR_GPU_LEASE_FILE", "").strip()
    if configured:
        return Path(configured)
    return Path.home() / ".kind-robots" / "gpu.lease"


def _lock(fd):
    if os.name == "nt":  # pragma: no cover
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    else:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)


def _unlock(fd):
    if os.name == "nt":  # pragma: no cover
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    else:
        fcntl.flock(fd, fcntl.LOCK_UN)


class GpuLease:
    """Non-reentrant exclusive lease. Every acquire is non-blocking at the OS
    level; `acquire` polls with a deadline and an optional stop predicate."""

    def __init__(self, owner, path=None, clock=time.monotonic, sleep=time.sleep):
        if not isinstance(owner, str) or not owner.strip():
            raise ValueError("GPU lease owner required")
        self.owner = owner.strip()[:80]
        self.path = Path(path) if path else default_lease_path()
        self.sidecar = self.path.with_name(self.path.name + ".owner.json")
        self.clock, self.sleep = clock, sleep
        self._fd = None
        self.purpose = None

    @property
    def held(self):
        return self._fd is not None

    def try_acquire(self, purpose):
        if self._fd is not None:
            raise RuntimeError("GPU lease already held by this holder")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_CREAT | os.O_RDWR, 0o600)
        try:
            _lock(fd)
        except OSError:
            os.close(fd)
            return False
        self._fd = fd
        self.purpose = str(purpose)[:200]
        try:
            self.sidecar.write_text(json.dumps({
                "owner": self.owner, "purpose": self.purpose,
                "pid": os.getpid(), "since": round(time.time()),
            }), encoding="utf-8")
        except OSError:
            pass  # diagnostics only
        return True

    def acquire(self, purpose, timeout_s, poll_s=5.0, should_stop=None):
        deadline = self.clock() + max(0.0, timeout_s)
        while True:
            if self.try_acquire(purpose):
                return True
            if should_stop is not None and should_stop():
                return False
            if self.clock() >= deadline:
                return False
            self.sleep(poll_s)

    def release(self):
        fd, self._fd = self._fd, None
        if fd is None:
            return
        try:
            self.sidecar.unlink(missing_ok=True)
        except OSError:
            pass
        try:
            _unlock(fd)
        finally:
            os.close(fd)
        self.purpose = None

    def holder(self):
        """Last recorded holder, or None. Diagnostics only: may be stale."""
        try:
            data = json.loads(self.sidecar.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return data if isinstance(data, dict) else None

    @contextmanager
    def hold(self, purpose, timeout_s=0.0, poll_s=5.0, should_stop=None):
        """Yields True while held, False if the lease could not be taken."""
        got = (self.try_acquire(purpose) if timeout_s <= 0
               else self.acquire(purpose, timeout_s, poll_s, should_stop))
        try:
            yield got
        finally:
            if got:
                self.release()
