"""Authenticated transport for the existing leased mesh candidate runner."""
import json
import re
import urllib.error
import urllib.request
from urllib.parse import urlsplit

from relay_mesh_executor import MAX_REFERENCE_BYTES, mesh_payload
from relay_mesh_validation import rejection_detail

REJECTIONS = {
    "import-failed", "nonfinite-geometry", "not-static", "empty-mesh", "degenerate-triangle",
    "over-budget", "missing-geometry", "simplify-failed", "surface-torn", "export-failed",
    "generation-failed",
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class MeshTransport:
    """Bind callbacks to one authenticated relay identity; never admit jobs."""

    def __init__(self, base_url, token, agent_id, *, opener=None):
        url = urlsplit(base_url)
        if (url.scheme != "https" or not url.hostname or url.username is not None
                or url.password is not None or url.path not in ("", "/")
                or url.query or url.fragment):
            raise ValueError("Expected HTTPS API origin")
        if not isinstance(token, str) or not token.strip() or any(c in token for c in "\r\n"):
            raise ValueError("Missing or invalid relay authentication")
        if not isinstance(agent_id, str) or not agent_id.strip() or len(agent_id) > 255:
            raise ValueError("Invalid relay identity")
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.agent_id = agent_id
        self.opener = opener if opener is not None else urllib.request.build_opener(NoRedirect())

    def _post(self, job, operation, limit, *, delivery_digest=None, stage=None, reason=None,
              detail=None, timeout=60):
        if delivery_digest is not None and operation == "mesh-complete":
            mesh_payload({**job, "status": "RUNNING"})
            if job.get("status") not in {"RUNNING", "DONE"}:
                raise ValueError("Expected running or completed mesh attempt")
        else:
            mesh_payload(job)
        if job.get("claimedBy") != self.agent_id:
            raise ValueError("Mesh claim belongs to another relay")
        packet = {"agentId": self.agent_id, "attempt": job["attempts"]}
        if delivery_digest is not None:
            packet["deliveryReceiptSha256"] = delivery_digest
        if stage is not None:
            if operation != "mesh-lease" or stage not in {
                    "reference", "generating", "staging", "validating", "delivering",
                    "acknowledging", "retrying", "blocked"}:
                raise ValueError("Invalid mesh progress stage")
            packet["stage"] = stage
        if reason is not None:
            if operation != "mesh-fail" or reason not in REJECTIONS:
                raise ValueError("Invalid mesh rejection reason")
            packet["reason"] = reason
        if detail is not None:
            if reason is None or rejection_detail(detail) != detail:
                raise ValueError("Invalid mesh rejection detail")
            packet["detail"] = detail
        body = json.dumps(packet).encode()
        req = urllib.request.Request(
            f"{self.base_url}/api/art/queue/{job['id']}/{operation}",
            data=body, method="POST", headers={"Content-Type": "application/json",
                                               "Authorization": f"Bearer {self.token}"},
        )
        try:
            with self.opener.open(req, timeout=timeout) as response:
                if response.status != 200:
                    raise ValueError("Mesh API rejected request")
                raw = response.read(limit + 1)
                if not 0 < len(raw) <= limit:
                    raise ValueError("Mesh API response outside bounds")
                return raw, response.headers.get_content_type()
        except (OSError, urllib.error.URLError) as error:
            # Don't echo server bodies, URLs, tokens or private reference data.
            raise ValueError("Mesh API request failed") from error

    def load_job(self, job_id, *, allow_done=False):
        """Read one reserved job; never call the queue claim endpoint."""
        if type(job_id) is not int or not 0 < job_id <= 2**53 - 1:
            raise ValueError("Invalid mesh job ID")
        req = urllib.request.Request(
            f"{self.base_url}/api/art/queue/{job_id}", method="GET",
            headers={"Authorization": f"Bearer {self.token}"},
        )
        try:
            with self.opener.open(req, timeout=60) as response:
                if response.status != 200 or response.headers.get_content_type() != "application/json":
                    raise ValueError("Mesh job read rejected")
                raw = response.read(64 * 1024 + 1)
                if not 0 < len(raw) <= 64 * 1024:
                    raise ValueError("Mesh job read outside bounds")
        except (OSError, urllib.error.URLError) as error:
            raise ValueError("Mesh job read failed") from error
        result = json.loads(raw)
        data = result.get("data") if isinstance(result, dict) else None
        job = data.get("job") if isinstance(data, dict) else None
        if (not isinstance(job, dict) or result.get("success") is not True
                or type(job.get("id")) is not int or job["id"] != job_id
                or job.get("claimedBy") != self.agent_id):
            raise ValueError("Mesh job read does not match reservation")
        if allow_done and job.get("status") == "DONE":
            mesh_payload({**job, "status": "RUNNING"})
        else:
            mesh_payload(job)
        return job

    def renew(self, job, *, stage=None):
        raw, mime = self._post(job, "mesh-lease", 64 * 1024, stage=stage,
                               timeout=8 if stage is not None else 60)
        if mime != "application/json":
            raise ValueError("Invalid mesh lease response type")
        result = json.loads(raw)
        data = result.get("data") if isinstance(result, dict) else None
        if (not isinstance(data, dict) or result.get("success") is not True
                or type(data.get("jobId")) is not int or data["jobId"] != job["id"]
                or type(data.get("attempt")) is not int or data["attempt"] != job["attempts"]
                or not isinstance(data.get("claimedAt"), str) or not data["claimedAt"]):
            raise ValueError("Mesh lease receipt does not match attempt")
        return True

    def report_stage(self, job, stage):
        """Best-effort reporting uses the same attempt-bound authenticated lease."""
        return self.renew(job, stage=stage)

    def fetch_reference(self, job):
        raw, mime = self._post(job, "mesh-reference", MAX_REFERENCE_BYTES)
        if mime not in {"image/png", "image/jpeg", "image/webp"}:
            raise ValueError("Unexpected mesh reference type")
        return raw


    def complete(self, job, delivery_digest):
        """Only an exact terminal server receipt permits local release."""
        if not isinstance(delivery_digest, str) or not re.fullmatch(
                r"[0-9a-f]{64}", delivery_digest):
            raise ValueError("Invalid mesh delivery digest")
        raw, mime = self._post(job, "mesh-complete", 64 * 1024,
                               delivery_digest=delivery_digest)
        if mime != "application/json":
            raise ValueError("Invalid mesh completion response type")
        result = json.loads(raw)
        data = result.get("data") if isinstance(result, dict) else None
        if (not isinstance(data, dict) or result.get("success") is not True
                or type(data.get("jobId")) is not int or data["jobId"] != job["id"]
                or type(data.get("attempt")) is not int or data["attempt"] != job["attempts"]
                or data.get("status") != "DONE"
                or data.get("deliveryReceiptSha256") != delivery_digest
                or data.get("catalogApproved") is not False):
            raise ValueError("Mesh completion receipt does not match attempt")
        return True

    def fail(self, job, reason, detail=None):
        """Record a validator rejection; only the exact receipt permits release."""
        try:
            raw, mime = self._post(job, "mesh-fail", 64 * 1024, reason=reason, detail=detail)
        except ValueError as error:
            # A server that predates the counts answers 400 to them. The
            # refusal still has to land so the GPU goes back to the queue.
            cause = error.__cause__
            if (detail is None or not isinstance(cause, urllib.error.HTTPError)
                    or cause.code != 400):
                raise
            raw, mime = self._post(job, "mesh-fail", 64 * 1024, reason=reason)
        if mime != "application/json":
            raise ValueError("Invalid mesh failure response type")
        result = json.loads(raw)
        data = result.get("data") if isinstance(result, dict) else None
        if (not isinstance(data, dict) or result.get("success") is not True
                or type(data.get("jobId")) is not int or data["jobId"] != job["id"]
                or type(data.get("attempt")) is not int or data["attempt"] != job["attempts"]
                or data.get("status") != "FAILED" or data.get("reason") != reason):
            raise ValueError("Mesh failure receipt does not match attempt")
        return True

    def released(self, job_id, attempt):
        """True only when the server holds a terminal failure for this attempt.

        Covers a failure this relay recorded before a crash and an attempt an
        admin released. A row another relay still claims is never ours to drop.
        """
        if (type(job_id) is not int or not 0 < job_id <= 2**53 - 1
                or type(attempt) is not int or attempt < 1):
            raise ValueError("Invalid mesh attempt identity")
        req = urllib.request.Request(
            f"{self.base_url}/api/art/queue/{job_id}", method="GET",
            headers={"Authorization": f"Bearer {self.token}"},
        )
        try:
            with self.opener.open(req, timeout=20) as response:
                if response.status != 200 or response.headers.get_content_type() != "application/json":
                    raise ValueError("Mesh job read rejected")
                raw = response.read(64 * 1024 + 1)
                if not 0 < len(raw) <= 64 * 1024:
                    raise ValueError("Mesh job read outside bounds")
        except (OSError, urllib.error.URLError) as error:
            raise ValueError("Mesh job read failed") from error
        result = json.loads(raw)
        data = result.get("data") if isinstance(result, dict) else None
        job = data.get("job") if isinstance(data, dict) else None
        if (not isinstance(job, dict) or result.get("success") is not True
                or type(job.get("id")) is not int or job["id"] != job_id):
            raise ValueError("Mesh job read does not match reservation")
        payload = job.get("payload")
        return (job.get("status") in {"FAILED", "CANCELLED"}
                and type(job.get("attempts")) is int and job["attempts"] == attempt
                and job.get("claimedBy") in (None, self.agent_id)
                and isinstance(payload, dict) and payload.get("media") == "mesh-3d")
