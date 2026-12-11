"""Exclusive-GPU benchmark harness for local text engines (text-generation t-014).

One owner at a time: pause new art claims, wait for the in-flight ComfyUI job,
free Comfy VRAM, verify memory headroom, run ONE bounded trial, unload the
engine, verify release and only then resume art. Peak VRAM/RAM, timings and
errors are recorded per trial.

Default is a dry-run plan. ``--simulate`` exercises the full handoff with mock
host and engine objects. Live host execution is hard-disabled
(LIVE_EXECUTION_ENABLED) until t-010 and t-012 are done, t-013 is verified and
an exclusive maintenance window is authorized; t-015 enables and verifies it.
No production writes, no prompts beyond fixed synthetic fixtures, no public
binding and no direct chat path: callers get the GPU only through the lease.
"""
import argparse
from dataclasses import dataclass, field, asdict
import json
import os
from pathlib import Path
import subprocess
import sys
import threading
import time
import urllib.request

LIVE_EXECUTION_ENABLED = False
PAUSE_NOTE_PREFIX = "kr-text-bench"
LOCK_PATH = Path("D:/comfy-text-benchmark/gpu-lease.lock")
OLLAMA = "http://127.0.0.1:11434"


class HandoffAborted(RuntimeError):
    """The GPU could not be taken safely; art was left as found."""


class ReleaseFailed(RuntimeError):
    """The engine did not verifiably release the GPU; art stays paused."""


@dataclass
class Limits:
    idle_wait_s: float = 30 * 60
    settle_wait_s: float = 120
    trial_timeout_s: float = 600
    release_wait_s: float = 120
    poll_s: float = 5
    min_free_vram_mib: int = 6144
    min_free_ram_mib: int = 6144


@dataclass
class Trial:
    engine: str
    model: str
    workload: str
    prompt: str
    options: dict = field(default_factory=dict)


@dataclass
class TrialResult:
    engine: str
    model: str
    workload: str
    ok: bool = False
    timed_out: bool = False
    error: str = None
    wait_idle_s: float = None
    settle_s: float = None
    trial_s: float = None
    release_s: float = None
    load_s: float = None
    prompt_tokens: int = None
    prompt_tps: float = None
    output_tokens: int = None
    output_tps: float = None
    output: str = None
    vram_free_before_mib: int = None
    vram_free_after_mib: int = None
    peak_vram_used_mib: int = None
    min_ram_free_mib: int = None
    release_verified: bool = False
    art_resumed: bool = False


class PeakSampler(threading.Thread):
    """Poll GPU/RAM while a trial runs; keep only the extremes."""

    def __init__(self, host, interval):
        super().__init__(daemon=True)
        self.host, self.interval = host, interval
        self.stop_event = threading.Event()
        self.peak_vram_used = None
        self.min_ram_free = None

    def sample(self):
        try:
            _, used = self.host.gpu_memory()
            ram = self.host.ram_free_mib()
        except Exception:  # a missed sample is not a trial failure
            return
        self.peak_vram_used = used if self.peak_vram_used is None else max(self.peak_vram_used, used)
        self.min_ram_free = ram if self.min_ram_free is None else min(self.min_ram_free, ram)

    def run(self):
        while not self.stop_event.is_set():
            self.sample()
            self.stop_event.wait(self.interval)

    def finish(self):
        self.stop_event.set()
        self.join(timeout=5)
        self.sample()


class HostLock:
    """Host-wide exclusive file lock. A stale lock is never stolen."""

    def __init__(self, path):
        self.path = Path(path)
        self.held = False

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            raise HandoffAborted("another GPU lease holder exists; inspect the lock, do not steal it")
        with os.fdopen(fd, "w") as handle:
            handle.write(f"{os.getpid()} {time.time():.0f}\n")
        self.held = True
        return self

    def __exit__(self, *exc):
        if self.held:
            self.path.unlink(missing_ok=True)
            self.held = False
        return False


