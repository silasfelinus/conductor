"""One owner-authorized exclusive GPU window for Serendipity t-027 speech.

Runs under a one-shot PM2 app (SpeechGen-3-BenchmarkWindow.ps1):

  0. native SAPI baseline for the same fixed lines (CPU, before any pause)
  1. host lock + shared GPU lease; pause new art claims (refuse a foreign pause)
  2. wait for the in-flight ComfyUI job, then stop live ComfyUI
  3. per cycle and model size: start the isolated speech ComfyUI (text venv
     interpreter + overlay, --base-directory D:/comfy-speech-benchmark,
     loopback 8192, offline), one cold render, warm renders of every fixed
     line and speaker with distinct seeds, a final render with
     unload_models=True, then verify the node gave the VRAM back before the
     process is stopped and verify again after it exits
  4. restart live ComfyUI, resume art only if our own pause is still in place,
     time the first art completion

Measured per render: wall time from submission to a complete SaveAudio file,
audio duration from the FLAC header, real-time factor, peak VRAM, minimum
free RAM. First playable audio is not measurable with SaveAudio (complete
files only) and is reported as null with that reason.

An unverified release stops the run and leaves art paused for diagnosis.
``--simulate`` runs the same window against mock host and engine.
"""
import argparse
from dataclasses import asdict, dataclass, field
import json
import os
from pathlib import Path
import statistics
import struct
import subprocess
import sys
import tempfile
import time
import uuid

import comfy_speech_benchmark as speech
from comfy_speech_runtime import NODE_DIR, OVERLAY, ROOT, TEXT_COMFY, TEXT_PYTHON, speech_env
from gpu_lease import GpuLease
import stage_comfy_speech_models as models_stage
import text_benchmark_harness as h
import text_benchmark_window as tbw

SPEECH_PORT = 8192
SPEECH_COMFY = f"http://127.0.0.1:{SPEECH_PORT}"
RECEIPTS = Path("D:/speech-receipts")
PAUSE_NOTE = "kr-speech-bench"
SIZES = ("0.6B", "1.7B")
RELEASE_TOLERANCE_MIB = 512
FIRST_AUDIO_NOTE = "SaveAudio writes complete files only; streamed first audio is not measured"


# ---------------------------------------------------------------- audio files


def flac_duration(data):
    """Seconds from the FLAC STREAMINFO block (always the first metadata block)."""
    if len(data) < 42 or data[:4] != b"fLaC" or data[4] & 0x7F != 0:
        raise ValueError("not a FLAC file with STREAMINFO first")
    info = data[8:42]
    packed = int.from_bytes(info[10:18], "big")
    rate = packed >> 44
    samples = packed & ((1 << 36) - 1)
    if not rate or not samples:
        raise ValueError("FLAC header has no sample count")
    return samples / rate


def wav_duration(data):
    if len(data) < 12 or data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        raise ValueError("not a WAV file")
    pos, byte_rate = 12, None
    while pos + 8 <= len(data):
        kind, size = data[pos:pos + 4], struct.unpack("<I", data[pos + 4:pos + 8])[0]
        if kind == b"fmt ":
            byte_rate = struct.unpack("<I", data[pos + 16:pos + 20])[0]
        if kind == b"data":
            if not byte_rate:
                raise ValueError("WAV data before format")
            return size / byte_rate
        pos += 8 + size + (size & 1)
    raise ValueError("WAV has no data chunk")


def audio_duration(path):
    data = Path(path).read_bytes()
    return flac_duration(data) if data[:4] == b"fLaC" else wav_duration(data)


# ---------------------------------------------------------------- trials


def trial_plan(size, cycle, repeats):
    """(label, line, speaker, seed, keep_warm). Distinct seeds defeat Comfy's graph cache."""
    base = (cycle + 1) * 100_000 + (1 if size == "1.7B" else 0) * 10_000
    rows = [("cold", "reply", "Ryan", base + 1, True)]
    n = 2
    for repeat in range(repeats):
        for line in speech.LINES:
            for speaker in speech.SPEAKERS:
                rows.append((f"warm-{repeat}", line, speaker, base + n, True))
                n += 1
    rows.append(("unload", "reply", "Aiden", base + n, False))
    return rows


