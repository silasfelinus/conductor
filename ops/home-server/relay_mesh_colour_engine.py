"""A private ComfyUI, started only while one coloured mesh is being made.

The art engine on port 8188 runs an older ComfyUI with about sixty custom nodes,
so it is never updated or altered for this. The 0.41.0 copy staged for the text
benchmark already holds every node TRELLIS.2 needs; the relay runs that copy on
its own port while it owns the GPU lease, then stops it and frees the card. The
one file of our own nodes it loads, comfy_nodes/holodeck_outer_shell.py, is copied
into the private root at each start, so a pull is enough to update it.

mesh_colour_setup.py downloads the model files and writes READY once their
digests match. Without READY the relay does not offer to make coloured meshes.
"""
import json
import os
import re
import shutil
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

from relay_mesh_executor import CHILD_ENV
from relay_subprocess import background_creation_flags

PORT = 8191
START_SECONDS = 300
READY = "colour-ready.json"
SHELL_NODE_FILE = Path(__file__).resolve().parent / "comfy_nodes" / "holodeck_outer_shell.py"
SENTINEL_NODE = "HolodeckOuterShell"
NODE_ARGS = ["--disable-all-custom-nodes", "--whitelist-custom-nodes", SHELL_NODE_FILE.name,
             "--disable-api-nodes", "--disable-auto-launch",
             "--disable-metadata"]  # else the whole graph is written into every model
# folder, file, bytes, SHA-256 as published on Hugging Face (Comfy-Org/TRELLIS.2 and Comfy-Org/BiRefNet).
MODEL_FILES = (
    ("diffusion_models", "trellis_2_int8_convrot.safetensors", 5253048192,
     "d01952ad137213f6a868f86b6b877026276f84af5eec23069217475a0bad3a31"),
    ("vae", "trellis_2_shape_vae_bf16.safetensors", 1095844024,
     "de0cb4949a76c59ee5c091a995a69bcc8c51d5aeda939f0c641a50d2a72341f4"),
    ("vae", "trellis_2_texture_vae_bf16.safetensors", 948461364,
     "714e5ebf094a610e12a8e3b5175c18a62f37f6ea4218acb6073644456b73ab0e"),
    ("clip_vision", "dino_v3_vit_l.safetensors", 1212559776,
     "5cb785e458de7c460579082418af81f5c62380c181599344bdc60898c63468ee"),
    ("background_removal", "birefnet.safetensors", 444473596,
     "9ab37426bf4de0567af6b5d21b16151357149139362e6e8992021b8ce356a154"),
)


class ColourEngineError(RuntimeError):
    """The private engine could not be started; nothing was submitted to it."""


def _request(url, body=None, timeout=10):
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with opener.open(request, timeout=timeout) as response:
        raw = response.read(4 * 1024 * 1024)
    return json.loads(raw) if raw.strip() else None


def place_node(root):
    folder = Path(root) / "custom_nodes"
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SHELL_NODE_FILE, folder / SHELL_NODE_FILE.name)


def files_ready(root):
    """True once setup recorded matching digests and every file is still whole."""
    root = Path(root)
    try:
        ready = json.loads((root / READY).read_text(encoding="utf-8"))
        return ready.get("schemaVersion") == 1 and all(
            ready["sha256"].get(name) == digest
            and (root / "models" / folder / name).stat().st_size == size
            for folder, name, size, digest in MODEL_FILES)
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        return False


