#!/usr/bin/env python3
"""Pull-based ArtJob relay for the Kind Robots queue.

Runs on the home server beside ComfyUI:

  1. claim a runnable ArtJob from kind_robots
  2. render it on the local engine
  3. upload the bytes through /api/art/save-generated
  4. complete the ArtJob with exact Comfy request and output provenance

The upload creates a staging ArtImage. Normal jobs keep that id. An OVERWRITE
retry is finalized by kind_robots into its stable target ArtImage id; completion
returns that canonical id and this relay uses it for local-copy naming and logs.
That distinction matters because the temporary staging ArtImage is deleted by the
server's overwrite transaction.
"""

import base64
import contextlib
import hashlib
import io
import json
import os
import re
import signal
import socket
import subprocess
import threading
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

try:
    import relay_fingerprint
except ImportError:  # loaded by file path (tests, ad-hoc runs) without this folder on sys.path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import relay_fingerprint

from relay_checkpoint_inventory import checkpoint_inventory
from relay_subprocess import background_creation_flags

KR_BASE_URL = os.environ.get(
    "KR_BASE_URL", "https://kindrobots.org"
).rstrip("/")
KR_RELAY_TOKEN = os.environ.get("KR_RELAY_TOKEN", "").strip()
KR_RELAY_USER_ID = int(os.environ.get("KR_RELAY_USER_ID", "0") or 0)
KR_LOCAL_IMAGES_DIR = os.environ.get("KR_LOCAL_IMAGES_DIR", "").strip()
COMFY_URL = os.environ.get("COMFY_URL", "http://127.0.0.1:8188").rstrip("/")
POLL_SECONDS = float(os.environ.get("POLL_SECONDS", "10"))
GEN_TIMEOUT = float(os.environ.get("GEN_TIMEOUT", "600"))
AGENT_ID = os.environ.get("AGENT_ID", socket.gethostname())
HEARTBEAT_SECONDS = float(os.environ.get("HEARTBEAT_SECONDS", "60"))
# A heartbeat cycle is a 10s engine probe plus a 15s post: 25 seconds of
# timeout, and in practice well under one. 30s is past anything healthy and far
# short of the 60s sleep, so it cannot fire on ordinary jitter.
HEARTBEAT_SLOW_SECONDS = float(os.environ.get("HEARTBEAT_SLOW_SECONDS", "30"))

# The model tree ComfyUI loads weights from, as this box sees it. The relay
# never opens these files itself -- it hands ComfyUI a workflow and ComfyUI
# does the reading -- but a render is *guaranteed* to fail when the mount is
# gone, so claiming a job in that state only burns its retry budget.
#
# 2026-08-26: alexandria rebooted, Silas-PC's SMB mappings went Unavailable,
# and the relay cheerfully claimed and failed 71 jobs at ~5/min against a
# ComfyUI that still believed (from folder_paths' cached filename lists) that
# it had the models. PENDING drained straight into FAILED while every health
# signal -- relay heartbeat, /system_stats, pm2 status -- stayed green.
#
# Unset KR_SHARE_PROBE_PATH to disable the gate; the relay then behaves exactly
# as it did before this existed.
KR_SHARE_PROBE_PATH = os.environ.get("KR_SHARE_PROBE_PATH", "").strip()
SHARE_PROBE_SECONDS = float(os.environ.get("KR_SHARE_PROBE_SECONDS", "30") or 30)

# 2026-08-28: the scandir-only check above passed on a *partially* readable
# share -- "ComfyUI listed 1 file(s) for that input" on every failure, so the
# directory answered but the specific file every krea2 job needs
# (qwen_image_vae.safetensors) was not among what got listed. One entry is
# all probe_share() needed, so the gate stayed green while the relay claimed
# and burned ~2700 jobs, all three attempts each. KR_SHARE_REQUIRED_FILES
# (comma-separated, relative to KR_SHARE_PROBE_PATH) names files probe_share
# opens and reads a byte from -- not just stats -- so a truncated listing that
# is missing one of them fails the gate instead of passing it. Unset (the
# default) to keep the directory-only check exactly as it was; opt-in, like
# the gate itself.
KR_SHARE_REQUIRED_FILES = [
    entry.strip()
    for entry in os.environ.get("KR_SHARE_REQUIRED_FILES", "").split(",")
    if entry.strip()
]

# The render engine itself, as the other half of "do not claim what this box
# cannot render". The share gate above covers a dead model mount, which fails a
# job at model load. A dead ENGINE fails it at POST /prompt, and the queue
# counts that as an attempt exactly the same way.
#
# 2026-09-02: ComfyUI crash-looped under pm2 for hours. A custom node printed a
# "\N{HIGH VOLTAGE SIGN}" at import, stdout was cp1252 (pm2 gives it a pipe),
# and the UnicodeEncodeError escaped init_extra_nodes and killed main.py before
# the Prompt Server ever bound 8188 -- so ComfyUI was not slow or wedged, it was
# absent. The share stayed perfectly readable throughout, so the share gate
# stayed open and the relay kept claiming into nothing: each job waited out
# COMFY_RECOVERY_SECONDS at POST /prompt and then burned an attempt.
#
# The galling part is that the relay already KNEW. send_heartbeats() had been
# posting COMFY ok:false to Kind Robots on every cycle the whole time; it just
# never used its own signal to decide whether to claim. Now it does.
#
# Set KR_ENGINE_GATE=0 to restore the previous always-claim behaviour.
KR_ENGINE_GATE = os.environ.get("KR_ENGINE_GATE", "1").strip().lower() not in (
    "0",
    "off",
    "false",
    "no",
    "",
)
ENGINE_PROBE_SECONDS = float(os.environ.get("KR_ENGINE_PROBE_SECONDS", "15") or 15)
ENGINE_PROBE_TIMEOUT = float(os.environ.get("KR_ENGINE_PROBE_TIMEOUT", "10") or 10)
ENGINE_PROBE_PATH = "/system_stats"

# Three answers, not two. The gate above was written for an ABSENT engine and
# treats every probe failure as that, which is wrong for the most common one.
#
# ComfyUI serves /system_stats from the same process that loads models and
# decodes latents, and those hold the GIL for long stretches: staging
# wan2.2_ti2v_5B_fp16 (9.4 GB) into VRAM stalls its event loop for minutes at a
# time. The socket stays bound and the connection is accepted, so the probe
# neither connects-refused nor answers -- it times out at
# ENGINE_PROBE_TIMEOUT and the relay calls a working engine dead.
#
# 2026-09-11, Silas: "comfy is listed as down, even though it just made that
# image." comfyui.err.log shows the other half of it -- a burst of
# `ConnectionResetError: [WinError 10054]` at 15:30:34, which is this probe (and
# the heartbeat's) hanging up on ComfyUI mid-load, 33 seconds before
# `Model WanVAE prepared` and 3 minutes before `Model WAN22 prepared`. The same
# stall is already documented in warm_object_info_async() below ("a box whose
# ComfyUI was mid-render ... ~3 minutes").
#
# So distinguish them. A refused connection still means down instantly -- that
# is the 2026-09-02 crash-loop this gate exists for, and nothing about it is
# slow. A TIMEOUT means listening-but-stalled, which is what a busy render box
# looks like, and only counts as down once it has persisted past the grace
# below. 300s clears the observed model-load stall with room to spare and still
# lands inside check_engine_heartbeat.py's 10-minute DOWN alarm, so a genuinely
# wedged engine is not hidden -- only a working one stops being libelled.
ENGINE_BUSY_GRACE_SECONDS = float(
    os.environ.get("KR_ENGINE_BUSY_GRACE_SECONDS", "300") or 300
)

ENGINE_OK = "ok"
ENGINE_BUSY = "busy"
ENGINE_DOWN = "down"


def detect_relay_build():
    """Identify the code actually running, without needing anyone to set an env var.

    "Is this a live problem or a stale one, and is the box even running the
    fix?" has cost this project real time repeatedly. On 2026-08-13 a LoRA
    resolver that had been merged, tested, and pulled was diagnosed as a stale
    deployment, because nothing in the relay's logs or its heartbeat said which
    build was running -- the actual cause was a second submission path that
    never called it. KR_RELAY_COMMIT existed for exactly this and was empty,
    because it required a human to export it on every start.

    So derive it: git first (the relay runs from a conductor checkout), then
    this file's mtime, which still answers "older or newer than the fix?" on a
    box with no git. Returns a dict; never raises, never blocks startup.
    """
    here = Path(__file__).resolve().parent

    def git(*args):
        return subprocess.run(
            ["git", *args],
            cwd=here,
            capture_output=True,
            text=True,
            timeout=5,
            check=True,
            creationflags=background_creation_flags(),
        ).stdout.strip()

    try:
        commit = git("rev-parse", "--short", "HEAD")
        committed_at = git("log", "-1", "--format=%cI")
        dirty = bool(git("status", "--porcelain", "--", "."))
        return {
            "commit": commit + ("-dirty" if dirty else ""),
            "committed_at": committed_at,
            "source": "git",
        }
    except (OSError, ValueError, subprocess.SubprocessError):
        pass

    try:
        mtime = datetime.fromtimestamp(
            Path(__file__).resolve().stat().st_mtime, timezone.utc
        ).astimezone()
        return {
            "commit": "",
            "committed_at": mtime.isoformat(timespec="seconds"),
            "source": "mtime",
        }
    except OSError:
        return {"commit": "", "committed_at": "", "source": "unknown"}


RELAY_BUILD = detect_relay_build()
# An explicit env var still wins; it just is no longer the only way to get one.
RELAY_COMMIT = os.environ.get("KR_RELAY_COMMIT", "").strip() or RELAY_BUILD["commit"]
# Derived from the loaded code (see relay_fingerprint.py), so relay-status shows
# a relay still running code main has since changed. The env var still wins.
RELAY_VERSION = os.environ.get("KR_RELAY_VERSION", "").strip() or relay_fingerprint.relay_version(
    RELAY_COMMIT
)

# .webp covers animated-clip jobs saved via ComfyUI's native SaveAnimatedWEBP
# node (kind_robots' video generator defaults to it: smaller/better quality
# than gif, no custom node needed). Without it here, find_output_file()'s
# is_video_filename() check rejects the SaveAnimatedWEBP output for a
# want_video=True job and the relay reports "no output found" even though
# ComfyUI succeeded.
VIDEO_EXTENSIONS = (".mp4", ".webm", ".mov", ".mkv", ".gif", ".webp")

