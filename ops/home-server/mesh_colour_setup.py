"""One-time setup for coloured 3D models on Ferngrotto. Run it yourself; it resumes.

Downloads about 9 GB of model files into D:\\comfy-mesh-colour, checks every
SHA-256, and proves the staged ComfyUI 0.41.0 can see them. It installs no
program and never touches the art ComfyUI, its models or its settings. At the
end it waits for the picture being drawn to finish, then restarts kr-relay.

The files and their licences:
  TRELLIS.2 (Microsoft) and BiRefNet: MIT.
  DINOv3 (Meta): the DINOv3 License. Using it means agreeing to that licence.
      https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gpu_lease import GpuLease  # noqa: E402
from relay_mesh_colour_engine import (  # noqa: E402
    MODEL_FILES, NODE_ARGS, PORT, READY, SENTINEL_NODE, _request, files_ready, place_node)
from relay_subprocess import background_creation_flags  # noqa: E402

SOURCES = {name: ("https://huggingface.co/Comfy-Org/"
                  + ("BiRefNet" if folder == "background_removal" else "TRELLIS.2")
                  + f"/resolve/main/{folder}/{name}") for folder, name, _, _ in MODEL_FILES}
SPARE_BYTES = 3 * 1024 ** 3
CHUNK = 4 * 1024 * 1024


class SetupStopped(RuntimeError):
    pass


def say(text):
    print(time.strftime("%H:%M:%S ") + text, flush=True)


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def download(url, target, size, expected, *, opener=urllib.request.urlopen, sleep=time.sleep, tries=30):
    """Resume target.part until it is whole, then keep it only if its digest matches."""
    if target.is_file() and target.stat().st_size == size and digest(target) == expected:
        say(f"{target.name}: already here")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(target.name + ".part")
    shown = -1
    while tries:
        have = part.stat().st_size if part.exists() else 0
        if have > size:
            part.unlink()
            have = 0
        if have == size:
            break
        before = have
        try:
            request = urllib.request.Request(url, headers={"Range": f"bytes={have}-"} if have else {})
            with opener(request, timeout=60) as response, part.open("ab" if have else "wb") as out:
                if have and response.status != 206:
                    out.truncate(0)
                    have = 0
                while block := response.read(CHUNK):
                    out.write(block)
                    have += len(block)
                    if have * 10 // size != shown:
                        shown = have * 10 // size
                        say(f"{target.name}: {shown * 10}%")
            if have <= before:
                raise OSError("nothing arrived")
        except (OSError, urllib.error.URLError) as error:
            tries -= 1
            say(f"{target.name}: connection lost ({type(error).__name__}), carrying on in 20 seconds")
            sleep(20)
    if not part.exists() or part.stat().st_size != size:
        raise SetupStopped(f"{target.name} did not finish. Run the same line again to carry on")
    if digest(part) != expected:
        part.unlink()
        raise SetupStopped(f"{target.name} arrived damaged and was removed. Run the same line again")
    os.replace(part, target)
    say(f"{target.name}: downloaded and checked")


def comfy_version(home):
    try:
        found = re.search(r'__version__\s*=\s*"([0-9.]+)"', (Path(home) / "comfyui_version.py").read_text("utf-8"))
    except OSError:
        return None
    return found.group(1) if found else None


def check_engine(home, python, holodeck):
    if not Path(python).is_file() or not (Path(home) / "main.py").is_file():
        raise SetupStopped(f"The ComfyUI copy from the text test is not at {home}. Nothing was downloaded")
    if not (Path(home) / "comfy_extras" / "nodes_trellis2.py").is_file():
        raise SetupStopped(f"ComfyUI {comfy_version(home)} at {home} is too old for color. Nothing was downloaded")
    if not (Path(holodeck) / "tools" / "trellis-workflow.mjs").is_file():
        raise SetupStopped(f"The Holodeck copy at {holodeck} needs its update first. Nothing was downloaded")
    say(f"ComfyUI {comfy_version(home)} is in place")


def check_gpu(python, run=subprocess.run):
    out = run([str(python), "-s", "-c", "import torch; print(torch.__version__, torch.cuda.is_available())"],
              capture_output=True, text=True, timeout=180, creationflags=background_creation_flags())
    if out.returncode or not out.stdout.strip().endswith("True"):
        raise SetupStopped("That ComfyUI copy cannot see the graphics card: "
                           + (out.stdout.strip() or out.stderr.strip()[-200:]))
    say(f"PyTorch {out.stdout.split()[0]} sees the graphics card")


def prove_engine(root, home, python, popen=subprocess.Popen, request=_request, clock=time.monotonic,
                 sleep=time.sleep, run=subprocess.run):
    """Start it once without the graphics card and ask whether it lists all five files."""
    log_path = Path(root) / "logs" / "setup-check.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    port = PORT + 1
    place_node(root)
    with log_path.open("wb") as log:
        process = popen([str(python), "-s", "main.py", "--cpu", "--listen", "127.0.0.1", "--port", str(port),
                         "--base-directory", str(root), *NODE_ARGS],
                        cwd=str(home), stdin=subprocess.DEVNULL, stdout=log,
                        stderr=subprocess.STDOUT, creationflags=background_creation_flags(),
                        env={k: v for k, v in os.environ.items() if not k.upper().startswith("KR_")})
    wanted = ("UNETLoader", "VAELoader", "CLIPVisionLoader", "LoadBackgroundRemovalModel",
              "Trellis2TextureStage", SENTINEL_NODE)
    try:
        deadline = clock() + 300
        while clock() < deadline:
            if process.poll() is not None:
                raise SetupStopped(f"The ComfyUI copy stopped while starting. Its log is {log_path}")
            try:
                listed = {node: request(f"http://127.0.0.1:{port}/object_info/{node}") for node in wanted}
            except (OSError, ValueError):
                sleep(3)
                continue
            text = json.dumps(listed)
            missing = [name for _, name, _, _ in MODEL_FILES if name not in text]
            missing += [node for node, answer in listed.items() if node not in (answer or {})]
            if missing:
                raise SetupStopped("ComfyUI does not list: " + ", ".join(missing))
            say("ComfyUI lists all five model files")
            return
        raise SetupStopped(f"The ComfyUI copy did not answer. Its log is {log_path}")
    finally:
        if process.poll() is None:
            if os.name == "nt":
                run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True, timeout=60,
                    creationflags=background_creation_flags())
            else:
                process.terminate()
            process.wait(60)


def restart_relay(run=subprocess.run, lease=None):
    lease = lease or GpuLease("mesh colour setup", os.environ.get("KR_GPU_LEASE_FILE") or None)
    say("Waiting for the current picture to finish, so the relay can restart")
    if not lease.acquire("restart kr-relay", 3600):
        raise SetupStopped("The queue stayed busy for an hour. Later, run: pm2.cmd restart kr-relay")
    try:
        pm2 = shutil.which("pm2.cmd") or shutil.which("pm2") or "pm2.cmd"
        done = run([pm2, "restart", "kr-relay"], capture_output=True, text=True, encoding="utf-8",
                   errors="replace", timeout=120, creationflags=background_creation_flags())
    finally:
        lease.release()
    if done.returncode:
        raise SetupStopped("The files are ready, but kr-relay did not restart. Run: pm2.cmd restart kr-relay")
    say("kr-relay restarted")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default="D:/comfy-mesh-colour")
    parser.add_argument("--comfy", default="D:/comfy-text-benchmark/ComfyUI")
    parser.add_argument("--python", default="D:/comfy-text-benchmark/venv/Scripts/python.exe")
    parser.add_argument("--holodeck", default="D:/code/holodeck")
    parser.add_argument("--no-restart", action="store_true")
    options = parser.parse_args(argv)
    root = Path(options.root)
    try:
        check_engine(options.comfy, options.python, options.holodeck)
        check_gpu(options.python)
        root.mkdir(parents=True, exist_ok=True)
        waiting = 0
        for folder, name, size, _ in MODEL_FILES:
            target = root / "models" / folder / name
            held = next((p.stat().st_size for p in (target, target.with_name(name + ".part")) if p.exists()), 0)
            waiting += max(0, size - held)
        if shutil.disk_usage(root).free < waiting + SPARE_BYTES:
            raise SetupStopped(f"{root.anchor} needs about {(waiting + SPARE_BYTES) / 1e9:.0f} GB free")
        say(f"{waiting / 1e9:.1f} GB to download into {root}")
        for folder, name, size, expected in MODEL_FILES:
            download(SOURCES[name], root / "models" / folder / name, size, expected)
        prove_engine(root, options.comfy, options.python)
        (root / READY).write_text(json.dumps({
            "schemaVersion": 1, "comfyui": comfy_version(options.comfy),
            "sha256": {name: expected for _, name, _, expected in MODEL_FILES}}), encoding="utf-8")
        if not files_ready(root):
            raise SetupStopped("The files changed while they were being checked. Run the same line again")
        if not options.no_restart:
            restart_relay()
    except SetupStopped as stop:
        say(f"STOPPED: {stop}")
        return 1
    say("COLOR READY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
