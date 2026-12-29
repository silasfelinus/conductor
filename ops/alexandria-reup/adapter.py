#!/usr/bin/python3
"""Fixed adapters for the two verified Alexandria DockerMan identities.

Install this same file under each exact adapter basename. Inspection is
read-only. Mutation requires an enrolled exact-image integration; the stock
Unraid updater intentionally does not satisfy that contract.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from dispatch import DIGEST, ROOT, SHA, checked_file

TEMPLATES = Path("/boot/config/plugins/dockerMan/templates-user")
SITES = {
    "kind-robots-adapter": ("KindRobots", "my-kindrobots.xml", "kind_robots",
                            "kind-robots-exact-image"),
    "rainbow-butterflies-adapter": ("rainbowbutterflies", "my-rainbowbutterflies.xml",
                                    "rainbowbutterflies", "rainbow-butterflies-exact-image"),
}
IMAGE_ID = re.compile(r"sha256:[a-f0-9]{64}")


def read_docker(args):
    output = subprocess.check_output(["docker", *args], stdin=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL, timeout=12)
    if len(output) > 16384:
        raise ValueError("too much metadata")
    return output.decode().strip()


def pinned_prefix(repo):
    return "ghcr.io/silasfelinus/" + repo + "@"


def image(image_ref, repo):
    revision = read_docker(["image", "inspect", "--format",
                            '{{index .Config.Labels "org.opencontainers.image.revision"}}', image_ref])
    digests = json.loads(read_docker(["image", "inspect", "--format", "{{json .RepoDigests}}", image_ref]))
    prefix = pinned_prefix(repo)
    digest = next((d for d in digests if d.startswith(prefix) and DIGEST.fullmatch(d[len(prefix):])), None)
    image_id = read_docker(["image", "inspect", "--format", "{{.Id}}", image_ref])
    if not SHA.fullmatch(revision) or digest is None or not IMAGE_ID.fullmatch(image_id):
        raise ValueError("unverified immutable checkpoint")
    return {"image": digest, "commit": revision}, image_id


def inspect(container, template, repo):
    if not (TEMPLATES / template).is_file():
        raise ValueError("saved template missing")
    # Never read XML, environment variables, credentials or generic inspect JSON.
    literal = '{{.Name}} {{if index .NetworkSettings.Networks "cafepurr"}}cafepurr{{end}} {{.Image}}'
    fields = read_docker(["container", "inspect", "--format", literal, container]).split()
    if len(fields) != 3 or fields[:2] != ["/" + container, "cafepurr"] or not IMAGE_ID.fullmatch(fields[2]):
        raise ValueError("unexpected container/network")
    checkpoint, exact = image(fields[2], repo)
    if exact != fields[2]:
        raise ValueError("container image changed")
    return checkpoint


def adapter(name, argv):
    if name not in SITES:
        return 2
    container, template, repo, integration = SITES[name]
    try:
        if argv == ["inspect"]:
            print(json.dumps(inspect(container, template, repo), separators=(",", ":")))
            return 0
        if argv == ["preflight"]:
            checked_file(ROOT / integration, executable=True)
            inspect(container, template, repo)
            return 0
        if len(argv) != 3 or argv[0] not in {"apply", "rollback"}:
            return 2
        action, exact, commit = argv
        prefix = pinned_prefix(repo)
        if not exact.startswith(prefix) or not DIGEST.fullmatch(exact[len(prefix):]) or not SHA.fullmatch(commit):
            return 2
        hook = checked_file(ROOT / integration, executable=True)
        inspect(container, template, repo)
        verified, _ = image(exact, repo)
        if verified != {"image": exact, "commit": commit}:
            return 2
        # Each local name is fixed and separately owner-enrolled. No shell,
        # template edits, generic update_container, or supplied service name.
        subprocess.run([str(hook), action, exact, commit], stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return 0
    except Exception:
        return 2


if __name__ == "__main__":
    sys.exit(adapter(Path(sys.argv[0]).name, sys.argv[1:]))