# Song jobs (music-video/t-011): ACE-Step saves through SaveAudioAdvanced, and
# ComfyUI reports the file under history outputs[node]["audio"]. Without these
# an audio job's mp3 matched neither kind and the relay reported "no output",
# or -- worse, before kind_robots' supportsAudio claim gate -- an image-wanting
# search could pick it up and save-generated stored the song as a png.
AUDIO_EXTENSIONS = (".mp3", ".wav", ".flac", ".ogg", ".opus", ".m4a")
MEDIA_KINDS = ("image", "video", "audio")
DEFAULT_FILE_TYPE = {"image": "png", "video": "mp4", "audio": "mp3"}

# Named rather than inlined so the one place that has to survive a cp1252
# stdout is obvious. emit() guarantees it cannot raise; see _use_utf8_stdout.
WARN = "\N{WARNING SIGN}"
WRENCH = "\N{WRENCH}"


def _use_utf8_stdout():
    """Stop the console codepage from deciding what the relay may say.

    On Windows, Python picks stdout's encoding from the locale codepage
    (cp1252 here) whenever stdout is not a terminal -- which is exactly the
    case under pm2, where stdout is a pipe into a log file. Every non-cp1252
    character in a log message then raises UnicodeEncodeError from print().

    That is not cosmetic. `log("\N{HAMMER AND WRENCH} ...")` in
    align_workflow_asset_names and the two `\N{WARNING SIGN}` lines in
    fetch_comfy_object_info are all un-encodable in cp1252, and a raise from
    inside align_workflow_asset_names propagates out of run_comfy and FAILS
    THE JOB. ArtJobs 8276/8278 died exactly this way on 2026-08-13 -- the
    resolver had matched the LoRA and was logging the remap it was about to
    apply when print() killed the render. Worse, the warning that exists to
    report an unreachable /object_info would itself crash before reporting it.
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            # Python < 3.7, an already-detached stream, or a stream that
            # refuses reconfiguration. emit()'s fallback still covers us.
            pass


_use_utf8_stdout()


def emit(line):
    """print() that can never take a job down with it.

    _use_utf8_stdout() should make this unreachable, but a log call is not
    worth a failed render under any circumstance, so the encoding is degraded
    rather than raised. backslashreplace keeps the line readable and reversible
    (a dropped remap line is a lost diagnosis) instead of silently emitting
    nothing.
    """
    try:
        print(line, flush=True)
    except UnicodeEncodeError:
        encoding = getattr(sys.stdout, "encoding", None) or "ascii"
        print(
            line.encode(encoding, "backslashreplace").decode(encoding, "replace"),
            flush=True,
        )
    except OSError:
        # A closed or broken stdout must not end the relay either.
        pass


def human_time(moment):
    """`Aug 13 3:47PM` -- the scannable half of the timestamp.

    Built by hand rather than with strftime because the no-pad directives that
    would express it are platform-specific: %-I/%-d are glibc, Windows wants
    %#I/%#d, and this relay runs on Windows. %b is portable, the rest is
    arithmetic.
    """
    hour = (moment.hour % 12) or 12
    meridiem = "AM" if moment.hour < 12 else "PM"
    return (
        f"{moment:%b} {moment.day} "
        f"{hour}:{moment.minute:02d}:{moment.second:02d}{meridiem}"
    )


def log(message):
    # One readable local time, seconds included. The ISO stamp that used to
    # lead every line was dropped as noise (Silas, 2026-08-13) -- what it bought
    # was an explicit UTC offset for correlating against ArtJob
    # createdAt/updatedAt, and in practice the box's own local time reads fine
    # for that. Seconds stay because job timings are compared at that
    # granularity (a claim and its submit are seconds apart).
    emit(f"{human_time(datetime.now().astimezone())} relay {message}")


def log_build_identity():
    """Log which build is running, at startup, before anything can go wrong.

    Pairs with log_media_roots(): state that is invisible until it causes a
    confusing failure hours later belongs in the log at boot.
    """
    build = RELAY_BUILD
    commit = RELAY_COMMIT or "unknown"
    when = build["committed_at"] or "unknown"
    if build["source"] == "git":
        log(f"build {commit} committed {when} (git)")
    elif build["source"] == "mtime":
        log(f"build {commit or 'unknown'} relay_agent.py modified {when} (no git)")
    else:
        log("build unknown (no git, no readable mtime)")


def http_json(method, url, body=None, bearer=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(url, data=data, method=method)
    request.add_header("Content-Type", "application/json")
    if bearer:
        request.add_header("Authorization", f"Bearer {bearer}")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, json.loads(response.read().decode() or "null")
    except urllib.error.HTTPError as error:
        try:
            payload = json.loads(error.read().decode() or "null")
        except (ValueError, OSError):
            payload = None
        return error.code, payload


def post_heartbeat(engine, ok, latency_ms, note=None):
    body = {"engine": engine, "ok": ok, "latencyMs": latency_ms}
    if note:
        # The endpoint stores this on the ServerHealthCheck row, which is the
        # only place "up, but it was mid-render when we asked" can be read back
        # from later. Without it a busy beat is indistinguishable from an idle
        # one on the dashboard.
        body["note"] = note
    try:
        http_json(
            "POST",
            f"{KR_BASE_URL}/api/server/heartbeat",
            body,
            bearer=KR_RELAY_TOKEN,
            timeout=15,
        )
    except Exception as error:  # noqa: BLE001 - never crash on heartbeat
        log(f"heartbeat({engine}) failed to post: {error}")


def resolve_seconds(url):
    """How long DNS takes for `url`'s host, or None if it failed.

    Separated out because it is the one step in a heartbeat cycle that NO
    timeout covers. urlopen(timeout=N) sets the socket timeout, and the socket
    does not exist until after socket.getaddrinfo() has returned -- so a
    resolver that answers slowly (or not at all, until it falls through to a
    secondary) blocks for as long as it likes with the 15-second post timeout
    looking on. This box has a documented history of it: kr-relay.out.log
    carries `[Errno 11002] getaddrinfo failed` on 2026-09-02.
    """
    host = urllib.parse.urlsplit(url).hostname
    if not host:
        return None
    started = time.monotonic()
    try:
        socket.getaddrinfo(host, None)
    except OSError:
        return None
    return time.monotonic() - started


_heartbeat_engine_state = {"busy_since": None}


def send_heartbeats():
    """Report whether ComfyUI can render, not whether it answered in 10s.

    These are different questions during a video render, and conflating them is
    what put "COMFY down" on the dashboard while the box was busy producing the
    image Silas was looking at (2026-09-11). A probe that TIMES OUT against a
    bound socket says the engine is loading a model or decoding, which is the
    engine working; only a refusal, or a stall that outlasts
    ENGINE_BUSY_GRACE_SECONDS, is worth calling down.
    """
    status, detail, comfy_ms = probe_engine_status(COMFY_URL)
    comfy_ok, busy_for = busy_verdict(
        _heartbeat_engine_state, status, time.monotonic()
    )

    note = None
    if status == ENGINE_BUSY:
        note = (
            f"busy: no answer within {ENGINE_PROBE_TIMEOUT:g}s for {busy_for:.0f}s "
            f"({detail})"
        )
        if not comfy_ok:
            note = (
                f"{note}; past the {ENGINE_BUSY_GRACE_SECONDS:g}s busy grace, "
                "reporting down"
            )
    elif status == ENGINE_DOWN:
        note = detail or None

    # Timed separately so a slow cycle names its own culprit. COMFY_URL is
    # 127.0.0.1 and needs no resolver; KR_BASE_URL is the one that leaves the
    # house.
    dns_seconds = resolve_seconds(KR_BASE_URL)
    post_started = time.monotonic()
    post_heartbeat("COMFY", comfy_ok, comfy_ms, note=note)
    return dns_seconds, time.monotonic() - post_started


def start_heartbeat_thread():
    """Send heartbeats on their own clock, independent of the poll loop.

    Before this, the poll loop itself decided when to call send_heartbeats() --
    once per pass, only between jobs. That means a single long or wedged
    process(job) call (synchronous: claim -> render -> upload -> complete, no
    yielding back to the loop) silently stops heartbeats for the entire
    duration, because the loop never comes back around to check the cadence
    until process() returns. conductor/t-147 (ArtJob 21616, 2026-09-05): the
    relay's one concurrent slot hung inside process() for ~30 minutes with no
    error and no other job claimed. A watchdog reading heartbeat freshness
    during that window could not tell "alive but busy" from "silent" -- both
    look identical: no heartbeat. Decoupling the two means a wedged job still
    posts COMFY health on schedule, which is the only signal that actually
    distinguishes those two cases.

    Runs on a daemon thread so it never blocks startup or shutdown; each tick
    swallows its own exceptions (send_heartbeats -> post_heartbeat already
    does) so a transient failure here can never kill the thread or the relay.
    """

    def _loop():
        while True:
            started = time.monotonic()
            timings = None
            try:
                timings = send_heartbeats()
            except Exception as error:  # noqa: BLE001 - heartbeat must never die
                log(f"heartbeat loop failed to send: {error}")

            # A cycle that SUCCEEDS slowly is invisible without this line, and
            # that is the shape 2026-09-06 actually had: the COMFY series
            # carried one beat every ~7 minutes for 2h20m while kr-relay.out.log
            # recorded not one "failed to post". Every beat that was attempted
            # arrived; they were simply attempted 7 minutes apart. Nothing here
            # can pace itself that slowly -- sleep(60) plus a 10s probe and a
            # 15s post is 85 seconds -- so the excess was spent inside a call
            # whose timeout did not bind it. Say so, with the phase breakdown,
            # rather than leaving the next reader to infer it from a gap in a
            # chart on another machine.
            elapsed = time.monotonic() - started
            if elapsed >= HEARTBEAT_SLOW_SECONDS:
                detail = ""
                if timings:
                    dns_seconds, post_seconds = timings
                    dns_text = "FAILED" if dns_seconds is None else f"{dns_seconds:.1f}s"
                    detail = f" (dns {dns_text}, post {post_seconds:.1f}s)"
                log(
                    f"heartbeat cycle took {elapsed:.1f}s{detail} - over the "
                    f"{HEARTBEAT_SLOW_SECONDS:.0f}s that a healthy cycle cannot "
                    "exceed; beats will look sparse off-box"
                )
            time.sleep(HEARTBEAT_SECONDS)

    if HEARTBEAT_SECONDS <= 0:
        log("heartbeat thread disabled (HEARTBEAT_SECONDS <= 0)")
        return None
    thread = threading.Thread(target=_loop, name="heartbeat", daemon=True)
    thread.start()
    return thread


MESH_SETUP_RETRY_SECONDS = 300


def start_mesh_recovery(*, quiet=False):
    """(recovery or None, True when only a configured folder was missing)."""
    if os.environ.get("KR_MESH_RECOVERY_ENABLED", "").strip() != "1":
        return None, False
    try:
        from relay_mesh_recovery import MeshSetupMissing, build_mesh_recovery
    except Exception as error:  # noqa: BLE001 - ordinary art remains available
        log(f"mesh recovery unavailable ({type(error).__name__})")
        return None, False
    try:
        recovery = build_mesh_recovery(
            base_url=KR_BASE_URL, token=KR_RELAY_TOKEN,
            agent_id=AGENT_ID, comfy_url=COMFY_URL, log=log,
        )
    except MeshSetupMissing as error:
        if not quiet:
            log(f"mesh recovery unavailable ({error.detail}); "
                f"retrying every {MESH_SETUP_RETRY_SECONDS}s")
        return None, True
    except Exception as error:  # noqa: BLE001 - ordinary art remains available
        code = ""
        if isinstance(error, OSError):
            winerror = getattr(error, "winerror", None)
            code = (f" WinError {winerror}" if isinstance(winerror, int)
                    else f" errno {error.errno}" if isinstance(error.errno, int) else "")
        log(f"mesh recovery unavailable ({type(error).__name__}{code})")
        return None, False
    log("mesh recovery enabled; fresh admission " +
        ("enabled" if getattr(recovery, "admission_enabled", False) else "disabled"))
    return recovery, False


def claim_job(*, mesh_capable=False, mesh_colour=False):
    inventory = checkpoint_inventory_for_claim()
    status, response = http_json(
        "POST",
        f"{KR_BASE_URL}/api/art/queue/claim",
        {
            "agentId": AGENT_ID,
            "agentVersion": RELAY_VERSION,
            "supportsInputImages": True,
            **({"mesh3dRevision": 1, "singleSlot": True} if mesh_capable is True else {}),
            # Coloured meshes need the TRELLIS.2 files that mesh_colour_setup.py checks.
            **({"supportsMeshColour": True} if mesh_capable is True and mesh_colour is True else {}),
            **({"checkpointInventory": inventory} if inventory is not None else {}),
            # kind_robots holds payload.media == "audio" jobs back from any
            # relay that does not say this (music-video/t-020 claim gate).
            "supportsAudio": True,
            # The running relay_media_agent wrapper supplies a *live* preflight
            # callback. Unknown/older relays must never claim VACE work.
            "supportsVideoRestyle": bool(
                callable(globals().get("supports_video_restyle"))
                and supports_video_restyle()
            ),
            # Coat Dance Grab bag jobs carry one look per motion window. Only
            # a relay whose VACE worker honours that schedule may claim them.
            "supportsVideoRestyleStrength": bool(
                callable(globals().get("supports_video_restyle"))
                and supports_video_restyle()
            ),
            "supportsVideoRestyleGrabBag": bool(
                callable(globals().get("supports_video_restyle"))
                and supports_video_restyle()
            ),
            # Coat Dance Fast draft jobs sample with the CausVid LoRA. Only a
            # relay whose ComfyUI lists that LoRA may claim them.
            "supportsVideoRestyleFast": bool(
                callable(globals().get("supports_video_restyle_fast"))
                and supports_video_restyle_fast()
            ),
            "supportsCompletionProof": True,
            "supportsDerivativeAttemptReceipt": True,
            # claim.post.ts defaults this on (only an explicit false means FIFO);
            # sent anyway so model-affinity scheduling never depends on that default.
            "smartQueue": True,
        },
        bearer=KR_RELAY_TOKEN,
    )
    if status == 404:
        detail = ""
        if isinstance(response, dict):
            detail = str(response.get("message") or response.get("error") or "")[:200]
        log(f"claim got 404 - body: {detail or '(non-JSON body)'} - waiting")
        return None
    if status != 200 or not response or not response.get("success"):
        log(f"claim failed: HTTP {status} {response and response.get('message')}")
        return None
    return (response.get("data") or {}).get("job")


def decode_image_entry(entry):
    name = (entry or {}).get("name")
    data = (entry or {}).get("imageData") or ""
    if not name or not data:
        raise ValueError('each images entry needs "name" and "imageData"')
    if data.lstrip().lower().startswith("data:") and "," in data:
        data = data.split(",", 1)[1]
    return name, base64.b64decode(data)


def build_image_upload_request(name, raw, boundary):
    extension = os.path.splitext(name)[1].lstrip(".").lower() or "png"
    mime = "image/jpeg" if extension in ("jpg", "jpeg") else f"image/{extension}"
    parts = [
        (
            f"--{boundary}\r\n"
            f'Content-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f"Content-Type: {mime}\r\n\r\n"
        ).encode(),
        raw,
        (
            f"\r\n--{boundary}\r\n"
            'Content-Disposition: form-data; name="type"\r\n\r\ninput\r\n'
            f"--{boundary}\r\n"
            'Content-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
            f"--{boundary}--\r\n"
        ).encode(),
    ]
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def upload_comfy_input_images(payload):
    images = payload.get("images") or []
    if not isinstance(images, list):
        raise ValueError('COMFY payload "images" must be a list')
    for entry in images:
        name, raw = decode_image_entry(entry)
        boundary = "krrelay" + base64.b16encode(os.urandom(12)).decode().lower()
        body, content_type = build_image_upload_request(name, raw, boundary)
        request = urllib.request.Request(
            f"{COMFY_URL}/upload/image", data=body, method="POST"
        )
        request.add_header("Content-Type", content_type)
        with urllib.request.urlopen(request, timeout=120) as response:
            uploaded = json.loads(response.read().decode() or "null")
        if not uploaded or not uploaded.get("name"):
            raise RuntimeError(f"ComfyUI input upload failed for {name}")
        log(f"uploaded input image {uploaded['name']}")


def is_video_filename(filename):
    return bool(filename) and filename.lower().endswith(VIDEO_EXTENSIONS)


def is_audio_filename(filename):
    return bool(filename) and filename.lower().endswith(AUDIO_EXTENSIONS)


def filename_kind(filename):
    if is_audio_filename(filename):
        return "audio"
    if is_video_filename(filename):
        return "video"
    return "image"


def payload_media_kind(payload):
    """The output kind a job wants, from payload.media (image when unset)."""
    media = str((payload or {}).get("media") or "").strip().lower()
    return media if media in MEDIA_KINDS else "image"


def normalize_media_kind(want):
    """Accept the historical want_video bool as well as a kind string."""
    if isinstance(want, str) and want in MEDIA_KINDS:
        return want
    return "video" if want else "image"


def file_extension(filename):
    return os.path.splitext(filename or "")[1].lstrip(".").lower()


def find_output_file(value, want_video):
    """Find the first ComfyUI output of the wanted kind.

    `want_video` keeps its historical name and bool form; it also accepts a
    kind string ("image", "video", "audio").
    """
    kind = normalize_media_kind(want_video)
    if not value:
        return None
    if isinstance(value, list):
        for item in value:
            found = find_output_file(item, kind)
            if found:
                return found
        return None
    if isinstance(value, dict):
        filename = value.get("filename")
        if isinstance(filename, str) and filename:
            if filename_kind(filename) == kind:
                return {
                    "filename": filename,
                    "subfolder": value.get("subfolder", "") or "",
                    "type": value.get("type", "output") or "output",
                }
        for child in value.values():
            found = find_output_file(child, kind)
            if found:
                return found
    return None


def download_comfy_file(file_meta):
    from urllib.parse import urlencode

    query = urlencode(
        {
            "filename": file_meta["filename"],
            "subfolder": file_meta.get("subfolder", ""),
            "type": file_meta.get("type", "output"),
        }
    )
    request = urllib.request.Request(f"{COMFY_URL}/view?{query}")
    with urllib.request.urlopen(request, timeout=180) as response:
        return response.read()


def extract_comfy_output(outputs, want_video, prompt_id=None):
    kind = normalize_media_kind(want_video)
    file_meta = find_output_file(outputs, kind)
    if not file_meta:
        return None
    raw = download_comfy_file(file_meta)
    extension = file_extension(file_meta["filename"])
    return {
        "data_b64": base64.b64encode(raw).decode(),
        "file_type": extension or DEFAULT_FILE_TYPE[kind],
        "is_video": kind == "video",
        "is_audio": kind == "audio",
        "comfy": {
            "prompt_id": prompt_id,
            "output": file_meta,
            "image_hash": hashlib.sha256(raw).hexdigest(),
        },
    }


def describe_comfy_error(entry):
    """Pull the node/exception detail out of a ComfyUI history entry's
    status.messages, when ComfyUI's error status includes one, instead of
    letting the generic status_str == 'error' fire blind."""
    messages = (entry.get("status") or {}).get("messages") or []
    for message in messages:
        if not isinstance(message, (list, tuple)) or len(message) != 2:
            continue
        message_type, detail = message
        if message_type != "execution_error" or not isinstance(detail, dict):
            continue
        exception_message = detail.get("exception_message") or detail.get("exception_type")
        if not exception_message:
            continue
        node_id = detail.get("node_id")
        node_type = detail.get("node_type")
        where = f"node {node_id} ({node_type})" if node_id else "workflow"
        return f"{where}: {exception_message}"
    return None


# --- model/LoRA name resolution against ComfyUI's live filename lists ---------
#
# A workflow baked upstream (kind_robots) carries checkpoint/LoRA/unet/vae/clip
# names as literal strings. ComfyUI validates each against its object_info combo
# list and rejects the whole prompt with HTTP 400 `value_not_in_list` if the
# string does not match a list entry EXACTLY -- and the list entries drift from
# what a job stored: slash direction (`Flux\SFW\x` vs `Flux/SFW/x`), case
# (`FLUX/` vs `Flux/`), and folder prefix all vary across ComfyUI versions and
# installs. This burned nine real queue jobs even though every file was present
# on disk. We resolve each name against the live list here -- ignoring case and
# slash direction, with a unique-basename fallback -- and substitute the exact
# current entry before POSTing. Mirrors scripts/compare_comfy_lora_paths.py so
# the two agree on what "the same LoRA" means. A value ComfyUI already accepts
# is left untouched, so correct jobs are unaffected.

# 15 minutes, not 2. A render takes ~7.5 minutes, so a 120s TTL expired during
# every single job -- guaranteeing that the next job's refetch raced a ComfyUI
# that was busy sampling, and a multi-MB /object_info over a 30s timeout loses
# that race essentially every time. That is what produced
# "could not fetch ComfyUI object_info ... timed out" on 2026-08-13, which
# silently downgraded align_workflow_asset_names to a no-op and submitted
# unresolved LoRA names straight to ComfyUI.
#
# A long TTL is safe because staleness is already handled where it matters:
# align_workflow_asset_names refetches with force=True the moment a name fails
# to resolve against the cached copy, so a model added since the last fetch is
# picked up on demand rather than by expiry. The TTL only bounds how long a
# REMOVED entry lingers, which costs one failed resolve at worst.
_OBJECT_INFO_TTL = float(os.environ.get("COMFY_OBJECT_INFO_TTL", "900"))

# ComfyUI serves /object_info from the same process that runs the sampler, so
# while a render is in flight it can be slow rather than unavailable. Wait
# longer, and retry once, before giving up and submitting unresolved.
_OBJECT_INFO_TIMEOUT = float(os.environ.get("COMFY_OBJECT_INFO_TIMEOUT", "90"))
_OBJECT_INFO_ATTEMPTS = int(os.environ.get("COMFY_OBJECT_INFO_ATTEMPTS", "2"))
_object_info_cache = {"at": 0.0, "data": None}
# One fetch at a time. Without this the startup warm-up and the first job both
# pull a multi-MB response from a ComfyUI that is already the bottleneck; the
# waiter re-checks the cache after acquiring and usually returns immediately.
_object_info_lock = threading.Lock()
_checkpoint_inventory_refresh = {"thread": None, "requested_at": 0.0}


def _normalize_asset_name(value):
    return value.strip().replace("\\", "/").strip("/").casefold()


def _asset_basename(value):
    return _normalize_asset_name(value).rsplit("/", 1)[-1]


def _combo_candidates(definition):
    """Return the list of string choices for an object_info input definition,
    or None when the input is not a resolvable filename/enum combo (e.g.
    INT/FLOAT/STRING, or an upload-backed input).

    ComfyUI serves combo inputs in TWO shapes and the relay must read both:

      V1 (classic `INPUT_TYPES`):  [[<choices>], {opts}]
      V3 (`io.Schema` nodes):      ["COMBO", {"options": [<choices>], ...}]

    The V3 shape is not a variant anyone opted into: `comfy_api/latest/_io.py`
    builds a node's V1 info with `d[key][i.id] = (i.get_io_type(), i.as_dict())`,
    so for a V3 node the head of the pair is the literal string "COMBO" and the
    choices sit under `opts["options"]`. Reading only the V1 shape therefore
    skips a V3 node's filename input *silently* -- no remap, no unresolved
    entry, no log line -- and POSTs whatever the workflow stored.

    That is exactly how the 2026-08-19 LTX webp animation died. The image2video
    graph names the same checkpoint twice: node 317 `CheckpointLoaderSimple`
    (V1) and node 318 `LTXAVTextEncoderLoader` (V3), both reading ComfyUI's
    `checkpoints` list. The resolver remapped 317 (and the LoRA on 293 -- the
    "2 remap(s)" stamped on the failure), never looked at 318, and ComfyUI
    rejected the prompt on 318 alone:
    `ckpt_name: 'ltx/ltx-2.3-22b-dev-fp8.safetensors' not in (list of length
    58)`, with `input_config: None` -- the V3 validator's tell. One name, one
    list, two nodes, and only the V1 one was ever checked.
    """
    if not (isinstance(definition, (list, tuple)) and definition):
        return None
    opts = definition[1] if len(definition) > 1 and isinstance(definition[1], dict) else {}

    head = definition[0]
    if isinstance(head, (list, tuple)):
        choices = list(head)
    elif head == "COMBO":
        options = opts.get("options")
        if not isinstance(options, (list, tuple)):
            return None
        choices = list(options)
    else:
        return None

    if not choices or not all(isinstance(item, str) for item in choices):
        return None
    # Upload-backed combos (LoadImage `image`/`mask`, video loaders) are
    # populated from Comfy's input dir. The relay uploads those files separately
    # (upload_comfy_input_images), and a cached/stale object_info won't list a
    # just-uploaded name -- so never remap or fail-fast on them. V3 spells these
    # `image_upload`/`audio_upload`/`video_upload`/`file_upload`, so the same
    # substring test covers both schemas.
    if any("upload" in str(key).lower() for key in opts):
        return None
    # Remote combos fetch their real options from a route the frontend calls, so
    # whatever is in object_info is partial at best -- never resolve against it.
    if opts.get("remote"):
        return None
    # Multiselect combos take a list, not a filename string; the loop below only
    # touches str values anyway, but be explicit rather than incidentally safe.
    if opts.get("multiselect") or opts.get("multi_select"):
        return None
    return choices


_CHECKPOINT_INVENTORY_WAIT_SECONDS = 10.0


def checkpoint_inventory_for_claim():
    """Advertise cached filename evidence without stalling the claim loop.

    Do not refresh a stale snapshot's timestamp just because a poll succeeded.
    Reuse the existing object_info fetch and allow only one async refresh.

    A stale snapshot gets one short, bounded wait for that refresh. The relay
    polls only between jobs, and any job longer than the 15-minute snapshot
    window leaves the cache stale at the next poll. Returning None there, and
    again after every long job, meant work that needs this evidence (Dream
    Studio sheet and reference views) was never offered while long jobs ran.
    ComfyUI is idle at claim time, so the refresh normally lands in a second.
    """
    inventory, refresh = _cached_checkpoint_inventory()
    if inventory is not None or refresh is None:
        return inventory
    refresh.join(_CHECKPOINT_INVENTORY_WAIT_SECONDS)
    if refresh.is_alive():
        return None
    return _cached_checkpoint_inventory(start_refresh=False)[0]


def _cached_checkpoint_inventory(start_refresh=True):
    """Return (inventory, refresh thread started or already running, if any)."""
    if not _object_info_lock.acquire(blocking=False):
        return None, None
    try:
        sampled_at = _object_info_cache["at"]
        info = _object_info_cache["data"]
    finally:
        _object_info_lock.release()

    now = time.time()
    if isinstance(info, dict) and 0 <= now - sampled_at <= 900:
        loader = info.get("CheckpointLoaderSimple")
        if isinstance(loader, dict):
            inputs = loader.get("input")
            if isinstance(inputs, dict):
                required = inputs.get("required")
                if isinstance(required, dict):
                    names = _combo_candidates(required.get("ckpt_name"))
                    return checkpoint_inventory(names, sampled_at, now), None
        return None, None

    thread = _checkpoint_inventory_refresh["thread"]
    if thread is not None and thread.is_alive():
        return None, thread
    if start_refresh and now - _checkpoint_inventory_refresh["requested_at"] >= 60:
        _checkpoint_inventory_refresh["requested_at"] = now
        thread = warm_object_info_async()
        _checkpoint_inventory_refresh["thread"] = thread
        return None, thread
    return None, None


def _resolve_against_candidates(value, candidates):
    """Best current-list entry for `value`, or None. Exact match wins (caller
    skips those); then normalized-exact (case/slash-insensitive); then a unique
    basename match. Ambiguous basenames are left for a human, not guessed."""
    by_norm = {}
    for candidate in candidates:
        by_norm.setdefault(_normalize_asset_name(candidate), candidate)
    match = by_norm.get(_normalize_asset_name(value))
    if match is not None:
        return match

    by_base = {}
    for candidate in candidates:
        by_base.setdefault(_asset_basename(candidate), []).append(candidate)
    base_matches = by_base.get(_asset_basename(value), [])
    if len(base_matches) == 1:
        return base_matches[0]
    return None


def resolve_workflow_asset_names(workflow, object_info):
    """Rewrite filename-combo inputs in `workflow` in place to match the live
    `object_info` lists. Returns (remaps, unresolved): remaps is a list of
    (class_type, input_name, old, new); unresolved is (class_type, input_name,
    value) for names with no confident match. Values ComfyUI already lists are
    left as-is."""
    remaps = []
    unresolved = []
    _unresolved_candidate_counts.clear()
    if not isinstance(object_info, dict):
        return remaps, unresolved

    for node in workflow.values():
        if not isinstance(node, dict):
            continue
        class_type = node.get("class_type")
        inputs = node.get("inputs")
        if not class_type or not isinstance(inputs, dict):
            continue
        spec = object_info.get(class_type)
        if not isinstance(spec, dict):
            continue
        node_inputs = spec.get("input")
        if not isinstance(node_inputs, dict):
            continue
        required = node_inputs.get("required") if isinstance(node_inputs.get("required"), dict) else {}
        optional = node_inputs.get("optional") if isinstance(node_inputs.get("optional"), dict) else {}

        for input_name, value in list(inputs.items()):
            if not isinstance(value, str):
                continue
            definition = required.get(input_name, optional.get(input_name))
            candidates = _combo_candidates(definition)
            if not candidates or value in candidates:
                continue
            match = _resolve_against_candidates(value, candidates)
            if match is None:
                unresolved.append((class_type, input_name, value))
                _unresolved_candidate_counts[f"{class_type}.{input_name}"] = len(
                    candidates
                )
            elif match != value:
                inputs[input_name] = match
                remaps.append((class_type, input_name, value, match))

    return remaps, unresolved


def unknown_workflow_classes(workflow, object_info):
    """class_types in `workflow` that `object_info` does not describe, sorted.

    resolve_workflow_asset_names has to skip these -- with no schema it cannot
    tell a filename input from an INT -- but skipping them silently is what let
    the LTX failure above read as a clean "resolution ran" run. A class ComfyUI
    doesn't describe is also a class ComfyUI cannot execute, so this is either a
    stale cache (refetch fixes it) or a node that isn't installed (the prompt
    was doomed regardless). Either way it belongs in the failure message.
    """
    if not isinstance(object_info, dict):
        return []
    unknown = set()
    for node in workflow.values():
        if not isinstance(node, dict):
            continue
        class_type = node.get("class_type")
        if class_type and not isinstance(object_info.get(class_type), dict):
            unknown.add(class_type)
    return sorted(unknown)


def fetch_comfy_object_info(force=False):
    """Fetch ComfyUI's /object_info (node schemas + filename lists), cached for
    a short TTL to avoid refetching the multi-MB blob on every job. Returns the
    dict, or None when the fetch fails (resolution is then skipped, never fatal)."""
    def _fresh(at_time):
        return (
            _object_info_cache["data"] is not None
            and at_time - _object_info_cache["at"] < _OBJECT_INFO_TTL
        )

    now = time.time()
    if not force and _fresh(now):
        return _object_info_cache["data"]

    with _object_info_lock:
        # Someone may have fetched it while we waited for the lock.
        now = time.time()
        if _fresh(now):
            return _object_info_cache["data"]
        return _fetch_object_info_locked(now)


def _fetch_object_info_locked(now):
    last_error = None
    for attempt in range(1, max(1, _OBJECT_INFO_ATTEMPTS) + 1):
        try:
            status, info = http_json(
                "GET", f"{COMFY_URL}/object_info", timeout=_OBJECT_INFO_TIMEOUT
            )
        except Exception as error:  # noqa: BLE001 - resolution is best-effort
            last_error = error
            if attempt < _OBJECT_INFO_ATTEMPTS:
                time.sleep(2)
                continue
            break

        if status != 200 or not isinstance(info, dict):
            last_error = f"HTTP {status}"
            if attempt < _OBJECT_INFO_ATTEMPTS:
                time.sleep(2)
                continue
            break

        _object_info_cache["at"] = now
        _object_info_cache["data"] = info
        return info

    # Serving a stale copy beats skipping resolution: the model list barely
    # changes, and a name that is missing from it still force-refetches below.
    stale = _object_info_cache["data"]
    log(
        f"{WARN} could not fetch ComfyUI object_info after "
        f"{_OBJECT_INFO_ATTEMPTS} attempt(s): {last_error}"
        + (
            " - using the last known copy"
            if stale is not None
            else " - name resolution skipped for this job"
        )
    )
    return stale


# How many values ComfyUI offered for each input a name failed to match on, from
# the last resolution pass. `unresolved_asset_error` reports it because the count
# is what separates the two very different faults that reach that error:
# a genuinely misnamed file (the list is healthy and the name simply is not in
# it) and a model directory the box has half-lost (the list is a fraction of its
# usual size). Both otherwise read as "misnamed", which is how 30 jobs naming two
# registered, working models got reported as bad prompts on 2026-08-25.
_unresolved_candidate_counts = {}


# What the last call to align_workflow_asset_names actually did. Read only by
# run_comfy, to stamp the outcome onto a submission failure.
#
# "Returns [] when object_info can't be fetched" and "returns [] because every
# name resolved" are the same value, and the difference is the whole diagnosis.
# ArtJob 7905 failed three times on `ckpt_name:
# 'SDXL/dreamshaperXL_v21TurboDPMSDE.safetensors' not in (list of length 58)` —
# a file that is on disk, and a name this resolver would have fixed by slash or
# basename. From the queue it was impossible to tell whether the relay was
# running a build without the resolver or running it with /object_info
# unreachable, and the only place that distinction existed was a `⚠️` line in
# the relay's stdout on a machine nobody was watching. Now it rides along with
# the error.
_last_resolution = {"state": "not-run", "remaps": 0, "unknown_classes": []}


def align_workflow_asset_names(workflow):
    """Resolve every checkpoint/LoRA/unet/vae/clip name in `workflow` against
    the live ComfyUI lists before submission, rewriting each to the exact
    current list entry. Refetches object_info once if a name is unresolved
    against the cached copy (a model may have just been added). Logs each
    remap; returns the still-unresolved names as (class_type, input_name,
    value) tuples so the caller can fail fast. Returns [] when object_info
    can't be fetched (resolution skipped, submit as-is)."""
    object_info = fetch_comfy_object_info()
    if object_info is None:
        _last_resolution.update(
            state="skipped-no-object-info", remaps=0, unknown_classes=[]
        )
        return []

    remaps, unresolved = resolve_workflow_asset_names(workflow, object_info)
    unknown = unknown_workflow_classes(workflow, object_info)
    # A node class the cache has never heard of is the same "the box moved on
    # since we last looked" signal as an unresolved name -- ComfyUI gained LTX-2
    # nodes in an update -- so it earns the same one-shot forced refetch.
    if unresolved or unknown:
        fresh = fetch_comfy_object_info(force=True)
        if fresh is not None and fresh is not object_info:
            remaps, unresolved = resolve_workflow_asset_names(workflow, fresh)
            unknown = unknown_workflow_classes(workflow, fresh)

    for class_type, input_name, old, new in remaps:
        log(f"{WRENCH} {class_type}.{input_name}: {old!r} -> {new!r}")
    if unknown:
        log(
            f"{WARN} ComfyUI's object_info does not describe: {', '.join(unknown)}"
            " - any filename inputs on those nodes went unchecked"
        )

    _last_resolution.update(state="ran", remaps=len(remaps), unknown_classes=unknown)
    return unresolved


