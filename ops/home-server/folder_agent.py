#!/usr/bin/env python3
"""Serendipity's hands on Ferngrotto's files and Alexandria's (serendipity/t-067).

She may read every drive in this computer and three shares on Alexandria. She
may change files or run programs only inside a folder that Silas gave her full
access to on Kind Robots. This computer decides that itself: it asks the site
for his newest choices, and checks them before a search, before each file,
before a change and once more before anything is sent back.

    python folder_agent.py setup      first run, or again after a change here
    python folder_agent.py status     what she can reach, and how far the map is
    python folder_agent.py            the reader itself, run by PM2
    python folder_agent.py index      the map of the drives, started by the reader
"""

import argparse
import hashlib
import json
import math
import os
import queue
import re
import secrets
import shutil
import socket
import sqlite3
import stat
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import files_change as fc  # noqa: E402
import files_index as fx  # noqa: E402

PM2_NAME = "kr-folders"
HOST_NAME = "Ferngrotto"
BASE_URL = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")

# Alexandria's shares, by the names Silas gave, and the ways to it from here:
# its name, its Tailscale address, and its address on the home network.
SHARES = (("pc", "Alexandria pc"), ("appdata", "Alexandria appdata"), ("personal", "Alexandria personal"))
SHARE_HOSTS = ("alexandria", "100.89.251.10", "192.168.7.172")

POLL_WAIT_S = 20
POLICY_FRESH_S = 60
SEARCH_S = 14
MAX_FULL = 60
MAX_OPENED = 20
MAX_MATCHES = 5
MAX_REPLY_CHARS = 9_000
MAX_READ_CHARS = 24_000
WINDOW_CHARS = 900
RECHECKED = 60
LIVE_FILES = 60_000
DRIVES_AGAIN_S = 2 * 3600
SHARES_AGAIN_S = 24 * 3600

PRIVATE_TEXT = (
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|\Z)", re.S),
    re.compile(r"\b(?:sk|pk|rk|ghp|gho|ghs|ghu|github_pat|glpat|xox[abpr]|hf|AKIA|AIza)[-_A-Za-z0-9]{16,}"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]*"),
    re.compile(r"(?<=://)[^\s/:@]+:[^\s/@]+(?=@)"),
    re.compile(
        r"(?i)(?<![a-z])pass(?:word|wd|phrase|code)s?[\"']?[ \t]*[:=][ \t]*[\"']?"
        r"(?!(?:string|number|boolean|null|undefined|true|false)\b)[^\s\"',;<]{4,}"
    ),
    re.compile(r"(?i)<(\w*(?:password|passwd|apikey|api_key|token|secret)\w*)>[^<]{4,}(?=</)"),
    re.compile(
        r"(?i)(?:secret|token|key)[\"']?[ \t]*[:=][ \t]*[\"']?(?=[^\s\"',;]*\d)[^\s\"',;]{12,}"
    ),
)
OPAQUE = re.compile(r"[A-Za-z0-9_-]{1,40}")
OPENED = re.compile(r"open-\d{1,9}")
PERSONA = re.compile(r"[a-z]{1,12}:[a-z0-9-]{1,24}")


class Stopped(Exception):
    """The choice, the policy or the time ran out while looking."""


def log(message):
    print(f"{datetime.now().astimezone():%Y-%m-%dT%H:%M:%S%z} folders {message}", flush=True)


def without_private(text):
    for pattern in PRIVATE_TEXT:
        text = pattern.sub("[left out]", text)
    return text


# ---------------------------------------------------------------- places


def home_file(name):
    configured = os.environ.get("KR_FOLDERS_HOME", "").strip()
    if not configured:
        local = os.environ.get("LOCALAPPDATA", "").strip()
        configured = str((Path(local) if local else Path.home() / ".local" / "share") / "KindRobots")
    return Path(configured) / name


def host_key():
    """An id for this computer that says nothing about it."""
    path = home_file("serendipity-folders.json")
    try:
        found = json.loads(path.read_text(encoding="utf-8")).get("host")
        if isinstance(found, str) and OPAQUE.fullmatch(found):
            return found
    except (OSError, ValueError, AttributeError):
        pass
    found = "h_" + secrets.token_hex(8)
    save_json(path, {"host": found})
    return found


def save_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    draft = path.with_suffix(".new")
    draft.write_text(json.dumps(value), encoding="utf-8")
    os.replace(draft, path)


def _drives():
    import ctypes

    kernel = ctypes.windll.kernel32
    letters = kernel.GetLogicalDrives()
    for index in range(26):
        root = f"{chr(65 + index)}:\\"
        if letters >> index & 1 and kernel.GetDriveTypeW(ctypes.c_wchar_p(root)) == 3:
            yield root


def list_places():
    """Every place she may read, as {id, name, label, root, change}. `change` is
    what full access there could allow: 'full', 'write', or None on the drive
    Windows itself runs from."""
    configured = os.environ.get("KR_FOLDERS_PLACES", "").strip()
    if configured:  # made-up places, for the tests
        return json.loads(configured)
    places = []
    if os.name == "nt":
        system = os.environ.get("SystemDrive", "C:")[:2].upper()
        for root in _drives():
            letter = root[0]
            places.append({"id": f"drive-{letter.lower()}", "name": f"{letter} drive", "label": f"{letter}:",
                           "root": root, "change": None if root[:2].upper() == system else "full"})
        letters = _mapped()
        for share, name in SHARES:
            places.append({"alias": letters.get(share),
                           "id": f"share-{share}", "name": name, "label": f"Alexandria\\{share}",
                           "root": share_root(share), "change": "write"})
    return places


def away(place):
    return place["root"].startswith("\\\\") and not any(map(_answers, SHARE_HOSTS))


def slow(place):
    """Alexandria is looked at less often, so that its disks can sleep."""
    return place["id"].startswith("share-") or place["root"].startswith("\\\\")


def opened_places(places, opened):
    """The single folders he opened in a drive or share that is closed as a
    whole, each as a place of its own, and why any of them can't be."""
    by_id = {place["id"]: place for place in places}
    found, refused = [], {}
    for key, spot in opened.items():
        around = by_id.get(spot["place"])
        if not around or away(around):
            refused[key] = "This computer can't reach it right now."
            continue
        try:
            root = fc.real_target(around["root"], spot["path"])
        except fc.No as no:
            refused[key] = str(no)
            continue
        if fx.scan(root) is None:
            refused[key] = "That folder isn't there."
            continue
        found.append({
            "id": key, "name": f"{spot['path'].rsplit('/', 1)[-1]} in {around['name']}",
            "label": around["label"] + "\\" + spot["path"].replace("/", "\\"),
            "root": root, "change": around["change"], "opened": True,
        })
    return found, refused


def _mapped():
    """The drive letter each Alexandria share goes by here. This program may not
    see his mapped drives, and Z: is the one the rest of this folder counts on."""
    import ctypes

    found, kernel = {"pc": "Z"}, ctypes.windll.kernel32
    for index in range(26):
        letter = chr(65 + index)
        if kernel.GetDriveTypeW(ctypes.c_wchar_p(f"{letter}:\\")) != 4:
            continue
        target, size = ctypes.create_unicode_buffer(1024), ctypes.c_ulong(1024)
        if ctypes.windll.mpr.WNetGetConnectionW(ctypes.c_wchar_p(f"{letter}:"), target, ctypes.byref(size)) == 0:
            host, _, share = target.value.strip("\\").lower().partition("\\")
            if host in SHARE_HOSTS and share in dict(SHARES):
                found[share] = letter
    return found


