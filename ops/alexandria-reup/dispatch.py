"""Fixed no-input Alexandria release bridge. Host adapters must be enrolled separately."""
import json
import os
import re
import signal
import socket
import stat
import subprocess
import sys
from pathlib import Path
from urllib.request import build_opener, HTTPRedirectHandler, Request

ROOT = Path("/etc/alexandria-reup")
APPS = {
    "kind-robots": ("kind_robots", "https://kindrobots.org/api/version"),
    "rainbow-butterflies": ("rainbowbutterflies", "https://rainbowbutterflies.org/api/health"),
}
SHA = re.compile(r"[a-f0-9]{40}")
DIGEST = re.compile(r"sha256:[a-f0-9]{64}")
LIMIT = 256 * 1024


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def get(url):
    with build_opener(NoRedirect()).open(Request(url, headers={"User-Agent": "alexandria-reup-v1"}), timeout=15) as reply:
        raw = reply.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError("oversize")
    return json.loads(raw)


def command(args, timeout):
    with subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, start_new_session=True,
                          env={"PATH": "/usr/sbin:/usr/bin:/sbin:/bin", "HOME": "/root"}) as child:
        try:
            out, _ = child.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            # Ensure an adapter's child process is not still applying when recovery begins.
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            child.communicate()
            raise
        if child.returncode:
            raise ValueError("local adapter command failed")
    if len(out) > LIMIT:
        raise ValueError("oversize")
    return out.decode().strip()


def checked_file(path, executable=False):
    st = path.lstat()
    if not stat.S_ISREG(st.st_mode) or st.st_uid != 0 or st.st_mode & 0o022:
        raise ValueError("unsafe enrollment")
    if executable and not st.st_mode & stat.S_IXUSR:
        raise ValueError("not executable")
    return path


def published(repo):
    api = f"https://api.github.com/repos/silasfelinus/{repo}"
    wanted = get(f"{api}/commits/main")["sha"]
    runs = get(api + "/actions/workflows/publish-container.yml/runs?branch=main&status=success&per_page=12")["workflow_runs"]
    latest = next((r.get("head_sha") for r in runs if r.get("head_branch") == "main"
                   and r.get("conclusion") == "success" and r.get("event") in {"push", "workflow_dispatch"}), None)
    if not isinstance(wanted, str) or not SHA.fullmatch(wanted) or latest != wanted:
        raise ValueError("main not published")
    return wanted


def image_ref(repo, sha):
    # Both publisher contracts add this full-length OCI revision; tag lengths are
    # application-owned and fixed. Never hand DockerMan a mutable latest reference.
    image = "ghcr.io/silasfelinus/" + repo
    length = {"kind_robots": 7, "rainbowbutterflies": 12}[repo]
    tag = image + ":sha-" + sha[:length]
    command(["docker", "pull", tag], 120)
    revision = command(["docker", "image", "inspect", "--format", '{{index .Config.Labels "org.opencontainers.image.revision"}}', tag], 12)
    if revision != sha:
        raise ValueError("revision mismatch")
    prefix = image + "@"
    ref = next((item for item in json.loads(command(["docker", "image", "inspect", "--format", "{{json .RepoDigests}}", tag], 12)) if item.startswith(prefix) and DIGEST.fullmatch(item[len(prefix):])), None)
    if not ref:
        raise ValueError("missing immutable digest")
    return ref


def healthy(site, url, sha):
    info = get(url)
    if site == "kind-robots":
        return (info.get("success") is True and info["data"]["commit"] == sha
                and get("https://kindrobots.org/api/health/database").get("success") is True)
    return info.get("ok") is True and info.get("service") == site and info.get("commit") == sha


def run_site(site, root):
    result = {"site": site, "status": "blocked"}
    repo, url = APPS[site]
    prefix = "ghcr.io/silasfelinus/" + repo + "@"
    try:
        adapter = checked_file(root / (site + "-adapter"), executable=True)
        command([str(adapter), "preflight"], 40)
        wanted = published(repo)
        result["commit"] = wanted
        before = json.loads(command([str(adapter), "inspect"], 15))
        previous, old_sha = before["image"], before["commit"]
        if not previous.startswith(prefix) or not DIGEST.fullmatch(previous[len(prefix):]) or not SHA.fullmatch(old_sha):
            raise ValueError("invalid saved rollback image")
        candidate = image_ref(repo, wanted)
        result["image"] = candidate
        if before == {"image": candidate, "commit": wanted} and healthy(site, url, wanted):
            return {**result, "status": "verified"}
        if published(repo) != wanted:
            return result
    except Exception:
        return result
    try:
        command([str(adapter), "apply", candidate, wanted], 180)
        after = json.loads(command([str(adapter), "inspect"], 15))
        if after != {"image": candidate, "commit": wanted} or not healthy(site, url, wanted):
            raise ValueError("new version not verified")
        return {**result, "status": "updated"}
    except Exception:
        try:
            command([str(adapter), "rollback", previous, old_sha], 120)
            restored = json.loads(command([str(adapter), "inspect"], 15))
            if restored == before and healthy(site, url, old_sha):
                return {**result, "status": "rolled-back"}
        except Exception:
            pass
        return {**result, "status": "recovery-unverified"}


def dispatch(root=ROOT):
    import fcntl
    if len(sys.argv) != 1 or os.environ.get("SSH_ORIGINAL_COMMAND"):
        return 2
    # Enrollment is written by an owner later; no host fingerprint or template guessed here.
    try:
        for directory in (root, root.parent):
            st = directory.lstat()
            if not stat.S_ISDIR(st.st_mode) or st.st_uid != 0 or st.st_mode & 0o022:
                return 2
        expected = checked_file(root / "hostname").read_text().strip()
        if not expected or expected != socket.gethostname():
            return 2
        with open("/run/lock/alexandria-reup-v1.lock", "a", encoding="utf-8") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            sites = [run_site(site, root) for site in APPS]
    except Exception:
        return 2
    print(json.dumps({"protocol": "alexandria-reup-v1", "sites": sites}, separators=(",", ":")))
    return 0 if all(site["status"] in {"verified", "updated"} for site in sites) else 1


if __name__ == "__main__":
    sys.exit(dispatch())
