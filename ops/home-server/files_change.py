"""Changes and programs, in the folders Silas gave Serendipity full access to
(serendipity/t-067). Nothing here decides whether she may: folder_agent.py
checks the grant first and passes the real folder it covers.

Every change keeps what was there before for 30 days, on the same drive, so
that "undo that" can put it back. Each one has a key, and a key runs once.
"""

import hashlib
import json
import os
import re
import shutil
import signal
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

import files_index as fx

HERE = os.path.dirname(os.path.abspath(__file__))
KEPT = ".kindrobots-kept"
KEEP_DAYS = 30
MAX_WRITE_CHARS = 200_000
RUN_SECONDS = 30 * 60
OUTPUT_CHARS = 3_000
WINDOWS_NAMES = re.compile(r"^(?:con|prn|aux|nul|com\d|lpt\d)(?:\.|$)", re.I)
SECRET_SETTING = re.compile(r"TOKEN|SECRET|PASSW|API_?KEY|CREDENTIAL|DATABASE_URL", re.I)
PLAIN_ARGUMENT = re.compile(r"[\w .,:=@+\\/-]{0,200}")


class No(Exception):
    """Why a change was not made, in words for the person."""


def fold(path):
    return os.path.normcase(os.path.normpath(path))


def inside(path, root):
    path, root = fold(path), fold(root)
    return path == root or path.startswith(root.rstrip("\\/") + os.sep)


def _digest(path):
    found = hashlib.sha256()
    with open(fx.io_path(path), "rb") as handle:
        for part in iter(lambda: handle.read(1 << 20), b""):
            found.update(part)
    return found.hexdigest()


def real_target(folder, relative, new=False):
    """The one real path a change may touch. The way to it can't leave the
    folder through a link, and it is never a link itself."""
    parts = relative.split("/") if relative else []
    if any(part in ("", ".", "..") or re.search(r'[<>:"|?*\\\x00-\x1f]', part) or part != part.rstrip(" .")
           or WINDOWS_NAMES.match(part) for part in parts):
        raise No("That isn't a name a file can have.")
    path = os.path.join(folder, *parts)
    if fx.left_out(path):
        raise No("You've kept that away from me, so I left it alone.")
    above = os.path.dirname(path) if parts else path
    while new and not os.path.lexists(fx.io_path(above)) and inside(above, folder):
        above = os.path.dirname(above)
    real = os.path.realpath(above)
    if not inside(real, os.path.realpath(folder)) or fold(real) != fold(os.path.realpath(folder) + above[len(folder):]):
        raise No("The way to that goes through a shortcut, so I left it alone.")
    if os.path.lexists(fx.io_path(path)) and fx.links_elsewhere(os.lstat(fx.io_path(path))):
        raise No("That is a shortcut to somewhere else, so I left it alone.")
    if any(part.lower() in (KEPT, ".git") for part in Path(path).parts):
        raise No("That is part of how the folder keeps its history, so I leave it alone.")
    if inside(path, HERE):
        raise No("That folder holds the program that checks what I may do, so I can't change it.")
    return path


def holds_left_out(path):
    """Whether something he keeps away from her lies inside this folder."""
    if not os.path.isdir(fx.io_path(path)):
        return False
    return any(
        fx.left_out(os.path.join(path, os.path.relpath(here, fx.io_path(path)), name))
        for here, folders, files in os.walk(fx.io_path(path))
        for name in folders + files
    )