def audio_output(outputs):
    for node in outputs.values():
        for item in (node or {}).get("audio") or []:
            if isinstance(item, dict) and item.get("type") == "output" and item.get("filename"):
                return item
    raise ValueError("speech workflow produced no saved audio")


class SpeechEngine:
    """Submits fixed graphs to the isolated loopback speech ComfyUI."""

    name = "comfy-qwen-tts"

    def __init__(self, host, request=h._loopback_json, base=SPEECH_COMFY, output_root=ROOT / "output",
                 clock=time.monotonic, sleep=time.sleep):
        self.host, self.request, self.base = host, request, base
        self.output_root, self.clock, self.sleep = Path(output_root), clock, sleep
        self.baseline_used = None

    def render(self, graph, timeout=600):
        start = self.clock()
        receipt = self.request(self.base + "/prompt", {"prompt": graph, "client_id": str(uuid.uuid4())},
                               timeout=30)
        prompt_id = receipt.get("prompt_id")
        if not isinstance(prompt_id, str) or receipt.get("node_errors"):
            raise RuntimeError("speech graph refused: " + json.dumps(receipt.get("node_errors"))[:200])
        deadline = start + timeout
        while self.clock() < deadline:
            row = (self.request(f"{self.base}/history/{prompt_id}", timeout=30) or {}).get(prompt_id)
            status = (row or {}).get("status") or {}
            if status.get("completed") is not None:
                if status.get("status_str") != "success":
                    errors = [m[1].get("exception_message", "") for m in status.get("messages", [])
                              if m[0] == "execution_error"]
                    raise RuntimeError((errors[0] if errors else "speech workflow failed")[:300])
                elapsed = self.clock() - start
                item = audio_output(row.get("outputs") or {})
                path = self.output_root / (item.get("subfolder") or "") / item["filename"]
                if not path.resolve().is_relative_to(self.output_root.resolve()):
                    raise ValueError("speech output outside the isolated output folder")
                duration = audio_duration(path)
                return {"full_render_s": round(elapsed, 3), "audio_duration_s": round(duration, 3),
                        "real_time_factor": round(elapsed / duration, 3) if duration else None,
                        "audio_bytes": path.stat().st_size, "first_audio_s": None}
            self.sleep(0.25)
        raise TimeoutError("speech workflow did not finish before the fail-safe")

    def free(self):
        try:
            self.request(self.base + "/free", {"unload_models": True, "free_memory": True}, timeout=60)
        except OSError:
            pass

    def loaded(self):
        if self.baseline_used is None:
            return False
        return self.host.gpu_memory()[1] > self.baseline_used + RELEASE_TOLERANCE_MIB


# ---------------------------------------------------------------- host


def model_paths(roots=models_stage.KNOWN_ROOTS):
    """Speech snapshot locations the staging tool already found (read-only)."""
    found = {}
    for size in SIZES:
        candidates = models_stage.existing_snapshots(size, roots)
        if not candidates:
            raise h.HandoffAborted(f"no staged {size} speech snapshot; run SpeechGen-2 first; nothing was paused")
        found[size] = candidates[0]
    return found


def extra_paths_yaml(paths):
    roots = sorted({str(path.parent.parent.parent.as_posix()) for path in paths.values()
                    if not path.is_relative_to(ROOT)})
    lines = []
    for n, root in enumerate(roots):
        lines += [f"speechbench{n}:", f"  base_path: {root}", "  tts: models/TTS"]
    return "\n".join(lines) + "\n" if lines else ""


