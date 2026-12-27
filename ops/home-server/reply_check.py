"""Leave one relay running, then time a reply on the processor during a picture.

Run by hand on the home computer, in the usual window:

    C:\\Python312\\python.exe D:\\code\\Conductor\\ops\\home-server\\reply_check.py

1. Relays: with exactly one running it touches nothing. Otherwise it waits for a
   gap between pictures, stops kr-relay in PM2, stops the copies PM2 left behind
   and starts one. PM2 starts a relay again if a leftover ends while the app is
   still on, so the order matters.
2. Measurement: waits for a picture, then has the chat model write a made-up
   reply on the processor only, through the same code the relay would use
   (OllamaExecutor with cpu_threads), and compares the picture with earlier ones
   of the same kind. It claims no job and sends nothing anywhere.
3. Prints Check-ChatReadiness.ps1.

KR_TEXT_CPU_WHILE_DRAWING stays as it is. Prints no prompts, names or paths.
"""

import argparse
import json
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import sys
import threading
import time

from cpu_text_lane import cpu_threads, min_free_ram_from_env
from relay_text_executor import GpuUsed, OllamaExecutor
from text_benchmark_harness import COMFY, _loopback_json, windows_ram_free_mib

MODEL = "qwen3:8b"
RELAY = r"relay_(media_)?agent\.py"
MODEL_FILE = re.compile(r"\.(safetensors|gguf|ckpt|pth?|bin)$", re.IGNORECASE)
QUIET_CHECKS = 3
WATCH_S = 0.5
# About the length of a companion's instructions plus a little conversation.
SYSTEM = " ".join(
    f"Note {n}: you are a warm, curious companion. Keep replies short, answer the question "
    "first, never invent facts about the person, and say so plainly when you are unsure."
    for n in range(1, 21))
QUESTION = "Good evening! What would be a cosy thing to do on a rainy night at home?"


class Box:
    """What this check touches on the computer. Replaced by a fake in tests."""

    def __init__(self, request=_loopback_json, run=subprocess.run, sleep=time.sleep,
                 clock=time.monotonic):
        self.request, self.run, self.sleep, self.clock = request, run, sleep, clock

    def relays(self):
        """Process ids of running relays. Raises when they cannot be listed."""
        script = ("$ErrorActionPreference='Stop'; Get-CimInstance Win32_Process | Where-Object "
                  "{ $_.Name -eq 'python.exe' -and $_.CommandLine -match '" + RELAY + "' } | "
                  "ForEach-Object { $_.ProcessId }")
        out = self.run(["powershell", "-NoProfile", "-Command", script],
                       capture_output=True, text=True, check=True, timeout=60).stdout
        return [int(line) for line in out.split() if line.isdigit()]

    def pm2(self, action):
        # Not captured: a PM2 daemon started by this call could hold a pipe open.
        program = shutil.which("pm2.cmd") or shutil.which("pm2")
        if not program:
            return False
        return self.run([program, action, "kr-relay"], stdout=subprocess.DEVNULL,
                        timeout=120).returncode == 0

    def kill(self, pid):
        self.run(["taskkill", "/F", "/PID", str(pid)], stdout=subprocess.DEVNULL,
                 stderr=subprocess.DEVNULL, timeout=30)

    def drawing(self):
        """Prompt id of the picture being drawn, or None. Raises if ComfyUI is away."""
        running = (self.request(COMFY + "/queue", timeout=30) or {}).get("queue_running") or []
        return running[0][1] if running else None

    def queued(self):
        queue = self.request(COMFY + "/queue", timeout=30) or {}
        return bool(queue.get("queue_running") or queue.get("queue_pending"))

    def history(self):
        return self.request(COMFY + "/history?max_items=60", timeout=60) or {}

    def ram_free_mib(self):
        return windows_ram_free_mib()

    def readiness(self):
        script = Path(__file__).with_name("Check-ChatReadiness.ps1")
        self.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script)],
                 timeout=180)


# ---------------------------------------------------------------- one relay


def _comfy_is_off(error):
    """Refused means nothing is running. A slow or odd answer means it is busy."""
    return isinstance(getattr(error, "reason", error), ConnectionRefusedError)