class ExclusiveGpuHandoff:
    """Take the GPU from art for exactly one bounded trial."""

    def __init__(self, host, engine, limits, session, clock=time.monotonic, sleep=time.sleep):
        self.host, self.engine, self.limits = host, engine, limits
        self.note = f"{PAUSE_NOTE_PREFIX} {session}"
        self.clock, self.sleep = clock, sleep
        self.paused_here = False

    def wait_for(self, condition, timeout, message):
        deadline = self.clock() + timeout
        while True:
            if condition():
                return
            if self.clock() > deadline:
                raise HandoffAborted(message)
            self.sleep(self.limits.poll_s)

    def headroom(self):
        free, _ = self.host.gpu_memory()
        return (free >= self.limits.min_free_vram_mib
                and self.host.ram_free_mib() >= self.limits.min_free_ram_mib
                and not self.host.ollama_loaded())

    def acquire(self, result):
        state = self.host.queue_state()
        if state.get("paused"):
            # Someone else (e.g. LoRA training) owns the pause; never share or resume it.
            raise HandoffAborted("art queue already paused by another owner")
        self.host.set_paused(True, self.note)
        self.paused_here = True
        start = self.clock()
        idle = [0]

        def drained():
            idle[0] = idle[0] + 1 if self.host.comfy_idle() else 0
            return idle[0] >= 2
        self.wait_for(drained, self.limits.idle_wait_s, "ComfyUI did not finish its current job in time")
        result.wait_idle_s = round(self.clock() - start, 3)
        start = self.clock()
        self.host.comfy_free()
        self.wait_for(self.headroom, self.limits.settle_wait_s, "insufficient VRAM/RAM headroom after freeing ComfyUI")
        result.settle_s = round(self.clock() - start, 3)
        result.vram_free_before_mib = self.host.gpu_memory()[0]

    def release(self, result):
        start = self.clock()
        try:
            self.engine.unload()
        except Exception as error:  # verification below decides
            result.error = result.error or f"unload failed: {error}"

        def released():
            free, _ = self.host.gpu_memory()
            return not self.engine.loaded() and free >= self.limits.min_free_vram_mib
        try:
            self.wait_for(released, self.limits.release_wait_s, "engine did not release the GPU")
        except HandoffAborted as error:
            raise ReleaseFailed(str(error)) from None
        result.release_s = round(self.clock() - start, 3)
        result.release_verified = True
        result.vram_free_after_mib = self.host.gpu_memory()[0]

    def resume_art(self, result):
        if not self.paused_here:
            return
        state = self.host.queue_state()
        self.paused_here = False
        if state.get("paused") and state.get("note") == self.note:
            self.host.set_paused(False, None)
            result.art_resumed = True
        # A pause replaced by another owner is theirs to lift (art_resumed stays False).


def run_bounded(engine, trial, timeout):
    """Run one generation with a hard wall-clock fail-safe."""
    box = {}

    def target():
        try:
            box["value"] = engine.generate(trial)
        except Exception as error:
            box["error"] = error
    worker = threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(timeout)
    if worker.is_alive():
        return None, True
    if "error" in box:
        raise box["error"]
    return box["value"], False


def run_trial(host, engine, trial, limits, session, clock=time.monotonic, sleep=time.sleep):
    """One exclusive trial. Art is resumed unless GPU release cannot be verified."""
    result = TrialResult(trial.engine, trial.model, trial.workload)
    handoff = ExclusiveGpuHandoff(host, engine, limits, session, clock, sleep)
    acquired = False
    try:
        handoff.acquire(result)
        acquired = True
        sampler = PeakSampler(host, min(limits.poll_s, 0.5))
        sampler.start()
        start = clock()
        try:
            metrics, timed_out = run_bounded(engine, trial, limits.trial_timeout_s)
        finally:
            sampler.finish()
            result.trial_s = round(clock() - start, 3)
            result.peak_vram_used_mib = sampler.peak_vram_used
            result.min_ram_free_mib = sampler.min_ram_free
        if timed_out:
            result.timed_out = True
            result.error = f"trial exceeded {limits.trial_timeout_s:.0f}s fail-safe"
        else:
            for key, value in metrics.items():
                if hasattr(result, key) and key not in {"engine", "model", "workload"}:
                    setattr(result, key, value)
            result.ok = True
    except HandoffAborted as error:
        result.error = str(error)
    except Exception as error:
        result.ok = False
        result.error = f"{type(error).__name__}: {error}"
    finally:
        if acquired or handoff.paused_here:
            try:
                if acquired:
                    handoff.release(result)
                handoff.resume_art(result)
            except ReleaseFailed as error:
                # Preserve the pause; starting art over a resident model risks OOM.
                result.ok = False
                result.error = f"{result.error + '; ' if result.error else ''}{error}; art left paused for diagnosis"
    return result