def check_model_dirs(dirs):
    """The node lists each model folder and reads its weights; prove this
    account can do both before art is paused (Access denied, 2026-12-22)."""
    for folder in dirs:
        try:
            names = os.listdir(folder)
            for name in ("config.json", "model.safetensors"):
                if name not in names:
                    raise h.HandoffAborted(f"{folder} has no {name}; nothing was paused")
                with (Path(folder) / name).open("rb") as handle:
                    handle.read(1)
        except OSError as error:
            raise h.HandoffAborted(f"cannot read {folder} from the window's account ({error.strerror}); "
                                   "run: icacls D:\\comfy-speech-benchmark\\models /reset /T /C /Q; "
                                   "nothing was paused") from None


LIVE_COMFY_PORT = 8188


def listening_pid(port, run=subprocess.run):
    """PID that listens on a loopback or any-address port, from netstat -ano."""
    try:
        out = run(["netstat", "-ano", "-p", "TCP"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    for line in out.splitlines():
        parts = line.split()
        if len(parts) >= 5 and parts[3].upper() == "LISTENING" and parts[1].rsplit(":", 1)[-1] == str(port):
            return parts[4]
    return None


class SpeechHost(tbw.WindowHost):
    """Live host plus PM2 control of live ComfyUI and the isolated speech process."""

    def __init__(self, yaml_path, log_path, model_dirs=(), **kwargs):
        super().__init__(TEXT_PYTHON, TEXT_COMFY, yaml_path, log_path, **kwargs)
        self.model_dirs = tuple(model_dirs)

    def preflight(self):
        files = [TEXT_PYTHON, TEXT_COMFY / "main.py", NODE_DIR / "__init__.py",
                 NODE_DIR / "AILab_QwenTTS.py", OVERLAY / ".kr-overlay-receipt.json"]
        for path in files:
            try:
                with Path(path).open("rb") as handle:
                    handle.read(1)
            except OSError as error:
                raise h.HandoffAborted(f"cannot read {path} from the window's account "
                                       f"({error.strerror}); nothing was paused") from None
        check_model_dirs(self.model_dirs)
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=NODE_DIR, capture_output=True,
                              text=True, timeout=60).stdout.strip()
        if head != speech.NODE_COMMIT:
            raise h.HandoffAborted("speech node is not at the pinned commit; nothing was paused")

    def stop_live_comfy(self, clock=time.monotonic, sleep=time.sleep):
        super().stop_live_comfy()
        # A ComfyUI started outside PM2 survives "pm2 stop comfyui" and keeps
        # the GPU (third Ferngrotto window, 2026-12-22, PID 12148 on 8188).
        deadline = clock() + 60
        while tbw.port_open(LIVE_COMFY_PORT) and clock() < deadline:
            sleep(2)
        if tbw.port_open(LIVE_COMFY_PORT):
            pid = listening_pid(LIVE_COMFY_PORT)
            raise h.HandoffAborted(f"something outside PM2 still serves ComfyUI's port {LIVE_COMFY_PORT}"
                                   f"{' (PID ' + pid + ')' if pid else ''}; stop it, then rerun")

    def start_bench(self):
        args = [self.bench_python, "-s", "main.py", "--listen", "127.0.0.1", "--port", str(SPEECH_PORT),
                "--base-directory", str(ROOT), "--disable-auto-launch"]
        if Path(self.yaml_path).is_file() and Path(self.yaml_path).stat().st_size:
            args += ["--extra-model-paths-config", self.yaml_path]
        log = self.log_path.open("ab")
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        self.bench = subprocess.Popen(args, cwd=self.bench_dir, stdout=log, stderr=subprocess.STDOUT,
                                      stdin=subprocess.DEVNULL, creationflags=flags, env=speech_env(OVERLAY))
        log.close()

    def bench_ready(self):
        try:
            info = self.request(SPEECH_COMFY + "/object_info", timeout=30)
        except OSError:
            return None
        return info if isinstance(info, dict) and speech.NODE in info else None

    def stop_bench(self, clock=time.monotonic, sleep=time.sleep):
        # A venv python.exe on Windows is a launcher; the interpreter that owns
        # port 8192 and the GPU is its child. Kill the whole tree, then wait
        # for the listener to close (first Ferngrotto run, 2026-12-22).
        if self.bench and self.bench.poll() is None:
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(self.bench.pid)],
                           capture_output=True, timeout=60)
            try:
                self.bench.wait(60)
            except subprocess.TimeoutExpired:
                self.bench.kill()
                self.bench.wait(30)
        exited = self.bench is None or self.bench.poll() is not None
        self.bench = None
        deadline = clock() + 30
        while tbw.port_open(SPEECH_PORT) and clock() < deadline:
            sleep(1)
        return exited and not tbw.port_open(SPEECH_PORT)


