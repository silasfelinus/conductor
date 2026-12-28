#!/usr/bin/env python3
"""Reads the Ferngrotto folders Silas allowed, for Serendipity (serendipity/t-067).

This computer keeps the only list of real paths. Kind Robots is told each
folder's name and an id, and nothing else, and it can only ask about words. It
never sends a path. Every request is checked here against the newest choices
from the site before the search, before each file is opened and once more before
anything is sent back.

Read only: nothing here writes, moves, runs or deletes a file in those folders.

    python folder_agent.py setup            first run: offer folders, start it
    python folder_agent.py pick             offer more folders, in a window
    python folder_agent.py add "D:\\Plan"    offer one folder
    python folder_agent.py list | remove NAME
    python folder_agent.py                  the reader itself, run by PM2
"""

import argparse
import concurrent.futures
import json
import math
import os
import queue
import re
import secrets
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PM2_NAME = "kr-folders"
HOST_NAME = "Ferngrotto"
BASE_URL = os.environ.get("KR_BASE_URL", "https://kindrobots.org").rstrip("/")

# Checkouts that scripts/reup.ps1 already keeps here, and the Holodeck work
# folder. Setup only offers the ones that exist, and none is allowed by that.
SUGGESTED = (
    ("Conductor code", r"D:\code\Conductor"),
    ("Kind Robots code", r"D:\code\kind_robots"),
    ("Holodeck code", r"D:\code\holodeck"),
    ("Holodeck work", r"D:\holodeck-work"),
)

POLL_WAIT_S = 20
POLICY_FRESH_S = 60
SEARCH_S = 14
MAX_FOLDERS = 40
MAX_FILES = 80_000
MAX_DEPTH = 24
MAX_TEXT_BYTES = 1_000_000
MAX_MATCHES = 5
MAX_REPLY_CHARS = 9_000
WINDOW_CHARS = 900
READERS = 8
RECHECKED = 80

TEXT_TYPES = frozenset(
    "md mdx markdown txt text rst org log csv tsv json jsonl yaml yml toml ini cfg conf xml html htm "
    "css scss js mjs cjs ts tsx jsx vue svelte py ps1 psm1 bat cmd sh sql prisma graphql cs cpp cc c h "
    "hpp java kt go rs rb php lua usf ush gd shader glsl wgsl tex srt vtt fountain".split()
)
PROSE_TYPES = frozenset("md mdx markdown txt text rst org fountain".split())
SKIP_DIRS = frozenset(
    "node_modules dist build out coverage __pycache__ venv site-packages vendor target secrets "
    "credentials intermediate deriveddatacache saved binaries temp tmp appdata $recycle.bin".split()
) | {"system volume information"}
PRIVATE_NAME = re.compile(
    r"(?:^|[^a-z])(?:secrets|credentials?|passwords?|passwd|passphrases?|api[-_ ]?keys?|"
    r"private[-_ ]?keys?|recovery[-_ ]?(?:codes?|keys?|phrases?)|seed[-_ ]?phrases?|2fa)(?:[^a-z]|$)"
    r"|^id_(?:rsa|dsa|ecdsa|ed25519)"
    r"|\.(?:pem|key|pfx|p12|kdbx?|keystore|jks|ppk|asc|gpg|pgp|ovpn|rdp|env)$"
    r"|\.env\.",
    re.I,
)
PRIVATE_TEXT = (
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(?:-----END [A-Z ]*PRIVATE KEY-----|\Z)", re.S),
    re.compile(r"\b(?:sk|pk|rk|ghp|gho|ghs|ghu|github_pat|glpat|xox[abpr]|hf|AKIA|AIza)[-_A-Za-z0-9]{16,}"),
    re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]*"),
    re.compile(r"(?<=://)[^\s/:@]+:[^\s/@]+(?=@)"),
    re.compile(
        r"(?i)(?<![a-z])pass(?:word|wd|phrase|code)s?[\"']?[ \t]*[:=][ \t]*[\"']?"
        r"(?!(?:string|number|boolean|null|undefined|true|false)\b)[^\s\"',;]{4,}"
    ),
    re.compile(
        r"(?i)(?:secret|token|key)[\"']?[ \t]*[:=][ \t]*[\"']?(?=[^\s\"',;]*\d)[^\s\"',;]{12,}"
    ),
)
OPAQUE = re.compile(r"[A-Za-z0-9_-]{1,40}")
PERSONA = re.compile(r"[a-z]{1,12}:[a-z0-9-]{1,24}")