class ColourEngine:
    def __init__(self, *, root, comfy_dir, python, input_root, output_root, art_url,
                 port=PORT, run=subprocess.run, popen=subprocess.Popen, request=_request,
                 clock=time.monotonic, sleep=time.sleep, windows=os.name == "nt"):
        self.root, self.comfy_dir, self.python = Path(root), Path(comfy_dir), Path(python)
        self.input_root, self.output_root = str(input_root), str(output_root)
        self.art_url, self.port = art_url.rstrip("/"), port
        self.url = f"http://127.0.0.1:{port}"
        self.run, self.popen, self.request = run, popen, request
        self.clock, self.sleep, self.windows = clock, sleep, windows
        self.process = None

    def available(self):
        return (self.python.is_file() and (self.comfy_dir / "main.py").is_file()
                and files_ready(self.root))

    def alive(self):
        try:
            info = self.request(f"{self.url}/object_info/{SENTINEL_NODE}", timeout=10)
        except (OSError, ValueError):
            return False
        return isinstance(info, dict) and SENTINEL_NODE in info

    def running(self):
        """False only when the engine is certainly gone, never just slow to answer."""
        if self.process is not None:
            return self.process.poll() is None
        try:
            self.request(f"{self.url}/system_stats", timeout=20)
        except urllib.error.HTTPError:
            return True
        except urllib.error.URLError as error:
            return not isinstance(error.reason, ConnectionRefusedError)
        except (OSError, ValueError):
            return True
        return True

    def start(self):
        if self.alive():
            return
        if not self.available():
            raise ColourEngineError("colour engine or its model files are missing")
        # The art engine keeps its last model on the card until asked to let go.
        try:
            self.request(f"{self.art_url}/free", {"unload_models": True, "free_memory": True}, timeout=20)
            self.sleep(3)
        except (OSError, ValueError):
            pass
        env = {key: value for key, value in os.environ.items() if key.upper() in CHILD_ENV}
        env["PYTHONIOENCODING"] = "utf-8"
        logs = self.root / "logs"
        logs.mkdir(parents=True, exist_ok=True)
        place_node(self.root)
        with (logs / "colour-engine.log").open("wb") as log:
            self.process = self.popen(
                [str(self.python), "-s", "main.py", "--listen", "127.0.0.1", "--port", str(self.port),
                 "--base-directory", str(self.root), "--input-directory", self.input_root,
                 "--output-directory", self.output_root, *NODE_ARGS],
                cwd=self.comfy_dir, env=env, stdin=subprocess.DEVNULL, stdout=log,
                stderr=subprocess.STDOUT, creationflags=background_creation_flags())
        deadline = self.clock() + START_SECONDS
        while self.clock() < deadline:
            if self.process.poll() is not None:
                self.process = None
                raise ColourEngineError("colour engine stopped while starting")
            if self.alive():
                return
            self.sleep(2)
        self.stop()
        raise ColourEngineError("colour engine did not start in time")

    def stop(self):
        """Stop it and give the card back. Never touches another program."""
        process, self.process = self.process, None
        pid = str(process.pid) if process is not None and process.poll() is None else None
        if pid is None and self.windows and self.alive():
            pid = self._leftover()  # started by a relay that has since restarted
        if pid is None:
            return
        if self.windows:
            # venv python.exe is a launcher; the interpreter is its child.
            self.run(["taskkill", "/F", "/T", "/PID", pid], capture_output=True, timeout=60,
                     creationflags=background_creation_flags())
        else:
            process.terminate()
        if process is not None:
            try:
                process.wait(60)
            except subprocess.TimeoutExpired:
                process.kill()

    def _leftover(self):
        """PID of our own engine on its port, only if its command line proves it."""
        script = (f"$c = Get-NetTCPConnection -State Listen -LocalPort {self.port} "
                  "-ErrorAction SilentlyContinue | Select-Object -First 1; if ($c) { "
                  "$p = Get-CimInstance Win32_Process -Filter \"ProcessId=$($c.OwningProcess)\"; "
                  "\"$($p.ProcessId)|$($p.CommandLine)\" }")
        try:
            out = self.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                           capture_output=True, text=True, timeout=60,
                           creationflags=background_creation_flags()).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            return None
        pid, _, command = out.partition("|")
        ours = (re.search(rf"--port\s+{self.port}\b", command)
                and str(self.root).lower() in command.lower() and "main.py" in command)
        return pid if pid.isdigit() and ours else None


def build_colour_engine(env, *, input_root, output_root, art_url):
    """None when this PC has no colour setup; nothing else about meshes changes."""
    windows = os.name == "nt"
    root = env.get("KR_MESH_COLOUR_ROOT", "").strip() or ("D:/comfy-mesh-colour" if windows else "")
    home = env.get("KR_MESH_COLOUR_COMFY", "").strip() or ("D:/comfy-text-benchmark/ComfyUI" if windows else "")
    python = env.get("KR_MESH_COLOUR_PYTHON", "").strip() or (
        "D:/comfy-text-benchmark/venv/Scripts/python.exe" if windows else "")
    if not (root and home and python):
        return None
    return ColourEngine(root=root, comfy_dir=home, python=python,
                        input_root=input_root, output_root=output_root, art_url=art_url)
