"""Answer a waiting chat on the CPU while the GPU draws a picture.

Off unless KR_TEXT_CPU_WHILE_DRAWING=1: its speed and memory use on the home
computer are not measured yet. A picture is never stopped, slowed on the GPU or
moved: this lane holds no GPU lease because it uses no GPU, and the executor
unloads a model that took any GPU memory before it answers.

It runs only while a picture is being drawn, takes only chat-priority jobs, one
at a time, and only with enough free memory. After the picture it finishes the
reply in hand and takes no more; the GPU batch waits for that (`busy`).
"""

from contextlib import contextmanager, nullcontext
import os
import threading

from relay_text_executor import GpuUsed, UnsafeEngineState
from relay_text_job import LeaseLost, run_one_text_job

POLL_S = 2
MAX_FAILURES = 2


def enabled_from_env(env=None):
    env = os.environ if env is None else env
    return str(env.get("KR_TEXT_CPU_WHILE_DRAWING", "")).strip().lower() in ("1", "true", "yes", "on")


def min_free_ram_from_env(env=None):
    env = os.environ if env is None else env
    try:
        value = int(str(env.get("KR_TEXT_CPU_MIN_FREE_RAM_MIB", "")).strip() or 10240)
    except ValueError:
        value = 10240
    return max(value, 8192)


def cpu_threads(count=None):
    """Leave ComfyUI, the relay and the desktop some of the processor."""
    return max(2, (count or os.cpu_count() or 4) // 2 - 1)


class CpuTextLane:
    def __init__(self, *, worker_id, post, executor, inventory, supported, free_ram_mib,
                 log, min_priority=80, min_free_ram_mib=10240, run_job=run_one_text_job):
        self.worker_id, self.post, self.executor = worker_id, post, executor
        self.inventory, self.supported, self.free_ram_mib = inventory, supported, free_ram_mib
        self.log, self.min_priority, self.min_free_ram_mib = log, min_priority, min_free_ram_mib
        self.run_job = run_job
        self.stopped = None
        self.failures = 0
        self.rest_until_next_picture = False
        self._drawing = threading.Event()
        self._answering = threading.Lock()
        self._thread = None

    @contextmanager
    def drawing(self):
        self.rest_until_next_picture = False
        self._drawing.set()
        try:
            yield
        finally:
            self._drawing.clear()

    def busy(self):
        return self._answering.locked()

    def _stop(self, reason):
        self.stopped = reason
        self.log(f"cpu chat: off until the relay restarts ({reason})")

    def tick(self):
        """At most one reply. Returns the job outcome, or None when idle."""
        with self._answering:
            # Checked under the lock: after the picture, busy() is final.
            if (self.stopped or self.rest_until_next_picture or not self._drawing.is_set()
                    or not self.supported()):
                return None
            models = list(self.inventory())
            if not models:
                return None
            try:
                if self.free_ram_mib() < self.min_free_ram_mib:
                    return None
            except Exception as error:  # noqa: BLE001 - no reading, no admission
                self._stop(f"free memory unreadable: {type(error).__name__}")
                return None
            try:
                outcome = self.run_job(
                    enabled=True, admission=lambda: nullcontext(True), post=self.post,
                    execute=self.executor, worker_id=self.worker_id,
                    models={"ollama": models}, log=self.log, min_priority=self.min_priority)
            except GpuUsed:
                self._stop("the model asked for GPU memory")
                return "gpu-used"
            except UnsafeEngineState as error:
                self._stop(str(error))
                return "unsafe"
            except LeaseLost:
                return "lost"
            if outcome == "failed":
                # Keep the job's remaining tries for the GPU.
                self.rest_until_next_picture = True
                self.failures += 1
                if self.failures >= MAX_FAILURES:
                    self._stop("two failed answers")
            elif outcome == "done":
                self.failures = 0
                self.log("cpu chat: answered while a picture was being drawn")
            return outcome

    def start(self):
        if self._thread is not None:
            return
        pause = threading.Event()

        def loop():
            while not self.stopped:
                self._drawing.wait()
                try:
                    outcome = self.tick()
                except Exception as error:  # noqa: BLE001 - never reaches the art loop
                    self.log(f"cpu chat: {type(error).__name__}")
                    outcome = None
                if outcome not in ("done", "cancelled", "expired"):
                    pause.wait(POLL_S)

        self._thread = threading.Thread(target=loop, name="cpu-text-lane", daemon=True)
        self._thread.start()


def build_from_env(*, worker_id, post, inventory, supported, host, policy, log, env=None):
    if not enabled_from_env(env):
        return None
    from relay_text_executor import OllamaExecutor

    lane = CpuTextLane(
        worker_id=f"{worker_id[:76]}-cpu", post=post,
        executor=OllamaExecutor(log=log, cpu_threads=cpu_threads()),
        inventory=inventory, supported=supported, free_ram_mib=host.ram_free_mib, log=log,
        min_priority=policy.interactive_priority, min_free_ram_mib=min_free_ram_from_env(env))
    log(f"cpu chat: on while pictures are drawn ({cpu_threads()} threads, "
        f"needs {lane.min_free_ram_mib} MiB free memory)")
    lane.start()
    return lane
