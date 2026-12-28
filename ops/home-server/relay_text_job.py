"""Offline TextJob lifecycle seam for the existing home relay (t-016).

No network, process creation, timers, or main loop here. The future shared
scheduler (t-017) supplies admission, authenticated API transport and a local
executor. Do not call from a second worker process.
"""

from datetime import datetime, timezone
import re
import time


class LeaseLost(RuntimeError):
    """Stop execution; never publish using an uncertain lease."""


class SiteUnavailable(LeaseLost):
    """No verdict from the site (restarting, or the network dropped).

    Unlike a refusal, this says nothing about the lease, so it may be retried
    while the last confirmed lease is still running."""


class Cancelled(RuntimeError):
    """Cooperative cancellation requested by the server."""


class DeadlineExpired(RuntimeError):
    """A claimed job exceeded its deadline."""


class ExecutionFailed(RuntimeError):
    """An executor may raise this after safe cleanup."""


class UnsafeEngineState(RuntimeError):
    """The scheduler must quarantine ownership, not resume art."""


TOKEN = re.compile(r"[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}")
WORKER = re.compile(r"[A-Za-z0-9._-]{1,80}")


def _call(post, body, observe=None):
    # Transport is injected; it must use the trusted worker endpoint and
    # bounded request timeout. Never propagate an upstream body into logs.
    try:
        status, response = post(body)
    except Exception:
        if observe is not None:
            observe(None, None)
        raise SiteUnavailable("TextJob API transport unavailable") from None
    if observe is not None:
        observe(status, response)
    if type(status) is int and (status >= 500 or status in (408, 429)):
        raise SiteUnavailable("TextJob API temporarily unavailable")
    if status != 200 or not isinstance(response, dict) or response.get("success") is not True:
        code = status if type(status) is int else "none"
        raise LeaseLost(f"the site refused {body.get('operation')} with HTTP {code}")
    data = response.get("data")
    if not isinstance(data, dict):
        raise LeaseLost("TextJob API response invalid")
    return data


# The site replaces itself after every merge, which drops requests for a while.
LEASE_MARGIN_S = 30
DELIVERY_RETRY_S = 240
DELIVERY_BACKOFF_S = (1, 2, 4, 8, 15)


def _lease_time(value):
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed if parsed.tzinfo is not None else None
    except (ValueError, TypeError, AttributeError):
        return None


def log_first_heartbeat(log, job_id, status, response, now):
    # Do not emit the response, lease token, URL, exception, or job content.
    if log is None:
        return
    try:
        http = status if type(status) is int and 100 <= status <= 599 else "none"
        data = response.get("data") if isinstance(response, dict) and response.get("success") is True else None
        expiry = data.get("leaseExpiresAt") if isinstance(data, dict) else None
        remaining = None
        verdict = "missing" if expiry is None else "invalid"
        if isinstance(expiry, str):
            try:
                end = datetime.fromisoformat(expiry.replace("Z", "+00:00"))
                if end.tzinfo is not None:
                    remaining = int((end - now()).total_seconds() * 1000)
                    verdict = "valid" if remaining > 0 else "expired"
            except (ValueError, TypeError, OverflowError):
                pass
        suffix = f" remaining_ms={remaining}" if remaining is not None else ""
        log(f"text first heartbeat: job={job_id} http={http} lease_expiry={verdict}{suffix}")
    except Exception:
        pass  # diagnostics must not change the job outcome


LATENCY_PHASES = frozenset({
    "claim", "queue_wait", "cold_load", "stream_first_content", "executor_first_content",
    "generation_complete", "durable_done", "failed_attempt", "cancelled", "expired",
})