# ---------------------------------------------------------------- SAPI baseline


SAPI_SCRIPT = r"""
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SetOutputToWaveFile($env:KR_SAPI_OUT)
$w = [Diagnostics.Stopwatch]::StartNew()
$s.Speak($env:KR_SAPI_TEXT)
$w.Stop()
$s.Dispose()
Write-Output $w.Elapsed.TotalSeconds
"""


def sapi_baseline(run=subprocess.run, repeats=2):
    rows = []
    with tempfile.TemporaryDirectory(prefix="kr-sapi-") as work:
        for line, text in speech.LINES.items():
            for repeat in range(repeats):
                out = Path(work) / f"{line}-{repeat}.wav"
                env = {k: v for k, v in os.environ.items() if not k.startswith("KR_")}
                env.update(KR_SAPI_TEXT=text, KR_SAPI_OUT=str(out))
                row = {"engine": "native-sapi", "line": line, "repeat": repeat}
                try:
                    done = run(["powershell", "-NoProfile", "-NonInteractive", "-Command", SAPI_SCRIPT],
                               env=env, capture_output=True, text=True, timeout=120)
                    row["full_render_s"] = round(float(done.stdout.strip().splitlines()[-1]), 3)
                    row["audio_duration_s"] = round(audio_duration(out), 3)
                    row["real_time_factor"] = round(row["full_render_s"] / row["audio_duration_s"], 3)
                except Exception as error:
                    row["error"] = f"{type(error).__name__}: {error}"[:200]
                rows.append(row)
    return rows


# ---------------------------------------------------------------- window


@dataclass
class SpeechReport:
    session: str
    authorization: str
    started_utc: str = None
    finished_utc: str = None
    wait_idle_s: float = None
    settle_s: float = None
    vram_free_before_mib: int = None
    model_paths: dict = None
    sapi: list = field(default_factory=list)
    cycles: list = field(default_factory=list)
    trials: list = field(default_factory=list)
    first_audio_note: str = FIRST_AUDIO_NOTE
    stopped_early: str = None
    release_failed: bool = False
    bench_stopped: bool = None
    live_comfy_restarted: bool = None
    live_comfy_ready_s: float = None
    art_resumed: bool = False
    art_first_completion_s: float = None
    error: str = None


def _utc():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def run_window(host, engine, session, authorization, *, sizes=SIZES, cycles=2, repeats=1,
               limits=None, stop_live=True, recovery_wait_s=1200, lock_path=h.LOCK_PATH,
               gpu_lease=None, sapi=None, paths=None, clock=time.monotonic, sleep=time.sleep):
    limits = limits or h.Limits()
    report = SpeechReport(session, authorization, started_utc=_utc())
    report.model_paths = {k: str(v) for k, v in (paths or {}).items()}
    if sapi is not None:
        report.sapi = sapi()
    handoff = h.ExclusiveGpuHandoff(host, None, limits, session, clock, sleep)
    handoff.note = f"{PAUSE_NOTE} {session}"
    stopped_live = False
    with h.HostLock(lock_path):
        try:
            preflight = getattr(host, "preflight", None)
            if preflight:
                preflight()
            if gpu_lease is not None and not gpu_lease.acquire(
                    f"speech benchmark window {session}", limits.idle_wait_s, limits.poll_s):
                holder = (gpu_lease.holder() or {}).get("owner") or "another consumer"
                raise h.HandoffAborted(f"shared GPU lease held by {holder}")
            if stop_live:
                def take_gpu():
                    nonlocal stopped_live
                    stopped_live = True  # restart PM2's copy even if the stop check aborts
                    host.stop_live_comfy()
                host.comfy_free = take_gpu
            handoff.acquire(report)
            for cycle in range(cycles):
                for size in sizes:
                    _model_cycle(host, engine, handoff, report, limits, size, cycle, repeats, clock)
        except h.ReleaseFailed as error:
            report.release_failed = True
            report.stopped_early = str(error)
        except h.HandoffAborted as error:
            report.stopped_early = str(error)
        except Exception as error:
            report.error = f"{type(error).__name__}: {error}"[:400]
        finally:
            report.bench_stopped = host.stop_bench()
            if report.release_failed or not report.bench_stopped:
                report.stopped_early = (report.stopped_early or "speech process did not stop") + \
                    "; art left paused for diagnosis"
            else:
                if gpu_lease is not None and gpu_lease.held:
                    gpu_lease.release()
                tbw._restore_art(host, report, handoff, stopped_live, recovery_wait_s, clock, sleep)
    report.finished_utc = _utc()
    return report