def last_resolution_note():
    """The resolver-state suffix stamped onto a ComfyUI rejection.

    Defined once and shared by every submission path, so a caller that
    reimplements submission cannot quietly drop the diagnosis half of the
    error while keeping the rest.
    """
    unknown = _last_resolution.get("unknown_classes") or []
    unchecked = (
        f", unchecked node class(es): {', '.join(unknown)}" if unknown else ""
    )
    return (
        f"[asset-name resolution: {_last_resolution['state']}, "
        f"{_last_resolution['remaps']} remap(s){unchecked}]"
    )


# ComfyUI reports a node's *validation crash* inside `node_errors`, the same
# place it reports a rejected input value, and answers both with HTTP 400 from
# POST /prompt. So a render box that cannot read its own model directory
# arrives at the relay looking exactly like a bad prompt. It is not one.
#
# The 2026-08-25 backlog is the worked example: 414 jobs failed with
#
#   [WinError 1117] The request could not be performed because of an I/O
#   device error: 'Z:\\ai\\models\\unet'
#
# raised from ComfyUI-GGUF's `INPUT_TYPES()` -> `folder_paths.get_filename_list`
# -> `os.stat()`. `INPUT_TYPES()` is a classmethod taking no arguments: it runs
# to build the list of *available* models, before ComfyUI compares a single
# value from the submitted graph. No prompt can cause it and no edit to a prompt
# can fix it -- but the relay's own message led with "POST /prompt failed", and
# that is what the logs showed for 414 jobs across three unrelated projects.
HOST_FAULT_EXCEPTION_TYPES = frozenset(
    {
        "OSError",
        "IOError",
        "PermissionError",
        "FileNotFoundError",
        "NotADirectoryError",
    }
)
# Fallback for a ComfyUI build that doesn't forward `exception_type`.
HOST_FAULT_MESSAGE = re.compile(r"\[WinError \d+\]|\[Errno \d+\]")