def emit_text_latency(log, job, phase, elapsed_s, residency="unknown"):
    """Correlate numeric attempt timings without logging request/result data."""
    if log is None or phase not in LATENCY_PHASES or residency not in ("cold", "warm", "unknown"):
        return
    job_id, attempt = job.get("id"), job.get("attempt")
    if (type(job_id) is not int or not 0 < job_id < 2 ** 53
            or type(attempt) is not int or not 0 < attempt < 2 ** 31):
        return
    try:
        ms = round(elapsed_s * 1000)
        if ms < 0:
            return
        log(f"text latency: job={job_id} attempt={attempt} phase={phase} ms={ms} residency={residency}")
    except Exception:
        pass  # diagnostic failures must not change a durable job outcome


QUEUE_WAIT_MAX_MS = 30 * 24 * 60 * 60 * 1000


def emit_first_claim_queue_wait(log, job):
    """Use only the optional server-clock queue receipt, never executor time."""
    attempt, ms = job.get("attempt"), job.get("queueWaitMs")
    if (type(attempt) is int and attempt == 1
            and type(ms) is int and 0 <= ms <= QUEUE_WAIT_MAX_MS):
        emit_text_latency(log, job, "queue_wait", ms / 1000)


def run_one_text_job(*, enabled, admission, post, execute, worker_id, models,
                     now=lambda: datetime.now(timezone.utc), clock=time.monotonic, log=None,
                     sleep=time.sleep, min_priority=None):
    """Claim and process at most one job inside the scheduler's GPU admission.

    admission() is a context manager yielding True only while exclusive GPU
    ownership is held; it must fail closed on uncertain release. execute(job,
    checkpoint) must call checkpoint during bounded polling (at least every
    30 seconds), stop on any exception, and return/raise only after verified
    engine cleanup. An uncertain engine cleanup must escape as an exception
    other than ExecutionFailed, so the scheduler can quarantine GPU ownership;
    the job is handed back with that reason first, for a later attempt.
    The caller must not enable this seam until t-017 provides those guarantees.
    """
    if enabled is not True:
        return "disabled"
    if not isinstance(worker_id, str) or not WORKER.fullmatch(worker_id):
        raise ValueError("Invalid worker identity")
    # Each claim advertises one provider and exact verified inventory to
    # avoid the API's independent provider/model filters creating a cross product.
    if not isinstance(models, dict) or len(models) != 1:
        raise ValueError("Exactly one local provider is required per claim")
    provider, inventory = next(iter(models.items()))
    if (provider not in ("ollama", "comfy") or not isinstance(inventory, (list, tuple))
            or not 1 <= len(inventory) <= 50
            or any(not isinstance(m, str) or not m for m in inventory)):
        raise ValueError("Explicit verified local model inventory required")
    claim = {
        "operation": "claim", "workerId": worker_id,
        "providers": [provider], "models": list(inventory),
    }
    if min_priority is not None:
        claim["minPriority"] = min_priority
    with admission() as admitted:
        if admitted is not True:
            return "not-admitted"
        data = _call(post, claim)
        job = data.get("job")
        if job is None and "job" in data:
            return "empty"
        if not isinstance(job, dict):
            raise LeaseLost("Invalid claimed TextJob")
        job_id, token = job.get("id"), job.get("leaseToken")
        if (type(job_id) is not int or job_id <= 0
                or not isinstance(token, str) or not TOKEN.fullmatch(token)):
            raise LeaseLost("Invalid TextJob lease identity")
        identity = {"id": job_id, "leaseToken": token}
        claim_received = clock()
        emit_text_latency(log, job, "claim", 0)
        emit_first_claim_queue_wait(log, job)

        def timing(phase):
            emit_text_latency(log, job, phase, clock() - claim_received)

        def operation(name, **fields):
            return _call(post, {"operation": name, **identity, **fields})

        first_heartbeat = True
        lease_until = _lease_time(job.get("leaseExpiresAt"))

        def lease_left_s():
            return (lease_until - now()).total_seconds() if lease_until else 0

        def checkpoint(*, preview=None):
            """Renew the lease. A site that gives no answer is tolerated while
            the last confirmed lease has time left; a refusal never is."""
            try:
                renew(preview)
            except SiteUnavailable:
                if lease_left_s() <= LEASE_MARGIN_S:
                    raise
                deadline = _lease_time(job.get("deadlineAt"))
                if deadline is not None and deadline <= now():
                    raise DeadlineExpired("TextJob deadline passed") from None

        def deliver(result):
            """Send the finished reply until the site confirms it. The server
            accepts one completion per lease, so repeating cannot deliver twice."""
            stop, attempt = None, 0
            while True:
                try:
                    return operation("complete", result=result)
                except SiteUnavailable:
                    if stop is None:
                        stop = clock() + max(0, min(DELIVERY_RETRY_S,
                                                    lease_left_s() - LEASE_MARGIN_S))
                    pause = DELIVERY_BACKOFF_S[min(attempt, len(DELIVERY_BACKOFF_S) - 1)]
                    attempt += 1
                    if clock() + pause > stop:
                        raise
                    if attempt == 1 and log is not None:
                        log(f"text delivery: job={job_id} waiting for the site to come back")
                    sleep(pause)

        def renew(preview):
            nonlocal first_heartbeat, lease_until
            progress = {"preview": preview} if preview is not None else {}
            if first_heartbeat:
                first_heartbeat = False
                receipt = _call(post, {"operation": "heartbeat", **identity, **progress},
                                lambda status, response: log_first_heartbeat(log, job_id, status, response, now))
            else:
                receipt = operation("heartbeat", **progress)
            if receipt.get("cancelRequested") is True:
                raise Cancelled("TextJob cancelled")
            if receipt.get("cancelRequested") is not False:
                raise LeaseLost("Invalid TextJob heartbeat")
            try:
                expires = datetime.fromisoformat(receipt["leaseExpiresAt"].replace("Z", "+00:00"))
                deadline = job.get("deadlineAt")
                deadline = datetime.fromisoformat(deadline.replace("Z", "+00:00")) if deadline else None
                instant = now()
                if expires <= instant:
                    raise LeaseLost("TextJob lease expired")
                if deadline is not None and deadline <= instant:
                    raise DeadlineExpired("TextJob deadline passed")
                lease_until = expires
            except (KeyError, ValueError, TypeError, AttributeError):
                raise LeaseLost("Invalid TextJob time receipt") from None

        try:
            if (job.get("provider") != provider or job.get("model") not in inventory
                    or not isinstance(job.get("request"), dict)):
                raise ExecutionFailed("Claim outside worker capability")
            checkpoint()
            result = execute(job, checkpoint)
            checkpoint()
            if (not isinstance(result, dict) or result.get("provider") != provider
                    or result.get("model") != job["model"]
                    or not isinstance(result.get("text"), str)):
                raise ExecutionFailed("Invalid executor result")
        except Cancelled:
            operation("fail", cancelled=True, retryable=False, error="TextJob cancelled")
            timing("cancelled")
            return "cancelled"
        except DeadlineExpired:
            operation("fail", retryable=False, error="TextJob deadline passed")
            timing("expired")
            return "expired"
        except ExecutionFailed:
            # Do not include prompts, tokens, raw responses or exception text.
            operation("fail", retryable=True, error="Local text generation failed")
            timing("failed_attempt")
            return "failed"
        except LeaseLost:
            raise
        except Exception as error:
            # The caller still quarantines the engine. Without this the job sat
            # on a lease nobody held, and its only trace was "lease expired".
            reason = str(error) if isinstance(error, UnsafeEngineState) else type(error).__name__
            try:
                operation("fail", retryable=True, error=f"Home engine problem: {reason}")
                timing("failed_attempt")
            except LeaseLost:
                pass
            raise
        receipt = deliver(result)
        if receipt.get("id") != job_id or receipt.get("status") != "DONE":
            raise LeaseLost("TextJob completion not confirmed")
        timing("durable_done")
        return "done"