def run_series(host, engine_for, trials, limits, session, lock_path=LOCK_PATH, **kwargs):
    """Serial trials under one host lock. Stops at the first unverified release."""
    results = []
    with HostLock(lock_path):
        for trial in trials:
            result = run_trial(host, engine_for(trial.engine), trial, limits, session, **kwargs)
            results.append(result)
            if not result.release_verified:
                # Aborted handoff or unverified release: never queue another trial.
                break
    return results


# ---------------------------------------------------------------- live adapters
# Present for t-015; unreachable while LIVE_EXECUTION_ENABLED is False.


def _loopback_json(url, body=None, timeout=30):
    if not url.startswith(("http://127.0.0.1:", "http://localhost:")):
        raise ValueError("loopback only")
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(request, timeout=timeout) as response:
        return json.loads(response.read(8 * 1024 * 1024) or b"null")


class OllamaEngine:
    """Loopback Ollama with keep_alive=0 so the model leaves after each trial."""

    name = "ollama"

    def __init__(self, base=OLLAMA, request=_loopback_json):
        self.base, self.request = base, request
        self.model = None

    def generate(self, trial):
        self.model = trial.model
        body = {"model": trial.model, "prompt": trial.prompt, "stream": False,
                "keep_alive": 0, "options": trial.options}
        row = self.request(self.base + "/api/generate", body, timeout=None)
        ns = 1e9
        prompt_s = (row.get("prompt_eval_duration") or 0) / ns
        eval_s = (row.get("eval_duration") or 0) / ns
        return {
            "load_s": round((row.get("load_duration") or 0) / ns, 3),
            "prompt_tokens": row.get("prompt_eval_count"),
            "prompt_tps": round(row["prompt_eval_count"] / prompt_s, 2) if prompt_s else None,
            "output_tokens": row.get("eval_count"),
            "output_tps": round(row["eval_count"] / eval_s, 2) if eval_s else None,
            "output": row.get("response"),
        }

    def unload(self):
        if self.model:
            self.request(self.base + "/api/generate", {"model": self.model, "keep_alive": 0}, timeout=60)

    def loaded(self):
        return bool((self.request(self.base + "/api/ps", timeout=15) or {}).get("models"))


COMFY = "http://127.0.0.1:8188"


def parse_nvidia_smi(text):
    """'free, used' MiB from nvidia-smi csv,noheader,nounits; first GPU only."""
    free, used = (int(part.strip()) for part in text.strip().splitlines()[0].split(","))
    return free, used