def _model_cycle(host, engine, handoff, report, limits, size, cycle, repeats, clock):
    handoff.wait_for(handoff.headroom, limits.settle_wait_s, "insufficient headroom before a cold start")
    row = {"cycle": cycle, "model": size, "vram_free_before_mib": host.gpu_memory()[0]}
    engine.baseline_used = host.gpu_memory()[1]
    start = clock()
    host.start_bench()
    try:
        handoff.wait_for(lambda: host.bench_ready() is not None, 300, "isolated speech ComfyUI did not start")
        info = host.bench_ready()
        row["process_ready_s"] = round(clock() - start, 3)
        sampler = h.PeakSampler(host, min(limits.poll_s, 0.5))
        sampler.start()
        try:
            for label, line, speaker, seed, keep_warm in trial_plan(size, cycle, repeats):
                graph = speech.workflow(size, line, speaker, seed=seed, keep_warm=keep_warm)
                speech.validate_graph(graph, info)
                trial = {"cycle": cycle, "model": size, "kind": label, "line": line,
                         "speaker": speaker, "seed": seed, "ok": False}
                try:
                    metrics, timed_out = h.run_bounded(tbw._Call(engine.render, graph), None,
                                                       limits.trial_timeout_s)
                    if timed_out:
                        trial["error"] = "render exceeded the fail-safe"
                    else:
                        trial.update(metrics, ok=True)
                except Exception as error:
                    trial["error"] = f"{type(error).__name__}: {error}"[:300]
                report.trials.append(trial)
                print(f"[{_utc()}] {size} {label} {line}/{speaker}: "
                      f"{trial.get('full_render_s')}s for {trial.get('audio_duration_s')}s audio"
                      f"{', ' + trial['error'] if trial.get('error') else ''}", flush=True)
                if trial.get("error") and label == "cold":
                    break
        finally:
            sampler.finish()
            row["peak_vram_used_mib"] = sampler.peak_vram_used
            row["min_ram_free_mib"] = sampler.min_ram_free
        engine.free()
        release_start = clock()

        def node_released():
            return not engine.loaded()
        try:
            handoff.wait_for(node_released, limits.release_wait_s, "node unload did not return VRAM")
            row["node_release_verified"] = True
            row["node_release_s"] = round(clock() - release_start, 3)
        except h.HandoffAborted:
            row["node_release_verified"] = False
    finally:
        stopped = host.stop_bench()
        row["process_stopped"] = stopped
        report.cycles.append(row)
    if not stopped:
        raise h.ReleaseFailed(f"speech process for {size} did not stop")
    try:
        handoff.wait_for(lambda: not engine.loaded() and host.gpu_memory()[0] >= limits.min_free_vram_mib,
                         limits.release_wait_s, f"VRAM not recovered after the {size} process exited")
    except h.HandoffAborted as error:
        row["release_verified"] = False
        raise h.ReleaseFailed(str(error)) from None
    row["release_verified"] = True
    row["vram_free_after_mib"] = host.gpu_memory()[0]


