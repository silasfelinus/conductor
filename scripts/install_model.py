#!/usr/bin/env python3
"""Install a finished 3D model (GLB) in Holodeck's 3D assets, from any machine.

    python scripts/install_model.py record "Midnight Cat.glb"
    python scripts/install_model.py send "Midnight Cat.glb"

`record` checks the file and writes its hash and size under
ops/home-server/model-installs/. Commit that one small file and get it onto
main: that is the permission to install. The model itself never goes in Git.
`send` hands the model to Kind Robots over HTTPS and waits until the downloader
on Ferngrotto has saved it. Needs no token. Explained in
ops/home-server/MODEL-INSTALLS.md.
"""
import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ops" / "home-server"))

import relay_model_install as lane  # noqa: E402

RECORDS = ROOT / "ops" / "home-server" / "model-installs"
SITE = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")


def ask(method, url, data=None, headers=None):
    request = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            return response.status, json.loads(response.read() or b"null")
    except urllib.error.HTTPError as error:
        try:
            return error.code, json.loads(error.read() or b"null")
        except ValueError:
            return error.code, None
    except (OSError, ValueError) as error:
        return 0, {"message": f"no usable answer ({type(error).__name__})"}


def record(data, folder=RECORDS):
    facts = lane.inspect_glb(data)
    path = folder / f"{facts['sha256']}.json"
    folder.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"sha256": facts["sha256"], "bytes": facts["bytes"]}) + "\n", encoding="utf-8")
    return path, facts


def send(data, name, site=SITE, wait=600, pause=10, say=print, request=ask):
    """True once the model is in 3D assets. GitHub can take five minutes to show
    a record that has just reached main, so a missing one is asked for again."""
    sha = hashlib.sha256(data).hexdigest()
    url = f"{site}/api/model-installs/{sha}"
    headers = {"Content-Type": "model/gltf-binary", "X-Model-Name": quote(name)}
    until, said = time.monotonic() + wait, None
    while True:
        code, answer = request("GET", url)
        state = ((answer or {}).get("data") or {}) if code == 200 else {}
        if state.get("status") == "installed":
            say(f"{name} is in 3D assets.")
            return True
        if state.get("status") == "waiting":
            news = f"{name} is at Kind Robots, waiting for Ferngrotto."
        elif state.get("status") == "refused" and said:
            say(f"Ferngrotto refused {name}: {state.get('reason', 'no reason given')}.")
            return False
        else:
            code, answer = request("PUT", url, data, headers)
            if code == 200:
                news = f"{name} is at Kind Robots, waiting for Ferngrotto."
            else:
                news = f"Not taken yet (HTTP {code}): {(answer or {}).get('message', 'no reason given')}"
                if code in (400, 411, 413):
                    say(news)
                    return False
        if news != said:
            say(news)
            said = news
        if time.monotonic() >= until:
            say("Stopped waiting. Run send again later; nothing is installed twice.")
            return False
        time.sleep(pause)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=("record", "send"))
    parser.add_argument("file", type=Path)
    parser.add_argument("--name", help="the name it should have in 3D assets (default: its own)")
    parser.add_argument("--wait", type=int, default=600, help="seconds to wait for Ferngrotto (default 600)")
    options = parser.parse_args(argv)
    try:
        name = lane.file_name(options.name or options.file.name)
        data = options.file.read_bytes()
        path, facts = record(data) if options.step == "record" else (None, lane.inspect_glb(data))
    except (OSError, lane.Refused) as error:
        print(f"{options.file.name} can't be installed: {error}.", file=sys.stderr)
        return 1
    print(f"{name}: {facts['bytes']} bytes, {facts['joints']} joints, {facts['moves']} moves.")
    if path:
        print(f"Wrote {path.relative_to(ROOT)}. Get it onto main, then run send.")
        return 0
    return 0 if send(data, name, wait=options.wait) else 1


if __name__ == "__main__":
    sys.exit(main())
