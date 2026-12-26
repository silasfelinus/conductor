"""Shared GPU scheduler for the home relay: ArtJobs and TextJobs (t-017).

Off unless KR_TEXT_JOBS_ENABLED=1. With it off, relay_agent.main never builds
a scheduler, never takes the GPU lease and claims art exactly as before: that
is the rollback.

With it on, the relay loop asks `turn()` at every art-job boundary:

* "art"  - claim art as usual (inside `art_lease()`, the host-wide GPU lease);
* "text" - a bounded same-model TextJob batch just ran; loop again;
* "hold" - neither: another owner has the GPU, the art queue is paused, or
  the scheduler is quarantined after an unverified release.

Handoff to text: the GPU lease is taken, ComfyUI must be idle, ComfyUI is asked
to free its models, and free VRAM must reach the configured headroom. The batch
keeps one Ollama model warm (model affinity) for at most N jobs / S seconds,
then unloads it, verifies Ollama is empty and VRAM came back, and only then
releases the lease to art. Any unverified release quarantines the scheduler:
no art and no text are claimed by this relay until a later verified unload
clears it (the marker file survives restarts). TextJob leases that a crash
abandoned expire server-side and are reclaimed.

Preemption is at job boundaries only: a running art job (or a running text
job) is never interrupted. Deadline escalation, starvation protection and the
art quantum are pure policy in `decide()`.
"""

from contextlib import contextmanager, nullcontext
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import time
import threading

from gpu_lease import GpuLease
from relay_text_job import LeaseLost, run_one_text_job
from relay_text_executor import UnsafeEngineState

PROVIDER = "ollama"  # the live scheduler serves the default engine (t-015)
CONVERSATION_TTL_MS = 30_000
SERVER_CONVERSATION_TTL_S = 45
CONVERSATION_BATCH_S = 90
CALL_WARM_MAX_S = 1800


def conversation_model(path, now):
    """Local intent only: never a GPU lock or a client-provided job."""
    try:
        with Path(path).open(encoding="utf-8") as stream:
            value = json.loads(stream.read(4096))
        expiry = value.get("expiresAtMs")
        model = value.get("model")
        if (value.get("version") != 1 or type(expiry) is not int
                or not 0 < expiry - int(now.timestamp() * 1000) <= CONVERSATION_TTL_MS
                or not isinstance(model, str) or not model or len(model) > 200):
            return None
        return model
    except (OSError, ValueError, AttributeError, TypeError):
        return None


def conversation_request_path(env=None):
    env = os.environ if env is None else env
    configured = str(env.get("KR_CONVERSATION_REQUEST_FILE", "")).strip()
    return Path(configured) if configured else Path.home() / ".kind-robots" / "conversation-request.json"


def _env_int(env, name, default, low, high):
    raw = str(env.get(name, "")).strip()
    try:
        value = int(raw) if raw else default
    except ValueError:
        value = default
    return min(max(value, low), high)


def enabled_from_env(env=None):
    env = os.environ if env is None else env
    return str(env.get("KR_TEXT_JOBS_ENABLED", "")).strip().lower() in ("1", "true", "yes", "on")


