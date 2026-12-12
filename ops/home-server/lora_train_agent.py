"""kr-lora-train — pull-based LoRA training agent for Kind Robots (LoRA Studio).

The third pull agent beside kr-relay (renders) and kr-download (model files).
Silas queues a training from Admin > LoRA Studio: a trigger word, a base model,
settings, and a chosen set of images from images/lora/<folder>/. This agent:

  1. claims the next PENDING training   POST /api/lora/training/claim
  2. downloads the chosen images and writes a kohya dataset (captions with the
     trigger word first, dataset.toml with an ABSOLUTE image_dir -- kohya
     resolves a relative one against its own working directory, 2026-10-09)
  3. takes the GPU politely: pauses the ArtJob queue (/api/art/queue/control,
     so jobs stay queued and the site says why), waits for ComfyUI to be idle
     twice in a row, then asks ComfyUI to free its VRAM
  4. runs kohya sd-scripts (sdxl_train_network.py, train_network.py or
     flux_train_network.py) with no console window, streaming step / epoch /
     loss / log tail back to POST /api/lora/training/{id}/progress; a reply of
     {cancelled: true} (Cancel in LoRA Studio) kills the trainer
  5. registers <trigger>_v<version>.safetensors through the same scan_loras +
     import_catalog path as watched-folder drops and kr-download, so the file
     lands in the canonical LoRA tree and becomes a Resource
  6. POST /api/lora/training/{id}/complete with the Resource id; the site sets
     the trigger, category and privacy and queues the style samples
  7. always resumes the art queue -- but only if this agent paused it.

On failure it POSTs .../failed with the trainer's last lines. A failure before
the trainer starts (share blinked, ComfyUI never went idle) is retryable; the
server hands it back to the queue until its attempts run out.

Run via pm2 as the `kr-lora-train` app (ecosystem.config.js). Env:
  KR_BASE_URL, KR_RELAY_TOKEN       shared with the relay
  KR_SD_SCRIPTS                     kohya checkout with its venv (D:/ai/sd-scripts)
  KR_ENGINE_MODEL_ROOT              where ComfyUI reads models (D:/comfy/comfy-fast/models)
  KR_LORA_DIR                       sorted LoRA root (default <engine root>/Lora)
  KR_LORA_TRAIN_WORK                scratch for datasets and logs (D:/ai/lora-train)
  KR_LORA_TRAIN_POLL_SECONDS        claim interval, default 60
  KR_LORA_TRAIN_HOURS               optional local-hour window to START trainings,
                                    e.g. "22-7"; empty means any time
  KR_LORA_TRAIN_MAX_HOURS           hard timeout per training, default 8
  KR_LORA_TRAIN_IDLE_WAIT_MINUTES   how long to wait for ComfyUI to go idle, default 45
  KR_LORA_TRAIN_STOP_RELAY          "1" also stops pm2 kr-relay while training
  KR_FLUX_CLIP_L, KR_FLUX_T5XXL, KR_FLUX_AE   text encoders / VAE for FLUX runs
  COMFY_URL                         default http://127.0.0.1:8188
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import deque
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

try:
    import gpu_lease as shared_gpu_lease  # host-wide GPU lease (t-017)
except Exception:  # pragma: no cover - the lease is additive protection
    shared_gpu_lease = None

try:
    import relay_agent as relay
except Exception:  # pragma: no cover - tests import pieces without the relay env
    relay = None

ENGINE_MODEL_ROOT = os.environ.get(
    "KR_ENGINE_MODEL_ROOT", os.environ.get("KR_MODEL_ROOT", "D:/comfy/comfy-fast/models")
).strip()
LORA_DIR = os.environ.get("KR_LORA_DIR", os.path.join(ENGINE_MODEL_ROOT, "Lora")).strip()
SD_SCRIPTS = os.environ.get("KR_SD_SCRIPTS", "D:/ai/sd-scripts").strip()
WORK_ROOT = os.environ.get("KR_LORA_TRAIN_WORK", "D:/ai/lora-train").strip()
POLL_SECONDS = float(os.environ.get("KR_LORA_TRAIN_POLL_SECONDS", "60") or 60)
TRAIN_HOURS = os.environ.get("KR_LORA_TRAIN_HOURS", "").strip()
MAX_HOURS = float(os.environ.get("KR_LORA_TRAIN_MAX_HOURS", "8") or 8)
IDLE_WAIT_MINUTES = float(os.environ.get("KR_LORA_TRAIN_IDLE_WAIT_MINUTES", "45") or 45)
STOP_RELAY = os.environ.get("KR_LORA_TRAIN_STOP_RELAY", "").strip() in ("1", "true", "yes")
COMFY_URL = os.environ.get("COMFY_URL", "http://127.0.0.1:8188").rstrip("/")
FLUX_CLIP_L = os.environ.get("KR_FLUX_CLIP_L", "").strip()
FLUX_T5XXL = os.environ.get("KR_FLUX_T5XXL", "").strip()
FLUX_AE = os.environ.get("KR_FLUX_AE", "").strip()
AGENT_ID = os.environ.get("AGENT_ID", socket.gethostname())
PAUSE_NOTE_PREFIX = "kr-lora-train"
PROGRESS_SECONDS = 20
LOG_TAIL_LINES = 80

# Windows: no console window for the trainer (the 2026-09 popup hunt), and its
# own process group so a cancel can take the whole accelerate tree down.
CREATE_NO_WINDOW = 0x08000000
CREATE_NEW_PROCESS_GROUP = 0x00000200

STEP_RE = re.compile(r"steps:\s*\d+%.*?\|\s*(\d+)/(\d+)\s*\[[^\]]*?([\d.]+)\s*(s/it|it/s)(?:.*?avr_loss=([\d.eE+-]+))?")
EPOCH_RE = re.compile(r"\bepoch (\d+)/(\d+)", re.IGNORECASE)


class TrainingError(Exception):
    def __init__(self, message, retryable=False):
        super().__init__(message)
        self.retryable = retryable


class Cancelled(Exception):
    pass


def log(message):
    stamp = datetime.now().astimezone()
    hour = (stamp.hour % 12) or 12
    line = (
        f"{stamp:%b} {stamp.day} {hour}:{stamp.minute:02d}:{stamp.second:02d}"
        f"{'AM' if stamp.hour < 12 else 'PM'} lora-train {message}"
    )
    try:
        print(line, flush=True)
    except (UnicodeEncodeError, OSError):
        pass


def base_url():
    return relay.KR_BASE_URL if relay else os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")


def token():
    return relay.KR_RELAY_TOKEN if relay else os.environ.get("KR_RELAY_TOKEN", "").strip()


def api(method, path, body=None, timeout=60):
    status, response = relay.http_json(method, f"{base_url()}{path}", body, bearer=token(), timeout=timeout)
    return status, response or {}


# ---------------------------------------------------------------- pure helpers


def within_hours(window, hour):
    """True when `hour` (0-23) falls in a "start-end" local window. "22-7" wraps midnight."""
    if not window:
        return True
    match = re.fullmatch(r"\s*(\d{1,2})\s*-\s*(\d{1,2})\s*", window)
    if not match:
        return True
    start, end = int(match.group(1)) % 24, int(match.group(2)) % 24
    if start == end:
        return True
    if start < end:
        return start <= hour < end
    return hour >= start or hour < end


def safe_name(value, fallback="item"):
    clean = re.sub(r"[^A-Za-z0-9_.-]+", "-", str(value or "")).strip("-.")
    return clean[:80] or fallback


def subset_dir_name(training):
    settings = training["settings"]
    class_word = safe_name(training.get("classWord") or training["kind"].lower(), "subject").replace("-", " ")
    return f"{int(settings['repeats'])}_{training['trigger']} {class_word}"


def dataset_toml(training, image_dir):
    settings = training["settings"]
    resolution = int(settings["resolution"])
    keep = int(settings.get("keepTokens", 1))
    return (
        "[general]\n"
        "enable_bucket = true\n"
        f"shuffle_caption = {'true' if settings.get('shuffleCaption') else 'false'}\n"
        f"keep_tokens = {keep}\n"
        "caption_extension = '.txt'\n"
        "\n"
        "[[datasets]]\n"
        f"resolution = {resolution}\n"
        f"batch_size = {int(settings['batchSize'])}\n"
        f"min_bucket_reso = {max(256, resolution // 2)}\n"
        f"max_bucket_reso = {min(2048, resolution * 2)}\n"
        "\n"
        "  [[datasets.subsets]]\n"
        f"  image_dir = '{Path(image_dir).as_posix()}'\n"
        f"  num_repeats = {int(settings['repeats'])}\n"
        f"  flip_aug = {'true' if settings.get('flipAugment') else 'false'}\n"
    )


def resolve_base_model(training, engine_root=None):
    """The base model file on this box: checkpoints/ for SDXL and SD 1.5, diffusion_models/ for FLUX."""
    engine_root = Path(engine_root or ENGINE_MODEL_ROOT)
    relative = str(training.get("baseModel") or "").replace("\\", "/").lstrip("/")
    if not relative or ".." in relative.split("/"):
        raise TrainingError("The training has no usable base model path.")
    if Path(relative).is_absolute():
        return Path(relative)
    folder = "diffusion_models" if training["architecture"] == "FLUX" else "checkpoints"
    candidates = [engine_root / folder / relative, engine_root / "unet" / relative]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return candidates[0]


def warmup_steps(settings, total_steps):
    if settings.get("lrScheduler") in ("constant",):
        return 0
    return int(min(100, max(0, round(total_steps * 0.05))))


def total_steps(training):
    settings = training["settings"]
    images = len(training["images"])
    per_epoch = -(-images * int(settings["repeats"]) // max(1, int(settings["batchSize"])))
    return per_epoch * int(settings["epochs"])


def train_command(training, base_model, dataset_config, output_dir, sd_scripts=None):
    """The accelerate/kohya command line for one training, as an argv list."""
    sd_scripts = Path(sd_scripts or SD_SCRIPTS)
    settings = training["settings"]
    architecture = training["architecture"]
    accelerate = sd_scripts / "venv" / ("Scripts/accelerate.exe" if os.name == "nt" else "bin/accelerate")
    script = {
        "SDXL": "sdxl_train_network.py",
        "SD15": "train_network.py",
        "FLUX": "flux_train_network.py",
    }[architecture]
    te_lr = float(settings.get("textEncoderLearningRate") or 0)
    steps = total_steps(training)

    cmd = [
        str(accelerate), "launch", "--num_cpu_threads_per_process", "1", script,
        "--pretrained_model_name_or_path", str(base_model),
        "--dataset_config", str(dataset_config),
        "--output_dir", str(output_dir),
        "--output_name", training["outputName"],
        "--save_model_as", "safetensors",
        "--network_dim", str(int(settings["networkDim"])),
        "--network_alpha", str(int(settings["networkAlpha"])),
        "--learning_rate", repr(float(settings["learningRate"])),
        "--optimizer_type", settings["optimizer"],
        "--lr_scheduler", settings["lrScheduler"],
        "--lr_warmup_steps", str(warmup_steps(settings, steps)),
        "--max_train_epochs", str(int(settings["epochs"])),
        "--save_every_n_epochs", str(int(settings["saveEveryNEpochs"])),
        "--train_batch_size", str(int(settings["batchSize"])),
        "--gradient_checkpointing",
        "--cache_latents", "--cache_latents_to_disk",
        "--sdpa",
        "--max_data_loader_n_workers", "1",
        "--seed", str(int(settings["seed"])),
        "--metadata_title", training["outputName"],
        "--training_comment", f"Kind Robots LoRA Studio #{training['id']}: trigger {training['trigger']}",
    ]
    if float(settings.get("noiseOffset") or 0) > 0:
        cmd += ["--noise_offset", repr(float(settings["noiseOffset"]))]
    if settings["optimizer"] == "Adafactor":
        cmd += ["--optimizer_args", "scale_parameter=False", "relative_step=False", "warmup_init=False"]

    if architecture == "FLUX":
        missing = [name for name, value in (("KR_FLUX_CLIP_L", FLUX_CLIP_L), ("KR_FLUX_T5XXL", FLUX_T5XXL), ("KR_FLUX_AE", FLUX_AE)) if not value]
        if missing:
            raise TrainingError(f"FLUX training needs {', '.join(missing)} set on the render box.")
        cmd += [
            "--clip_l", FLUX_CLIP_L, "--t5xxl", FLUX_T5XXL, "--ae", FLUX_AE,
            "--network_module", "networks.lora_flux",
            "--network_train_unet_only",
            "--cache_text_encoder_outputs", "--cache_text_encoder_outputs_to_disk",
            "--fp8_base", "--blocks_to_swap", "18",
            "--timestep_sampling", "shift", "--discrete_flow_shift", "3.1582",
            "--model_prediction_type", "raw", "--guidance_scale", "1.0",
            "--mixed_precision", "bf16", "--save_precision", "bf16",
        ]
        return cmd

    cmd += ["--network_module", "networks.lora", "--mixed_precision", "fp16", "--save_precision", "fp16"]
    if float(settings.get("minSnrGamma") or 0) > 0:
        cmd += ["--min_snr_gamma", repr(float(settings["minSnrGamma"]))]
    if te_lr > 0:
        cmd += ["--text_encoder_lr", repr(te_lr), "--unet_lr", repr(float(settings["learningRate"]))]
    else:
        cmd += ["--network_train_unet_only"]
        if architecture == "SDXL":
            cmd += ["--cache_text_encoder_outputs"]
    return cmd


def parse_progress(line, state):
    """Fold one trainer output line into the progress dict; True when it moved."""
    moved = False
    epoch = EPOCH_RE.search(line)
    if epoch:
        state["epoch"], state["totalEpochs"] = int(epoch.group(1)), int(epoch.group(2))
        moved = True
    step = STEP_RE.search(line)
    if step:
        state["step"], state["totalSteps"] = int(step.group(1)), int(step.group(2))
        rate = float(step.group(3))
        if rate > 0:
            state["secondsPerStep"] = rate if step.group(4) == "s/it" else round(1 / rate, 3)
        if step.group(5):
            try:
                state["loss"] = float(step.group(5))
            except ValueError:
                pass
        state["phase"] = "training"
        moved = True
    lower = line.lower()
    if "caching latents" in lower:
        state["phase"], moved = "caching latents", True
    elif "caching text encoder" in lower:
        state["phase"], moved = "caching text encoder outputs", True
    return moved


def final_output(output_dir, output_name):
    path = Path(output_dir) / f"{output_name}.safetensors"
    return path if path.is_file() and path.stat().st_size > 0 else None


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resource_id_from_import(result, file_hash, output_name):
    resources = list((result or {}).get("resources") or [])
    for resource in resources:
        if file_hash and resource.get("hash") == file_hash:
            return resource.get("id")
    for resource in resources:
        if output_name in str(resource.get("localPath") or resource.get("name") or ""):
            return resource.get("id")
    return resources[0].get("id") if len(resources) == 1 else None


# ------------------------------------------------------------- side effects


class Reporter:
    """Posts progress at most every PROGRESS_SECONDS and learns about cancels."""

    def __init__(self, training_id):
        self.training_id = training_id
        self.state = {"phase": "preparing"}
        self.lines = deque(maxlen=LOG_TAIL_LINES)
        self.last_post = 0.0
        self.cancelled = False

    def add_line(self, line):
        line = line.rstrip()
        if not line:
            return
        if self.lines and self.lines[-1].startswith("steps:") and line.startswith("steps:"):
            self.lines[-1] = line
        else:
            self.lines.append(line)
        if parse_progress(line, self.state):
            self.post()

    def phase(self, phase, message=None):
        self.state["phase"] = phase
        self.state["message"] = message
        log(f"#{self.training_id} {phase}{': ' + message if message else ''}")
        self.post(force=True)

    def log_tail(self):
        return "\n".join(self.lines)

    def post(self, force=False):
        now = time.monotonic()
        if not force and now - self.last_post < PROGRESS_SECONDS:
            return
        self.last_post = now
        body = dict(self.state)
        body["logTail"] = self.log_tail()
        try:
            status, response = api("POST", f"/api/lora/training/{self.training_id}/progress", body, timeout=30)
        except Exception as error:  # network blips must not kill a two-hour run
            log(f"progress post failed: {error}")
            return
        if status == 200 and (response.get("data") or {}).get("cancelled"):
            self.cancelled = True


def download_image(url, destination):
    request = urllib.request.Request(f"{base_url()}{url}")
    request.add_header("Authorization", f"Bearer {token()}")
    with urllib.request.urlopen(request, timeout=120) as response, open(destination, "wb") as handle:
        shutil.copyfileobj(response, handle)
    if os.path.getsize(destination) == 0:
        raise TrainingError(f"{url} downloaded empty", retryable=True)


def build_dataset(training, work_dir, reporter):
    image_dir = Path(work_dir) / "img" / subset_dir_name(training)
    if image_dir.parent.exists():
        shutil.rmtree(image_dir.parent)
    image_dir.mkdir(parents=True)
    images = training["images"]
    if not images:
        raise TrainingError("The training has no images.")
    for index, image in enumerate(images, start=1):
        extension = Path(image["file"]).suffix.lower() or ".png"
        stem = f"{index:03d}"
        try:
            download_image(image["url"], image_dir / f"{stem}{extension}")
        except urllib.error.HTTPError as error:
            raise TrainingError(f"Could not fetch {image['file']}: HTTP {error.code}", retryable=error.code >= 500)
        except (urllib.error.URLError, OSError) as error:
            raise TrainingError(f"Could not fetch {image['file']}: {error}", retryable=True)
        (image_dir / f"{stem}.txt").write_text(image["caption"] + "\n", encoding="utf-8")
        if index % 10 == 0 or index == len(images):
            reporter.phase("downloading images", f"{index}/{len(images)}")
    config = Path(work_dir) / "dataset.toml"
    config.write_text(dataset_toml(training, image_dir), encoding="utf-8")
    return config


def comfy_json(path, body=None, timeout=15):
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(f"{COMFY_URL}{path}", data=data, method="POST" if data else "GET")
    if data:
        request.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        raw = response.read().decode() or "null"
    return json.loads(raw)


def comfy_idle():
    try:
        queue = comfy_json("/queue")
    except (urllib.error.URLError, OSError, ValueError):
        return True  # ComfyUI down holds no VRAM worth waiting for
    return not (queue or {}).get("queue_running") and not (queue or {}).get("queue_pending")


def queue_control():
    status, response = api("GET", "/api/art/queue/control", timeout=30)
    return response.get("data") if status == 200 else None


def set_queue_paused(paused, note=None):
    status, response = api("POST", "/api/art/queue/control", {"paused": paused, "note": note}, timeout=30)
    if status != 200:
        raise TrainingError(f"Could not {'pause' if paused else 'resume'} the art queue: HTTP {status} {response.get('message')}", retryable=True)


def pm2(*args):
    try:
        subprocess.run(["pm2", *args], capture_output=True, timeout=60, creationflags=CREATE_NO_WINDOW if os.name == "nt" else 0)
    except (OSError, subprocess.SubprocessError) as error:
        log(f"pm2 {' '.join(args)} failed: {error}")


class GpuLease:
    """Pause the art queue, wait for ComfyUI to drain, free VRAM; undo on exit."""

    def __init__(self, training, reporter):
        self.training = training
        self.reporter = reporter
        self.paused_here = False
        self.stopped_relay = False
        self.shared = None

    def __enter__(self):
        try:
            return self._acquire()
        except BaseException:
            self.__exit__(None, None, None)
            raise

    def _acquire(self):
        state = queue_control() or {}
        if not state.get("paused"):
            note = f"{PAUSE_NOTE_PREFIX} {AGENT_ID}: training LoRA #{self.training['id']} {self.training['outputName']}"
            set_queue_paused(True, note)
            self.paused_here = True
        self.reporter.phase("waiting for the GPU", "Art queue paused; waiting for ComfyUI to finish its current job.")
        deadline = time.monotonic() + IDLE_WAIT_MINUTES * 60
        idle_checks = 0
        while idle_checks < 2:
            if self.reporter.cancelled:
                raise Cancelled()
            if time.monotonic() > deadline:
                raise TrainingError(f"ComfyUI stayed busy for {IDLE_WAIT_MINUTES:.0f} minutes.", retryable=True)
            idle_checks = idle_checks + 1 if comfy_idle() else 0
            time.sleep(20)
            self.reporter.post()
        # The shared lease also fences TextJob batches (Ollama), which the
        # ComfyUI idle check above cannot see. A crashed holder frees it.
        if shared_gpu_lease is not None:
            lease = shared_gpu_lease.GpuLease(f"{AGENT_ID} LoRA trainer")
            self.reporter.phase("waiting for the GPU", "Waiting for the shared GPU lease.")
            if not lease.acquire(
                f"training LoRA #{self.training['id']}",
                max(0.0, deadline - time.monotonic()),
                poll_s=10,
                should_stop=lambda: self.reporter.cancelled,
            ):
                if self.reporter.cancelled:
                    raise Cancelled()
                holder = (lease.holder() or {}).get("owner") or "another consumer"
                raise TrainingError(f"Shared GPU lease stayed held by {holder}.", retryable=True)
            self.shared = lease
        if STOP_RELAY:
            pm2("stop", "kr-relay")
            self.stopped_relay = True
        try:
            comfy_json("/free", {"unload_models": True, "free_memory": True}, timeout=60)
        except (urllib.error.URLError, OSError, ValueError):
            pass
        return self

    def __exit__(self, *exc):
        if self.shared is not None:
            self.shared.release()
            self.shared = None
        if self.stopped_relay:
            pm2("start", "kr-relay")
        if self.paused_here:
            for attempt in range(5):
                try:
                    set_queue_paused(False, None)
                    log("art queue resumed")
                    break
                except Exception as error:
                    log(f"resume attempt {attempt + 1} failed: {error}")
                    time.sleep(15)
        return False


def kill_tree(process):
    if process.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], capture_output=True, creationflags=CREATE_NO_WINDOW)
    else:
        try:
            os.killpg(process.pid, signal.SIGTERM)
        except OSError:
            process.kill()


def run_trainer(cmd, reporter, log_path):
    log(f"$ {' '.join(cmd[:6])} …")
    flags = (CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP) if os.name == "nt" else 0
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
    process = subprocess.Popen(
        cmd,
        cwd=SD_SCRIPTS,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        env=env,
        creationflags=flags,
        start_new_session=os.name != "nt",
    )
    deadline = time.monotonic() + MAX_HOURS * 3600

    def watchdog():
        while process.poll() is None:
            if reporter.cancelled or time.monotonic() > deadline:
                kill_tree(process)
                return
            reporter.post()
            time.sleep(5)

    threading.Thread(target=watchdog, daemon=True).start()
    buffer = b""
    with open(log_path, "ab") as log_file:
        while True:
            chunk = process.stdout.read1(4096) if hasattr(process.stdout, "read1") else process.stdout.read(4096)
            if not chunk:
                break
            log_file.write(chunk)
            buffer += chunk
            parts = re.split(rb"[\r\n]", buffer)
            buffer = parts.pop()
            for part in parts:
                reporter.add_line(part.decode("utf-8", "replace"))
    if buffer:
        reporter.add_line(buffer.decode("utf-8", "replace"))
    code = process.wait()
    if reporter.cancelled:
        raise Cancelled()
    if time.monotonic() > deadline:
        raise TrainingError(f"Training ran past {MAX_HOURS:g} hours and was stopped.")
    return code


def register(training, output_path, work_dir, reporter):
    """Hand the finished file to the canonical LoRA scanner/importer; return the Resource id."""
    import lora_import_agent as model_import

    reporter.phase("registering", "Scanning and cataloging the trained LoRA.")
    staging = Path(LORA_DIR) / f".train-import-{training['id']}"
    staging.mkdir(parents=True, exist_ok=True)
    staged = staging / output_path.name
    shutil.copy2(output_path, staged)
    file_hash = sha256_file(staged)
    result = model_import.process_lora_folder(str(staging), str(Path(work_dir) / "import"))
    resource_id = resource_id_from_import(result, file_hash, training["outputName"])
    if not resource_id:
        raise TrainingError(f"Trained {output_path.name}, but the importer returned no Resource id; the file is in {staging}.")
    try:
        if not any(staging.iterdir()):
            staging.rmdir()
    except OSError:
        pass
    return int(resource_id)


def train(training):
    reporter = Reporter(training["id"])
    work_dir = Path(WORK_ROOT) / f"{training['id']}-{safe_name(training['outputName'])}"
    output_dir = work_dir / "output"
    log_path = work_dir / "train.log"
    try:
        work_dir.mkdir(parents=True, exist_ok=True)
        output_dir.mkdir(exist_ok=True)
        accelerate = Path(SD_SCRIPTS) / "venv" / ("Scripts/accelerate.exe" if os.name == "nt" else "bin/accelerate")
        if not accelerate.is_file():
            raise TrainingError(f"kohya sd-scripts is not installed at {SD_SCRIPTS} (no {accelerate.name}); see projects/comic-creator/docs/lora-training.md for the one-time setup.")
        base_model = resolve_base_model(training)
        if not base_model.is_file():
            raise TrainingError(f"Base model not found on the render box: {base_model}")
        reporter.phase("downloading images", f"0/{len(training['images'])}")
        dataset_config = build_dataset(training, work_dir, reporter)
        cmd = train_command(training, base_model, dataset_config, output_dir)

        with GpuLease(training, reporter):
            reporter.phase("training", f"{total_steps(training)} steps on {base_model.name}")
            code = run_trainer(cmd, reporter, log_path)
        output = final_output(output_dir, training["outputName"])
        if code != 0 or not output:
            raise TrainingError(
                f"kohya exited {code} and wrote {'no' if not output else 'a'} {training['outputName']}.safetensors. "
                f"Full log: {log_path}"
            )
        resource_id = register(training, output, work_dir, reporter)
        status, response = api(
            "POST",
            f"/api/lora/training/{training['id']}/complete",
            {"resourceId": resource_id, "outputFile": output.name, "logTail": reporter.log_tail()},
            timeout=180,
        )
        if status != 200:
            raise TrainingError(f"Registered Resource #{resource_id} but completion failed: HTTP {status} {response.get('message')}")
        log(f"#{training['id']} done: {response.get('message')}")
    except Cancelled:
        log(f"#{training['id']} cancelled from LoRA Studio")
    except TrainingError as error:
        report_failure(training, str(error), reporter, error.retryable)
    except Exception as error:  # anything unexpected still reports, never strands the row
        report_failure(training, f"{type(error).__name__}: {error}", reporter, False)


def report_failure(training, message, reporter, retryable):
    log(f"#{training['id']} failed: {message}")
    try:
        api(
            "POST",
            f"/api/lora/training/{training['id']}/failed",
            {"error": message, "logTail": reporter.log_tail(), "retryable": retryable},
            timeout=60,
        )
    except Exception as error:
        log(f"failure report failed too: {error}")


def resume_orphaned_pause():
    """A crash mid-training leaves the queue paused with our note; undo it at startup."""
    try:
        state = queue_control() or {}
        if state.get("paused") and str(state.get("note") or "").startswith(f"{PAUSE_NOTE_PREFIX} {AGENT_ID}"):
            set_queue_paused(False, None)
            log("resumed an art-queue pause left by a previous run")
    except Exception as error:
        log(f"could not check for an orphaned pause: {error}")


def claim():
    status, response = api("POST", "/api/lora/training/claim", {"agentId": AGENT_ID}, timeout=60)
    if status != 200:
        log(f"claim failed: HTTP {status} {response.get('message') or ''}")
        return None
    return (response.get("data") or {}).get("training")


def main():
    if relay is None:
        sys.exit("relay_agent could not be imported; run from ops/home-server")
    if not token():
        sys.exit("KR_RELAY_TOKEN is not set")
    log(f"starting as {AGENT_ID}; sd-scripts {SD_SCRIPTS}; work {WORK_ROOT}; window {TRAIN_HOURS or 'any time'}")
    resume_orphaned_pause()
    while True:
        try:
            if within_hours(TRAIN_HOURS, datetime.now().hour):
                training = claim()
                if training:
                    log(f"claimed #{training['id']} {training['outputName']} ({len(training['images'])} images, {training['architecture']})")
                    train(training)
                    continue
        except Exception as error:
            log(f"poll error: {error}")
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