def summarize(report):
    out = {}
    for size in SIZES:
        rows = [t for t in report.trials if t["model"] == size and t.get("ok")]
        cold = [t["full_render_s"] for t in rows if t["kind"] == "cold"]
        warm = [t for t in rows if t["kind"].startswith("warm")]
        reply = [t["full_render_s"] for t in warm if t["line"] == "reply"]
        cycles = [c for c in report.cycles if c["model"] == size]
        out[size] = {
            "renders_ok": len(rows),
            "renders_failed": len([t for t in report.trials if t["model"] == size and not t.get("ok")]),
            "cold_first_render_s": cold,
            "warm_reply_median_s": round(statistics.median(reply), 3) if reply else None,
            "warm_median_rtf": round(statistics.median(t["real_time_factor"] for t in warm), 3) if warm else None,
            "process_ready_s": [c.get("process_ready_s") for c in cycles],
            "peak_vram_used_mib": max((c.get("peak_vram_used_mib") or 0 for c in cycles), default=None),
            "node_release_verified": [c.get("node_release_verified") for c in cycles],
            "release_verified": [c.get("release_verified") for c in cycles],
        }
    sapi = [r for r in report.sapi if "error" not in r]
    out["native-sapi"] = {
        "reply_median_s": round(statistics.median(r["full_render_s"] for r in sapi if r["line"] == "reply"), 3)
        if any(r["line"] == "reply" for r in sapi) else None,
        "median_rtf": round(statistics.median(r["real_time_factor"] for r in sapi), 3) if sapi else None,
    }
    out["first_audio"] = FIRST_AUDIO_NOTE
    return out


# ---------------------------------------------------------------- simulation


def _flac_bytes(seconds, rate=24000):
    samples = int(seconds * rate)
    packed = (rate << 44) | (0 << 41) | (15 << 36) | samples
    info = b"\x10\x00\x10\x00" + b"\x00" * 6 + packed.to_bytes(8, "big") + b"\x00" * 16
    return b"fLaC" + b"\x80\x00\x00\x22" + info


class _SimHost(h.MockHost):
    def __init__(self):
        super().__init__(total_vram=12288, comfy_vram=7000)
        self.bench_up = False

    def stop_live_comfy(self):
        self.comfy_vram = 0
        self.events.append(("live_comfy_stopped", None))

    def start_live_comfy(self):
        self.events.append(("live_comfy_started", None))
        return True

    def live_comfy_ready(self):
        return True

    def live_history_ids(self):
        return {"x"} if self.queue.get("paused") else {"x", "y"}

    def start_bench(self):
        self.bench_up = True

    def bench_ready(self):
        if not self.bench_up:
            return None
        graph = speech.workflow("0.6B", "reply", "Ryan")
        inputs = {k: [[v] if isinstance(v, str) else "INT"] for k, v in graph["1"]["inputs"].items()}
        inputs["model_size"] = [["0.6B", "1.7B"]]
        inputs["speaker"] = [list(speech.SPEAKERS)]
        inputs["text"] = ["STRING"]
        inputs["instruct"] = ["STRING"]
        return {speech.NODE: {"input": {"required": inputs}, "output": ["AUDIO"]},
                "SaveAudio": {"input": {"required": {"audio": ["AUDIO"], "filename_prefix": ["STRING"]}}}}

    def stop_bench(self):
        self.bench_up = False
        self.engine_vram = 0
        return True


class _SimEngine(SpeechEngine):
    def __init__(self, host, folder, sticky=False):
        super().__init__(host, request=None, output_root=folder)
        self.sticky = sticky

    def render(self, graph, timeout=600):
        inputs = graph["1"]["inputs"]
        self.host.engine_vram = 2600 if inputs["model_size"] == "0.6B" else 4800
        seconds = 3.0 if len(inputs["text"]) < 80 else 11.0
        path = self.output_root / f"{inputs['seed']}.flac"
        path.write_bytes(_flac_bytes(seconds))
        if not inputs["unload_models"] or self.sticky:
            pass
        else:
            self.host.engine_vram = 0
        return {"full_render_s": round(seconds * 0.4, 3), "audio_duration_s": round(audio_duration(path), 3),
                "real_time_factor": 0.4, "audio_bytes": path.stat().st_size, "first_audio_s": None}

    def free(self):
        if not self.sticky:
            self.host.engine_vram = 0