@dataclass(frozen=True)
class Policy:
    poll_s: int = 1                 # how often to read the TextJob summary
    escalate_s: int = 600            # deadline within this -> text at next boundary
    starvation_s: int = 1200         # oldest text this old -> text after art quantum
    art_quantum_jobs: int = 3        # art jobs guaranteed between starving text batches
    batch_max_jobs: int = 8
    batch_max_s: int = 300
    min_free_vram_mib: int = 7168    # headroom before loading a text model
    vram_tolerance_mib: int = 768    # used VRAM after release vs. before load
    settle_s: int = 60               # wait for ComfyUI /free to take effect
    release_wait_s: int = 30         # wait for VRAM to come back after unload
    recovery_retry_s: int = 60
    conversation_max_s: int = CONVERSATION_BATCH_S
    call_max_s: int = CALL_WARM_MAX_S  # a live site call keeps its model this long
    interactive_priority: int = 80

    @classmethod
    def from_env(cls, env=None):
        env = os.environ if env is None else env
        return cls(
            poll_s=_env_int(env, "KR_TEXT_POLL_SECONDS", 1, 1, 600),
            escalate_s=_env_int(env, "KR_TEXT_ESCALATE_SECONDS", 600, 30, 86400),
            starvation_s=_env_int(env, "KR_TEXT_STARVATION_SECONDS", 1200, 60, 86400),
            art_quantum_jobs=_env_int(env, "KR_TEXT_ART_QUANTUM_JOBS", 3, 0, 100),
            batch_max_jobs=_env_int(env, "KR_TEXT_BATCH_MAX_JOBS", 8, 1, 50),
            batch_max_s=_env_int(env, "KR_TEXT_BATCH_MAX_SECONDS", 300, 30, 3600),
            min_free_vram_mib=_env_int(env, "KR_TEXT_MIN_FREE_VRAM_MIB", 7168, 1024, 49152),
            vram_tolerance_mib=_env_int(env, "KR_TEXT_VRAM_TOLERANCE_MIB", 768, 128, 8192),
            conversation_max_s=_env_int(env, "KR_TEXT_CONVERSATION_WARM_SECONDS", 90, 15, 900),
            call_max_s=_env_int(env, "KR_TEXT_CALL_WARM_MAX_SECONDS", CALL_WARM_MAX_S, 15, 7200),
            interactive_priority=_env_int(env, "KR_TEXT_INTERACTIVE_PRIORITY", 80, 1, 100),
        )


@dataclass(frozen=True)
class Group:
    provider: str
    model: str
    pending: int
    max_priority: int
    earliest_deadline: datetime | None
    oldest: datetime


@dataclass(frozen=True)
class Summary:
    paused: bool
    groups: tuple
    conversation: tuple | None = None
    min_priority_claims: bool = False


@dataclass(frozen=True)
class Decision:
    action: str          # "art" | "text" | "hold"
    reason: str
    model: str | None = None
    max_jobs: int = 0
    max_s: int = 0


def _time(value):
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("timestamp")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp without zone")
    return parsed


def parse_summary(data, inventory):
    """Validate the worker `summary` payload. Groups outside the declared
    provider/inventory are dropped, never trusted."""
    if not isinstance(data, dict) or not isinstance(data.get("paused"), bool):
        raise ValueError("Invalid TextJob summary")
    raw = data.get("groups")
    if not isinstance(raw, list) or len(raw) > 200:
        raise ValueError("Invalid TextJob summary groups")
    groups = []
    for row in raw:
        if not isinstance(row, dict):
            raise ValueError("Invalid TextJob summary group")
        pending, priority = row.get("pending"), row.get("maxPriority")
        if type(pending) is not int or pending < 1 or type(priority) is not int:
            raise ValueError("Invalid TextJob summary counts")
        if row.get("provider") != PROVIDER or row.get("model") not in inventory:
            continue
        groups.append(Group(PROVIDER, row["model"], pending, priority,
                            _time(row.get("earliestDeadlineAt")), _time(row.get("oldestCreatedAt"))))
    # The trusted summary can propose a live Chat Friend conversation. It
    # conveys intent only, never a lease, prompt, account, or job identity.
    hint = data.get("conversation")
    conversation = None
    if isinstance(hint, dict):
        model = hint.get("model")
        if isinstance(model, str) and model in inventory:
            try:
                expiry = _time(hint.get("expiresAt"))
                if expiry is not None:
                    conversation = (model, expiry)
            except (TypeError, ValueError, OverflowError):
                pass
    return Summary(data["paused"], tuple(groups), conversation,
                   data.get("minPriorityClaims") is True)


def _order(group):
    deadline = group.earliest_deadline.timestamp() if group.earliest_deadline else float("inf")
    return (deadline, -group.max_priority, group.oldest.timestamp())