class Refused(Exception):
    """A folder that may not be offered, said in words for the person."""


class Stopped(Exception):
    """The choice, the policy or the time ran out while looking."""


def log(message):
    print(f"{datetime.now().astimezone():%Y-%m-%dT%H:%M:%S%z} folders {message}", flush=True)


# ---------------------------------------------------------------- the list


def registry_path():
    configured = os.environ.get("KR_FOLDERS_FILE", "").strip()
    if configured:
        return Path(configured)
    home = os.environ.get("LOCALAPPDATA", "").strip()
    return (Path(home) if home else Path.home() / ".local" / "share") / "KindRobots" / "serendipity-folders.json"


def load_registry(path=None):
    path = Path(path or registry_path())
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"host": "h_" + secrets.token_hex(8), "revision": 1, "folders": []}
    folders = [
        {"id": row["id"], "name": row["name"], "path": row["path"]}
        for row in data["folders"]
        if OPAQUE.fullmatch(row["id"]) and row["name"] and os.path.isabs(row["path"])
    ]
    if not OPAQUE.fullmatch(data["host"]) or len({row["id"] for row in folders}) != len(folders):
        raise ValueError("the folder list is damaged")
    return {"host": data["host"], "revision": int(data["revision"]), "folders": folders[:MAX_FOLDERS]}


def save_registry(registry, path=None):
    path = Path(path or registry_path())
    path.parent.mkdir(parents=True, exist_ok=True)
    draft = path.with_suffix(".new")
    draft.write_text(json.dumps(registry, indent=2), encoding="utf-8")
    os.replace(draft, path)


def fold(path):
    return os.path.normcase(os.path.normpath(path))


def inside(path, root):
    path, root = fold(path), fold(root)
    return path == root or path.startswith(root.rstrip("\\/") + os.sep)


def _closed_places():
    names = ("SystemRoot", "ProgramFiles", "ProgramFiles(x86)", "ProgramData", "APPDATA", "LOCALAPPDATA")
    places = [os.environ[name] for name in names if os.environ.get(name)]
    if os.name != "nt":
        places += ["/etc", "/proc", "/sys", "/dev", "/boot", "/root/.ssh"]
    return places


def check_folder(raw, registry):
    """The one real path a folder stands for, or a plain reason it can't be offered."""
    raw = str(raw).strip().strip('"')
    if not raw or not os.path.isabs(raw):
        raise Refused("Use the folder's full path, such as D:\\Plan.")
    if not os.path.isdir(raw):
        raise Refused("That folder isn't on this computer.")
    real = os.path.realpath(raw)
    if real.startswith(("\\\\", "//")):
        raise Refused("That folder is on the network. Only folders on this computer can be offered.")
    if os.path.dirname(real) == real:
        raise Refused("That is a whole drive. Pick a folder inside it.")
    home = str(Path.home())
    if fold(real) == fold(home) or inside(home, real):
        raise Refused("That holds your whole Windows account. Pick a folder inside it.")
    if any(inside(real, place) or inside(place, real) for place in _closed_places()):
        raise Refused("Windows and apps keep their own files there, so it can't be offered.")
    if any(part.startswith(".") or part.lower() in ("secrets", "credentials") for part in Path(real).parts[1:]):
        raise Refused("That looks like a place for keys or settings, so it can't be offered.")
    for row in registry["folders"]:
        if fold(row["path"]) == fold(real):
            raise Refused(f"{row['name']} is already on the list.")
        if inside(real, row["path"]) or inside(row["path"], real):
            raise Refused(f"It overlaps {row['name']}, which is already on the list. Remove that one first.")
    if len(registry["folders"]) >= MAX_FOLDERS:
        raise Refused(f"The list is full at {MAX_FOLDERS} folders.")
    return real


