"""Host-wide exclusive GPU lease shared by every local GPU consumer (t-017).

One lock file, one owner at a time: the art relay (per art job, including art-only mode), the TextJob scheduler (per bounded text batch),
the LoRA trainer (per training) and the exclusive benchmark window. The lock is
an OS byte-range lock (msvcrt on Windows, flock on POSIX), so a crashed holder
releases it with its process; nobody ever needs to steal a stale lease. A
sidecar JSON names the current holder for diagnostics only; the OS lock is the
truth and a stale sidecar is ignored.

A mesh attempt may outlive its relay process inside ComfyUI. A durable mesh
reservation supplements (never replaces) the OS lock: normal consumers cannot
acquire it until the same relay reconciles the recorded attempt.

No network, secrets or engine control here.
"""

from contextlib import contextmanager
import json
import os
import re
import tempfile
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

    @property
    def mesh_reservation_path(self):
        return self.path.with_name(self.path.name + ".mesh.json")

    @staticmethod
    def _valid_mesh_attempt(attempt):
        return isinstance(attempt, str) and re.fullmatch(
            r"artjob-[1-9][0-9]{0,15}-attempt-[1-9][0-9]{0,15}", attempt
        ) is not None

    def mesh_reservation(self):
        """Read the durable guard. Corruption is an unsafe state, not absence."""
        try:
            with self.mesh_reservation_path.open("rb") as stream:
                raw = stream.read(4097)
        except FileNotFoundError:
            return None
        if len(raw) > 4096:
            raise ValueError("Oversized GPU mesh reservation")
        value = json.loads(raw)
        if (not isinstance(value, dict)
                or set(value) != {"version", "owner", "attemptId"}
                or type(value["version"]) is not int or value["version"] != 1
                or not isinstance(value["owner"], str)
                or not value["owner"].strip() or len(value["owner"]) > 80
                or not self._valid_mesh_attempt(value["attemptId"])):
            raise ValueError("Invalid GPU mesh reservation")
        return value

    def _mesh_identity(self, attempt_id):
        if not self._valid_mesh_attempt(attempt_id):
            raise ValueError("Invalid mesh attempt ID")
        return {"version": 1, "owner": self.owner, "attemptId": attempt_id}

    def reserve_mesh(self, attempt_id):
        """Persist intent under the existing OS lease before submitting a prompt.

        A process death may leave a live Comfy prompt. Never remove this guard
        in a context-manager finally block or in generic restart cleanup.
        """
        if not self.held:
            raise RuntimeError("Mesh reservation requires the held GPU lease")
        expected = self._mesh_identity(attempt_id)
        existing = self.mesh_reservation()
        if existing is not None:
            if existing != expected:
                raise RuntimeError("GPU reserved by a different mesh attempt")
            return
        # Only the OS lease holder can publish. Complete the marker before
        # replacing its absent destination so a crash before submission does
        # not leave a partially written reservation.
        temporary = None
        try:
            with tempfile.NamedTemporaryFile(
                dir=self.path.parent, prefix=".mesh-reservation-", delete=False
            ) as stream:
                temporary = Path(stream.name)
                stream.write(json.dumps(expected).encode("utf-8"))
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, self.mesh_reservation_path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def clear_mesh_reservation(self, attempt_id, *, reconciled):
        """Only the recovering owner may clear after verified terminal outcome.

        The caller must establish that its exact prompt has stopped and the
        durable server outcome is recorded. This primitive cannot observe
        ComfyUI or the server by itself.
        """
        if not self.held or reconciled is not True:
            raise RuntimeError("Mesh release requires held lease and reconciled outcome")
        if self.mesh_reservation() != self._mesh_identity(attempt_id):
            raise RuntimeError("Mesh reservation does not match this attempt")
        self.mesh_reservation_path.unlink()

    def try_acquire(self, purpose, *, mesh_recovery=None):
        if self._fd is not None:
            raise RuntimeError("GPU lease already held by this holder")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_CREAT | os.O_RDWR, 0o600)
        try:
            _lock(fd)
        except OSError:
            os.close(fd)
            return False
        # Read while holding the OS lock, so a reservation cannot appear
        # between the guard check and acquisition by a different consumer.
        try:
            reservation = self.mesh_reservation()
            allowed = (reservation is None and mesh_recovery is None) or (
                reservation is not None
                and mesh_recovery is not None
                and reservation == self._mesh_identity(mesh_recovery)
            )
        except (OSError, ValueError):
            allowed = False
        if not allowed:
            try:
                _unlock(fd)
            finally:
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

    def acquire(self, purpose, timeout_s, poll_s=5.0, should_stop=None, *,
                mesh_recovery=None):
        deadline = self.clock() + max(0.0, timeout_s)
        while True:
            if self.try_acquire(purpose, mesh_recovery=mesh_recovery):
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
    def hold(self, purpose, timeout_s=0.0, poll_s=5.0, should_stop=None, *,
             mesh_recovery=None):
        """Yields True while held, False if the lease could not be taken."""
        got = (self.try_acquire(purpose, mesh_recovery=mesh_recovery)
               if timeout_s <= 0
               else self.acquire(purpose, timeout_s, poll_s, should_stop,
                                 mesh_recovery=mesh_recovery))
        try:
            yield got
        finally:
            if got:
                self.release()