def decide(summary, *, art_paused, art_idle, art_jobs_since_text, policy, now):
    """Pure policy. Never blocks art when there is no runnable text work."""
    if summary is None:
        return Decision("art", "text summary unavailable")
    if summary.paused:
        return Decision("art", "text lane paused")
    if not summary.groups:
        return Decision("art", "no text work")
    if art_paused:
        return Decision("hold", "art queue paused by its owner; text yields too")
    groups = sorted(summary.groups, key=_order)
    urgent = [g for g in groups if g.earliest_deadline is not None
              and (g.earliest_deadline - now).total_seconds() <= policy.escalate_s]
    interactive = [g for g in groups if g.max_priority >= policy.interactive_priority]
    if interactive:
        # Someone is waiting for this answer and it is short, so it goes before
        # background text, even text that is due.
        pick, reason = interactive[0], "interactive priority"
    elif urgent:
        pick, reason = urgent[0], "deadline escalation"
    elif art_idle:
        pick, reason = groups[0], "art idle"
    else:
        oldest = min(groups, key=lambda g: g.oldest)
        starving = (now - oldest.oldest).total_seconds() >= policy.starvation_s
        if starving and art_jobs_since_text >= policy.art_quantum_jobs:
            pick, reason = oldest, "starvation after art quantum"
        else:
            return Decision("art", "art first; text not yet due")
    return Decision("text", reason, pick.model, policy.batch_max_jobs, policy.batch_max_s)


def default_quarantine_path(env=None):
    env = os.environ if env is None else env
    configured = str(env.get("KR_GPU_QUARANTINE_FILE", "")).strip()
    return Path(configured) if configured else Path.home() / ".kind-robots" / "gpu.quarantine"