def clean_name(raw, registry):
    name = re.sub(r"[^\w &'.()-]+", " ", str(raw), flags=re.UNICODE)
    name = re.sub(r"\s+", " ", name).strip(" .")[:40] or "Folder"
    taken = {row["name"].casefold() for row in registry["folders"]}
    found, number = name, 2
    while found.casefold() in taken:
        found, number = f"{name[:36]} {number}", number + 1
    return found


def offer_folder(raw, name=None, path=None):
    registry = load_registry(path)
    real = check_folder(raw, registry)
    row = {
        "id": "f_" + secrets.token_hex(6),
        "name": clean_name(name or os.path.basename(real), registry),
        "path": real,
    }
    registry["folders"].append(row)
    registry["revision"] += 1
    save_registry(registry, path)
    return row


def withdraw_folder(name, path=None):
    registry = load_registry(path)
    kept = [row for row in registry["folders"] if name.casefold() not in (row["name"].casefold(), row["id"])]
    if len(kept) == len(registry["folders"]):
        raise Refused("No folder on the list has that name.")
    registry["folders"] = kept
    registry["revision"] += 1
    save_registry(registry, path)


# ---------------------------------------------------------------- reading


def _links_elsewhere(info):
    reparse = getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    return bool(reparse) or stat.S_ISLNK(info.st_mode)


def _hidden(info):
    return bool(getattr(info, "st_file_attributes", 0) & 0x6)  # hidden or system


def root_ready(folder):
    """The folder is still the same real place it was when it was offered."""
    path = folder["path"]
    try:
        info = os.lstat(path)
    except OSError:
        return False
    return stat.S_ISDIR(info.st_mode) and not _links_elsewhere(info) and fold(os.path.realpath(path)) == fold(path)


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


def read_text(root, relative):
    """A text file's words, or None when it isn't one or isn't really in here."""
    path = os.path.join(root, *relative.split("/"))
    try:
        if _links_elsewhere(os.lstat(path)):
            return None
        flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        descriptor = os.open(path, flags)
    except (OSError, ValueError):
        return None
    try:
        info = os.fstat(descriptor)
        if not stat.S_ISREG(info.st_mode) or info.st_size > MAX_TEXT_BYTES:
            return None
        if not inside(_opened_path(descriptor), root):
            return None
        with os.fdopen(descriptor, "rb", closefd=False) as handle:
            raw = handle.read(MAX_TEXT_BYTES + 1)
    except OSError:
        return None
    finally:
        os.close(descriptor)
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "replace")
    if b"\0" in raw[:4096]:
        return None
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace")


def file_type(name):
    return name.rsplit(".", 1)[-1].lower() if "." in name else ""


def walk(root, check):
    """Every ordinary file under a folder as (relative name, size, changed)."""
    waiting = deque([("", 0)])
    seen = 0
    while waiting:
        check()
        prefix, depth = waiting.popleft()
        try:
            entries = list(os.scandir(os.path.join(root, *prefix.split("/")) if prefix else root))
        except OSError:
            continue
        for entry in entries:
            name = entry.name
            if name.startswith((".", "~$")) or PRIVATE_NAME.search(name):
                continue
            try:
                info = entry.stat(follow_symlinks=False)
            except OSError:
                continue
            if _links_elsewhere(info) or _hidden(info):
                continue
            relative = f"{prefix}/{name}" if prefix else name
            if stat.S_ISDIR(info.st_mode):
                if name.lower() not in SKIP_DIRS and depth < MAX_DEPTH:
                    waiting.append((relative, depth + 1))
            elif stat.S_ISREG(info.st_mode):
                seen += 1
                if seen > MAX_FILES:
                    raise Stopped("too many files")
                yield relative, info.st_size, info.st_mtime