def windows_ram_free_mib():
    import ctypes

    class MemoryStatus(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    status = MemoryStatus()
    status.dwLength = ctypes.sizeof(MemoryStatus)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        raise OSError("GlobalMemoryStatusEx failed")
    return status.ullAvailPhys // (1024 * 1024)


class LiveHost:
    """Ferngrotto: canonical art queue control, loopback ComfyUI/Ollama, nvidia-smi.

    Reuses the same /api/art/queue/control contract as the LoRA worker. The
    relay token is read from the environment and never logged.
    """

    def __init__(self, request=_loopback_json, run=subprocess.run):
        self.request, self.run = request, run
        self.base = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")

    def _api(self, method, path, body=None):
        token = os.environ.get("KR_RELAY_TOKEN", "").strip()
        if not token:
            raise HandoffAborted("KR_RELAY_TOKEN is not set; cannot own the art queue pause")
        data = None if body is None else json.dumps(body).encode()
        request = urllib.request.Request(self.base + path, data=data, method=method, headers={
            "Content-Type": "application/json", "Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read(1024 * 1024) or b"null") or {}

    def queue_state(self):
        return self._api("GET", "/api/art/queue/control").get("data") or {}

    def set_paused(self, paused, note):
        self._api("POST", "/api/art/queue/control", {"paused": paused, "note": note})

    def comfy_idle(self):
        try:
            queue = self.request(COMFY + "/queue", timeout=15) or {}
        except OSError:
            return True  # a stopped ComfyUI holds no VRAM; headroom is still verified
        return not queue.get("queue_running") and not queue.get("queue_pending")

    def comfy_free(self):
        try:
            self.request(COMFY + "/free", {"unload_models": True, "free_memory": True}, timeout=60)
        except OSError:
            pass  # headroom verification decides

    def gpu_memory(self):
        out = self.run(["nvidia-smi", "--query-gpu=memory.free,memory.used",
                        "--format=csv,noheader,nounits"],
                       capture_output=True, text=True, check=True, timeout=30).stdout
        return parse_nvidia_smi(out)

    def ram_free_mib(self):
        return windows_ram_free_mib()

    def ollama_loaded(self):
        try:
            return bool((self.request(OLLAMA + "/api/ps", timeout=15) or {}).get("models"))
        except OSError:
            return False


# ---------------------------------------------------------------- simulation


class MockHost:
    """In-memory art queue, ComfyUI and GPU for dry runs and tests."""

    def __init__(self, total_vram=12288, comfy_vram=7000, busy_polls=1, ram_free=10000):
        self.total, self.comfy_vram, self.engine_vram = total_vram, comfy_vram, 0
        self.busy_polls, self.ram = busy_polls, ram_free
        self.queue = {"paused": False, "note": None}
        self.events = []

    def queue_state(self):
        return dict(self.queue)

    def set_paused(self, paused, note):
        self.queue = {"paused": paused, "note": note}
        self.events.append(("paused" if paused else "resumed", note))

    def comfy_idle(self):
        self.busy_polls -= 1
        return self.busy_polls < 0

    def comfy_free(self):
        self.comfy_vram = 0
        self.events.append(("comfy_free", None))

    def gpu_memory(self):
        used = self.comfy_vram + self.engine_vram
        return self.total - used, used

    def ram_free_mib(self):
        return self.ram

    def ollama_loaded(self):
        return False


class MockEngine:
    name = "mock"

    def __init__(self, host, vram=3000, delay=0.0, fail=None, sticky=False):
        self.host, self.vram, self.delay, self.fail, self.sticky = host, vram, delay, fail, sticky

    def generate(self, trial):
        self.host.engine_vram = self.vram
        time.sleep(self.delay)
        if self.fail:
            raise RuntimeError(self.fail)
        return {"load_s": 1.0, "prompt_tokens": 40, "prompt_tps": 400.0,
                "output_tokens": 64, "output_tps": 50.0, "output": "synthetic"}

    def unload(self):
        if not self.sticky:
            self.host.engine_vram = 0

    def loaded(self):
        return self.host.engine_vram > 0


DECODING = {"num_ctx": 4096, "temperature": 0, "seed": 7, "num_predict": 256}
FIXTURES = [
    ("todo-extract", "Extract action items as JSON from: buy glue; email Sam about the gig; fix fence."),
    ("classify", "Classify the sentiment of 'the robot painted a lovely sunset' as positive, neutral or negative."),
]


def plan(models, engines, limits):
    return {
        "live_execution_enabled": LIVE_EXECUTION_ENABLED,
        "limits": asdict(limits),
        "trials": [{"engine": e, "model": m, "workload": w}
                   for e in engines for m in models for w, _ in FIXTURES],
        "decoding": DECODING,
        "sequence": ["host lock", "pause art (refuse if already paused)", "wait 2 idle Comfy polls",
                     "Comfy /free", "verify VRAM/RAM headroom and no resident Ollama model",
                     "bounded trial with peak sampler", "unload engine", "verify release",
                     "resume art only if our pause is still in place"],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", action="append", default=[])
    parser.add_argument("--engine", action="append", choices=["ollama"], default=[])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--simulate", action="store_true", help="run the handoff against mock host/engine")
    mode.add_argument("--live", action="store_true", help="disabled until t-015 enables live execution")
    args = parser.parse_args(argv)
    limits = Limits()
    models = args.model or ["qwen3:4b"]
    engines = args.engine or ["ollama"]
    if args.live:
        if not LIVE_EXECUTION_ENABLED or sys.platform != "win32":
            print("Live execution is disabled: requires t-010/t-012 done, t-013 verified, an authorized "
                  "exclusive maintenance window and native Windows (t-015).", file=sys.stderr)
            return 2
        raise SystemExit("live wiring is completed and verified in t-015")
    if args.simulate:
        host = MockHost()
        engine = MockEngine(host)
        fast = Limits(poll_s=0.01, idle_wait_s=1, settle_wait_s=1, release_wait_s=1, trial_timeout_s=5)
        trials = [Trial("mock", m, w, p, DECODING) for m in models for w, p in FIXTURES]
        lock = Path(os.environ.get("TEMP", "/tmp")) / f"kr-text-bench-sim-{os.getpid()}.lock"
        results = run_series(host, lambda _: engine, trials, fast, "simulation", lock_path=lock)
        print(json.dumps({"simulated": True, "results": [asdict(r) for r in results],
                          "art_events": host.events}, indent=2))
        return 0
    print(json.dumps(plan(models, engines, limits), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