def host_fault_in_node_errors(node_errors):
    """One-line description of an OS-level fault inside `node_errors`, or None.

    Distinguishes "ComfyUI could not read its own files" from "ComfyUI rejected
    a value in the graph". Only the second is a prompt problem, and only the
    second is worth retrying or repairing.
    """
    if not isinstance(node_errors, dict):
        return None
    for node_id, node in node_errors.items():
        if not isinstance(node, dict):
            continue
        class_type = str(node.get("class_type") or "unknown node")
        for error in node.get("errors") or []:
            if not isinstance(error, dict):
                continue
            extra = error.get("extra_info")
            extra = extra if isinstance(extra, dict) else {}
            exception_type = str(extra.get("exception_type") or "").strip()
            detail = " ".join(
                str(
                    extra.get("exception_message")
                    or error.get("details")
                    or error.get("message")
                    or ""
                ).split()
            )
            if exception_type in HOST_FAULT_EXCEPTION_TYPES or (
                detail and HOST_FAULT_MESSAGE.search(detail)
            ):
                label = exception_type or "OS error"
                return f"{class_type} (node {node_id}): {label} -- {detail}"
    return None


def unresolved_asset_error(unresolved):
    """The fail-fast raised when a name cannot match ComfyUI's live list.

    Shared for the same reason as `last_resolution_note`: both submission
    paths must refuse an unresolvable name identically. `relay_media_agent`'s
    `run_comfy_with_recovery` reimplemented submission and, until 2026-08-13,
    called neither this nor `align_workflow_asset_names` — so every job going
    through the media wrapper (i.e. every job `kr-relay` actually runs)
    bypassed the resolver entirely and POSTed the unresolved name straight to
    ComfyUI. See the module docstring in relay_media_agent.py.
    """
    details = "; ".join(
        f"{class_type}.{input_name}={value!r}"
        f" (ComfyUI listed"
        f" {_unresolved_candidate_counts.get(f'{class_type}.{input_name}', '?')}"
        f" file(s) for that input)"
        for class_type, input_name, value in unresolved
    )
    return RuntimeError(
        f"ComfyUI has no matching file for: {details}. Not in the live model "
        f"list at {COMFY_URL}. A name that used to work, against a list that "
        "has shrunk, means the render host lost sight of the file -- check the "
        "model directory is mounted and readable before treating this as a "
        "misnamed or missing model. "
        "Failing fast instead of submitting a prompt ComfyUI would reject."
    )


