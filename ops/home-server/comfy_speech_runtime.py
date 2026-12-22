"""Serendipity t-027: isolated speech runtime on the verified text stack.

Owner feedback (2026-12-14): reuse the verified Text Generation install, do
not reinstall it. The speech process therefore runs the existing
D:/comfy-text-benchmark interpreter and ComfyUI 0.41.0 source unchanged, with

  --base-directory D:/comfy-speech-benchmark   own custom_nodes, models, output
  PYTHONPATH=D:/comfy-speech-benchmark/site-overlay

The overlay holds only the packages the pinned QwenTTS node needs that the
text venv lacks, so torch 2.15.0+cu132 is shared, not duplicated, and the
text backend never sees the overlay.

Modes
  (default)              plan only; no host access
  --check-dependencies   pip dry-run inside the text venv with every installed
                         version as a constraint. Network for index metadata;
                         installs nothing. Writes a report, lock and summary.
  --stage --authorize-staging "<owner receipt>" --resolution <dir>
                         pinned node checkout, hash-locked overlay install
                         (--no-deps --require-hashes --only-binary), then an
                         import receipt. Never touches the text venv, live
                         ComfyUI, model files or the GPU.

openai-whisper is left out on purpose: only the node's transcription helper
imports it, inside try/except, and PyPI ships it as source only.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

from comfy_speech_benchmark import NODE_COMMIT, NODE_REPO
from lock_comfy_text_dependencies import canonical_name, lock_report

TEXT_ROOT = Path("D:/comfy-text-benchmark")
TEXT_PYTHON = TEXT_ROOT / "venv/Scripts/python.exe"
TEXT_COMFY = TEXT_ROOT / "ComfyUI"
ROOT = Path("D:/comfy-speech-benchmark")
NODE_DIR = ROOT / "custom_nodes/ComfyUI-QwenTTS"
OVERLAY = ROOT / "site-overlay"
RECEIPTS = Path("D:/speech-receipts")
RESERVE = 10 * 1024**3

# Exact upstream requirements.txt at NODE_COMMIT (Git blob below).
NODE_REQUIREMENTS_BLOB = "7245f60b7958544270870d572a7dc1bb079f2238"
NODE_REQUIREMENTS = (
    b"accelerate>=1.12.0\neinops>=0.8.1\nhuggingface_hub\nlibrosa>=0.11.0\n"
    b"numpy\nopenai-whisper\nsentencepiece>=0.2.1\nsoundfile>=0.13.1\n"
    b"tiktoken>=0.12.0\ntorch>=2.9.1\ntorchaudio>=2.9.1\ntransformers>=4.57.0\n"
    b"\n\n# flash-attn>=2.8.0 (optional)  # CUDA-only, speeds up attention\n"
    b"# sageattention>=1.0.0 (optional)  # CUDA-only, experimental attention backend\n"
)
OMITTED = {"openai-whisper": "transcription helper only, optional import, source-only on PyPI"}
# Never shadow these in the overlay: compiled packages in the text venv
# are built against them.
PROTECTED = frozenset({"torch", "torchvision", "numpy"})
# The node's bundled qwen_tts code targets transformers 4.57: under 5.x its
# 12 Hz tokenizer fails at import (check_model_inputs changed signature;
# first Ferngrotto window 2026-12-22). The speech process carries its own
# 4.57.3 plus the hub and tokenizers versions it accepts; the text venv keeps
# its newer copies.
SPEECH_PINS = {"transformers": "4.57.3"}
SPEECH_SHADOWED = frozenset({"transformers", "tokenizers", "huggingface-hub"})
TORCH = re.compile(r"([0-9]+\.[0-9]+\.[0-9]+)\+(cu[0-9]{3})\Z")
FREEZE = re.compile(r"([A-Za-z0-9][A-Za-z0-9_.-]*)==([0-9][A-Za-z0-9.!+_-]*)\Z")
IMPORTS = ("accelerate", "einops", "huggingface_hub", "librosa", "sentencepiece",
           "soundfile", "tiktoken", "torchaudio", "transformers")


def git_blob_id(data):
    normalized = data.replace(b"\r\n", b"\n")
    return hashlib.sha1(b"blob %d\0" % len(normalized) + normalized,
                        usedforsecurity=False).hexdigest()


def speech_requirements(torchaudio_pin):
    if git_blob_id(NODE_REQUIREMENTS) != NODE_REQUIREMENTS_BLOB:
        raise ValueError("embedded node requirements do not match the pinned blob")
    lines = []
    for raw in NODE_REQUIREMENTS.decode().splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        name = canonical_name(re.split(r"[<>=!~ ]", line, maxsplit=1)[0])
        if name in OMITTED:
            continue
        if name == "torchaudio":
            line = torchaudio_pin
        elif name in SPEECH_PINS:
            line = f"{name}=={SPEECH_PINS[name]}"
        lines.append(line)
    return lines


def parse_freeze(text):
    installed = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = FREEZE.fullmatch(line)
        if not match:
            raise ValueError("text venv holds a non-index package; inspect it first")
        installed[canonical_name(match.group(1))] = match.group(2)
    if "torch" not in installed:
        raise ValueError("text venv has no torch")
    return installed


def torchaudio_pin(installed, override=None):
    """torchaudio no longer shares torch's version number (2.9+ builds on the
    stable libtorch ABI and declares torch>=X). Pin only the CUDA flavour; the
    lock check then refuses a CPU-only or other-CUDA wheel."""
    match = TORCH.fullmatch(installed.get("torch", ""))
    if not match:
        raise ValueError("text venv torch is not an exact CUDA build")
    if override is None:
        return "torchaudio>=2.9.1", match.group(2)
    if not TORCH.fullmatch(override) or override.split("+")[1] != match.group(2):
        raise ValueError("torchaudio must be a build for the same CUDA as torch")
    return "torchaudio==" + override, match.group(2)


def constraints(installed, allow_upgrade=()):
    allowed = {canonical_name(name) for name in allow_upgrade}
    if allowed & PROTECTED:
        raise ValueError("torch, torchvision and numpy are shared and never shadowed")
    return "".join(f"{name}=={version}\n" for name, version in sorted(installed.items())
                   if name not in allowed | SPEECH_SHADOWED)


def dependency_command(python, requirements, constraint_file, cuda, report):
    return [
        str(python), "-I", "-m", "pip", "--isolated", "--disable-pip-version-check",
        "--no-input", "--no-cache-dir", "install", "--dry-run", "--only-binary=:all:",
        "--index-url", "https://pypi.org/simple",
        "--extra-index-url", f"https://download.pytorch.org/whl/{cuda}",
        "--report", str(report), "-c", str(constraint_file), "-r", str(requirements),
    ]


def overlay_lock(report, installed, allow_upgrade=()):
    """Hash lock for the overlay plus a plain summary of what it adds."""
    lock = lock_report(report, required=("torchaudio",))
    cuda = TORCH.fullmatch(installed.get("torch", ""))
    audio = next(line for line in lock.splitlines() if line.startswith("torchaudio=="))
    if not cuda or not audio.split(" ", 1)[0].endswith("+" + cuda.group(2)):
        raise ValueError("resolution picked a torchaudio wheel without the shared CUDA build")
    allowed = {canonical_name(name) for name in allow_upgrade} | SPEECH_SHADOWED
    added, replaced = [], []
    for line in lock.splitlines():
        name, version = line.split(" ", 1)[0].split("==")
        if name in PROTECTED:
            raise ValueError(f"resolution would shadow shared {name}")
        if name in installed:
            if name not in allowed:
                raise ValueError(f"resolution changes {name} without --allow-upgrade")
            if installed[name] != version:
                replaced.append(f"{name} {installed[name]} -> {version} (speech only)")
        else:
            added.append(f"{name}=={version}")
    for name, version in SPEECH_PINS.items():
        if f"{name}=={version} " not in lock:
            raise ValueError(f"resolution did not pin {name} {version}")
    return lock, {"added": added, "replaced": replaced,
                  "omitted": OMITTED, "shared": {k: installed.get(k) for k in sorted(PROTECTED)}}


def install_command(python, overlay, lock_file, cuda):
    return [
        str(python), "-I", "-m", "pip", "--isolated", "--disable-pip-version-check",
        "--no-input", "--no-cache-dir", "install", "--target", str(overlay),
        "--no-deps", "--require-hashes", "--only-binary=:all:",
        "--index-url", "https://pypi.org/simple",
        "--extra-index-url", f"https://download.pytorch.org/whl/{cuda}",
        "-r", str(lock_file),
    ]


IMPORT_CHECK = r"""
import importlib, importlib.metadata as md, json, sys
names = sys.argv[1].split(",")
for name in names:
    importlib.import_module(name)