class TextScheduler:
    """Relay-side runner. Dependencies are injected so the policy and every
    handoff/failure path are testable without a GPU, Ollama or network.

    host: comfy_idle(), comfy_free(), gpu_memory() -> (free, used),
          queue_state() -> art queue control dict
    executor: OllamaExecutor-like (begin_batch, end_batch, __call__,
              resident_names, unload_all, installed)
    post: TextJob worker transport (make_worker_post)
    """

    def __init__(self, *, worker_id, post, executor, host, lease, policy,
                 quarantine_path, log, clock=time.monotonic, sleep=time.sleep,
                 now=lambda: datetime.now(timezone.utc), dream_tick=None, telemetry_post=None, conversation_request=None):
        self.dream_tick = dream_tick
        self.cpu_lane = None
        self.min_priority_claims = False
        self.progress = lambda: None  # the relay's proof that its loop moves
        self.telemetry_post = telemetry_post
        self.telemetry_thread = None
        self.conversation_request = conversation_request
        self.conversation_yield = False
        self.server_conversation = None
        self.worker_id, self.post, self.executor, self.host = worker_id, post, executor, host
        self.lease, self.policy, self.log = lease, policy, log
        self.quarantine_path = Path(quarantine_path)
        self.clock, self.sleep, self.now = clock, sleep, now
        self.art_jobs_since_text = 0
        self.next_poll = 0.0
        self.next_dream_poll = 0.0
        self.next_recovery = 0.0
        self.recovered = False
        self.last_hold = None
        self.inventory = []
        self.gpu = {"state": "art", "reason": None, "batchModel": None}
        self.quarantined = self._read_quarantine()
        if self.quarantined:
            self._set_gpu("quarantined", self.quarantined)

    # ---------------------------------------------------------- quarantine
    def _read_quarantine(self):
        try:
            text = self.quarantine_path.read_text(encoding="utf-8")
        except OSError:
            return None
        try:
            return str(json.loads(text).get("reason") or "previous unverified release")
        except (ValueError, AttributeError):
            return "previous unverified release"

    def _set_gpu(self, state, reason=None, model=None):
        """What the console shows as GPU status (t-018): printable, bounded."""
        def clean(value):
            if not isinstance(value, str):
                return None
            text = "".join(c for c in value if " " <= c <= "~")[:160].strip()
            return text or None
        self.gpu = {"state": state, "reason": clean(reason), "batchModel": clean(model)}

    def _summary(self, inventory):
        """Summary poll; it also carries this scheduler's GPU status."""
        return self.post({"operation": "summary", "workerId": self.worker_id,
                          "providers": [PROVIDER], "models": inventory, "gpu": dict(self.gpu)})

    def _report(self):
        """Best-effort status-only poll (quarantine, batch start)."""
        if not self.inventory:
            return
        try:
            self._summary(self.inventory)
        except Exception:
            pass

    def report_telemetry(self):
        """Metadata-only heartbeat; safe even while a live TextJob owns a lease.

        Read immutable snapshots, never probe the GPU, claim, reap or call the
        ordinary summary operation. A separate transport owns this thread.
        """
        if self.telemetry_post is None:
            return False
        inventory = list(self.inventory)
        gpu = dict(self.gpu)
        if not inventory and gpu["state"] == "art":
            gpu = {"state": "hold", "reason": "waiting for model inventory", "batchModel": None}
        body = {"operation": "telemetry", "workerId": self.worker_id,
                "providers": [PROVIDER], "gpu": gpu}
        if inventory:
            body["models"] = inventory
        try:
            status, payload = self.telemetry_post(body)
            return status == 200 and isinstance(payload, dict) and payload.get("success") is True
        except Exception:
            return False

    def start_telemetry(self, interval_s=30):
        """Daemon heartbeat independent of long art renders and text batches."""
        if self.telemetry_post is None or self.telemetry_thread is not None:
            return
        def loop():
            previous = None
            while True:
                ok = self.report_telemetry()
                if ok != previous:
                    self.log("gpu scheduler: telemetry confirmed" if ok else
                             "gpu scheduler: telemetry unavailable (server update or connection required)")
                    previous = ok
                time.sleep(interval_s)
        self.telemetry_thread = threading.Thread(
            target=loop, name="text-worker-telemetry", daemon=True)
        self.telemetry_thread.start()

    def _quarantine(self, reason):
        self.quarantined = reason
        self._set_gpu("quarantined", reason)
        try:
            self.quarantine_path.parent.mkdir(parents=True, exist_ok=True)
            self.quarantine_path.write_text(json.dumps(
                {"reason": reason, "since": self.now().isoformat()}), encoding="utf-8")
        except OSError:
            pass  # in-memory quarantine still holds for this process
        self.log(f"gpu scheduler QUARANTINED: {reason}; no art or text will be claimed "
                 "until a verified unload clears it")

    def _recover(self):
        """Startup/quarantine recovery under the lease: unload anything
        resident in Ollama, verify empty, then clear the marker."""
        if self.clock() < self.next_recovery:
            return False
        self.next_recovery = self.clock() + self.policy.recovery_retry_s
        with self.lease.hold("gpu scheduler recovery") as held:
            if not held:
                return False
            try:
                self.executor.unload_all()
                if self.executor.resident_names():
                    raise UnsafeEngineState("Ollama still resident")
            except Exception:
                if not self.quarantined:
                    self._quarantine("startup found Ollama models it could not unload")
                return False
        if self.quarantined:
            self.log(f"gpu scheduler quarantine cleared after verified unload ({self.quarantined})")
        self.quarantined = None
        self._set_gpu("art", "recovered after verified unload")
        try:
            self.quarantine_path.unlink(missing_ok=True)
        except OSError:
            pass
        self.recovered = True
        return True

    # ---------------------------------------------------------- relay hooks
    @contextmanager
    def art_lease(self):
        """Wrap each art claim+render. Yields False when art must not run."""
        if self.quarantined:
            yield False
            return
        with self.lease.hold("art job") as held:
            if held:
                self._set_gpu("art", "art lane owns GPU lease")
            yield held

    def drawing(self):
        """Around one render: chat may be answered on the CPU meanwhile."""
        return self.cpu_lane.drawing() if self.cpu_lane is not None else nullcontext()

    def note_art_job(self):
        self.art_jobs_since_text += 1

    def _hold(self, reason):
        if not self.quarantined:
            self._set_gpu("hold", reason)
        if reason != self.last_hold:
            self.log(f"gpu scheduler: hold ({reason})")
            self.last_hold = reason
        return "hold"

    def _read_summary(self, inventory):
        # Remove old intent on unavailable/malformed responses. A past call
        # must not hold art after a disconnect or a failed poll.
        self.server_conversation = None
        status, response = self._summary(inventory)
        if status != 200 or not isinstance(response, dict) or response.get("success") is not True:
            raise ValueError("summary not confirmed")
        summary = parse_summary(response.get("data"), inventory)
        self.min_priority_claims = summary.min_priority_claims
        if not summary.paused:
            self.server_conversation = summary.conversation
        return summary

    def _twice(self, read):
        """One missed answer at a boundary would hand the GPU to a picture that
        can take over ten minutes, so ask once more before giving it away."""
        try:
            return read()
        except Exception:
            self.sleep(1)
            return read()

    def _chat_waits_elsewhere(self, model):
        """Between background jobs: is someone waiting on a different model?"""
        try:
            summary = self._read_summary(self.inventory)
        except Exception:
            return False
        if summary.paused:
            return False
        waiting = {g.model for g in summary.groups
                   if g.max_priority >= self.policy.interactive_priority}
        call = self.requested_conversation()
        if call is not None:
            waiting.add(call)
        return bool(waiting) and model not in waiting

    def requested_conversation(self):
        now = self.now()
        if self.conversation_request is not None:
            model = conversation_model(self.conversation_request, now)
            if model in self.inventory:
                return model
        if self.server_conversation is not None:
            model, expiry = self.server_conversation
            if model in self.inventory and 0 < (expiry - now).total_seconds() <= SERVER_CONVERSATION_TTL_S:
                return model
        return None

    def call_live(self, model):
        """True only while the site itself reports a live voice call on `model`.

        That call already keeps the site's art claim empty, so holding the
        model through it costs no picture. A local request file does not hold
        art, so it never counts here and keeps the short window.
        """
        if self.server_conversation is None:
            return False
        hinted, expiry = self.server_conversation
        return (hinted == model
                and 0 < (expiry - self.now()).total_seconds() <= SERVER_CONVERSATION_TTL_S)

    def turn(self, art_idle):
        if self.quarantined or not self.recovered:
            if not self._recover():
                if self.quarantined:
                    if self.clock() >= self.next_poll:
                        self.next_poll = self.clock() + self.policy.poll_s
                        self._report()
                    return self._hold(self.quarantined)
                return "art"
        if self.conversation_yield:
            self.conversation_yield = False
            self._set_gpu("art", "conversation yielded an art boundary")
            return "art"
        if self.clock() < self.next_poll:
            return "art"
        self.next_poll = self.clock() + self.policy.poll_s
        try:
            inventory = [m for m in self._twice(self.executor.installed)
                         if isinstance(m, str) and m][:50]
        except Exception:
            inventory = []
        self.inventory = inventory
        if not inventory:
            return "art"
        # Reconcile the parent Dream request before reading the TextJob summary.
        # This is metadata-only: no GPU claim, inference, or second worker.
        # A Dream API outage must never stop ordinary art or text.
        if self.dream_tick is not None and self.clock() >= self.next_dream_poll:
            self.next_dream_poll = self.clock() + max(15, self.policy.poll_s)
            try:
                self.dream_tick({"workerId": self.worker_id, "models": inventory})
            except Exception:
                self.log("gpu scheduler: Dream pitch reconciliation unavailable")
        try:
            summary = self._twice(lambda: self._read_summary(inventory))
        except Exception:
            summary = None
        dedicated = self.requested_conversation()
        art_paused = False
        if summary is not None and (summary.groups or dedicated) and not summary.paused:
            try:
                art_paused = bool((self.host.queue_state() or {}).get("paused"))
            except Exception:
                return self._hold("art queue state unavailable")
        if dedicated and summary is not None and not summary.paused and not art_paused:
            decision = Decision("text", "dedicated conversation", dedicated,
                                self.policy.batch_max_jobs,
                                self.policy.conversation_max_s)
            try:
                return self.run_batch(decision, dedicated=True)
            finally:
                self.conversation_yield = True
        decision = decide(summary, art_paused=art_paused, art_idle=art_idle,
                          art_jobs_since_text=self.art_jobs_since_text,
                          policy=self.policy, now=self.now())
        if decision.action == "art":
            self.last_hold = None
            self._set_gpu("art", decision.reason)
            return "art"
        if decision.action == "hold":
            return self._hold(decision.reason)
        return self.run_batch(decision)

    # ---------------------------------------------------------- text batch
    def _wait_free(self, minimum, seconds):
        deadline = self.clock() + seconds
        while True:
            free, used = self.host.gpu_memory()
            if free >= minimum:
                return used
            if self.clock() >= deadline:
                return None
            self.sleep(2)

    def run_batch(self, decision, dedicated=False):
        if self.cpu_lane is not None and self.cpu_lane.busy():
            return self._hold("finishing a chat reply on the CPU")
        with self.lease.hold(f"text batch {decision.model}") as held:
            if not held:
                return self._hold("GPU lease held by another consumer")
            if not self.host.comfy_idle():
                return self._hold("ComfyUI busy at the boundary")
            self.host.comfy_free()
            baseline = self._wait_free(self.policy.min_free_vram_mib, self.policy.settle_s)
            if baseline is None:
                return self._hold("insufficient free VRAM after ComfyUI /free")
            try:
                self.executor.begin_batch(decision.model)
            except UnsafeEngineState as error:
                self._quarantine(str(error))
                return "hold"
            self.last_hold = None
            self._set_gpu("text", decision.reason, decision.model)
            self._report()
            self.log(f"gpu scheduler: text batch {decision.model} ({decision.reason}; "
                     f"<= {decision.max_jobs} jobs / {decision.max_s}s)")
            started, done, outcomes = self.clock(), 0, {}
            touched = started  # last time the engine's keep-alive was renewed
            try:
                if dedicated and self.requested_conversation() == decision.model:
                    self._set_gpu("text", "warming conversation model", decision.model)
                    self._report()
                    warm_started = self.clock()
                    self.executor.prewarm(self.policy.conversation_max_s)
                    self.log(f"gpu scheduler: conversation preload {self.clock() - warm_started:.1f}s")
                    touched = self.clock()
                    self._set_gpu("text", "conversation model ready", decision.model)
                    self._report()
                while True:
                    self.progress()
                    if dedicated:
                        # Between claims only: summary may reap an abandoned
                        # lease; never call it during active generation.
                        # Before the bounds, so a long load or reply never
                        # judges the call by a hint that expired meanwhile.
                        known = self.server_conversation
                        try:
                            refreshed = self._read_summary(self.inventory)
                            stop = refreshed.paused or bool(
                                (self.host.queue_state() or {}).get("paused"))
                        except Exception:
                            # The site restarts itself after merges. Keep the
                            # model only as long as the call it last confirmed.
                            self.server_conversation = known
                            limit = (max(self.policy.call_max_s, decision.max_s)
                                     if self.call_live(decision.model) else decision.max_s)
                            if (self.requested_conversation() != decision.model
                                    or self.clock() - started >= limit):
                                break
                            self.sleep(self.policy.poll_s)
                            continue
                        if stop or self.requested_conversation() != decision.model:
                            break
                    # The job and time bounds exist to give art its turn. During
                    # a live site call art is held anyway, and closing the batch
                    # only made the caller wait out another cold load.
                    elapsed = self.clock() - started
                    in_call = dedicated and self.call_live(decision.model)
                    if in_call:
                        if elapsed >= max(self.policy.call_max_s, decision.max_s):
                            break
                    elif done >= decision.max_jobs or elapsed >= decision.max_s:
                        break
                    outcome = run_one_text_job(
                        enabled=True, admission=lambda: nullcontext(True), post=self.post,
                        execute=self.executor, worker_id=self.worker_id,
                        models={PROVIDER: [decision.model]}, now=self.now,
                        clock=self.clock, log=self.log, sleep=self.sleep)
                    if outcome == "empty" and dedicated:
                        # The keep-alive stays short, so a crashed relay's model
                        # still leaves on its own; a quiet call renews it.
                        if in_call and self.clock() - touched >= self.policy.conversation_max_s / 3:
                            self.executor.prewarm(self.policy.conversation_max_s)
                            touched = self.clock()
                        # Recheck intent and both lane controls before the next claim.
                        self.sleep(self.policy.poll_s)
                        continue
                    if outcome in ("empty", "not-admitted", "disabled"):
                        break
                    done += 1
                    touched = self.clock()
                    outcomes[outcome] = outcomes.get(outcome, 0) + 1
                    if self.executor.batch_model is None:
                        break  # executor ended the batch after a failure
                    if not dedicated and self._chat_waits_elsewhere(decision.model):
                        self.log("gpu scheduler: batch steps aside for a waiting chat")
                        break
            except UnsafeEngineState as error:
                self._quarantine(str(error))
                return "hold"
            except LeaseLost as error:
                self.log(f"gpu scheduler: TextJob lease or API lost ({error}); ending batch")
            except Exception as error:  # noqa: BLE001 - must reach verified release
                self.log(f"gpu scheduler: batch error {type(error).__name__}; ending batch")
            try:
                self.executor.end_batch()
                if self.executor.resident_names():
                    raise UnsafeEngineState("Ollama still resident after batch")
            except Exception:
                self._quarantine("Ollama release not verified after text batch")
                return "hold"
            if self._wait_used(baseline + self.policy.vram_tolerance_mib) is None:
                self._quarantine("VRAM did not recover after text batch")
                return "hold"
            self.art_jobs_since_text = 0
            self._set_gpu("art", "text batch finished; GPU back to art")
            self.log(f"gpu scheduler: text batch {decision.model} done "
                     f"{dict(sorted(outcomes.items()))} in {self.clock() - started:.1f}s; GPU back to art")
            return "text"

    def _wait_used(self, ceiling):
        deadline = self.clock() + self.policy.release_wait_s
        while True:
            free, used = self.host.gpu_memory()
            if used <= ceiling:
                return used
            if self.clock() >= deadline:
                return None
            self.sleep(2)