# The job this process claimed and has not finished. Read by the shutdown
# handler so a restart hands the job back instead of abandoning it.
_in_flight_job_id = None
_in_flight_mesh = False


def release_in_flight_claim(reason):
    """Hand a claimed-but-unfinished job back to the queue.

    Without this, every relay restart strands whatever was rendering: the row
    stays RUNNING with a stale claimedAt, and nothing reaps it, because the
    claim endpoint only FAILs a stale RUNNING job once attempts >= MAX_ATTEMPTS.
    Below that it is merely re-claimable after STALE_CLAIM_MINUTES -- correct,
    but it means the dashboard counts abandoned work as "running" for as long as
    it takes the queue to come back around. On 2026-08-13 six restarts in one
    afternoon left three RUNNING rows against one real render.

    resetAttempts is false on purpose. The attempt was already counted when the
    job was claimed, and a job that crashes the relay on every start would loop
    forever if each abandonment gave it a fresh budget; leaving the count intact
    means it eventually reaches MAX_ATTEMPTS and stops. A human requeue still
    resets, which is the right asymmetry.
    """
    job_id = _in_flight_job_id
    if not job_id:
        return
    if _in_flight_mesh:
        log(f"{reason}: preserving mesh attempt {job_id} for reconciliation")
        return
    log(f"{reason}: releasing claim on job {job_id}")
    try:
        status, _ = http_json(
            "POST",
            f"{KR_BASE_URL}/api/art/queue/{job_id}/requeue",
            {"resetAttempts": False},
            bearer=KR_RELAY_TOKEN,
            timeout=5,
        )
        if status == 200:
            log(f"job {job_id} returned to the queue")
        else:
            log(f"{WARN} could not release job {job_id}: HTTP {status}")
    except Exception as error:  # noqa: BLE001 - shutdown must not raise
        log(f"{WARN} could not release job {job_id}: {error}")