def wait_for_gap(box, wait_s):
    """True once ComfyUI has been empty for a few seconds, or is not running."""
    until, quiet = box.clock() + wait_s, 0
    while box.clock() < until:
        try:
            quiet = 0 if box.queued() else quiet + 1
        except (OSError, ValueError) as error:
            if _comfy_is_off(error):
                return True
            quiet = 0
        if quiet >= QUIET_CHECKS:
            return True
        box.sleep(1)
    return False


def one_relay(box, say, wait_s=600):
    try:
        before = box.relays()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        say(f"RELAYS: could not be counted ({type(error).__name__}); nothing was touched")
        return False
    if len(before) == 1:
        say("RELAYS: 1 running, nothing to clean up")
        return True
    say(f"RELAYS: {len(before)} running; waiting for a gap between pictures")
    if not wait_for_gap(box, wait_s):
        say("RELAYS: pictures were drawn the whole time, so nothing was touched")
        return False
    if not box.pm2("stop"):
        say("RELAYS: PM2 would not stop kr-relay, so nothing else was touched")
        return False
    try:
        box.sleep(3)
        for pid in box.relays():
            box.kill(pid)
        box.sleep(12)
        left = len(box.relays())
        say(f"RELAYS: {left} left after stopping them all (should be 0)")
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        say(f"RELAYS: clean-up interrupted ({type(error).__name__})")
    finally:
        started = box.pm2("restart")
    box.sleep(15)
    try:
        after = len(box.relays())
    except (OSError, ValueError, subprocess.SubprocessError):
        after = "unknown"
    say(f"RELAYS: {after} running now (should be 1); PM2 started it: {'yes' if started else 'NO'}")
    return after == 1


# ---------------------------------------------------------------- pictures


def picture_seconds(entry):
    """How long ComfyUI took over one finished picture, or None."""
    times = {}
    for message in ((entry.get("status") or {}).get("messages") or []):
        if isinstance(message, list) and len(message) == 2 and isinstance(message[1], dict):
            times[message[0]] = message[1].get("timestamp")
    start, end = times.get("execution_start"), times.get("execution_success")
    if not all(isinstance(t, (int, float)) for t in (start, end)) or end <= start:
        return None
    return (end - start) / 1000


def picture_kind(entry):
    """Same models, sizes and steps make the same kind. Words and seeds do not count."""
    prompt = entry.get("prompt")
    graph = prompt[2] if isinstance(prompt, list) and len(prompt) > 2 else None
    if not isinstance(graph, dict):
        return None
    nodes = []
    for node in graph.values():
        if not isinstance(node, dict):
            continue
        inputs = node.get("inputs") or {}
        kept = {k: v for k, v in inputs.items() if "seed" not in k and (
            isinstance(v, (int, float)) or (isinstance(v, str) and MODEL_FILE.search(v)))}
        nodes.append(json.dumps([node.get("class_type"), kept], sort_keys=True))
    return tuple(sorted(nodes)) or None


def compare_picture(history, picture, tested):
    """(seconds, [seconds of earlier pictures of the same kind])."""
    entry = history.get(picture) or {}
    kind = picture_kind(entry)
    others = [picture_seconds(other) for key, other in history.items()
              if key not in tested and kind is not None and picture_kind(other) == kind]
    return picture_seconds(entry), [s for s in others if s is not None]


def wait_for_picture(box, wait_s, skip=()):
    until = box.clock() + wait_s
    while box.clock() < until:
        try:
            picture = box.drawing()
        except (OSError, ValueError) as error:
            if _comfy_is_off(error):
                raise
            picture = None
        if picture and picture not in skip:
            return picture
        box.sleep(1)
    return None


def _watch(box, picture, ended, stop):
    """Note when the picture finishes. A missed poll is not a finish."""
    while not stop.is_set():
        try:
            if box.drawing() != picture:
                ended.append(box.clock())
                return
        except (OSError, ValueError):
            pass
        stop.wait(WATCH_S)