def stem(word):
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3]
    if len(word) > 4 and re.search(r"(?:x|ch|sh|ss)es$", word):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def without_private(text):
    for pattern in PRIVATE_TEXT:
        text = pattern.sub("[left out]", text)
    return text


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
    if stems:
        scored = []
        for index, (title, piece) in enumerate(pieces):
            counts = _counts(f"{title}\n{piece}", stems)
            score = sum(weight * (count / (count + 1)) for count, weight in zip(counts, weights)) * (
                1 + sum(1 for count in counts if count)
            )
            scored.append((-score, index))
        scored.sort()
        chosen = [index for score, index in scored if score < 0]
        if not chosen:
            chosen = list(range(len(pieces)))
    else:
        chosen = list(range(len(pieces)))
    kept, used = [], 0
    for index in chosen:
        title, piece = pieces[index]
        block = piece if not title or piece.startswith(title) else f"{title}\n{piece}"
        if used and used + len(block) > budget:
            break
        kept.append((index, block[:budget]))
        used += len(block)
    return "\n…\n".join(block for _, block in sorted(kept))


def look(folders, request, check):
    """Find what a question is about in these folders. `check` raises Stopped
    as soon as the person's choice, the policy or the time says so."""
    words = request["words"]
    names = [name.lower() for name in request["files"]]
    stems = [stem(word) for word in words]
    found, complete = [], True
    for folder in folders:
        try:
            check()
            if not root_ready(folder):
                complete = False
                continue
            for relative, size, changed in walk(folder["path"], check):
                found.append((folder, relative, size, changed))
        except Stopped as stopped:
            if str(stopped) == "choice":
                raise
            complete = False

    if request["list"]:
        return _listing(folders, found, complete)

    def name_hits(relative):
        spoken = re.sub(r"[\W_]+", " ", relative.lower())
        return [1 if re.search(rf"(?<!\w){re.escape(word)}", spoken) else 0 for word in stems]

    def asked_for(relative):
        base = relative.rsplit("/", 1)[-1].lower()
        bare = re.sub(r"[\W_]+", " ", base.rsplit(".", 1)[0]).strip()
        for name in names:
            if base == name or bare == re.sub(r"[\W_]+", " ", name.rsplit(".", 1)[0] if "." in name else name).strip():
                return True
        return False

    rows = []
    for folder, relative, size, changed in found:
        readable = file_type(relative) in TEXT_TYPES and 0 < size <= MAX_TEXT_BYTES
        rows.append({
            "folder": folder, "file": relative, "size": size, "changed": changed, "readable": readable,
            "hits": name_hits(relative), "asked": asked_for(relative), "counts": [0] * len(stems),
        })
    rows.sort(key=lambda row: (
        not row["asked"], -sum(row["hits"]), file_type(row["file"]) not in PROSE_TYPES, -row["changed"],
    ))

    texts = [row for row in rows if row["readable"]] if stems else []
    looked = 0

    def count(row):
        check()
        text = read_text(row["folder"]["path"], row["file"])
        if text is not None:
            lower = text.lower()
            row["counts"] = [min(50, lower.count(word)) for word in stems]
        return True

    if texts:
        with concurrent.futures.ThreadPoolExecutor(READERS) as pool:
            # In blocks, so that a stop is noticed and nothing piles up.
            for start in range(0, len(texts), 256):
                block = [pool.submit(count, row) for row in texts[start:start + 256]]
                out_of_time = False
                for job in block:
                    try:
                        looked += bool(job.result())
                    except Stopped as stopped:
                        if str(stopped) == "choice":
                            raise
                        out_of_time = True
                if out_of_time:
                    complete = False
                    break

    total = len(rows) or 1
    weights = []
    for index in range(len(stems)):
        holding = sum(1 for row in rows if row["counts"][index] or row["hits"][index])
        weights.append(math.log(1 + total / (1 + holding)))

    def score(row):
        # A word counts for less in a long file, which mentions everything once.
        slack = 0.8 + 0.8 * min(row["size"] / 20_000, 8)
        value = sum(
            weight * (tally / (tally + slack) + 1.2 * hit)
            for weight, tally, hit in zip(weights, row["counts"], row["hits"])
        )
        covered = sum(1 for tally, hit in zip(row["counts"], row["hits"]) if tally or hit)
        value *= (covered / len(stems)) ** 1.5 if stems else 1
        if file_type(row["file"]) in PROSE_TYPES:
            value *= 1.3
        return value + (100 if row["asked"] else 0)

    # The first pass is quick and takes "art" in "start". The likeliest files are
    # read again for whole word beginnings.
    for row in sorted(rows, key=score, reverse=True)[:RECHECKED] if stems else ():
        if any(row["counts"]):
            check(finishing=True)
            text = read_text(row["folder"]["path"], row["file"])
            row["counts"] = _counts(text, stems) if text is not None else [0] * len(stems)
            row["sure"] = True
    likely = [row for row in rows if row.get("sure") or not any(row["counts"])]
    ranked = sorted(((score(row), row) for row in likely), key=lambda pair: (-pair[0], -pair[1]["changed"]))
    best = ranked[0][0] if ranked else 0
    # A file with only the commonest word of several is not about the question.
    keep = [row for value, row in ranked if value > 0 and value >= best * 0.35][:MAX_MATCHES]
    named = [row for row in keep if row["asked"]]
    if named and not (stems and any(any(row["counts"]) for row in keep if not row["asked"])):
        keep = named[:3]

    matches, left = [], MAX_REPLY_CHARS
    for index, row in enumerate(keep):
        check(finishing=True)
        text = None
        if row["readable"] and left > 400:
            share = min(left, 3_800 if index == 0 else 1_300)
            whole = read_text(row["folder"]["path"], row["file"])
            if whole is not None:
                text = excerpt(without_private(whole), stems, weights, share) or None
                left -= len(text or "")
        matches.append({
            "folder": row["folder"]["id"],
            "file": row["file"][:300],
            "changed": datetime.fromtimestamp(row["changed"], timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "text": text,
        })
    return {"matches": matches, "entries": [], "files": len(found), "looked": looked, "complete": complete}


def _listing(folders, found, complete):
    entries = []
    for folder in folders:
        top = {}
        for owner, relative, _size, _changed in found:
            if owner is folder:
                head, _, rest = relative.partition("/")
                top[head] = top.get(head, 0) + 1 if rest else None
        ordered = sorted(top, key=lambda name: (top[name] is None, name.lower()))
        entries += [
            {"folder": folder["id"], "name": name[:120], "files": top[name]} for name in ordered[: 40 // len(folders)]
        ]
    return {"matches": [], "entries": entries, "files": len(found), "looked": 0, "complete": complete}


# ---------------------------------------------------------------- the site


def parse_policy(value):
    if not isinstance(value, dict) or type(value.get("revision")) is not int or value["revision"] < 1:
        return None
    allowed = {}
    for row in value.get("allowed") if isinstance(value.get("allowed"), list) else []:
        if (
            isinstance(row, dict)
            and isinstance(row.get("id"), str)
            and OPAQUE.fullmatch(row["id"])
            and isinstance(row.get("expiresAt"), (int, float))
            and isinstance(row.get("except"), list)
            and row["id"] not in allowed
        ):
            allowed[row["id"]] = {"until": row["expiresAt"] / 1000, "except": frozenset(map(str, row["except"]))}
    return {"revision": value["revision"], "allowed": allowed}


def parse_request(value):
    """A question from the site, or None. Anything unexpected is refused."""
    if not isinstance(value, dict):
        return None
    plain = {"id", "epoch", "persona", "folders", "words", "files", "list", "seconds"}
    if set(value) != plain:
        return None

    def texts(key, limit, longest):
        rows = value[key]
        return (
            isinstance(rows, list)
            and len(rows) <= limit
            and all(isinstance(row, str) and 0 < len(row) <= longest and "\0" not in row for row in rows)
        )

    if (
        not all(isinstance(value[key], str) for key in ("id", "epoch", "persona"))
        or not OPAQUE.fullmatch(value["id"])
        or not PERSONA.fullmatch(value["persona"])
        or not texts("folders", MAX_FOLDERS, 40)
        or not value["folders"]
        or not all(OPAQUE.fullmatch(row) for row in value["folders"])
        or len(set(value["folders"])) != len(value["folders"])
        or not texts("words", 8, 40)
        or not texts("files", 3, 120)
        or type(value["list"]) is not bool
        or type(value["seconds"]) is not int
        or not 1 <= value["seconds"] <= 60
    ):
        return None
    return value


class Reader:
    def __init__(self, post, registry_file=None, clock=time.monotonic, wall=time.time):
        self.post = post
        self.registry_file = Path(registry_file or registry_path())
        self.clock, self.wall = clock, wall
        self.epoch = secrets.token_hex(12)
        self.lock = threading.Lock()
        self.policy, self.policy_at = None, 0.0
        self.registry, self.registry_stamp = load_registry(self.registry_file), None
        self.work = queue.Queue(maxsize=4)

    def refresh_registry(self):
        try:
            info = os.stat(self.registry_file)
            stamp = (info.st_mtime_ns, info.st_size)
        except OSError:
            stamp = None
        if stamp != self.registry_stamp:
            registry = load_registry(self.registry_file)
            with self.lock:
                self.registry, self.registry_stamp = registry, stamp

    def allowed(self, folder_id, persona):
        """The folder, only while the newest choices still open it to this companion."""
        with self.lock:
            policy, age = self.policy, self.clock() - self.policy_at
            folder = next((row for row in self.registry["folders"] if row["id"] == folder_id), None)
        if policy is None or age > POLICY_FRESH_S or folder is None:
            return None
        grant = policy["allowed"].get(folder_id)
        if grant is None or grant["until"] <= self.wall() or persona in grant["except"]:
            return None
        return folder

    def report(self):
        with self.lock:
            registry, policy = self.registry, self.policy
        known = {row["id"] for row in registry["folders"]}
        return {
            "host": registry["host"],
            "name": HOST_NAME,
            "epoch": self.epoch,
            "revision": registry["revision"],
            "folders": [
                {"id": row["id"], "name": row["name"], "ready": root_ready(row)} for row in registry["folders"]
            ],
            "policyRevision": policy["revision"] if policy else 0,
            "confirmed": sorted(known & set(policy["allowed"])) if policy else [],
            "wait": POLL_WAIT_S,
        }

    def poll(self):
        self.refresh_registry()
        data = self.post("/api/serendipity/host/poll", self.report(), POLL_WAIT_S + 15)
        policy = parse_policy(data.get("policy"))
        with self.lock:
            # No readable choices means nothing is open.
            self.policy, self.policy_at = policy, self.clock()
        for value in data.get("requests") or []:
            request = parse_request(value)
            if request is None or request["epoch"] != self.epoch:
                continue
            try:
                self.work.put_nowait((request, self.clock() + min(request["seconds"], SEARCH_S)))
            except queue.Full:
                self.answer(request, {"state": "busy"})

    def answer(self, request, outcome):
        with self.lock:
            host = self.registry["host"]
        body = {"host": host, "epoch": self.epoch, "request": request["id"], "outcome": outcome}
        try:
            self.post("/api/serendipity/host/result", body, 20)
        except (OSError, ValueError) as error:
            log(f"an answer could not be delivered ({type(error).__name__})")

    def handle(self, request, until):
        def permitted():
            return [self.allowed(folder_id, request["persona"]) for folder_id in request["folders"]]

        def check(finishing=False):
            if not all(permitted()):
                raise Stopped("choice")
            if not finishing and self.clock() > until:
                raise Stopped("time")

        started = self.clock()
        folders = permitted()
        if not all(folders):
            return {"state": "denied"}
        try:
            found = look(folders, request, check)
            check(finishing=True)
        except Stopped as stopped:
            return {"state": "denied" if str(stopped) == "choice" else "slow"}
        except Exception as error:  # one odd file never ends the reader
            log(f"a search failed ({type(error).__name__})")
            return {"state": "failed"}
        log(
            f"searched {len(folders)} folder(s): {found['looked']} of {found['files']} files read, "
            f"{len(found['matches'])} kept, {self.clock() - started:.1f}s"
        )
        return {"state": "ok", **found}

    def work_loop(self):
        while True:
            request, until = self.work.get()
            self.answer(request, self.handle(request, until))


def site_post(token):
    def post(path, body, timeout):
        request = urllib.request.Request(BASE_URL + path, data=json.dumps(body).encode(), method="POST")
        request.add_header("Content-Type", "application/json")
        request.add_header("Authorization", f"Bearer {token}")
        request.add_header("User-Agent", "kr-folders/1")
        with urllib.request.urlopen(request, timeout=timeout) as response:
            value = json.loads(response.read().decode() or "null")
        if not isinstance(value, dict) or value.get("success") is not True or not isinstance(value.get("data"), dict):
            raise ValueError("unexpected answer from the site")
        return value["data"]

    return post


def _own_stamp():
    return os.stat(__file__).st_mtime_ns


def _new_code_ready():
    try:
        compile(Path(__file__).read_text(encoding="utf-8"), __file__, "exec")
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


def run():
    token = os.environ.get("KR_RELAY_TOKEN", "").strip()
    if not token:
        log("KR_RELAY_TOKEN is not set, so the site can't be asked. Run: folder_agent.py setup")
        time.sleep(300)
        return 1
    lock = only_one(registry_path().with_suffix(".lock"))
    if lock is None:
        log("another copy is still running, trying again shortly")
        time.sleep(30)
        return 1
    reader = Reader(site_post(token))
    threading.Thread(target=reader.work_loop, name="folder-search", daemon=True).start()
    log(f"started with {len(reader.registry['folders'])} folder(s) on the list")
    stamp, failures = _own_stamp(), 0
    while True:
        try:
            reader.poll()
            if failures:
                log("the site is answering again")
            failures = 0
        except (OSError, ValueError, KeyError) as error:
            failures += 1
            if failures in (1, 10) or failures % 100 == 0:
                code = f" {error.code}" if isinstance(error, urllib.error.HTTPError) else ""
                log(f"the site did not take the last check-in ({type(error).__name__}{code})")
            time.sleep(min(60, 3 * failures))
        # A git pull brings new code here; PM2 starts it again at once.
        if _own_stamp() != stamp and _new_code_ready():
            log("newer code is here, starting again")
            return 0


# ---------------------------------------------------------------- setting up


def safety_check():
    """Proves on this computer that a shortcut out of a folder is not followed."""
    with tempfile.TemporaryDirectory() as raw:
        base = Path(os.path.realpath(raw))
        inner, outer = base / "allowed", base / "outside"
        inner.mkdir()
        outer.mkdir()
        (inner / "note.txt").write_text("lighthouse inside", encoding="utf-8")
        (outer / "other.txt").write_text("lighthouse outside", encoding="utf-8")
        link = inner / "shortcut"
        if os.name == "nt":
            made = subprocess.run(["cmd", "/d", "/c", "mklink", "/J", str(link), str(outer)],
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False).returncode == 0
        else:
            link.symlink_to(outer, target_is_directory=True)
            made = True
        try:
            request = {"words": ["lighthouse"], "files": [], "list": False}
            found = look([{"id": "f", "path": str(inner)}], request, lambda finishing=False: None)
            return (
                made
                and [row["file"] for row in found["matches"]] == ["note.txt"]
                and read_text(str(inner), "shortcut/other.txt") is None
            )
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


def pick_folders():
    """Offer folders from the ordinary Windows folder window until Cancel."""
    try:
        import tkinter
        from tkinter import filedialog, messagebox

        window = tkinter.Tk()
        window.withdraw()
        window.attributes("-topmost", True)
    except Exception:
        print("The folder window can't open here. Use: folder_agent.py add \"D:\\Your folder\"")
        return
    print("A folder window is open. Pick a folder to offer, as often as you like, then press Cancel.")
    while True:
        chosen = filedialog.askdirectory(parent=window, mustexist=True,
                                         title="Offer Serendipity a folder (Cancel when you're done)")
        if not chosen:
            break
        try:
            print(f"  offered: {offer_folder(os.path.normpath(chosen))['name']}")
        except Refused as refused:
            print(f"  not offered: {refused}")
            messagebox.showinfo("Not offered", str(refused), parent=window)
    window.destroy()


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
    time.sleep(4)
    shown = subprocess.run([pm2, "pid", PM2_NAME], cwd=HERE, env=settings, capture_output=True, text=True,
                           timeout=30, check=False).stdout
    if not re.search(r"^\s*[1-9]\d*\s*$", shown, re.M):
        print("PM2 started the reader but it did not stay up. Paste this back.")
        return False
    if not call("save"):
        print("The reader is running, but PM2 didn't save it, so it may not come back after a restart.")
    return True


def check_in(token):
    """One check-in with the site, to see that it knows this computer."""
    reader = Reader(site_post(token))
    report = {**reader.report(), "wait": 0}
    try:
        reader.post("/api/serendipity/host/poll", report, 30)
        return True
    except urllib.error.HTTPError as error:
        reason = {401: "the saved relay key was refused", 403: "the saved relay key was refused",
                  404: "the site isn't updated yet"}.get(error.code, f"it answered {error.code}")
    except (OSError, ValueError):
        reason = "it didn't answer"
    print(f"Kind Robots: {reason}.")
    return False


def show_list():
    folders = load_registry()["folders"]
    print("Offered on this computer:" if folders else "No folders are offered yet.")
    for row in folders:
        print(f"  {row['name']}  ({row['path']})" + ("" if root_ready(row) else "  not there right now"))


def setup():
    if not safety_check():
        print("STOPPED: the safety check failed, so nothing was started. Paste this back.")
        return 1
    print("Safety check: passed. Shortcuts that lead out of a folder are not followed.")
    registry = load_registry()
    if not registry_path().exists():
        save_registry(registry)
        for name, path in SUGGESTED:
            if os.path.isdir(path):
                try:
                    offer_folder(path, name)
                except Refused as refused:
                    print(f"  {name}: {refused}")
    pick_folders()
    show_list()
    token = _saved_setting("KR_RELAY_TOKEN")
    if not token:
        print("STOPPED: this Windows account has no saved relay key, so the reader was not started.")
        return 1
    known = check_in(token)
    started = start_with_pm2(token)
    print("READER: " + ("running" if started else "not running") + "; KIND ROBOTS: "
          + ("knows this computer" if known else "not reached"))
    if started and known:
        print("Nothing is open to her yet. Turn folders on at "
              "https://kindrobots.org/admin/serendipity?panel=connections")
    return 0 if started and known else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="Reads the folders Silas allowed, for Serendipity.")
    parser.add_argument("command", nargs="?", default="run", choices=["run", "setup", "pick", "add", "list", "remove"])
    parser.add_argument("target", nargs="?")
    parser.add_argument("--name")
    options = parser.parse_args(argv)
    try:
        if options.command == "run":
            return run()
        if options.command == "setup":
            return setup()
        if options.command == "pick":
            pick_folders()
        elif options.command in ("add", "remove") and not options.target:
            parser.error("name the folder")
        elif options.command == "add":
            print(f"offered: {offer_folder(options.target, options.name)['name']}. "
                  "It stays closed until you turn it on.")
        elif options.command == "remove":
            withdraw_folder(options.target)
        show_list()
        return 0
    except Refused as refused:
        print(str(refused))
        return 1


if __name__ == "__main__":
    sys.exit(main())