def install_shutdown_handler():
    """Release the in-flight claim on SIGTERM/SIGINT.

    pm2 sends SIGTERM on restart, stop and delete. Python's default SIGTERM
    disposition kills the process outright -- no exception, no finally, so the
    existing KeyboardInterrupt catch never sees it and the claim leaks.
    """

    def _handle(signum, _frame):
        release_in_flight_claim(f"signal {signum}")
        sys.exit(0)

    for sig in (signal.SIGTERM, signal.SIGINT):
        try:
            signal.signal(sig, _handle)
        except (ValueError, OSError, AttributeError):
            # Not the main thread, or a platform without this signal.
            pass


# Probe state, kept between polls so a 2s poll loop is not stat()ing an SMB
# share every two seconds -- and so the log records transitions, not a wall of
# identical lines. `reported` is the last state we logged: None until the first
# transition, then True/False.
_share_state = {"checked_at": 0.0, "ok": True, "detail": "", "reported": None}


def probe_share(path):
    """Read `path` as a directory, then confirm any required files are
    actually readable. Return (ok, detail).

    A listing rather than a bare isdir(): a stale SMB handle can satisfy
    os.path.isdir() and still fail every read, which is the exact shape of the
    2026-08-25 failure (an interactive `dir` said "cannot find the path" while
    the process holding the mount saw something else). Reading one entry costs
    nothing and proves the mount answers.

    That alone is not enough for a *partially* readable share: 2026-08-28 saw
    a directory that scandir'd fine but was missing the one file every krea2
    job needs. KR_SHARE_REQUIRED_FILES (unset by default) names paths, relative
    to `path`, that must each open and yield at least one byte -- a real read,
    not just a listing or a stat(), since a stale handle can satisfy those too.
    """
    try:
        with os.scandir(path) as entries:
            next(entries, None)
    except StopIteration:  # pragma: no cover - scandir yields via next() above
        pass
    except OSError as error:
        return False, f"{type(error).__name__}: {error}"

    for relative in KR_SHARE_REQUIRED_FILES:
        required_path = os.path.join(path, relative)
        try:
            with open(required_path, "rb") as handle:
                handle.read(1)
        except OSError as error:
            return False, (
                f"required model file unreadable: {relative} "
                f"({type(error).__name__}: {error})"
            )

    return True, ""


def share_available(now=None):
    """False only when a configured model share fails a directory read.

    Returns True when KR_SHARE_PROBE_PATH is unset -- the gate is opt-in, and a
    relay without one keeps its previous behaviour exactly. Result is cached for
    SHARE_PROBE_SECONDS so the poll loop stays cheap.
    """
    if not KR_SHARE_PROBE_PATH:
        return True

    moment = time.time() if now is None else now
    if moment - _share_state["checked_at"] < SHARE_PROBE_SECONDS:
        return _share_state["ok"]

    ok, detail = probe_share(KR_SHARE_PROBE_PATH)
    _share_state["checked_at"] = moment
    _share_state["ok"] = ok
    _share_state["detail"] = detail

    # Log the edges only. A NAS reboot is otherwise a line every poll.
    #
    # `reported is None` means this is the process's FIRST probe. A healthy
    # share there is the ordinary case and must stay silent -- the first armed
    # run on 2026-08-27 announced "is readable again - resuming claims" on a
    # share that had never been down, because None is not True. That reads as a
    # recovery from an outage that did not happen, and tells you to restart
    # ComfyUI for nothing. A first probe that FAILS still logs: that one you
    # want to hear about immediately.
    first_probe = _share_state["reported"] is None
    if _share_state["reported"] is not ok:
        if ok and not first_probe:
            log(
                f"model share {KR_SHARE_PROBE_PATH} is readable again - "
                "resuming claims. If ComfyUI was running throughout, restart "
                "it too: folder_paths caches its filename lists and will keep "
                "failing reads against the names it cached while the share was "
                "down."
            )
        elif not ok:
            log(
                f"{WARN} model share {KR_SHARE_PROBE_PATH} is unreachable "
                f"({detail}) - NOT claiming jobs until it returns. Renders "
                "would fail on model load and burn their retry budget. Check "
                "the mount on this box (net use), not the queue."
            )
        _share_state["reported"] = ok
    return ok


_engine_state = {
    "checked_at": 0.0,
    "ok": True,
    "detail": "",
    "reported": None,
    "busy_since": None,
    "busy_reported": False,
}


def classify_probe_failure(error):
    """ENGINE_BUSY for a timeout, ENGINE_DOWN for everything else.

    A timeout is the one failure that does NOT mean absent: the socket was
    bound and the connection accepted, and nobody came back in time. On this
    box that is overwhelmingly a model load or a VAE decode holding the GIL,
    not a dead process.

    Everything else names an engine that genuinely cannot serve: a refused
    connection (crash-looping or never started -- the 2026-09-02 shape), a
    resolver failure, or an HTTP status that is not a success. Those are
    reported down immediately, exactly as before.

    urllib wraps socket errors in URLError with the original on `.reason`, so
    check both. socket.timeout has been an alias of TimeoutError since 3.10.
    """
    if isinstance(error, urllib.error.HTTPError):
        return ENGINE_DOWN
    for candidate in (error, getattr(error, "reason", None)):
        if isinstance(candidate, (socket.timeout, TimeoutError)):
            return ENGINE_BUSY
    return ENGINE_DOWN


def probe_engine_status(base_url=None):
    """GET the engine's health endpoint. Return (status, detail, latency_ms).

    The heartbeat asks the same question and used to throw the reason away --
    and the reason is most of the diagnosis here.
    "ConnectionRefusedError" (not listening: crash-looping, or never started)
    reads very differently from a timeout (listening, but wedged), and the
    operator does something different about each. So does the relay now: see
    ENGINE_BUSY_GRACE_SECONDS.
    """
    url = (base_url or COMFY_URL).rstrip("/")
    started = time.time()
    try:
        request = urllib.request.Request(
            f"{url}{ENGINE_PROBE_PATH}", method="GET"
        )
        with urllib.request.urlopen(request, timeout=ENGINE_PROBE_TIMEOUT) as response:
            if not 200 <= response.status < 300:
                return ENGINE_DOWN, f"HTTP {response.status}", None
            response.read(1)
    except Exception as error:  # noqa: BLE001 - classify, never raise
        return (
            classify_probe_failure(error),
            f"{type(error).__name__}: {error}",
            None,
        )
    return ENGINE_OK, "", int((time.time() - started) * 1000)


def probe_engine(base_url=None):
    """(ok, detail), where only ENGINE_OK is ok.

    Kept for callers that want the raw verdict without the busy grace applied.
    """
    status, detail, _ = probe_engine_status(base_url)
    return status == ENGINE_OK, detail


def busy_verdict(state, status, moment):
    """Is `status` still 'up' given how long it has been ENGINE_BUSY?

    Returns (up, busy_for_seconds). `state` is a plain dict carrying
    "busy_since" -- the gate and the heartbeat run on independent clocks
    (different threads, different cadences) and each tracks its own window.
    """
    if status != ENGINE_BUSY:
        state["busy_since"] = None
        return status == ENGINE_OK, 0.0

    if state.get("busy_since") is None:
        state["busy_since"] = moment
    busy_for = max(0.0, moment - state["busy_since"])
    return busy_for < ENGINE_BUSY_GRACE_SECONDS, busy_for


def engine_available(now=None):
    """False while ComfyUI is not answering. The sibling of share_available().

    Same contract as the share gate, deliberately: opt-out rather than
    always-on-and-unkillable, cached so a 2s poll loop is not hammering the
    engine, and logging the edges rather than a line per poll. See the
    KR_ENGINE_GATE comment at the top of this file for the 2026-09-02 outage
    this exists to stop repeating.
    """
    if not KR_ENGINE_GATE:
        return True

    moment = time.time() if now is None else now
    if moment - _engine_state["checked_at"] < ENGINE_PROBE_SECONDS:
        return _engine_state["ok"]

    status, detail, _ = probe_engine_status()
    ok, busy_for = busy_verdict(_engine_state, status, moment)

    # A stalled engine inside its grace is up, but silence about it would make
    # a real wedge look like a healthy box for five minutes. Say it once, on
    # the edge, the same way every other state change here is reported.
    if status == ENGINE_BUSY and ok:
        if not _engine_state["busy_reported"]:
            log(
                f"{WARN} ComfyUI at {COMFY_URL}{ENGINE_PROBE_PATH} is not "
                f"answering within {ENGINE_PROBE_TIMEOUT:g}s ({detail}), but "
                "the connection was accepted -- treating it as BUSY (a model "
                "load or decode holding the event loop), not down. Claims "
                f"continue for up to {ENGINE_BUSY_GRACE_SECONDS:g}s."
            )
            _engine_state["busy_reported"] = True
    elif status != ENGINE_BUSY:
        _engine_state["busy_reported"] = False

    if status == ENGINE_BUSY and not ok:
        detail = (
            f"{detail}; unanswered for {busy_for:.0f}s, past the "
            f"{ENGINE_BUSY_GRACE_SECONDS:g}s busy grace"
        )

    _engine_state["checked_at"] = moment
    _engine_state["ok"] = ok
    _engine_state["detail"] = detail

    # Edges only, and a healthy first probe stays silent -- the share gate
    # shipped announcing a recovery from an outage that had never happened
    # (2026-08-27), because the initial reported state is None and
    # `None is not True`. A first probe that FAILS still warns immediately.
    first_probe = _engine_state["reported"] is None
    if _engine_state["reported"] is not ok:
        if ok and not first_probe:
            log(f"ComfyUI at {COMFY_URL} is answering again - resuming claims.")
        elif not ok:
            log(
                f"{WARN} ComfyUI at {COMFY_URL}{ENGINE_PROBE_PATH} is not "
                f"answering ({detail}) - NOT claiming jobs until it returns. "
                "Every claim would fail at POST /prompt and burn its retry "
                "budget. Check the engine on this box, not the queue: "
                "`pm2 status comfyui` (a climbing restart count means it is "
                "crash-looping, and a crash-loop under min_uptime ends in "
                "`errored`), then `pm2 logs comfyui --err --lines 200`."
            )
        _engine_state["reported"] = ok
    return ok