def simulate(sticky=False, lock_dir=None):
    host = _SimHost()
    with tempfile.TemporaryDirectory() as folder:
        engine = _SimEngine(host, Path(folder), sticky=sticky)
        fast = h.Limits(poll_s=0.01, idle_wait_s=1, settle_wait_s=1, release_wait_s=0.05, trial_timeout_s=5)
        lock = Path(lock_dir or tempfile.gettempdir()) / f"kr-speech-window-sim-{os.getpid()}-{uuid.uuid4().hex}.lock"
        report = run_window(host, engine, "simulation", "simulation", cycles=1, repeats=1, limits=fast,
                            lock_path=lock, recovery_wait_s=1, sleep=lambda _: None,
                            sapi=lambda: [{"engine": "native-sapi", "line": "reply", "repeat": 0,
                                           "full_render_s": 0.3, "audio_duration_s": 3.2,
                                           "real_time_factor": 0.094}])
    return host, report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--simulate", action="store_true")
    mode.add_argument("--live", action="store_true", help="run the exclusive window")
    parser.add_argument("--authorize-window", default="", help="who authorized this window, and when")
    parser.add_argument("--cycles", type=int, default=2)
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--receipt-dir", default=str(RECEIPTS))
    args = parser.parse_args(argv)
    session = f"speech-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}"

    if args.simulate:
        host, report = simulate()
        print(json.dumps({"simulated": True, "summary": summarize(report), "art_events": host.events,
                          "art_resumed": report.art_resumed, "stopped_early": report.stopped_early,
                          "error": report.error}, indent=2))
        return 0
    if sys.platform != "win32":
        print("Live mode requires native Windows on Ferngrotto.", file=sys.stderr)
        return 2
    if not args.authorize_window.strip():
        print("Refusing: --authorize-window must name the owner's authorization for this window.",
              file=sys.stderr)
        return 2
    if not 1 <= args.cycles <= 5 or not 1 <= args.repeats <= 5:
        print("Refusing: cycles and repeats must each be 1 to 5.", file=sys.stderr)
        return 2
    tbw.relay_token_from_user_env()
    receipts = Path(args.receipt_dir)
    receipts.mkdir(parents=True, exist_ok=True)
    try:
        paths = model_paths()
    except h.HandoffAborted as error:
        print(str(error), file=sys.stderr)
        return 1
    yaml_path = ROOT / "extra_model_paths_speechbench.yaml"
    yaml_path.write_text(extra_paths_yaml(paths), encoding="utf-8")
    host = SpeechHost(yaml_path, receipts / f"t027-bench-comfy-{session}.log", model_dirs=paths.values())
    engine = SpeechEngine(host)
    print(f"[{_utc()}] window {session}: SAPI baseline, then pausing art", flush=True)
    report = run_window(host, engine, session, args.authorize_window, cycles=args.cycles,
                        repeats=args.repeats, gpu_lease=GpuLease(f"speech benchmark window {session}"),
                        sapi=sapi_baseline, paths=paths)
    out = {"report": asdict(report), "summary": summarize(report),
           "node": {"repo": speech.NODE_REPO, "revision": speech.NODE_COMMIT},
           "models": speech.MODELS, "lines": speech.LINES}
    path = receipts / f"t027-window-{session}.json"
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({"receipt": str(path), "stopped_early": report.stopped_early, "error": report.error,
                      "art_resumed": report.art_resumed, "summary": out["summary"]}, indent=2), flush=True)
    return 0 if not (report.stopped_early or report.error) else 1


if __name__ == "__main__":
    raise SystemExit(main())