def build_from_env(*, agent_id, base_url, token, log, env=None):
    """The relay's only entry point. Returns None (art-only) unless enabled."""
    env = os.environ if env is None else env
    if not enabled_from_env(env):
        return None
    from relay_text_executor import OllamaExecutor, make_worker_post, make_dream_pitch_post
    from text_benchmark_harness import LiveHost

    worker_id = str(env.get("KR_TEXT_WORKER_ID", "")).strip() or f"{agent_id}-text"[:80]
    scheduler = TextScheduler(
        worker_id=worker_id,
        post=make_worker_post(base_url, token),
        telemetry_post=make_worker_post(base_url, token),
        conversation_request=conversation_request_path(env),
        executor=OllamaExecutor(log=log),
        host=LiveHost(),
        lease=GpuLease(f"{agent_id} relay"),
        policy=Policy.from_env(env),
        quarantine_path=default_quarantine_path(env),
        log=log,
        dream_tick=make_dream_pitch_post(base_url, token)
        if str(env.get("KR_DREAM_LOCAL_PITCH_ENABLED", "")).strip() == "1"
        else None,
    )
    import cpu_text_lane
    scheduler.cpu_lane = cpu_text_lane.build_from_env(
        worker_id=worker_id, post=make_worker_post(base_url, token),
        inventory=lambda: scheduler.inventory,
        supported=lambda: scheduler.min_priority_claims,
        host=scheduler.host, policy=scheduler.policy, log=log, env=env)
    return scheduler