def warm_object_info_async():
    """Warm the object_info cache WITHOUT blocking startup.

    The first version of this called fetch_comfy_object_info(force=True)
    inline, which was wrong: the fetch is allowed to take up to
    _OBJECT_INFO_TIMEOUT x _OBJECT_INFO_ATTEMPTS plus backoff, so on a box
    whose ComfyUI was mid-render the relay sat in main() for ~3 minutes before
    it could claim its first job -- silently, since neither the warm-up line
    nor the "polling" line had been reached yet. Observed 2026-08-13: a restart
    logged the build banner and then nothing.

    Warming is an optimisation, never a precondition. Every consumer of the
    cache already fetches on demand and degrades to submit-as-is, so this runs
    on a daemon thread and the poll loop starts immediately.
    """

    def _warm():
        try:
            if fetch_comfy_object_info(force=True) is not None:
                log("object_info cached for asset-name resolution")
            else:
                log("object_info not cached yet; will fetch on the first job")
        except Exception as error:  # noqa: BLE001 - warming must never escape
            log(f"{WARN} object_info warm-up failed: {error}")

    thread = threading.Thread(target=_warm, name="object-info-warm", daemon=True)
    thread.start()
    return thread


def run_comfy(payload):
    workflow = payload.get("workflow")
    if not isinstance(workflow, dict) or not workflow:
        raise ValueError('COMFY payload needs a "workflow" object (API format)')

    upload_comfy_input_images(payload)

    # Fail fast on model names ComfyUI's live list can't match, rather than
    # POSTing a prompt it will reject with a 400 and then waiting out the
    # accept/generation timeout (× the queue's retry budget). ComfyUI validates
    # these combo inputs itself, so an unresolved name here is a guaranteed
    # rejection -- surface it immediately with the exact node/input/value.
    unresolved = align_workflow_asset_names(workflow)
    if unresolved:
        raise unresolved_asset_error(unresolved)

    want_kind = payload_media_kind(payload)

    try:
        status, response = http_json(
            "POST",
            f"{COMFY_URL}/prompt",
            {"prompt": workflow, "client_id": AGENT_ID},
        )
    except Exception as error:  # noqa: BLE001 - add actionable context
        raise RuntimeError(
            f"ComfyUI POST /prompt failed at {COMFY_URL} ({error}). "
            "Is ComfyUI running and responsive on that port? "
            f"Try opening {COMFY_URL}/system_stats."
        ) from error

    if status != 200 or not response or not response.get("prompt_id"):
        # Stamp the resolver's state onto the rejection. A `value_not_in_list`
        # here with "asset-name resolution ran" means the catalog and ComfyUI
        # genuinely disagree beyond slash/case/basename; the same rejection with
        # "skipped" means the relay never got to look, and the fix is the box,
        # not the name.
        node_errors = response and response.get("node_errors")
        host_fault = host_fault_in_node_errors(node_errors)
        if host_fault:
            raise RuntimeError(
                f"ComfyUI cannot read its own model files at {COMFY_URL}: "
                f"{host_fault}. This is the render host, not the submitted "
                "prompt -- ComfyUI raised it from INPUT_TYPES() while listing "
                "the models it has, before comparing any value in the graph, so "
                "no retry or prompt edit can clear it. Check that the model "
                "directory is mounted and readable, then restart ComfyUI so "
                "folder_paths rebuilds its cached filename lists. "
                f"{last_resolution_note()}"
            )
        raise RuntimeError(
            f"ComfyUI /prompt returned HTTP {status} at {COMFY_URL}: "
            f"{node_errors} "
            f"{last_resolution_note()}"
        )

    prompt_id = response["prompt_id"]
    deadline = time.time() + GEN_TIMEOUT
    while time.time() < deadline:
        time.sleep(2)
        status, history = http_json("GET", f"{COMFY_URL}/history/{prompt_id}")
        if status != 200 or not history:
            continue
        entry = history.get(prompt_id)
        if not entry:
            continue
        result = extract_comfy_output(
            entry.get("outputs") or {}, want_kind, prompt_id=prompt_id
        )
        if result:
            return result
        comfy_status = (entry.get("status") or {}).get("status_str")
        if comfy_status == "error":
            detail = describe_comfy_error(entry)
            message = "ComfyUI reported a workflow error"
            raise RuntimeError(f"{message}: {detail}" if detail else message)

    raise RuntimeError(f"ComfyUI {want_kind} job timed out after {GEN_TIMEOUT}s")


def completion_provenance(payload, media):
    request_provenance = payload.get("provenance") or {}
    comfy = media.get("comfy") or {}
    required = {
        "promptId": comfy.get("prompt_id"),
        "promptHash": request_provenance.get("promptHash"),
        "workflowHash": request_provenance.get("workflowHash"),
        "workflowPromptHash": request_provenance.get("workflowPromptHash"),
        "imageHash": comfy.get("image_hash"),
        "output": comfy.get("output"),
    }
    missing = [key for key, value in required.items() if not value]
    if missing:
        raise RuntimeError(
            "cannot complete strict COMFY ArtJob; missing provenance: "
            + ", ".join(missing)
        )
    return {
        "relayVersion": RELAY_VERSION,
        "relayCommit": RELAY_COMMIT or None,
        **required,
    }


class FinalJobFailure(RuntimeError):
    """A failure no retry can fix: /complete FAILs the job instead of requeueing it.

    Kind Robots answers save-generated with 413 when the finished file cannot fit in
    an ArtImage row. Requeueing that re-renders the same oversize clip: ArtJob 40972
    (a 1280x720 animated WebP) rendered three times on 2026-10-20 before running out
    of attempts, each failure reported only as "An unknown error occurred."
    """


def upload_result(job, media):
    payload = job.get("payload") or {}
    body = {
        "imageBase64": media["data_b64"],
        "promptString": payload.get("promptString")
        or payload.get("prompt")
        or f"art job {job['id']}",
        "negativePrompt": payload.get("negativePrompt")
        or payload.get("negative_prompt"),
        "steps": payload.get("steps"),
        "seed": payload.get("seed"),
        "fileType": media.get("file_type"),
        "designer": f"relay:{AGENT_ID}",
        "userId": KR_RELAY_USER_ID,
    }
    # Stage the row with the job's own visibility. /complete re-applies the
    # save block, but a staged row whose /complete never lands (cancel, stale
    # reclaim, 409) used to stay public and non-mature in the gallery.
    save = payload.get("save") or {}
    body["isMature"] = save.get("isMature") is True
    body["isPublic"] = save.get("isPublic") is True
    if media.get("is_audio"):
        # Songs are private from the moment the row exists, not only after
        # /complete applies the job's save block.
        body["isPublic"] = False
    status, response = http_json(
        "POST",
        f"{KR_BASE_URL}/api/art/save-generated",
        body,
        bearer=KR_RELAY_TOKEN,
        timeout=180,
    )
    if status == 413:
        raise FinalJobFailure(
            f"save-generated refused the file: HTTP 413 "
            f"{response and response.get('message')}"
        )
    if status != 201 or not response or not response.get("success"):
        raise RuntimeError(
            f"save-generated failed: HTTP {status} "
            f"{response and response.get('message')}"
        )
    return (response.get("data") or {}).get("id")


def encode_webp(raw):
    try:
        from PIL import Image

        with Image.open(io.BytesIO(raw)) as image:
            buffer = io.BytesIO()
            image.save(buffer, format="WEBP", quality=90, method=6)
            return buffer.getvalue(), "webp"
    except Exception as error:  # noqa: BLE001 - Pillow missing or bad bytes
        log(f"webp encode skipped ({error}); keeping png")
        return raw, "png"


def write_local_copy(job, art_image_id, media):
    if not KR_LOCAL_IMAGES_DIR:
        return
    try:
        payload = job.get("payload") or {}
        collection = str(payload.get("collection") or "sdxl").strip().lower()
        if not collection.replace("-", "").replace("_", "").isalnum():
            collection = "sdxl"
        base = KR_LOCAL_IMAGES_DIR.replace("\\", "/").rstrip("/")
        folder = f"{base}/{collection}"
        os.makedirs(folder, exist_ok=True)
        raw = base64.b64decode(media["data_b64"])
        if media.get("is_audio"):
            data, extension = raw, media.get("file_type") or "mp3"
        elif media.get("is_video"):
            data, extension = raw, media.get("file_type") or "mp4"
        else:
            data, extension = encode_webp(raw)
        file_path = f"{folder}/{collection}-{art_image_id}.{extension}"
        with open(file_path, "wb") as output:
            output.write(data)
        log(f"local copy: {file_path}")
    except Exception as error:  # noqa: BLE001 - DB result remains authoritative
        log(f"local copy failed (job still DONE): {error}")


def completion_attempt_fields(job):
    """Echo the claimed attempt for frozen Dream Studio derivatives only."""
    payload = job.get("payload") or {}
    if isinstance(payload, str):
        payload = json.loads(payload)
    key = payload.get("requestKey")
    derivative = payload.get("dreamStudioDerivative") is not None or (
        isinstance(key, str) and key.strip().lower().startswith("ddsheet:")
    )
    if not derivative:
        return {}
    attempt = job.get("attempts")
    if type(attempt) is not int or attempt < 1:
        raise RuntimeError("Dream Studio derivative claim lacks a valid attempt")
    return {"attempt": attempt}


def complete_job(
    job_id, success, art_image_id=None, error=None, provenance=None, final=False,
    attempt=None,
):
    body = {"success": success}
    if attempt is not None:
        body["attempt"] = attempt
    if final:
        body["final"] = True
    if art_image_id:
        body["artImageId"] = art_image_id
    if error:
        body["error"] = str(error)[:4000]
    if provenance:
        body["provenance"] = provenance
    status, response = http_json(
        "POST",
        f"{KR_BASE_URL}/api/art/queue/{job_id}/complete",
        body,
        bearer=KR_RELAY_TOKEN,
    )
    if status != 200 or not response or not response.get("success"):
        raise RuntimeError(
            f"complete({job_id}) failed: HTTP {status} "
            f"{response and response.get('message')}"
        )
    return (response.get("data") or {}).get("job") or {}


