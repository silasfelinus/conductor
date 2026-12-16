"""Authenticated transport for the existing leased mesh candidate runner."""
import json
import urllib.error
import urllib.request
from urllib.parse import urlsplit

from relay_mesh_executor import MAX_REFERENCE_BYTES, mesh_payload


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

    def _post(self, job, operation, limit):
        mesh_payload(job)
        if job.get("claimedBy") != self.agent_id:
            raise ValueError("Mesh claim belongs to another relay")
        body = json.dumps({"agentId": self.agent_id, "attempt": job["attempts"]}).encode()
        req = urllib.request.Request(
            f"{self.base_url}/api/art/queue/{job['id']}/{operation}",
            data=body, method="POST", headers={"Content-Type": "application/json",
                                               "Authorization": f"Bearer {self.token}"},
        )
        try:
            with self.opener.open(req, timeout=60) as response:
                if response.status != 200:
                    raise ValueError("Mesh API rejected request")
                raw = response.read(limit + 1)
                if not 0 < len(raw) <= limit:
                    raise ValueError("Mesh API response outside bounds")
                return raw, response.headers.get_content_type()
        except (OSError, urllib.error.URLError) as error:
            # Don't echo server bodies, URLs, tokens or private reference data.
            raise ValueError("Mesh API request failed") from error

    def renew(self, job):
        raw, mime = self._post(job, "mesh-lease", 64 * 1024)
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

    def fetch_reference(self, job):
        raw, mime = self._post(job, "mesh-reference", MAX_REFERENCE_BYTES)
        if mime not in {"image/png", "image/jpeg", "image/webp"}:
            raise ValueError("Unexpected mesh reference type")
        return raw