import types
root = sys.argv[2]
for pkg, sub in (("qwen_tts", ""), ("qwen_tts.core", "/core"), ("qwen_tts.core.tokenizer_12hz", "/core/tokenizer_12hz")):
    module = types.ModuleType(pkg); module.__path__ = [root + sub]; sys.modules[pkg] = module
importlib.import_module("qwen_tts.core.tokenizer_12hz.modeling_qwen3_tts_tokenizer_v2")
import torch, torchaudio, torchaudio.compliance.kaldi, transformers
from packaging.version import Version
out = {"torch": torch.__version__, "torchaudio": torchaudio.__version__,
       "transformers": transformers.__version__,
       "imported": names,
       "torchaudio_matches_torch": torchaudio.__version__.partition("+")[2] == torch.__version__.partition("+")[2] != "",
       "transformers_ok": Version(transformers.__version__).release[:2] == (4, 57),
       "qwen_tokenizer_imported": True,
       "cuda_initialized": torch.cuda.is_initialized()}
print(json.dumps(out))
"""


def speech_env(overlay, base=None):
    """Environment for every speech-process child: offline, no user site."""
    base = os.environ if base is None else base
    env = {key: base[key] for key in ("SystemRoot", "SYSTEMROOT", "PATH", "TEMP", "TMP",
                                      "USERPROFILE", "LOCALAPPDATA", "APPDATA") if key in base}
    env.update({"PYTHONPATH": str(overlay), "PYTHONNOUSERSITE": "1",
                "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                "HF_HUB_DISABLE_TELEMETRY": "1", "PYTHONUTF8": "1"})
    return env


def import_check(python=TEXT_PYTHON, overlay=OVERLAY, run=subprocess.run):
    with tempfile.TemporaryDirectory(prefix="speech-import-") as clean:
        done = run([str(python), "-s", "-c", IMPORT_CHECK, ",".join(IMPORTS),
                    (NODE_DIR / "qwen_tts").as_posix()], cwd=clean,
                   env=speech_env(overlay), capture_output=True, text=True, timeout=600)
    if done.returncode != 0:
        tail = (done.stderr or "").strip().splitlines()[-1:] or ["no output"]
        raise RuntimeError("speech import check failed: " + tail[0][:300])
    result = json.loads(done.stdout.strip().splitlines()[-1])
    if not (result["torchaudio_matches_torch"] and result["transformers_ok"]
            and not result["cuda_initialized"]):
        raise RuntimeError("speech import check found an incompatible environment")
    return result


def freeze(python, run=subprocess.run):
    done = run([str(python), "-I", "-m", "pip", "--isolated", "--disable-pip-version-check",
                "list", "--format=freeze", "--exclude-editable"],
               capture_output=True, text=True, timeout=300, check=True)
    return parse_freeze(done.stdout)


def check_dependencies(receipts, allow_upgrade=(), torchaudio=None, python=TEXT_PYTHON,
                       run=subprocess.run):
    installed = freeze(python, run)
    pin, cuda = torchaudio_pin(installed, torchaudio)
    folder = Path(tempfile.mkdtemp(prefix="speech-resolution-", dir=receipts))
    requirements = folder / "speech-requirements.txt"
    requirements.write_text("\n".join(speech_requirements(pin)) + "\n", encoding="utf-8")
    constraint_file = folder / "text-venv-constraints.txt"
    constraint_file.write_text(constraints(installed, allow_upgrade), encoding="utf-8")
    report = folder / "pip-report.json"
    done = run(dependency_command(python, requirements, constraint_file, cuda, report),
               capture_output=True, text=True, timeout=1800)
    summary = {"resolution": folder.name, "torch": installed["torch"], "torchaudio": pin,
               "allowUpgrade": sorted(allow_upgrade), "compatible": False}
    if done.returncode != 0:
        # pip names the conflicting requirement on its last error lines.
        summary["conflict"] = [line for line in (done.stderr or "").splitlines()
                               if "conflict" in line.lower() or "requires" in line.lower()
                               or line.startswith("ERROR")][-6:]
    else:
        lock, detail = overlay_lock(json.loads(report.read_text(encoding="utf-8")),
                                    installed, allow_upgrade)
        (folder / "overlay-lock.txt").write_text(lock, encoding="utf-8")
        summary.update(detail, compatible=True,
                       lockSha256=hashlib.sha256(lock.encode()).hexdigest())
    (folder / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def reset_acl(path, run=subprocess.run):
    # tempfile trees inherit a staging-only ACL on Windows; the PM2 account
    # must read them (text-generation 2026-12-12 lesson).
    run(["icacls", str(path), "/reset", "/T", "/C", "/Q"], capture_output=True, timeout=600)


def latest_resolution(receipts):
    """Newest compatible dependency check, so the owner never copies a name."""
    best = None
    for folder in Path(receipts).glob("speech-resolution-*"):
        summary = folder / "summary.json"
        try:
            if not json.loads(summary.read_text(encoding="utf-8")).get("compatible"):
                continue
        except (OSError, ValueError):
            continue
        if best is None or summary.stat().st_mtime > best[0]:
            best = (summary.stat().st_mtime, folder.name)
    return best[1] if best else None


def stage(receipts, resolution, authorization, python=TEXT_PYTHON, run=subprocess.run):
    from stage_comfy_text import stage_source

    folder = receipts / resolution
    summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    lock_file = folder / "overlay-lock.txt"
    lock = lock_file.read_text(encoding="utf-8")
    if not summary.get("compatible") or hashlib.sha256(lock.encode()).hexdigest() != summary.get("lockSha256"):
        raise ValueError("resolution is not a verified compatible lock")
    installed = freeze(python, run)
    if installed.get("torch") != summary["torch"]:
        raise ValueError("text venv changed since the dependency check; check again")
    ROOT.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(ROOT).free < RESERVE:
        raise ValueError("insufficient D: space reserve")
    result = {"authorization": authorization, "resolution": resolution}
    result["node"] = stage_source(ROOT, NODE_DIR, {"repository": NODE_REPO, "commit": NODE_COMMIT})
    if git_blob_id((NODE_DIR / "requirements.txt").read_bytes()) != NODE_REQUIREMENTS_BLOB:
        raise ValueError("staged node requirements differ from the pinned blob")
    if OVERLAY.exists():
        marker = OVERLAY / ".kr-overlay-receipt.json"
        if not marker.is_file():
            raise ValueError("an overlay without our receipt exists; inspect it, nothing replaced")
        previous = json.loads(marker.read_text(encoding="utf-8"))
        if previous.get("lockSha256") != summary["lockSha256"]:
            # Ours from an earlier resolution: keep it beside the new one, never delete.
            kept = OVERLAY.with_name("site-overlay.previous-" + str(previous.get("resolution", "unknown")))
            if kept.exists():
                raise ValueError("an earlier overlay copy is already kept; inspect it, nothing replaced")
            OVERLAY.rename(kept)
            result["previousOverlay"] = str(kept)
    if OVERLAY.exists():
        result["overlay"] = "already installed from this lock"
    else:
        _, cuda = torchaudio_pin(installed)
        with tempfile.TemporaryDirectory(prefix=".overlay-", dir=ROOT) as temp:
            pending = Path(temp) / "site-overlay"
            done = run(install_command(python, pending, lock_file, cuda),
                       capture_output=True, text=True, timeout=3600)
            if done.returncode != 0:
                raise RuntimeError("hash-locked overlay install failed; nothing published")
            (pending / ".kr-overlay-receipt.json").write_text(json.dumps(
                {"lockSha256": summary["lockSha256"], "resolution": resolution}), encoding="utf-8")
            pending.rename(OVERLAY)
        result["overlay"] = "installed"
    # Models are staged through a temp folder too; the first window that got
    # past the import failed with Access denied on the model folders.
    for path in (NODE_DIR, OVERLAY, ROOT / "models"):
        if path.exists():
            reset_acl(path, run)
    for name in ("output", "input", "temp", "user"):
        (ROOT / name).mkdir(exist_ok=True)
    result["imports"] = import_check(python, OVERLAY, run)
    result.update(engineLaunched=False, gpuTested=False, productionModified=False,
                  textVenvModified=False, stagedUtc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    (folder / "stage-receipt.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def plan():
    return {"textRoot": str(TEXT_ROOT), "speechRoot": str(ROOT), "node": NODE_REPO,
            "nodeRevision": NODE_COMMIT, "overlay": str(OVERLAY),
            "requirements": speech_requirements("torchaudio>=2.9.1"),
            "omitted": OMITTED, "shared": sorted(PROTECTED),
            "textVenvModified": False, "engineLaunched": False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check-dependencies", action="store_true")
    mode.add_argument("--stage", action="store_true")
    parser.add_argument("--authorize-staging", default="")
    parser.add_argument("--resolution", default="latest", help="speech-resolution-* folder from the check; default the newest compatible one")
    parser.add_argument("--allow-upgrade", action="append", default=[],
                        help="let the overlay carry a newer copy of this package (not torch/numpy)")
    parser.add_argument("--torchaudio", default=None, help="exact torchaudio build, e.g. 2.11.1+cu132")
    parser.add_argument("--receipt-dir", default=str(RECEIPTS))
    args = parser.parse_args(argv)
    if not (args.check_dependencies or args.stage):
        print(json.dumps(plan(), indent=2))
        return 0
    if sys.platform != "win32":
        print("Host modes require native Windows on Ferngrotto.", file=sys.stderr)
        return 2
    receipts = Path(args.receipt_dir)
    receipts.mkdir(parents=True, exist_ok=True)
    try:
        if args.check_dependencies:
            out = check_dependencies(receipts, args.allow_upgrade, args.torchaudio)
            print(json.dumps(out, indent=2))
            return 0 if out["compatible"] else 1
        resolution = latest_resolution(receipts) if args.resolution in ("", "latest") else args.resolution
        if not args.authorize_staging.strip() or not re.fullmatch(r"speech-resolution-[A-Za-z0-9_]+", resolution or ""):
            print("Refusing: --stage needs --authorize-staging and a compatible dependency check.", file=sys.stderr)
            return 2
        print(json.dumps(stage(receipts, resolution, args.authorize_staging), indent=2))
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(json.dumps({"error": f"{type(error).__name__}: {error}"[:400]}, indent=2))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