def time_one_reply(box, say, picture, tested, make_executor=OllamaExecutor, model=MODEL):
    lines, ended, stop = [], [], threading.Event()
    executor = make_executor(log=lines.append, cpu_threads=cpu_threads())
    job = {"id": 1, "attempt": 1, "provider": "ollama", "model": model, "request": {
        "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": QUESTION}],
        "maxTokens": 160, "temperature": 0.7, "format": "text"}}
    watcher = threading.Thread(target=_watch, args=(box, picture, ended, stop), daemon=True)
    watcher.start()
    started, result, problem = box.clock(), None, None
    try:
        result = executor(job, lambda **_: None)
    except GpuUsed:
        problem = "the model asked for graphics memory, so it was unloaded"
    except Exception as error:  # noqa: BLE001 - report it, this is only a check
        problem = f"{type(error).__name__}: {error}"
    finished = box.clock()
    phases = {m[1]: int(m[2]) / 1000 for line in lines
              for m in [re.search(r"phase=(\w+) ms=(\d+)", line)] if m}
    if problem:
        say(f"REPLY: none ({problem})")
    else:
        usage = result["usage"]
        say(f"REPLY: model loaded in {phases.get('cold_load', 0):.1f}s, first word at "
            f"{phases.get('executor_first_content', 0):.1f}s, finished at "
            f"{phases.get('generation_complete', 0):.1f}s ({usage['promptTokens']} tokens read, "
            f"{usage['completionTokens']} written)")
    # Its own time is only known once it is done; a long film is not waited out.
    until = box.clock() + 600
    while not ended and box.clock() < until:
        box.sleep(1)
    stop.set()
    if not ended:
        say("PICTURE: still being drawn ten minutes later, so not compared")
        return problem is None
    say(f"PICTURE: ended {ended[0] - started:.1f}s after the reply began; both ran together for "
        f"{max(0, min(ended[0], finished) - started):.1f}s")
    box.sleep(2)
    seconds, others = compare_picture(box.history(), picture, tested | {picture})
    if seconds is None:
        say("PICTURE: its time could not be read")
    elif not others:
        say(f"PICTURE: took {seconds:.1f}s; no earlier picture of the same kind to compare")
    else:
        say(f"PICTURE: took {seconds:.1f}s; {len(others)} of the same kind without a reply took "
            f"{statistics.median(others):.1f}s (middle one; {min(others):.1f} to {max(others):.1f})")
    return problem is None


def measure(box, say, rounds=2, wait_s=600, make_executor=OllamaExecutor):
    tested = set()
    for number in range(rounds):
        say(f"MEASURING {number + 1} of {rounds}: waiting for a picture to be drawn")
        try:
            picture = wait_for_picture(box, wait_s if number == 0 else 180, tested)
        except (OSError, ValueError) as error:
            say(f"MEASURING: ComfyUI is not answering ({type(error).__name__})")
            return
        if picture is None:
            say("MEASURING: no picture came along, so nothing was measured this time")
            return
        try:
            free = box.ram_free_mib()
        except (OSError, AttributeError):
            free = None
        needed = min_free_ram_from_env()
        say(f"MEMORY: {free if free is not None else 'unknown'} MiB free, {needed} needed; "
            f"using {cpu_threads()} processor threads")
        if free is None or free < needed:
            say("MEASURING: stopped, there is not enough free memory to answer this way")
            return
        try:
            worked = time_one_reply(box, say, picture, tested, make_executor)
        except (OSError, ValueError) as error:
            say(f"MEASURING: interrupted ({type(error).__name__})")
            return
        tested.add(picture)
        if not worked:
            return


def main(argv=None, box=None, say=None):
    parser = argparse.ArgumentParser(description="Clean up extra relays, then time a reply during a picture.")
    parser.add_argument("--wait-minutes", type=int, default=10)
    options = parser.parse_args(argv)
    box = box or Box()
    say = say or (lambda text: print(text, flush=True))
    wait_s = max(1, options.wait_minutes) * 60
    one_relay(box, say, wait_s)
    measure(box, say, wait_s=wait_s)
    try:
        box.readiness()
    except (OSError, subprocess.SubprocessError) as error:
        say(f"The chat check did not finish ({type(error).__name__})")
    say("FINISHED. Paste everything above.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