_share_hosts = {}


_answered = {}


def _answers(host):
    """Whether file sharing answers there at all. Windows itself would wait
    most of a minute for an address that doesn't."""
    known = _answered.get(host)
    if not known or time.monotonic() - known[1] > 60:
        try:
            socket.create_connection((host, 445), timeout=3).close()
            found = True
        except OSError:
            found = False
        known = _answered[host] = (found, time.monotonic())
    return known[0]


def share_root(share):
    known = _share_hosts.get(share)
    if known and time.monotonic() - known[1] < 600:
        return known[0]
    for host in SHARE_HOSTS:
        if not _answers(host):
            continue
        root = f"\\\\{host}\\{share}"
        if fx.scan(root) is not None:
            _share_hosts[share] = (root, time.monotonic())
            return root
    return known[0] if known else f"\\\\{SHARE_HOSTS[0]}\\{share}"


def known_folder(name):
    """Downloads, Desktop and so on, where Windows really keeps them."""
    names = {"downloads": "{374DE290-123F-4565-9164-39C4925E467B}", "download": "{374DE290-123F-4565-9164-39C4925E467B}",
             "desktop": "Desktop", "documents": "Personal", "my documents": "Personal", "pictures": "My Pictures",
             "videos": "My Video", "music": "My Music"}
    if os.name != "nt" or name not in names:
        return None
    import winreg

    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders") as key:
            return os.path.expandvars(str(winreg.QueryValueEx(key, names[name])[0]))
    except OSError:
        return str(Path.home() / name.title())


def place_of(path, places):
    """A full path as (place, the rest with forward slashes), or None. A single
    folder he opened comes before the drive or share around it."""
    for place in sorted(places, key=lambda place: -len(place["root"])):
        if fc.inside(path, place["root"]):
            rest = os.path.normpath(path)[len(os.path.normpath(place["root"])):].strip("\\/")
            return place, rest.replace("\\", "/")
    return None


# ---------------------------------------------------------------- reading


def _opened_path(descriptor):
    """Where an open file really is, asked of the system and not of its name."""
    if os.name != "nt":
        return os.readlink(f"/proc/self/fd/{descriptor}")
    import ctypes
    import msvcrt
    from ctypes import wintypes

    ask = ctypes.WinDLL("kernel32", use_last_error=True).GetFinalPathNameByHandleW
    ask.argtypes = [wintypes.HANDLE, wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD]
    ask.restype = wintypes.DWORD
    buffer = ctypes.create_unicode_buffer(32768)
    length = ask(msvcrt.get_osfhandle(descriptor), buffer, len(buffer), 0)
    if not 0 < length < len(buffer):
        raise OSError("the file's real place is unknown")
    path = buffer.value
    if path.startswith("\\\\?\\UNC\\"):
        return "\\\\" + path[8:]
    return path[4:] if path.startswith("\\\\?\\") else path


def _same_share(path, root):
    """The same share can answer by its name or by its address."""
    if not (path.startswith("\\\\") and root.startswith("\\\\")):
        return False
    a, b = (value.strip("\\").split("\\") for value in (path, root))
    return {a[0].lower(), b[0].lower()} <= set(SHARE_HOSTS) and [x.lower() for x in a[1:len(b)]] == [
        x.lower() for x in b[1:]]


def read_file(root, relative, pages=fx.MAX_PDF_PAGES):
    """A file's words, or None when it has none or isn't really in this place."""
    if fx.private(relative) or fx.left_out(fx.join(root, relative)) or "\0" in relative or any(part in ("", ".", "..") for part in relative.split("/")):
        return None
    kind = fx.file_type(relative)
    limit = fx.MAX_DOC_BYTES if kind in fx.DOC_TYPES else fx.MAX_TEXT_BYTES
    path = fx.io_path(fx.join(root, relative))
    try:
        info = os.lstat(path)
        if fx.links_elsewhere(info) or fx.not_here(info) or not stat.S_ISREG(info.st_mode) or info.st_size > limit:
            return None
        flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        descriptor = os.open(path, flags)
    except (OSError, ValueError):
        return None
    try:
        real = _opened_path(descriptor)
        if fx.left_out(real):
            return None
        if not fc.inside(real, os.path.realpath(root)) and not fc.inside(real, root) and not _same_share(real, root):
            return None
        with os.fdopen(descriptor, "rb", closefd=False) as handle:
            raw = handle.read(limit + 1)
    except OSError:
        return None
    finally:
        os.close(descriptor)
    if len(raw) > limit:
        return None
    return fx.document_text(kind, raw, pages) if kind in fx.DOC_TYPES else fx.decode(raw)


def stem(word):
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3]
    if len(word) > 4 and re.search(r"(?:x|ch|sh|ss)es$", word):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def _counts(text, stems):
    lower = text.lower()
    found = []
    for word in stems:
        if word not in lower:
            found.append(0)
            continue
        found.append(min(50, len(re.findall(rf"(?<![^\W_]){re.escape(word)}", lower))))
    return found


def _windows(text):
    """The text in pieces of about a paragraph or two, each with its heading."""
    pieces, lines, size, heading, start = [], [], 0, "", ""
    for line in text.splitlines():
        if re.match(r"#{1,4} \S", line):
            if size > WINDOW_CHARS // 3:
                pieces.append((start, "\n".join(lines)))
                lines, size = [], 0
            heading = line.strip()
        if not lines:
            start = heading
        for part in ([line[i:i + WINDOW_CHARS] for i in range(0, len(line), WINDOW_CHARS)] or [""]):
            lines.append(part)
            size += len(part) + 1
            if size >= WINDOW_CHARS:
                pieces.append((start, "\n".join(lines)))
                lines, size, start = [], 0, heading
    if size:
        pieces.append((start, "\n".join(lines)))
    return [(title, piece.strip()) for title, piece in pieces if piece.strip()]


def excerpt(text, stems, weights, budget):
    pieces = _windows(text)
    if not pieces:
        return ""
    chosen = list(range(len(pieces)))
    if stems:
        scored = []
        for index, (title, piece) in enumerate(pieces):
            counts = _counts(f"{title}\n{piece}", stems)
            score = sum(weight * (count / (count + 1)) for count, weight in zip(counts, weights)) * (
                1 + sum(1 for count in counts if count)
            )
            scored.append((-score, index))
        scored.sort()
        chosen = [index for score, index in scored if score < 0] or chosen
    kept, used = [], 0
    for index in chosen:
        title, piece = pieces[index]
        block = piece if not title or piece.startswith(title) else f"{title}\n{piece}"
        if used and used + len(block) > budget:
            break
        kept.append((index, block[:budget]))
        used += len(block)
    return "\n…\n".join(block for _, block in sorted(kept))