class Changes:
    def __init__(self, ledger, private_text):
        Path(ledger).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(ledger, timeout=20, isolation_level=None, check_same_thread=False)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS changes(key TEXT PRIMARY KEY, at REAL NOT NULL, kind TEXT NOT NULL, "
            "state TEXT NOT NULL, detail TEXT NOT NULL)"
        )
        # Whatever was under way when this program stopped has no one to report to.
        self.db.execute("UPDATE changes SET state='lost' WHERE state IN ('running','started')")
        self.private_text = private_text
        self.lock = threading.RLock()

    # the ledger

    def known(self, key):
        row = self.db.execute("SELECT kind, state, detail FROM changes WHERE key=?", (key,)).fetchone()
        return {"kind": row[0], "state": row[1], **json.loads(row[2])} if row else None

    def _claim(self, key, kind, detail):
        self.db.execute("INSERT INTO changes VALUES(?,?,?,?,?)", (key, time.time(), kind, "started", json.dumps(detail)))

    def _settle(self, key, state, detail):
        self.db.execute("UPDATE changes SET state=?, detail=? WHERE key=?", (state, json.dumps(detail), key))

    def _keep(self, root, key, path, move):
        """Set the old version aside on the same drive."""
        shelf = os.path.join(root, KEPT, re.sub(r"\W", "", key))
        try:
            os.makedirs(fx.io_path(shelf), exist_ok=True)
            kept = os.path.join(shelf, os.path.basename(path))
            if move:
                os.rename(fx.io_path(path), fx.io_path(kept))
            else:
                shutil.copy2(fx.io_path(path), fx.io_path(kept))
        except OSError as error:
            raise No(f"I couldn't set the old version aside ({type(error).__name__}), so I changed nothing.") from error
        return kept

    @staticmethod
    def _write(path, text):
        draft = f"{path}.kr-new"
        with open(fx.io_path(draft), "xb") as handle:
            handle.write(text)
        os.replace(fx.io_path(draft), fx.io_path(path))

    # one change

    def do(self, key, kind, work):
        with self.lock:
            before = self.known(key)
            if before:
                return before
            self._claim(key, kind, {})
            try:
                detail = work()
            except No as no:
                self._settle(key, "refused", {"why": str(no)})
            except OSError as error:
                why = "it is open in another program or closed to me" if isinstance(error, PermissionError) else (
                    f"the drive said no ({type(error).__name__})")
                self._settle(key, "refused", {"why": f"I couldn't, because {why}."})
            else:
                self._settle(key, detail.pop("state", "done"), detail)
            return self.known(key)

    def create(self, key, path, text):
        def work():
            if os.path.lexists(fx.io_path(path)):
                raise No("There is already something with that name.")
            if len(text) > MAX_WRITE_CHARS:
                raise No("That is too much text for one file.")
            made = os.path.dirname(path)
            fresh = None
            while not os.path.isdir(fx.io_path(made)):
                fresh, made = made, os.path.dirname(made)
            os.makedirs(fx.io_path(os.path.dirname(path)), exist_ok=True)
            self._write(path, text.encode("utf-8"))
            return {"path": path, "after": _digest(path), "fresh": fresh}

        return self.do(key, "create", work)

    def make_folder(self, key, path):
        def work():
            if os.path.lexists(fx.io_path(path)):
                raise No("There is already something with that name.")
            os.makedirs(fx.io_path(path))
            return {"path": path}

        return self.do(key, "folder", work)

    def edit(self, key, root, path, edits, add):
        """Exact replacements, each of which must fit in one place, or words
        added at the end. The rest of the file stays byte for byte."""
        def work():
            info = os.stat(fx.io_path(path))
            if info.st_size > fx.MAX_TEXT_BYTES or fx.file_type(path) in fx.DOC_TYPES:
                raise No("I can only change files made of plain text.")
            raw = Path(fx.io_path(path)).read_bytes()
            for encoding in ("utf-8", "cp1252"):
                try:
                    text = raw.decode(encoding)
                    break
                except UnicodeDecodeError:
                    continue
            else:
                raise No("I can only change files made of plain text.")
            if "\0" in text:
                raise No("I can only change files made of plain text.")
            ending = "\r\n" if "\r\n" in text else "\n"
            fit = lambda value: value.replace("\r\n", "\n").replace("\n", ending)
            for edit in edits:
                find = fit(edit["find"])
                if text.count(find) != 1:
                    raise No("I couldn't tell exactly which part to change, so I changed nothing.")
                new = fit(edit["replace"])
                if not new and f"{ending}{find}{ending}" in f"{ending}{text}{ending}":
                    # A line that goes takes its line break with it.
                    find = find + ending if text.count(find + ending) else ending + find
                text = text.replace(find, new, 1)
            if add:
                text += ("" if not text or text.endswith("\n") else ending) + fit(add) + ending
            try:
                new = text.encode(encoding)
            except UnicodeEncodeError:
                new = text.encode("utf-8")
            if new == raw:
                raise No("It already says that, so there was nothing to change.")
            kept = self._keep(root, key, path, move=False)
            self._write(path, new)
            return {"path": path, "kept": kept, "after": _digest(path)}

        return self.do(key, "edit", work)

    def move(self, key, path, to):
        def work():
            if os.path.lexists(fx.io_path(to)):
                raise No("There is already something with that name there.")
            if inside(to, path):
                raise No("A folder can't go inside itself.")
            os.makedirs(fx.io_path(os.path.dirname(to)), exist_ok=True)
            shutil.move(fx.io_path(path), fx.io_path(to))
            return {"path": to, "from": path}

        return self.do(key, "move", work)

    def copy(self, key, path, to):
        def work():
            if os.path.lexists(fx.io_path(to)):
                raise No("There is already something with that name there.")
            if inside(to, path):
                raise No("A folder can't go inside itself.")
            os.makedirs(fx.io_path(os.path.dirname(to)), exist_ok=True)
            if os.path.isdir(fx.io_path(path)):
                shutil.copytree(fx.io_path(path), fx.io_path(to), symlinks=True)
                return {"path": to, "from": path}
            shutil.copy2(fx.io_path(path), fx.io_path(to))
            return {"path": to, "from": path, "after": _digest(to)}

        return self.do(key, "copy", work)

    def delete(self, key, root, path):
        def work():
            if inside(HERE, path):
                raise No("That folder holds the program that checks what I may do, so I can't delete it.")
            return {"path": path, "kept": self._keep(root, key, path, move=True)}

        return self.do(key, "delete", work)

    def last(self, keys):
        """The newest of these that changed something and still stands."""
        for key in keys:
            row = self.known(key)
            if row and row["state"] == "done" and row["kind"] not in ("undo", "run"):
                return key, row
        return None, None

    def undo(self, key, target, row, root):
        def work():
            path, kept = row["path"], row.get("kept")
            there = os.path.lexists(fx.io_path(path))
            if row["kind"] == "delete":
                if there:
                    raise No("Something new has that name now, so I left both alone.")
                os.makedirs(fx.io_path(os.path.dirname(path)), exist_ok=True)
                os.rename(fx.io_path(kept), fx.io_path(path))
            elif row["kind"] == "move":
                if not there or os.path.lexists(fx.io_path(row["from"])):
                    raise No("Things moved again since then, so I left it alone.")
                os.makedirs(fx.io_path(os.path.dirname(row["from"])), exist_ok=True)
                shutil.move(fx.io_path(path), fx.io_path(row["from"]))
                path = row["from"]
            elif not there or (row.get("after") and _digest(path) != row["after"]):
                raise No("It changed again since then, so I left it alone.")
            elif row["kind"] == "edit":
                self._write(path, Path(fx.io_path(kept)).read_bytes())
            else:  # something that was made: set it aside as well
                self._keep(root, key, path, move=True)
                fresh = row.get("fresh")
                spot = os.path.dirname(path)
                while fresh and inside(spot, fresh):
                    try:
                        os.rmdir(fx.io_path(spot))  # only while empty
                    except OSError:
                        break
                    spot = os.path.dirname(spot)
            self.db.execute("UPDATE changes SET state='undone' WHERE key=?", (target,))
            return {"path": path, "undid": row["kind"]}

        return self.do(key, "undo", work)

    # programs

    @staticmethod
    def command(path, arguments):
        kind = fx.file_type(path)
        folder = os.path.dirname(path)
        if kind == "py":
            for own in (".venv", "venv"):
                python = os.path.join(folder, own, *(("Scripts", "python.exe") if os.name == "nt" else ("bin", "python")))
                if os.path.isfile(python):
                    return [python, path, *arguments]
            return [sys.executable, path, *arguments]
        if kind in ("js", "mjs", "cjs"):
            return [shutil.which("node") or "node", path, *arguments]
        if kind == "ps1":
            return [shutil.which("powershell") or "powershell", "-NoProfile", "-NonInteractive",
                    "-ExecutionPolicy", "Bypass", "-File", path, *arguments]
        if kind in ("bat", "cmd") and os.name == "nt":
            if re.search(r'[&%^!"|<>]', path):
                raise No("Its folder's name has characters that Windows would misread, so I didn't run it.")
            return [path, *arguments]
        if kind == "sh" and os.name != "nt":
            return ["sh", path, *arguments]
        if kind == "exe" and os.name == "nt":
            return [path, *arguments]
        raise No("I don't know how to run that kind of file.")

    def run(self, key, path, arguments, script=None):
        """Start a program without a shell. It gets its own folder, none of the
        keys this process holds, and half an hour."""
        def work():
            if not all(PLAIN_ARGUMENT.fullmatch(argument) for argument in arguments):
                raise No("Those extra words have characters I won't pass to a program.")
            if any(fx.left_out(argument) for argument in arguments):
                raise No("You've kept that away from me, so I left it alone.")
            if script is not None:
                npm = shutil.which("npm.cmd") or shutil.which("npm")
                listed = json.loads(Path(fx.io_path(path)).read_text(encoding="utf-8")).get("scripts", {})
                if not npm or script not in listed or not re.fullmatch(r"[\w:.-]{1,60}", script):
                    raise No("That project has no script with that name.")
                command = [npm, "run", script, *(["--", *arguments] if arguments else [])]
            else:
                command = self.command(path, arguments)
            settings = {name: value for name, value in os.environ.items() if not SECRET_SETTING.search(name)}
            log = Path(self.db.execute("PRAGMA database_list").fetchone()[2]).parent / "runs" / f"{key}.log"
            log.parent.mkdir(exist_ok=True)
            handle = open(log, "wb")
            try:
                process = subprocess.Popen(
                    command, cwd=os.path.dirname(path), env=settings, stdin=subprocess.DEVNULL, stdout=handle,
                    stderr=subprocess.STDOUT, creationflags=0x08000000 if os.name == "nt" else 0,
                    start_new_session=os.name != "nt",
                )
            finally:
                handle.close()
            detail = {"path": path, "log": str(log), "started": time.time()}
            threading.Thread(target=self._watch, args=(key, process, detail), daemon=True).start()
            return {"state": "running", **detail}

        return self.do(key, "run", work)

    def _watch(self, key, process, detail):
        try:
            code = process.wait(RUN_SECONDS)
            state = "done"
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL, check=False)
            else:
                os.killpg(process.pid, signal.SIGKILL)
            code, state = process.wait(), "stopped"
        with self.lock:
            self._settle(key, state, {**detail, "code": code, "took": round(time.time() - detail["started"], 1)})

    def output(self, row):
        try:
            raw = Path(row["log"]).read_bytes()[-20_000:]
        except (OSError, KeyError):
            return ""
        text = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", raw.decode("utf-8", "replace")).replace("\r\n", "\n")
        return self.private_text(text).strip()[-OUTPUT_CHARS:]

    def tidy(self, roots, now=None):
        """Let go of what was set aside more than 30 days ago, and nothing else."""
        limit = (now or time.time()) - KEEP_DAYS * 86_400
        rows = self.db.execute("SELECT key, detail FROM changes WHERE at<? AND state IN ('done','undone')", (limit,))
        for key, detail in rows.fetchall():
            log = json.loads(detail).get("log")
            shelves = [os.path.join(root, KEPT, re.sub(r"\W", "", key)) for root in roots]
            for shelf in shelves:
                if os.path.isdir(fx.io_path(shelf)):
                    shutil.rmtree(fx.io_path(shelf), ignore_errors=True)
            if log and os.path.isfile(log):
                os.remove(log)
            self.db.execute("UPDATE changes SET state='gone' WHERE key=?", (key,))