def media_kind_label(media):
    if media.get("is_audio"):
        return "audio"
    return "video" if media.get("is_video") else "image"


def resolve_job_engine(job):
    """ComfyUI is the only engine this box runs; anything else is rejected.

    A1111/Forge was removed 2026-08-29 -- it had not been used in a long time,
    and the pm2 entry that kept it resident was quietly costing VRAM ComfyUI
    wanted. Rejecting an explicitly-labeled A1111 job here fails it fast with a
    clear reason instead of letting it time out against a port nothing is
    listening on.
    """
    engine = str(job.get("engine") or "COMFY").strip().upper()
    if engine != "COMFY":
        raise ValueError(
            f"unsupported ArtJob engine {engine!r}; this relay only drives ComfyUI"
        )
    return engine


def process(job):
    job_id = job["id"]
    engine = resolve_job_engine(job)
    payload = job.get("payload") or {}
    if isinstance(payload, str):
        payload = json.loads(payload)
    log(f"job {job_id}: {engine} attempt {job.get('attempts')}")
    if str(payload.get("media") or "").strip().lower() == "mesh-3d":
        raise FinalJobFailure("Mesh jobs require the dedicated delivery path")

    attempt_fields = completion_attempt_fields(job)
    media = run_comfy(payload)
    provenance = completion_provenance(payload, media)

    staged_art_image_id = upload_result(job, media)
    if not staged_art_image_id:
        raise RuntimeError("upload returned no ArtImage id")

    completed_job = complete_job(
        job_id,
        True,
        art_image_id=staged_art_image_id,
        provenance=provenance,
        **attempt_fields,
    )
    final_art_image_id = completed_job.get("artImageId") or staged_art_image_id

    if final_art_image_id != staged_art_image_id:
        log(
            f"job {job_id}: staged ArtImage {staged_art_image_id} finalized "
            f"as canonical ArtImage {final_art_image_id}"
        )

    write_local_copy(job, final_art_image_id, media)
    kind = media_kind_label(media)
    log(f"job {job_id}: DONE ({kind} ArtImage {final_art_image_id})")


def build_text_scheduler():
    """t-017 shared GPU scheduler, or None (art-only) unless explicitly enabled.

    A scheduler that fails to build leaves the relay art-only: text must never
    be able to stop art from running.
    """
    try:
        import gpu_scheduler
    except Exception as error:  # noqa: BLE001
        if os.environ.get("KR_TEXT_JOBS_ENABLED", "").strip():
            log(f"text scheduler unavailable ({type(error).__name__}); art-only")
        return None
    if not gpu_scheduler.enabled_from_env():
        return None
    try:
        scheduler = gpu_scheduler.build_from_env(
            agent_id=AGENT_ID, base_url=KR_BASE_URL, token=KR_RELAY_TOKEN, log=log
        )
    except Exception as error:  # noqa: BLE001
        log(f"text scheduler failed to start ({type(error).__name__}); art-only")
        return None
    log(
        f"text scheduler ENABLED as {scheduler.worker_id}: shared GPU lease "
        f"{scheduler.lease.path}; batches <= {scheduler.policy.batch_max_jobs} "
        f"jobs / {scheduler.policy.batch_max_s}s"
    )
    scheduler.start_telemetry()
    return scheduler


def is_mesh_job(job):
    """Recognize mesh jobs before choosing generic image outcome handling."""
    payload = job.get("payload") or {}
    if isinstance(payload, str):
        try:
            payload = json.loads(payload)
        except ValueError:
            return False
    return (isinstance(payload, dict) and
            str(payload.get("media") or "").strip().lower() == "mesh-3d")


def main():
    if not KR_RELAY_TOKEN or not KR_RELAY_USER_ID:
        log("KR_RELAY_TOKEN and KR_RELAY_USER_ID are required - exiting")
        sys.exit(1)

    log_build_identity()
    install_shutdown_handler()
    from relay_guard import LoopWatch, sole_relay
    alone = sole_relay(AGENT_ID, log)
    try:
        run_relay(LoopWatch(log))
    finally:
        if alone is not None:
            alone.release()


def run_relay(watch):
    global _in_flight_job_id, _in_flight_mesh
    watch.start()
    _checkpoint_inventory_refresh["requested_at"] = time.time()
    _checkpoint_inventory_refresh["thread"] = warm_object_info_async()
    start_heartbeat_thread()
    log(
        f"agent {AGENT_ID} ({RELAY_VERSION}) polling {KR_BASE_URL} "
        f"every {POLL_SECONDS}s"
    )
    if KR_SHARE_PROBE_PATH:
        log(
            f"share gate armed on {KR_SHARE_PROBE_PATH} "
            f"(re-probed every {SHARE_PROBE_SECONDS:g}s)"
        )
    else:
        log(
            "share gate disabled (KR_SHARE_PROBE_PATH unset) - jobs will be "
            "claimed even if the model mount is down"
        )
    if KR_ENGINE_GATE:
        log(
            f"engine gate armed on {COMFY_URL}{ENGINE_PROBE_PATH} "
            f"(re-probed every {ENGINE_PROBE_SECONDS:g}s; a timeout counts as "
            f"busy for up to {ENGINE_BUSY_GRACE_SECONDS:g}s)"
        )
    else:
        log(
            "engine gate disabled (KR_ENGINE_GATE=0) - jobs will be claimed "
            "even if ComfyUI is down"
        )
    # Shared GPU scheduler for TextJobs (t-017). None unless
    # KR_TEXT_JOBS_ENABLED=1; with None every line below behaves exactly as
    # the art-only relay did. Unsetting the flag and restarting is the rollback.
    scheduler = build_text_scheduler()
    if scheduler is not None:
        scheduler.progress = watch.beat
    # Art-only is a scheduling policy, not permission to bypass the shared
    # physical GPU lock. In particular, a restarted relay with text disabled
    # must still respect a durable mesh reservation left by its predecessor.
    from gpu_lease import GpuLease
    art_only_lease = GpuLease(f"{AGENT_ID} relay") if scheduler is None else None
    mesh_recovery, mesh_missing = start_mesh_recovery()
    mesh_retry_at = time.monotonic() + MESH_SETUP_RETRY_SECONDS
    art_idle = False
    while True:
        job = None
        watch.beat()
        try:
            # A missing mesh folder (an offline share at startup) must not
            # switch 3D off until the next manual restart: look again.
            if mesh_missing and time.monotonic() >= mesh_retry_at:
                mesh_recovery, mesh_missing = start_mesh_recovery(quiet=True)
                mesh_retry_at = time.monotonic() + MESH_SETUP_RETRY_SECONDS
            # A committed mesh can be validated/delivered without the model
            # share or ComfyUI. Fresh generation still passes both gates.
            if mesh_recovery is not None:
                lease = scheduler.lease if scheduler is not None else art_only_lease
                with watch.working():
                    recovered = mesh_recovery.recover(lease, staged_only=True)
                if recovered:
                    time.sleep(POLL_SECONDS)
                    continue

            # Do not claim what this box cannot render. A dead model
            # mount fails every job at the first model load, and the queue
            # counts that as an attempt -- see share_available(). Nor claim
            # what has no engine to render it: a crash-looping ComfyUI fails
            # every claim at POST /prompt, after sitting out
            # COMFY_RECOVERY_SECONDS first -- see engine_available().
            if not share_available() or not engine_available():
                # Both gates are about pictures. Chat runs on Ollama, which
                # needs neither, so text still gets its turn: a hung ComfyUI
                # used to silence Serendipity too, with nothing on the page to
                # say why. The scheduler still takes the shared GPU lease (a
                # reserved mesh keeps it) and verifies free VRAM first.
                if scheduler is not None and scheduler.turn(True) == "text":
                    continue
                time.sleep(POLL_SECONDS)
                continue

            # An unresolved mesh may survive relay death. Recover that exact
            # attempt before text scheduler startup/unload or a new art claim.
            if mesh_recovery is not None:
                lease = scheduler.lease if scheduler is not None else art_only_lease
                with watch.working():
                    recovered = mesh_recovery.recover(lease)
                if recovered:
                    time.sleep(POLL_SECONDS)
                    continue

            if scheduler is not None:
                turn = scheduler.turn(art_idle)
                if turn == "text":
                    continue
                if turn != "art":
                    time.sleep(POLL_SECONDS)
                    continue
            with (scheduler.art_lease() if scheduler is not None
                  else art_only_lease.hold("art job")) as gpu_held:
                if not gpu_held:
                    time.sleep(POLL_SECONDS)
                    continue
                mesh_capable = getattr(mesh_recovery, "admission_enabled", False) is True
                claims = {"mesh_capable": True} if mesh_capable else {}
                if mesh_capable and getattr(mesh_recovery, "colour_ready", False) is True:
                    claims["mesh_colour"] = True
                job = claim_job(**claims)
                art_idle = job is None
                if job:
                    _in_flight_job_id = job["id"]
                    _in_flight_mesh = is_mesh_job(job)
                    try:
                        if _in_flight_mesh:
                            if not mesh_capable:
                                raise RuntimeError("Unexpected mesh claim; preserve server attempt")
                            lease = scheduler.lease if scheduler is not None else art_only_lease
                            mesh_recovery.reserve_claim(job, lease)
                            log(f"mesh job {job['id']}: reserved for dedicated recovery")
                        else:
                            answering = getattr(scheduler, "drawing", contextlib.nullcontext)
                            with watch.working(), answering():
                                process(job)
                    finally:
                        _in_flight_job_id = None
                        _in_flight_mesh = False
                        if scheduler is not None:
                            scheduler.note_art_job()
                    continue
            if scheduler is not None:
                # Empty art claim: promptly check interactive text again,
                # outside the GPU lease. Preserve art-only and error backoff.
                time.sleep(min(POLL_SECONDS, scheduler.policy.poll_s))
                continue
        except KeyboardInterrupt:
            raise
        except Exception as error:  # noqa: BLE001 - relay must survive failures
            log(f"error: {error}")
            _in_flight_job_id = None
            if job and is_mesh_job(job):
                log(f"mesh job {job['id']}: preserving attempt for reconciliation")
            elif job:
                try:
                    complete_job(
                        job["id"],
                        False,
                        error=error,
                        final=isinstance(error, FinalJobFailure),
                        **completion_attempt_fields(job),
                    )
                except Exception as report_error:  # noqa: BLE001
                    log(f"could not report failure: {report_error}")
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    main()