def look(file_map, places, request, check):
    """Find what a question is about. `check` raises Stopped as soon as the
    person's choice or the time says so. The map only proposes files: each one
    is read again, now, before anything is said about it."""
    by_id = {place["id"]: place for place in places}
    stems = [stem(word) for word in request["words"]]
    names = request["files"]
    within, missing = [], []
    for spot in request["within"]:
        # In the drive's own spelling, since the map knows capitals.
        real = place_of(os.path.realpath(fx.join(by_id[spot["place"]]["root"], spot["path"])), places)
        within.append((spot["place"], real[1] if real and real[0]["id"] == spot["place"] else spot["path"]))
    for name in request["folders"]:
        home = known_folder(name.lower())
        spot = place_of(home, places) if home else None
        found = [(spot[0]["id"], spot[1])] if spot else file_map.folders_called(name, list(by_id))
        within += found
        if not found:
            missing.append(name)
    result = {"matches": [], "entries": [], "where": [], "missing": missing, "complete": True, "kept": False}
    if any(fx.left_out(name) for name in names + request["folders"]) or any(
            fx.left_out(fx.join(by_id[place]["root"], path)) for place, path in within):
        return {**result, "missing": [], "kept": True}
    if missing and not within:
        return result
    result["where"] = [{"place": place, "path": path} for place, path in within[:4]]

    # A spot that names a file is that file.
    direct = {}
    for place, relative in list(within):
        if not relative:  # the top of a drive or a share is always a folder
            continue
        path = fx.io_path(fx.join(by_id[place]["root"], relative))
        try:
            info = os.lstat(path)
        except OSError:
            if request["within"]:
                missing.append(relative.rsplit("/", 1)[-1])
                within.remove((place, relative))
            continue
        if stat.S_ISREG(info.st_mode):
            direct[(place, relative)] = (info.st_size, int(info.st_mtime))
            within.remove((place, relative))
    if missing and not within and not direct:
        return result

    if not direct and (request["list"] or not (stems or names)):
        for place, relative in within[:3]:
            check()
            listing = fx.scan(fx.join(by_id[place]["root"], relative))
            if listing is None:
                result["complete"] = False
                continue
            folders, files = listing
            entries = [{"place": place, "name": name[:120], "folder": True} for name in sorted(folders, key=str.lower)]
            entries += [{"place": place, "name": row[0][:120], "folder": False}
                        for row in sorted(files, key=lambda row: -row[2])]
            result["entries"] += entries[: 60 // min(3, len(within))]
            result["folders"] = result.get("folders", 0) + len(folders)
            result["files"] = result.get("files", 0) + len(files)
        return result

    picked = dict(direct)
    if not direct:
        found, finished = file_map.pick(stems, names, list(by_id), within)
        picked.update(found)
        # The folders with full access change most, so they are looked at as they are now.
        for place, relative in request.get("fresh", []):
            if within and not any(place == spot and (not path or relative == path or relative.startswith(path + "/")
                                                     or path.startswith(relative + "/")) for spot, path in within):
                continue
            finished = fresh_names(by_id[place], relative, stems, names, picked, check) and finished
        result["complete"] = finished and all(file_map.progress(place)["done"] for place in by_id)

    rows = []
    for (place, relative), (size, changed) in picked.items():
        if fx.left_out(fx.join(by_id[place]["root"], relative)):
            continue
        spoken = fx.bare(fx.spelled(relative))
        base = relative.rsplit("/", 1)[-1].lower()
        hits = [1 if re.search(rf"(?<!\w){re.escape(word)}", spoken) else 0 for word in stems]
        in_name = [1 if re.search(rf"(?<!\w){re.escape(word)}", fx.bare(fx.spelled(base))) else 0 for word in stems]
        rows.append({
            "place": place, "file": relative, "size": size, "changed": changed, "hits": hits, "named": in_name,
            "asked": (place, relative) in direct or any(
                base == name.lower() or fx.bare(base.rsplit(".", 1)[0]) == fx.bare(name.rsplit(".", 1)[0])
                for name in names),
            "counts": [0] * len(stems), "readable": fx.readable(relative, size), "sure": False,
        })
    quiet = lambda row: bool(fx.QUIET.search(row["file"])) and not within
    first = lambda row: (not row["asked"], quiet(row), -sum(row["hits"]), -sum(row["named"]),
                         fx.file_type(row["file"]) not in fx.PROSE_TYPES, -row["changed"])
    rows.sort(key=first)
    total = len(rows) or 1

    def reread(row):
        check()
        row["sure"] = True
        if row["readable"]:
            row["text"] = read_file(by_id[row["place"]]["root"], row["file"], pages=30)
            if row["text"] is not None:
                row["counts"] = _counts(row["text"], stems)

    # The map gave the likely ones in two ways, by name and by words. Read both kinds.
    order, seen = [], set()
    place_in = {(row["place"], row["file"]): row for row in rows}
    by_words = [key for key in picked if key in place_in]
    for pair in zip(rows, (place_in[key] for key in by_words)):
        for row in pair:
            if id(row) not in seen:
                seen.add(id(row))
                order.append(row)
    try:
        for row in order[:RECHECKED]:
            reread(row)
    except Stopped as stopped:
        if str(stopped) == "choice":
            raise
        result["complete"] = False
    rows = [row for row in rows if row["sure"]]
    weights = []
    for index in range(len(stems)):
        holding = sum(1 for row in rows if row["counts"][index] or row["hits"][index])
        weights.append(math.log(1 + total / (1 + holding)) + 0.1)

    def score(row):
        # A word counts for less in a long file, which mentions everything once.
        slack = 0.8 + 0.8 * min(row["size"] / 20_000, 8)
        value = sum(
            weight * (tally / (tally + slack) + 0.6 * hit + 0.8 * named)
            for weight, tally, hit, named in zip(weights, row["counts"], row["hits"], row["named"])
        )
        covered = sum(1 for tally, hit in zip(row["counts"], row["hits"]) if tally or hit)
        value *= (covered / len(stems)) ** 1.5 if stems else 1
        if fx.file_type(row["file"]) in fx.PROSE_TYPES:
            value *= 1.3
        if quiet(row):
            value *= 0.35
        return value + (100 if row["asked"] else 0)

    ranked = sorted(((score(row), row) for row in rows), key=lambda pair: (-pair[0], -pair[1]["changed"]))
    best = ranked[0][0] if ranked else 0
    # A file with only the commonest word of several is not about the question.
    keep = [row for value, row in ranked if value > 0 and value >= best * 0.35][:MAX_MATCHES]
    named = [row for row in keep if row["asked"]]
    if named and (direct or not (stems and any(any(row["counts"]) for row in keep if not row["asked"]))):
        keep = named[:3]

    left = MAX_REPLY_CHARS
    for index, row in enumerate(keep):
        check(finishing=True)
        text = None
        if row.get("text") and left > 400:
            text = excerpt(without_private(row["text"]), stems, weights,
                           min(left, 3_800 if index == 0 else 1_300)) or None
            left -= len(text or "")
        result["matches"].append({
            "place": row["place"],
            "file": row["file"][:600],
            "changed": datetime.fromtimestamp(max(0, row["changed"]), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "text": text,
            "closed": fx.private(row["file"]),
        })
    return result


def fresh_names(place, relative, stems, names, picked, check, most=LIVE_FILES):
    """Walk one folder as it is now and add the files whose names fit."""
    waiting, seen, whole = [relative], 0, True
    wanted = [fx.bare(name) for name in names]
    try:
        while waiting:
            check()
            here = waiting.pop()
            listing = fx.scan(fx.join(place["root"], here))
            if listing is None:
                continue
            for name, size, changed in listing[1]:
                seen += 1
                spoken = fx.bare(fx.spelled(name))
                if any(word in spoken for word in stems) or any(name_ in spoken for name_ in wanted):
                    picked.setdefault((place["id"], f"{here}/{name}" if here else name), (size, changed))
            if seen > most or len(picked) > 2_000:
                return False
            waiting += [f"{here}/{name}" if here else name for name in listing[0] if name.lower() not in fx.UNMAPPED]
    except Stopped as stopped:
        if str(stopped) == "choice":
            raise
        whole = False
    return whole


def resolve(places, full, request, check):
    """What a change is about: files or folders in the full-access folders that
    go by this name, as they are now."""
    by_id = {place["id"]: place for place in places}
    wanted = request["name"].replace("\\", "/").strip("/")
    last = wanted.rsplit("/", 1)[-1]
    target = fx.bare(last)
    loose = fx.bare(last.rsplit(".", 1)[0]) if "." in last else target
    exact, close = [], []
    for grant in full:
        place = by_id.get(grant["place"])
        if not place:
            continue
        start, under = grant["path"], request["under"]
        if under:
            low, high = under["path"].lower(), start.lower()
            if under["place"] != grant["place"]:
                continue
            if not high or low == high or low.startswith(high + "/"):
                start = under["path"]
            elif low and not high.startswith(low + "/"):
                continue
        waiting, seen = [start], 0
        while waiting and seen < LIVE_FILES * 3:
            check()
            here = waiting.pop(0)
            listing = fx.scan(fx.join(place["root"], here))
            if listing is None:
                continue
            seen += len(listing[1])
            for folder in listing[0]:
                path = f"{here}/{folder}" if here else folder
                if folder.lower() in (fc.KEPT, ".git"):
                    continue
                if request["want"] != "file" and fx.bare(folder) in (target, loose):
                    exact.append((place["id"], path, True))
                if folder.lower() not in fx.UNMAPPED:
                    waiting.append(path)
            if request["want"] != "folder":
                for name, _, _ in listing[1]:
                    path = f"{here}/{name}" if here else name
                    if name.lower() == last.lower() or ("." not in last and fx.bare(name.rsplit(".", 1)[0]) == target):
                        exact.append((place["id"], path, False))
                    elif target and all(re.search(rf"(?<!\w){re.escape(stem(word))}", fx.bare(fx.spelled(name)))
                                        for word in loose.split()):
                        close.append((place["id"], path, False))
        if request["want"] != "file" and fx.bare(grant["path"].rsplit("/", 1)[-1]) == target:
            exact.insert(0, (place["id"], grant["path"], True))
    if "/" in wanted:  # "ideas/list.md" means the one in ideas
        tail = [row for row in exact if row[1].lower().endswith(wanted.lower())]
        exact = tail or exact
    unique = list(dict.fromkeys(exact or close))
    return [{"place": place, "path": path, "folder": folder} for place, path, folder in unique[:6]]


# ---------------------------------------------------------------- the site


def _spot(value, places=None):
    if not isinstance(value, dict) or not isinstance(value.get("place"), str) or not isinstance(value.get("path"), str):
        return None
    path = value["path"].replace("\\", "/").strip("/")
    if not OPAQUE.fullmatch(value["place"]) or len(path) > 600 or "\0" in path:
        return None
    if path and any(part in ("", ".", "..") for part in path.split("/")):
        return None
    return {"place": value["place"], "path": path}


def parse_policy(value):
    if not isinstance(value, dict) or type(value.get("revision")) is not int or value["revision"] < 1:
        return None
    read, full, opened = {}, {}, {}
    for row in value.get("read") if isinstance(value.get("read"), list) else []:
        if (isinstance(row, dict) and isinstance(row.get("id"), str) and OPAQUE.fullmatch(row["id"])
                and isinstance(row.get("except"), list)):
            read[row["id"]] = frozenset(map(str, row["except"]))
    for row in value.get("open") if isinstance(value.get("open"), list) else []:
        spot = _spot(row)
        if (spot and spot["path"] and isinstance(row.get("id"), str) and OPENED.fullmatch(row["id"])
                and isinstance(row.get("except"), list) and len(opened) < MAX_OPENED):
            opened[row["id"]] = spot
            read[row["id"]] = frozenset(map(str, row["except"]))
    for row in value.get("full") if isinstance(value.get("full"), list) else []:
        spot = _spot(row)
        if spot and isinstance(row.get("id"), str) and OPAQUE.fullmatch(row["id"]) and len(full) < MAX_FULL:
            full[row["id"]] = spot
    return {"revision": value["revision"], "read": read, "full": full, "open": opened}


REQUESTS = {
    "look": {"words", "files", "folders", "within", "list"},
    "browse": {"spot"},
    "resolve": {"name", "want", "under"},
    "read": {"spot"},
    "change": {"key", "action", "spot", "to", "text", "edits", "arguments", "script", "keys"},
    "progress": {"key"},
}
ACTIONS = ("create", "folder", "edit", "add", "move", "copy", "delete", "run", "undo")


def parse_request(value):
    """A question from the site, or None. Anything unexpected is refused."""
    if not isinstance(value, dict) or value.get("kind") not in REQUESTS:
        return None
    if set(value) != REQUESTS[value["kind"]] | {"id", "epoch", "persona", "kind", "seconds"}:
        return None

    def texts(rows, limit, longest):
        return isinstance(rows, list) and len(rows) <= limit and all(
            isinstance(row, str) and 0 < len(row) <= longest and "\0" not in row for row in rows)

    if (
        not all(isinstance(value[key], str) for key in ("id", "epoch", "persona"))
        or not OPAQUE.fullmatch(value["id"])
        or not PERSONA.fullmatch(value["persona"])
        or type(value["seconds"]) is not int
        or not 1 <= value["seconds"] <= 60
    ):
        return None
    made = dict(value)
    if value["kind"] == "look":
        spots = [_spot(row) for row in value["within"]] if isinstance(value["within"], list) else [None]
        if (not all(spots) or len(spots) > 4 or type(value["list"]) is not bool or not texts(value["words"], 8, 40)
                or not texts(value["files"], 3, 200) or not texts(value["folders"], 3, 120)):
            return None
        made["within"] = spots
    if "spot" in value:
        made["spot"] = _spot(value["spot"]) if value["spot"] is not None else None
        if made["spot"] is None and not (value["kind"] == "change" and value["action"] == "undo"):
            return None
    if value["kind"] == "resolve":
        made["under"] = _spot(value["under"]) if value["under"] is not None else None
        if (not texts([value["name"]], 1, 300) or value["want"] not in ("file", "folder", "any")
                or (value["under"] is not None and made["under"] is None)):
            return None
    if value["kind"] in ("change", "progress") and (
            not isinstance(value["key"], str) or not OPAQUE.fullmatch(value["key"])):
        return None
    if value["kind"] == "change":
        made["to"] = _spot(value["to"]) if value["to"] is not None else None
        edits = value["edits"]
        if (
            value["action"] not in ACTIONS
            or (value["to"] is not None and made["to"] is None)
            or (value["action"] in ("move", "copy")) != (made["to"] is not None)
            or not isinstance(value["text"], str) or len(value["text"]) > fc.MAX_WRITE_CHARS
            or not isinstance(edits, list) or len(edits) > 20
            or not all(isinstance(row, dict) and set(row) == {"find", "replace"} and isinstance(row["find"], str)
                       and isinstance(row["replace"], str) and row["find"] for row in edits)
            or not texts(value["arguments"], 12, 200)
            or not (value["script"] is None or isinstance(value["script"], str))
            or not isinstance(value["keys"], list) or not all(
                isinstance(row, str) and OPAQUE.fullmatch(row) for row in value["keys"][:20])
        ):
            return None
    return made


class Reader:
    def __init__(self, post, clock=time.monotonic, places=list_places, file_map=None, changes=None):
        self.post, self.clock, self.find_places = post, clock, places
        self.epoch = secrets.token_hex(12)
        self.host = host_key()
        self.lock = threading.Lock()
        self.policy, self.policy_at = None, 0.0
        self.places, self.revision = [], 1
        self.ready, self.ready_at, self.verdicts, self.unopened = {}, {}, {}, {}
        self.file_map = file_map or fx.FileMap(home_file("files-map.db"))
        self.map_facts = fx.FileMap(self.file_map.path)  # its own line, so a slow search never holds up a check-in
        self.changes = changes or fc.Changes(home_file("changes.db"), without_private)
        self.work = {"quick": queue.Queue(maxsize=8), "long": queue.Queue(maxsize=4)}
        self.refresh_places()

    def refresh_places(self):
        """New drives appear by themselves. This runs off to the side, so that a
        check-in never waits for a share that sleeps."""
        places = self.find_places()
        with self.lock:
            opened = dict(self.policy["open"]) if self.policy else {}
        single, unopened = opened_places(places, opened)
        places = places + single
        ready = dict(self.ready)
        for place in places:
            rest = 600 if slow(place) and ready.get(place["id"]) else 50
            if self.clock() - self.ready_at.get(place["id"], -1e9) >= rest:
                ready[place["id"]] = not away(place) and fx.scan(place["root"]) is not None
                self.ready_at[place["id"]] = self.clock()
        with self.lock:
            if [(p["id"], p["name"], p["change"]) for p in places] != [
                    (p["id"], p["name"], p["change"]) for p in self.places]:
                self.revision = max(self.revision + 1, int(time.time()) // 60 % 2**30)
            self.places, self.ready, self.unopened = places, ready, unopened

    def places_loop(self):
        while True:
            time.sleep(60)
            try:
                self.refresh_places()
            except Exception as error:
                log(f"the drives could not be listed ({type(error).__name__})")

    # what he chose

    def readable(self, persona):
        """The places this companion may read, by the newest choices only."""
        with self.lock:
            policy, age, places = self.policy, self.clock() - self.policy_at, self.places
        if policy is None or age > POLICY_FRESH_S:
            return []
        return [place for place in places
                if place["id"] in policy["read"] and persona not in policy["read"][place["id"]]]

    def full_access(self, persona):
        """The full-access folders that hold right now, for this companion."""
        reading = {place["id"]: place for place in self.readable(persona)}
        with self.lock:
            full = dict(self.policy["full"]) if self.policy else {}
        return [{**spot, "id": key} for key, spot in full.items()
                if spot["place"] in reading and not self.why_not(reading[spot["place"]], spot["path"])]

    def why_not(self, place, relative):
        """Why a folder can't have full access, or None."""
        if not place["change"]:
            return "Windows runs from that drive, so it stays read only."
        if place["change"] == "full" and not relative and not place.get("opened"):
            return "Pick a folder on the drive, not the whole drive."
        try:
            path = fc.real_target(place["root"], relative)
        except fc.No as no:
            return str(no)
        if fx.scan(path) is None:  # also right for the top of a share, which Windows may not describe
            return "That folder isn't there."
        if any(part in fx.UNMAPPED for part in relative.lower().split("/")):
            return "Windows and other programs keep their own files there."
        return None

    def verdict(self, place, relative):
        """The same, remembered for five minutes. It is only for the page: a
        change asks again."""
        key = (place["id"], relative)
        known = self.verdicts.get(key)
        if not known or self.clock() - known[1] > 300:
            if len(self.verdicts) > 500:
                self.verdicts.clear()
            known = self.verdicts[key] = (self.why_not(place, relative), self.clock())
        return known[0]

    def covered(self, persona, spot):
        """The grant that covers a spot, as (place, its folder), or a refusal."""
        for grant in self.full_access(persona):
            if grant["place"] == spot["place"] and (
                    not grant["path"] or spot["path"].lower() == grant["path"].lower()
                    or spot["path"].lower().startswith(grant["path"].lower() + "/")):
                place = next(row for row in self.places if row["id"] == spot["place"])
                return place, grant
        return None, None

    # talking to the site

    def report(self):
        with self.lock:
            places, policy, ready, revision = self.places, self.policy, self.ready, self.revision
        by_id = {place["id"]: place for place in places}
        full, refused = [], []
        for key, spot in (policy["full"] if policy else {}).items():
            place = by_id.get(spot["place"])
            why = self.verdict(place, spot["path"]) if place else "That drive isn't here right now."
            refused.append({"id": key, "why": why}) if why else full.append(key)
        refused += [{"id": key, "why": why} for key, why in self.unopened.items() if policy and key in policy["open"]]
        progress = {}
        for place in places:
            known = self.map_facts.progress(place["id"])
            progress[place["id"]] = known
        return {
            "version": 2,
            "host": self.host,
            "name": HOST_NAME,
            "epoch": self.epoch,
            "revision": revision,
            "places": [
                {"id": p["id"], "name": p["name"], "label": p["label"], "alias": p.get("alias"), "ready": ready.get(p["id"], False),
                 "change": p["change"], "mapped": bool(progress[p["id"]]["done"]), "files": progress[p["id"]]["files"]}
                for p in places
            ],
            "policyRevision": policy["revision"] if policy else 0,
            "confirmed": sorted(set(by_id) & set(policy["read"])) if policy else [],
            "full": full,
            "refused": refused,
            "leftOut": list(fx.APART_LABELS),
            "opens": True,
            "wait": POLL_WAIT_S,
        }

    def take_policy(self, value):
        policy = parse_policy(value)
        with self.lock:
            changed = (policy and policy["read"].keys()) != (self.policy and self.policy["read"].keys())
            opened = (policy and policy["open"]) != (self.policy and self.policy["open"])
            # No readable choices means nothing is open.
            self.policy, self.policy_at = policy, self.clock()
        if changed:
            save_json(home_file("map-places.json"),
                      {"read": sorted(policy["read"]), "open": policy["open"]} if policy else {"read": [], "open": {}})
        if opened:
            self.refresh_places()

    def poll(self):
        data = self.post("/api/serendipity/host/poll", self.report(), POLL_WAIT_S + 15)
        self.take_policy(data.get("policy"))
        for value in data.get("requests") or []:
            request = parse_request(value)
            if request is None or request["epoch"] != self.epoch:
                continue
            line = "quick" if request["kind"] in ("browse", "progress", "read") else "long"
            try:
                self.work[line].put_nowait((request, self.clock() + min(request["seconds"], SEARCH_S)))
            except queue.Full:
                self.answer(request, {"state": "busy"})

    def answer(self, request, outcome):
        body = {"host": self.host, "epoch": self.epoch, "request": request["id"], "outcome": outcome}
        try:
            self.post("/api/serendipity/host/result", body, 20)
        except (OSError, ValueError) as error:
            log(f"an answer could not be delivered ({type(error).__name__})")

    # doing what was asked

    def handle(self, request, until):
        persona = request["persona"]
        granted = {place["id"] for place in self.readable(persona)}

        def check(finishing=False):
            if not granted <= {place["id"] for place in self.readable(persona)}:
                raise Stopped("choice")
            if not finishing and self.clock() > until:
                raise Stopped("time")

        started = self.clock()
        try:
            if not granted and request["kind"] != "browse":
                return {"state": "denied"}
            outcome = getattr(self, "_" + request["kind"])(request, check)
            check(finishing=True)
        except Stopped as stopped:
            return {"state": "denied" if str(stopped) == "choice" else "slow"}
        except Exception as error:  # one odd file never ends the reader
            log(f"a {request['kind']} failed ({type(error).__name__})")
            return {"state": "failed"}
        log(f"{request['kind']}{' ' + request['action'] if request['kind'] == 'change' else ''}: "
            f"{outcome['state']}, {self.clock() - started:.1f}s")
        return outcome

    def _look(self, request, check):
        places = self.readable(request["persona"])
        known = {place["id"] for place in places}
        if any(spot["place"] not in known for spot in request["within"]):
            return {"state": "denied"}
        fresh = [(grant["place"], grant["path"]) for grant in self.full_access(request["persona"]) if grant["path"]]
        return {"state": "ok", **look(self.file_map, places, {**request, "fresh": fresh[:6]}, check)}

    def _at(self, request):
        return next((row for row in self.readable(request["persona"]) if row["id"] == request["spot"]["place"]), None)

    def _browse(self, request, check):
        """The folders in one folder, for his own picker on the page. He may
        pick inside a place that is closed to her."""
        reading = self._at(request)
        place = reading or next((row for row in self.places if row["id"] == request["spot"]["place"]), None)
        if not place:
            return {"state": "denied"}
        listing = fx.scan(fx.join(place["root"], request["spot"]["path"]))
        if listing is None:
            return {"state": "gone"}
        here = request["spot"]["path"]
        names = [name for name in sorted(listing[0], key=str.lower) if name.lower() not in fx.UNMAPPED]
        return {"state": "ok", "folders": [name[:200] for name in names[:400]], "files": len(listing[1]),
                "why": self.why_not(place, here) if reading else None}

    def _resolve(self, request, check):
        full = self.full_access(request["persona"])
        return {"state": "ok", "found": resolve(self.places, full, request, check) if full else [], "full": len(full)}

    def _read(self, request, check):
        place = self._at(request)
        if not place:
            return {"state": "denied"}
        text = read_file(place["root"], request["spot"]["path"])
        if text is None:
            return {"state": "gone"}
        text = without_private(text)
        return {"state": "ok", "text": text[:MAX_READ_CHARS], "whole": len(text) <= MAX_READ_CHARS}

    def _progress(self, request, check):
        row = self.changes.known(request["key"])
        return {"state": "ok", "change": self.told(row)} if row else {"state": "gone"}

    def told(self, row):
        """A ledger row in the site's words: places and names, no real paths."""
        def spot(path):
            found = place_of(path, self.places) if path else None
            return {"place": found[0]["id"], "path": found[1]} if found else None

        return {
            "kind": row["kind"], "state": row["state"], "spot": spot(row.get("path")), "from": spot(row.get("from")),
            "why": row.get("why"), "undid": row.get("undid"), "code": row.get("code"), "took": row.get("took"),
            "output": self.changes.output(row) if row["kind"] == "run" and row["state"] != "refused" else "",
        }

    def _change(self, request, check):
        persona, key, action = request["persona"], request["key"], request["action"]
        before = self.changes.known(key)
        if before:  # asked again because the answer got lost
            return {"state": "ok", "change": self.told(before)}
        try:
            if action == "undo":
                target, row = self.changes.last(request["keys"])
                if not row:
                    raise fc.No("I have no change left to undo there.")
                for path in filter(None, (row["path"], row.get("from") if row["kind"] == "move" else None)):
                    found = place_of(path, self.places)
                    place, _ = self.covered(persona, {"place": found[0]["id"], "path": found[1]}) if found else (None, None)
                    if not place:
                        raise fc.No("I don't have full access to that folder any more.")
                    fc.real_target(place["root"], found[1], new=True)
                done = self.changes.undo(key, target, row, place["root"])
            else:
                done = self._change_there(request, persona, key, action)
        except fc.No as no:
            done = {"kind": action, "state": "refused", "why": str(no)}
        if done["state"] == "done":
            self.refresh_map(done)
        return {"state": "ok", "change": self.told(done)}

    def _change_there(self, request, persona, key, action):
        spot, to = request["spot"], request["to"]
        place, grant = self.covered(persona, spot)
        if action == "copy" and not place:  # she may copy out of anywhere she reads
            place = self._at(request)
            grant = None
            if place and fx.private(spot["path"]):
                raise fc.No("That looks like it holds keys or passwords, so I left it alone.")
        if not place:
            raise fc.No("I don't have full access to that folder.")
        root = place["root"]
        path = fc.real_target(root, spot["path"], new=action in ("create", "folder"))
        whole = grant is not None and spot["path"].lower() == grant["path"].lower()
        if action in ("move", "copy", "delete") and fc.holds_left_out(path):
            raise fc.No("Something in there is kept away from me, so I left all of it alone.")
        if action in ("move", "delete") and (whole or not spot["path"]):
            raise fc.No("That is the whole folder you gave me, so I left it where it is.")
        if action not in ("create", "folder") and not os.path.lexists(fx.io_path(path)):
            raise fc.No("I can't find that any more.")
        if to is not None:
            target, _ = self.covered(persona, to)
            if not target:
                raise fc.No("I don't have full access to the folder it would go to.")
            landing = fc.real_target(target["root"], to["path"], new=True)
            return getattr(self.changes, action)(key, path, landing)
        if action == "create":
            if fx.file_type(spot["path"]) in fx.DOC_TYPES:
                raise fc.No("I can only write files made of plain text, such as .md or .txt.")
            return self.changes.create(key, path, request["text"])
        if action == "folder":
            return self.changes.make_folder(key, path)
        if action in ("edit", "add"):
            if fx.private(spot["path"]):
                raise fc.No("That looks like it holds keys or passwords, so I left it alone.")
            return self.changes.edit(key, root, path, request["edits"], request["text"] if action == "add" else "")
        if action == "delete":
            return self.changes.delete(key, root, path)
        if place["change"] != "full":
            raise fc.No("I can change files on Alexandria, but I can't run programs there.")
        return self.changes.run(key, path, request["arguments"], request["script"])

    def refresh_map(self, done):
        """Put a change on the map right away. The next full walk would too."""
        for path in filter(None, (done.get("path"), done.get("from"))):
            for folder in (os.path.dirname(path), path):
                found = place_of(folder, self.places)
                if not found:
                    continue
                try:
                    listing = fx.scan(folder)
                    if listing is None:
                        if folder == path and found[1]:
                            self.file_map.forget(found[0]["id"], found[1])
                        continue
                    self.file_map.db.execute("BEGIN IMMEDIATE")
                    self.file_map.store(found[0]["id"], found[1], listing[1], time.time_ns() // 1_000_000)
                    self.file_map.db.execute("COMMIT")
                except Exception as error:  # the map is only a help
                    if self.file_map.db.in_transaction:
                        self.file_map.db.execute("ROLLBACK")
                    log(f"the map will catch up later ({type(error).__name__})")

    def work_loop(self, line):
        while True:
            request, until = self.work[line].get()
            self.answer(request, self.handle(request, until))


def site_post(token):
    def post(path, body, timeout):
        request = urllib.request.Request(BASE_URL + path, data=json.dumps(body).encode(), method="POST")
        request.add_header("Content-Type", "application/json")
        request.add_header("Authorization", f"Bearer {token}")
        request.add_header("User-Agent", "kr-folders/2")
        with urllib.request.urlopen(request, timeout=timeout) as response:
            value = json.loads(response.read().decode() or "null")
        if not isinstance(value, dict) or value.get("success") is not True or not isinstance(value.get("data"), dict):
            raise ValueError("unexpected answer from the site")
        return value["data"]

    return post


# ---------------------------------------------------------------- the map's keeper


def step_aside():
    """Ask Windows to give everything else on this computer the first turn."""
    if os.name == "nt":
        import ctypes

        kernel = ctypes.windll.kernel32
        kernel.GetCurrentProcess.restype = kernel.GetCurrentThread.restype = ctypes.c_void_p
        kernel.SetPriorityClass(ctypes.c_void_p(kernel.GetCurrentProcess()), 0x40)  # idle
        kernel.SetThreadPriority(ctypes.c_void_p(kernel.GetCurrentThread()), 0x10000)  # and last in line for the disk
    else:
        os.nice(15)


def keep_map(once=False, places=list_places, pace=0.02):
    """Walk the places he lets her read, then read the words of what is new.
    Drives are walked again every two hours and Alexandria once a day."""
    lock = only_one(home_file("files-map.lock"))
    if lock is None:
        log("the map is already being kept")
        return 0
    step_aside()
    parent, stamp = os.getppid(), _own_stamp()
    file_map = fx.FileMap(home_file("files-map.db"))
    rules = hashlib.sha256(repr((sorted(fx.APART_WORDS), sorted(fx.APART_PIECES), fx.PRIVATE_NAME.pattern)).encode()).hexdigest()
    if file_map.fact("rules") != rules:
        # What she may not see has changed, so nothing learned before may stay.
        file_map.start_over()
        file_map.note("rules", rules)
    allowed_file, checked = home_file("map-places.json"), [0.0, [], {}]

    def allowed():
        if time.monotonic() - checked[0] > 5 or not checked[0]:
            try:
                rows = json.loads(allowed_file.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                rows = []
            if not isinstance(rows, dict):  # as an older version wrote it
                rows = {"read": rows}
            checked[:] = [time.monotonic(), rows["read"], rows.get("open", {})]
        return checked[1]

    def leaving():
        return not once and (os.getppid() != parent or _own_stamp() != stamp)

    tried = {}
    while not leaving():
        allowed()
        here = places()
        here = here + opened_places(here, checked[2])[0]
        for (place,) in file_map.db.execute("SELECT DISTINCT place FROM dirs").fetchall():
            if place not in allowed():  # taken back: she forgets what was there
                file_map.forget(place)
                file_map.note(f"place:{place}", {"done": 0, "files": 0})
        for place in here:
            if place["id"] not in allowed() or leaving():
                continue
            again = SHARES_AGAIN_S if slow(place) else DRIVES_AGAIN_S
            if (time.time() - file_map.progress(place["id"])["done"] < again
                    or time.time() - tried.get(place["id"], 0) < 600) and not once:
                continue
            tried[place["id"]] = time.time()
            started = time.monotonic()
            home = place_of(str(Path.home()), [place])
            finished = file_map.walk(
                place["id"], place["root"], lambda: leaving() or place["id"] not in allowed(),
                first=[home[1]] if home and home[1] else (), pace=pace)
            if finished:
                log(f"mapped {place['name']}: {file_map.progress(place['id'])['files']} files, "
                    f"{time.monotonic() - started:.0f}s")
        until = time.monotonic() + 1800
        roots = {place["id"]: place["root"] for place in here if place["id"] in allowed()}
        read = file_map.read_words(
            roots, lambda root, relative: _words(root, relative),
            lambda: leaving() or time.monotonic() > until or not set(roots) <= set(allowed()), pace=pace)
        if read:
            log(f"read the words of {read} files")
        live = file_map.db.execute("SELECT count(*) FROM files WHERE body>0").fetchone()[0]
        if file_map.fact("bodies", 0) > 3 * live + 50_000:  # mostly words of older versions
            file_map.db.executescript("DROP TABLE body; UPDATE files SET body=NULL WHERE body>0;" + fx.SCHEMA)
            file_map.note("bodies", 0)
        if once:
            break
        if not read:
            time.sleep(20)
    file_map.close()
    return 0


def _words(root, relative):
    text = read_file(root, relative)
    return without_private(text) if text else None


def _own_stamp():
    return max(os.stat(HERE / name).st_mtime_ns for name in ("folder_agent.py", "files_index.py", "files_change.py"))


def _new_code_ready():
    try:
        for name in ("folder_agent.py", "files_index.py", "files_change.py"):
            compile((HERE / name).read_text(encoding="utf-8"), name, "exec")
        return True
    except (OSError, SyntaxError, ValueError):
        return False


def only_one(path):
    """A held lock file, or None while another reader has it. PM2 can leave an
    old copy running, and two copies would answer over each other."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = open(path, "a+b")
    try:
        handle.seek(0)
        if os.name == "nt":
            import msvcrt

            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return handle
    except OSError:
        handle.close()
        return None


def _mapper():
    """Keeps the map's keeper going, one at a time."""
    settings = {name: value for name, value in os.environ.items() if name != "KR_RELAY_TOKEN"}
    while True:
        started = time.monotonic()
        try:
            subprocess.run([sys.executable, str(HERE / "folder_agent.py"), "index"], env=settings,
                           stdin=subprocess.DEVNULL, creationflags=0x08000000 if os.name == "nt" else 0, check=False)
        except OSError as error:
            log(f"the map could not be kept ({type(error).__name__})")
        time.sleep(5 if time.monotonic() - started > 60 else 60)


def run():
    token = os.environ.get("KR_RELAY_TOKEN", "").strip()
    if not token:
        log("KR_RELAY_TOKEN is not set, so the site can't be asked. Run: folder_agent.py setup")
        time.sleep(300)
        return 1
    lock = only_one(home_file("serendipity-folders.lock"))
    if lock is None:
        log("another copy is still running, trying again shortly")
        time.sleep(30)
        return 1
    reader = Reader(site_post(token))
    for line in reader.work:
        threading.Thread(target=reader.work_loop, args=(line,), name=f"folders-{line}", daemon=True).start()
    threading.Thread(target=reader.places_loop, name="folders-places", daemon=True).start()
    threading.Thread(target=_mapper, name="folders-map", daemon=True).start()
    log(f"started with {len(reader.places)} place(s)")
    stamp, failures, tidied = _own_stamp(), 0, 0.0
    while True:
        try:
            reader.poll()
            if failures:
                log("the site is answering again")
            failures = 0
        except (OSError, ValueError, KeyError, sqlite3.Error) as error:
            failures += 1
            if failures in (1, 10) or failures % 100 == 0:
                code = f" {error.code}" if isinstance(error, urllib.error.HTTPError) else ""
                log(f"the site did not take the last check-in ({type(error).__name__}{code})")
            time.sleep(min(60, 3 * failures))
        save_json(home_file("reader-status.json"), {
            "at": time.time(), "site": failures == 0,
            "places": [{"name": p["name"], "ready": reader.ready.get(p["id"], False),
                        "open": bool(reader.policy) and p["id"] in reader.policy["read"]} for p in reader.places]})
        if time.monotonic() - tidied > 86_400 or not tidied:
            tidied = time.monotonic()
            reader.changes.tidy([place["root"] for place in reader.places if place["change"]])
        # A git pull brings new code here; PM2 starts it again at once.
        if _own_stamp() != stamp and _new_code_ready():
            log("newer code is here, starting again")
            return 0


# ---------------------------------------------------------------- setting up


def safety_check():
    """Proves on this computer that a change can't leave its folder through a
    shortcut, and that a deleted file comes back."""
    with tempfile.TemporaryDirectory() as raw:
        base = Path(os.path.realpath(raw))
        inner, outer = base / "allowed", base / "outside"
        inner.mkdir()
        outer.mkdir()
        (inner / "note.txt").write_text("inside", encoding="utf-8")
        (outer / "other.txt").write_text("outside", encoding="utf-8")
        link = inner / "shortcut"
        if os.name == "nt":
            made = subprocess.run(["cmd", "/d", "/c", "mklink", "/J", str(link), str(outer)],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False).returncode == 0
        else:
            link.symlink_to(outer, target_is_directory=True)
            made = True
        try:
            stopped = 0
            for spot in ("shortcut/other.txt", "shortcut", "../outside/other.txt"):
                try:
                    fc.real_target(str(inner), spot)
                except fc.No:
                    stopped += 1
            changes = fc.Changes(base / "ledger.db", without_private)
            changes.delete("a1", str(base), fc.real_target(str(base), "allowed/note.txt"))
            gone = not (inner / "note.txt").exists()
            changes.undo("a2", "a1", changes.known("a1"), str(base))
            back = (inner / "note.txt").read_text(encoding="utf-8") == "inside"
            changes.db.close()
            return made and stopped == 3 and fx.scan(str(inner))[0] == [] and gone and back
        finally:
            if os.name == "nt" and made:
                os.rmdir(link)  # removes the link only


def _saved_setting(name):
    """The setting as Windows keeps it, for a window opened before it was saved."""
    value = os.environ.get(name, "").strip()
    if value or os.name != "nt":
        return value
    import winreg

    for hive, key in (
        (winreg.HKEY_CURRENT_USER, "Environment"),
        (winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"),
    ):
        try:
            with winreg.OpenKey(hive, key) as opened:
                value = str(winreg.QueryValueEx(opened, name)[0]).strip()
        except OSError:
            continue
        if value:
            return value
    return ""


def start_with_pm2(token):
    pm2 = shutil.which("pm2.cmd") or shutil.which("pm2")
    if not pm2:
        print("PM2 isn't in this window's path, so the reader was not started.")
        return False
    settings = {**os.environ, "KR_RELAY_TOKEN": token}

    def call(*arguments):
        # Not captured: PM2 may start its background program, which would hold a pipe open.
        return subprocess.run([pm2, *arguments], cwd=HERE, env=settings, stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL, check=False).returncode == 0

    call("delete", PM2_NAME)  # only our own app, so that it starts with today's settings
    if not call("start", "ecosystem.config.js", "--only", PM2_NAME):
        print("PM2 didn't start the reader. If PM2 runs as administrator, open PowerShell as administrator "
              "and run this line again.")
        return False
    if not call("save"):
        print("PM2 didn't save the reader, so it may not come back after a restart.")
    return True


def reader_status(since, seconds=60):
    """What the running reader says of itself, which can differ from what this
    window sees: PM2 may not have Alexandria's sign-in."""
    until = time.monotonic() + seconds
    found = None
    while time.monotonic() < until:
        try:
            found = json.loads(home_file("reader-status.json").read_text(encoding="utf-8"))
            if found["at"] >= since and found["site"]:
                return found
        except (OSError, ValueError, KeyError):
            pass
        time.sleep(1)
    return found if found and found.get("at", 0) >= since else None


def show_status(found):
    for place in found["places"] if found else []:
        print(f"  {place['name']}: " + ("NOT REACHED" if not place["ready"] else
                                     "she can read it" if place.get("open", True) else "closed to her"))


def setup():
    if not safety_check():
        print("STOPPED: the safety check failed, so nothing was started. Paste this back.")
        return 1
    print("Safety check: passed.")
    token = _saved_setting("KR_RELAY_TOKEN")
    if not token:
        print("STOPPED: this Windows account has no saved relay key, so the reader was not started.")
        return 1
    since = time.time()
    started = start_with_pm2(token)
    print("Waiting for the reader to check in, up to a minute.")
    found = reader_status(since) if started else None
    show_status(found)
    known = bool(found and found["site"])
    print("READER: " + ("running" if found else "not running") + "; KIND ROBOTS: "
          + ("knows this computer" if known else "not reached"))
    if known:
        print("She learns what is in the open ones over the next hours. Choose what she may read and change at "
              "https://kindrobots.org/admin/serendipity?panel=connections")
    return 0 if known else 1


def status():
    try:
        found = json.loads(home_file("reader-status.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        print("The reader hasn't run here yet.")
        return 1
    print(f"Last check-in {round(time.time() - found['at'])}s ago; the site "
          + ("answered" if found["site"] else "didn't answer"))
    show_status(found)
    file_map = fx.FileMap(home_file("files-map.db"))
    for place in list_places():
        known = file_map.progress(place["id"])
        print(f"  {place['name']}: " + (f"{known['files']:,} files mapped" if known["done"] else "still being mapped"))
    print(f"  {file_map.waiting():,} files whose words are still to be read")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Serendipity's hands on Ferngrotto's files and Alexandria's.")
    parser.add_argument("command", nargs="?", default="run", choices=["run", "setup", "status", "index"])
    options = parser.parse_args(argv)
    return {"run": run, "setup": setup, "status": status, "index": keep_map}[options.command]()


if __name__ == "__main__":
    sys.exit(main())
