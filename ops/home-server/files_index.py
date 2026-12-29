"""The map of every drive that Serendipity searches (serendipity/t-067).

`folder_agent.py index` keeps it, as a quiet background process. It knows each
file's name, size and date, and which words are in the ones made of text. The
map stays on this computer and holds no readable text: a search uses it to pick
files, and then reads those files themselves.
"""

import functools
import hashlib
import html
import io
import json
import os
import re
import shutil
import sqlite3
import stat
import time
import xml.etree.ElementTree as ElementTree
import zipfile
from pathlib import Path

MAX_TEXT_BYTES = 1_000_000
MAX_DOC_BYTES = 40_000_000
MAX_DOC_CHARS = 400_000
MAX_WORDS_CHARS = 300_000
MAX_PDF_PAGES = 60
MAX_DEPTH = 40
MIN_FREE_BYTES = 10_000_000_000
MAX_MAP_BYTES = 8_000_000_000

TEXT_TYPES = frozenset(
    "md mdx markdown txt text rst org log csv tsv json jsonl yaml yml toml ini cfg conf xml html htm "
    "css scss js mjs cjs ts tsx jsx vue svelte py ps1 psm1 bat cmd sh sql prisma graphql cs cpp cc c h "
    "hpp java kt go rs rb php lua usf ush gd shader glsl wgsl tex srt vtt fountain nfo uproject".split()
)
DOC_TYPES = frozenset("docx docm pptx xlsx xlsm odt ods odp epub pdf rtf".split())
PROSE_TYPES = frozenset("md mdx markdown txt text rst org fountain docx odt rtf pdf epub".split())
# Left out of the map: made by programs in the hundreds of thousands. A file in
# one can still be opened by its full path.
UNMAPPED = frozenset(
    "node_modules .git __pycache__ site-packages $recycle.bin winsxs deriveddatacache intermediate "
    "gpucache shadercache dxcache .kindrobots-kept .nuxt .output .next .cache".split()
) | {"system volume information", "code cache", "windows.old", "$windows.~bt"}
# On the map, but a match here ranks behind the person's own files.
QUIET = re.compile(
    r"(?:^|/)(?:windows|program files(?: \(x86\))?|programdata|appdata|dist|build|vendor|venv|\.venv|"
    r"steamapps|cache|caches|logs|saved|engine|metadata)(?:/|$)",
    re.I,
)
PRIVATE_NAME = re.compile(
    r"(?:^|[^a-z])(?:secrets|credentials?|passwords?|passwd|passphrases?|api[-_ ]?keys?|"
    r"private[-_ ]?keys?|recovery[-_ ]?(?:codes?|keys?|phrases?)|seed[-_ ]?phrases?|2fa)(?:[^a-z]|$)"
    r"|^id_(?:rsa|dsa|ecdsa|ed25519)"
    r"|^(?:login data|cookies|web data|local state|key[34]\.db|logins\.json|wp-config\.php|acme\.json|\.netrc|_netrc|\.npmrc|\.pypirc|"
    r"\.git-credentials|hosts\.yml|consolehost_history\.txt)$"
    r"|\.(?:pem|key|pfx|p12|kdbx?|keystore|jks|ppk|asc|gpg|pgp|ovpn|rdp|env)$"
    r"|^\.env(?:\.|$)|\.env\.",
    re.I,
)
PRIVATE_FOLDER = re.compile(r"(?:^|/)(?:\.ssh|\.gnupg|\.aws|\.azure|\.kube|\.secrets|secrets|credentials|vault|vaultwarden|protect|"
                            r"microsoft/credentials|microsoft/vault)(?:/|$)", re.I)

# Names that are kept away from her altogether, wherever they lie: not listed,
# not on the map, not read and not changed. This file is public, so the names
# stand here as digests: words by themselves, and pieces of a longer word with
# their length. `apart_digest` makes one.
APART_WORDS = frozenset({"96293e4d42f6dd6c"})
APART_PIECES = {"a87e92c10691d60a": 5}
APART_LABELS = ("the business you keep separate",)

LINK_TAGS = (0xA000000C, 0xA0000003)  # a symbolic link, a junction or mount
NOT_HERE = 0x1000 | 0x40000 | 0x400000  # kept in the cloud, not on this disk


def io_path(path):
    """The spelling Windows needs for paths longer than 260 characters."""
    if os.name != "nt" or path.startswith("\\\\?\\"):
        return path
    path = os.path.normpath(path)
    return "\\\\?\\UNC\\" + path[2:] if path.startswith("\\\\") else "\\\\?\\" + path


def apart_digest(word):
    return hashlib.sha256(f"apart:{word.lower()}".encode("utf-8", "replace")).hexdigest()[:16]


@functools.lru_cache(maxsize=200_000)
def _apart(name):
    whole = re.findall(r"[a-z]+", name.lower())
    words = {*whole, *re.findall(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+", name)}
    if any(apart_digest(word) in APART_WORDS for word in words):
        return True
    return any(
        apart_digest(word[start:start + size]) in APART_PIECES
        for size in set(APART_PIECES.values()) for word in whole for start in range(len(word) - size + 1)
    )


def left_out(path):
    return any(map(_apart, path.replace("\\", "/").split("/")))


def join(root, relative):
    return os.path.join(root, *relative.split("/")) if relative else root


def links_elsewhere(info):
    return stat.S_ISLNK(info.st_mode) or getattr(info, "st_reparse_tag", 0) in LINK_TAGS


def not_here(info):
    return bool(getattr(info, "st_file_attributes", 0) & NOT_HERE)


def file_type(name):
    return name.rsplit(".", 1)[-1].lower() if "." in name[1:] else ""


def private(relative):
    """A file that looks like it holds keys or passwords. It is never opened."""
    folder, _, name = relative.rpartition("/")
    return bool(PRIVATE_NAME.search(name) or PRIVATE_FOLDER.search(folder))


def readable(relative, size):
    kind = file_type(relative)
    return size > 0 and not private(relative) and (
        (kind in TEXT_TYPES and size <= MAX_TEXT_BYTES) or (kind in DOC_TYPES and size <= MAX_DOC_BYTES)
    )


def scan(folder):
    """A folder's own folders and files as (name, size, changed), or None."""
    folders, files = [], []
    if left_out(folder):
        return None
    try:
        with os.scandir(io_path(folder)) as entries:
            for entry in entries:
                if left_out(os.path.join(folder, entry.name)):
                    continue
                try:
                    info = entry.stat(follow_symlinks=False)
                except OSError:
                    continue
                if links_elsewhere(info):
                    continue
                if stat.S_ISDIR(info.st_mode):
                    folders.append(entry.name)
                elif stat.S_ISREG(info.st_mode):
                    files.append((entry.name, info.st_size, int(info.st_mtime)))
    except (OSError, ValueError):
        return None
    return folders, files


# ---------------------------------------------------------------- documents


def decode(raw):
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "replace")
    if b"\0" in raw[:4096]:
        return None
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace")


def _member(archive, name):
    info = archive.getinfo(name)
    if info.file_size > MAX_DOC_BYTES:
        raise ValueError("too large")
    return archive.read(info)


def _paragraphs(raw, paragraph, words):
    lines = []
    for _, element in ElementTree.iterparse(io.BytesIO(raw)):
        if element.tag.rsplit("}", 1)[-1] in paragraph:
            line = "".join(
                "\t" if part.tag.endswith("}tab") else part.text or ""
                for part in element.iter()
                if not words or part.tag.rsplit("}", 1)[-1] in words or part.tag.endswith("}tab")
            ).strip()
            if line:
                lines.append(line)
            element.clear()
    return lines


def _in_order(names):
    return sorted(names, key=lambda name: [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", name)])


def _spreadsheet(archive):
    shared = []
    if "xl/sharedStrings.xml" in archive.namelist():
        for _, element in ElementTree.iterparse(io.BytesIO(_member(archive, "xl/sharedStrings.xml"))):
            if element.tag.endswith("}si"):
                shared.append("".join(part.text or "" for part in element.iter() if part.tag.endswith("}t")))
                element.clear()
    lines, size = [], 0
    for name in _in_order(n for n in archive.namelist() if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)):
        for _, row in ElementTree.iterparse(io.BytesIO(_member(archive, name))):
            if not row.tag.endswith("}row"):
                continue
            cells = []
            for cell in row:
                value = next((part.text for part in cell.iter() if part.tag.endswith(("}v", "}t")) and part.text), "")
                if cell.get("t") == "s" and value.isdigit() and int(value) < len(shared):
                    value = shared[int(value)]
                if value:
                    cells.append(value.strip())
            row.clear()
            if cells:
                lines.append(" | ".join(cells))
                size += len(lines[-1])
                if size > MAX_DOC_CHARS:
                    return lines
    return lines


def _plain_html(raw):
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", raw)
    text = re.sub(r"(?i)<(?:br|/p|/h\d|/li|/div|/tr)\b[^>]*>", "\n", text)
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def _plain_rtf(text):
    text = re.sub(r"\\\n|\\par[d]?\b ?", "\n", text)
    text = re.sub(r"\{\\(?:\*|fonttbl|colortbl|stylesheet|info|pict)(?:[^{}]|\{[^{}]*\})*\}", "", text)
    text = re.sub(r"\\'([0-9a-fA-F]{2})", lambda found: bytes.fromhex(found[1]).decode("cp1252", "replace"), text)
    return re.sub(r"\\[a-z]+-?\d* ?|[{}]", "", text).strip()


def document_text(kind, raw, pages=MAX_PDF_PAGES):
    """The words of a document, or None when they can't be had."""
    try:
        if kind == "rtf":
            return _plain_rtf(decode(raw) or "")[:MAX_DOC_CHARS] or None
        if kind == "pdf":
            try:
                from pypdf import PdfReader
            except ImportError:
                return None
            book = PdfReader(io.BytesIO(raw))
            parts, size = [], 0
            for page in book.pages[:pages]:
                parts.append(page.extract_text() or "")
                size += len(parts[-1])
                if size > MAX_DOC_CHARS:
                    break
            return "\n".join(parts).strip()[:MAX_DOC_CHARS] or None
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            names = archive.namelist()
            if kind in ("docx", "docm"):
                lines = _paragraphs(_member(archive, "word/document.xml"), {"p"}, {"t"})
            elif kind == "pptx":
                lines = [
                    line
                    for name in _in_order(n for n in names if re.fullmatch(r"ppt/slides/slide\d+\.xml", n))
                    for line in _paragraphs(_member(archive, name), {"p"}, {"t"})
                ]
            elif kind in ("xlsx", "xlsm"):
                lines = _spreadsheet(archive)
            elif kind == "epub":
                lines, size = [], 0
                for name in _in_order(n for n in names if n.lower().endswith((".xhtml", ".html", ".htm"))):
                    lines.append(_plain_html(_member(archive, name).decode("utf-8", "replace")).strip())
                    size += len(lines[-1])
                    if size > MAX_DOC_CHARS:
                        break
            else:
                lines = _paragraphs(_member(archive, "content.xml"), {"p", "h"}, None)
        return "\n".join(lines).strip()[:MAX_DOC_CHARS] or None
    except Exception:  # a damaged or locked document is one without words
        return None


# ---------------------------------------------------------------- the map


def spelled(relative):
    """A path as words, with FileNamesLikeThis taken apart."""
    return re.sub(r"(?<=[a-z\d])(?=[A-Z])", " ", relative)


def bare(name):
    return re.sub(r"[\W_]+", " ", name.lower()).strip()


SCHEMA = """
CREATE TABLE IF NOT EXISTS facts(name TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS dirs(id INTEGER PRIMARY KEY, place TEXT NOT NULL, path TEXT NOT NULL,
  base TEXT NOT NULL, depth INTEGER NOT NULL, seen INTEGER NOT NULL, UNIQUE(place, path));
CREATE INDEX IF NOT EXISTS dirs_base ON dirs(base);
CREATE TABLE IF NOT EXISTS files(id INTEGER PRIMARY KEY, dir INTEGER NOT NULL, name TEXT NOT NULL,
  size INTEGER NOT NULL, changed INTEGER NOT NULL, body INTEGER);
CREATE UNIQUE INDEX IF NOT EXISTS files_dir ON files(dir, name);
CREATE INDEX IF NOT EXISTS files_body ON files(body);
CREATE VIRTUAL TABLE IF NOT EXISTS names USING fts5(words, content='', tokenize='unicode61 remove_diacritics 2');
CREATE VIRTUAL TABLE IF NOT EXISTS body USING fts5(words, content='', detail=column,
  tokenize='unicode61 remove_diacritics 2');
"""


class FileMap:
    """`body` in a file row is NULL while its words wait to be read, 0 when it
    has none, and otherwise the row that holds them."""

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.path, timeout=20, isolation_level=None, check_same_thread=False)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=NORMAL")
        self.db.execute("PRAGMA cache_size=-65536")
        self.db.executescript(SCHEMA)

    def start_over(self):
        """Forget everything, words included, and leave none of it in the file."""
        self.db.execute("PRAGMA secure_delete=ON")
        for table in ("names", "body", "files", "dirs", "facts"):
            self.db.execute(f"DROP TABLE IF EXISTS {table}")
        self.db.executescript(SCHEMA)
        try:
            self.db.execute("VACUUM")
        except sqlite3.OperationalError:
            pass  # a search is open; the dropped pages were overwritten already

    def close(self):
        self.db.close()

    # facts about the map itself

    def fact(self, name, default=None):
        row = self.db.execute("SELECT value FROM facts WHERE name=?", (name,)).fetchone()
        return json.loads(row[0]) if row else default

    def note(self, name, value):
        self.db.execute("INSERT OR REPLACE INTO facts VALUES(?,?)", (name, json.dumps(value)))

    def progress(self, place):
        return self.fact(f"place:{place}", {"done": 0, "files": 0})

    # keeping it

    def _drop_files(self, where, values):
        rows = self.db.execute(
            f"SELECT f.id, d.path, f.name FROM files f JOIN dirs d ON d.id=f.dir WHERE {where}", values
        ).fetchall()
        for start in range(0, len(rows), 500):
            part = rows[start:start + 500]
            self.db.executemany(
                "INSERT INTO names(names, rowid, words) VALUES('delete', ?, ?)",
                [(key, spelled(f"{folder}/{name}")) for key, folder, name in part],
            )
            self.db.executemany("DELETE FROM files WHERE id=?", [(key,) for key, _, _ in part])

    def store(self, place, relative, files, seen):
        """Bring one folder's row up to date with what is really in it."""
        row = self.db.execute("SELECT id FROM dirs WHERE place=? AND path=?", (place, relative)).fetchone()
        if row:
            folder = row[0]
            self.db.execute("UPDATE dirs SET seen=? WHERE id=?", (seen, folder))
            known = {
                name: (key, size, changed)
                for key, name, size, changed in self.db.execute(
                    "SELECT id, name, size, changed FROM files WHERE dir=?", (folder,)
                )
            }
        else:
            base = bare(relative.rsplit("/", 1)[-1]) if relative else ""
            folder = self.db.execute(
                "INSERT INTO dirs(place, path, base, depth, seen) VALUES(?,?,?,?,?)",
                (place, relative, base, relative.count("/") + 1 if relative else 0, seen),
            ).lastrowid
            known = {}
        for name, size, changed in files:
            body = None if readable(f"{relative}/{name}" if relative else name, size) else 0
            old = known.pop(name, None)
            if old is None:
                try:
                    key = self.db.execute(
                        "INSERT INTO files(dir, name, size, changed, body) VALUES(?,?,?,?,?)",
                        (folder, name, size, changed, body),
                    ).lastrowid
                    self.db.execute("INSERT INTO names(rowid, words) VALUES(?,?)", (key, spelled(f"{relative}/{name}")))
                except (UnicodeEncodeError, sqlite3.IntegrityError):
                    continue  # a name that isn't valid text
            elif old[1:] != (size, changed):
                self.db.execute(
                    "UPDATE files SET size=?, changed=?, body=? WHERE id=?", (size, changed, body, old[0])
                )
        for key, _, _ in known.values():
            self._drop_files("f.id=?", (key,))

    def forget(self, place, relative=None, before=None):
        """Drop a place, a folder in it, or whatever a finished walk didn't see."""
        where, values = "d.place=?", [place]
        if relative is not None:
            where += " AND (d.path=? OR (d.path>? AND d.path<?))"
            values += [relative, relative + "/", relative + "0"]
        if before is not None:
            where += " AND d.seen<?"
            values.append(before)
        self.db.execute("BEGIN IMMEDIATE")
        self._drop_files(where, values)
        self.db.execute(f"DELETE FROM dirs AS d WHERE {where}", values)
        self.db.execute("COMMIT")

    def walk(self, place, root, stop, first=(), pace=0.0, only=""):
        """Put a whole place on the map. False when it stopped or broke off, and
        then nothing that was known is forgotten."""
        if not scan(root):
            return False
        seen, count = time.time_ns() // 1_000_000, 0
        waiting = [only] + [entry for entry in reversed(list(first)) if entry]
        visited = set()
        self.db.execute("BEGIN IMMEDIATE")
        since = time.monotonic()
        try:
            while waiting:
                relative = waiting.pop()
                if relative in visited:
                    continue
                if first:
                    visited.add(relative)
                listing = scan(join(root, relative))
                if listing is None:
                    # One closed folder is ordinary. A drive that went away is not.
                    if not scan(root):
                        return False
                    self.db.execute(
                        "UPDATE dirs SET seen=? WHERE place=? AND (path=? OR (path>? AND path<?))",
                        (seen, place, relative, relative + "/", relative + "0"),
                    )
                    continue
                folders, files = listing
                self.store(place, relative, files, seen)
                count += len(files)
                if relative.count("/") < MAX_DEPTH:
                    waiting += [
                        f"{relative}/{name}" if relative else name
                        for name in sorted(folders, reverse=True)
                        if name.lower() not in UNMAPPED and not (not relative and name.lower() == "windows")
                    ]
                if time.monotonic() - since > 0.5:
                    self.db.execute("COMMIT")
                    if stop():
                        return False
                    time.sleep(pace)
                    self.db.execute("BEGIN IMMEDIATE")
                    since = time.monotonic()
        finally:
            if self.db.in_transaction:
                self.db.execute("COMMIT")
        self.forget(place, only or None, before=seen)
        if not only:
            self.note(f"place:{place}", {"done": int(time.time()), "files": count})
        return True

    def room(self):
        try:
            return (
                shutil.disk_usage(self.path.parent).free > MIN_FREE_BYTES
                and os.path.getsize(self.path) < MAX_MAP_BYTES
            )
        except OSError:
            return False

    def read_words(self, roots, read, stop, pace=0.0, most=None):
        """Read the words of files that are new or changed, newest first."""
        done = 0
        number = self.db.execute("SELECT coalesce(max(body),0) FROM files").fetchone()[0]
        number = max(number, self.fact("bodies", 0))
        while not stop() and (most is None or done < most):
            rows = self.db.execute(
                "SELECT f.id, d.place, d.path, f.name, f.size, f.changed FROM files f JOIN dirs d ON d.id=f.dir "
                "WHERE f.body IS NULL LIMIT 200"
            ).fetchall()
            if not rows or not self.room():
                break
            found = []
            for key, place, folder, name, size, changed in rows:
                relative = f"{folder}/{name}" if folder else name
                text = read(roots[place], relative) if place in roots else None
                found.append((key, size, changed, text))
                if stop():
                    break
            self.db.execute("BEGIN IMMEDIATE")
            for key, size, changed, text in found:
                body = 0
                if text and text.strip():
                    number += 1
                    body = number
                    self.db.execute(
                        "INSERT INTO body(rowid, words) VALUES(?,?)", (body, spelled(text[:MAX_WORDS_CHARS]))
                    )
                self.db.execute(
                    "UPDATE files SET body=? WHERE id=? AND size=? AND changed=?", (body, key, size, changed)
                )
            self.note("bodies", number)
            self.db.execute("COMMIT")
            done += len(found)
            time.sleep(pace)
        return done

    def waiting(self):
        return self.db.execute("SELECT count(*) FROM files WHERE body IS NULL").fetchone()[0]

    # using it

    @staticmethod
    def _scope(places, within):
        if not within:
            return f"d.place IN ({','.join('?' * len(places))})", list(places)
        parts, values = [], []
        for place, relative in within:
            if not relative:
                parts.append("d.place=?")
                values.append(place)
            else:
                parts.append("(d.place=? AND (d.path=? OR (d.path>? AND d.path<?)))")
                values += [place, relative, relative + "/", relative + "0"]
        return "(" + " OR ".join(parts) + ")", values

    def _ask(self, sql, values, seconds):
        until = time.monotonic() + seconds
        self.db.set_progress_handler(lambda: time.monotonic() > until, 20_000)
        try:
            return self.db.execute(sql, values).fetchall(), True
        except sqlite3.OperationalError:
            return [], False
        finally:
            self.db.set_progress_handler(None, 0)

    def pick(self, words, names, places, within, seconds=6):
        """The likeliest files as {(place, relative): (size, changed)}, and
        whether every look finished."""
        scope, scoped = self._scope(places, within)
        columns = "d.place, d.path, f.name, f.size, f.changed"
        found, whole = {}, True
        safe = [re.sub(r'[^\w]+', " ", word).strip() for word in words]
        terms = [" ".join(f'"{part}"*' for part in word.split()) for word in safe if word]

        def add(sql, values):
            nonlocal whole
            rows, finished = self._ask(sql, values, seconds)
            whole = whole and finished
            for place, folder, name, size, changed in rows:
                found.setdefault((place, f"{folder}/{name}" if folder else name), (size, changed))
            return len(rows)

        for name in names:
            exact = add(
                f"SELECT {columns} FROM files f JOIN dirs d ON d.id=f.dir JOIN names n ON n.rowid=f.id "
                f"WHERE n.words MATCH ? AND {scope} AND lower(f.name)=? LIMIT 40",
                [" ".join(f'"{part}"' for part in re.findall(r"\w+", spelled(name))) or '""', *scoped, name.lower()],
            )
            if not exact:
                add(
                    f"SELECT {columns} FROM names n JOIN files f ON f.id=n.rowid JOIN dirs d ON d.id=f.dir "
                    f"WHERE n.words MATCH ? AND {scope} LIMIT 40",
                    [" ".join(f'"{part}"*' for part in re.findall(r"\w+", spelled(name))) or '""', *scoped],
                )
        if not terms:
            return found, whole
        for joiner, limit in ((" AND ", 150), (" OR ", 100)):
            match = joiner.join(f"({term})" for term in terms)
            enough = add(
                f"SELECT {columns} FROM names n JOIN files f ON f.id=n.rowid JOIN dirs d ON d.id=f.dir "
                f"WHERE n.words MATCH ? AND {scope} ORDER BY n.rank LIMIT {limit}", [match, *scoped],
            )
            enough += add(
                f"SELECT {columns} FROM body b JOIN files f ON f.body=b.rowid JOIN dirs d ON d.id=f.dir "
                f"WHERE b.words MATCH ? AND {scope} ORDER BY b.rank LIMIT {limit}", [match, *scoped],
            )
            if enough >= 60 or len(terms) == 1:
                break
        return found, whole

    def folders_called(self, name, places, limit=4):
        """Folders by what the person calls them, the least buried first."""
        wanted = bare(name)
        if not wanted:
            return []
        marks = ",".join("?" * len(places))
        for test, value in (("base=?", wanted), ("base LIKE ?", wanted.replace("%", "") + " %"),
                            ("base LIKE ?", "% " + wanted.replace("%", ""))):
            rows = self.db.execute(
                f"SELECT place, path FROM dirs WHERE {test} AND place IN ({marks}) ORDER BY depth, length(path) LIMIT 60",
                [value, *places],
            ).fetchall()
            rows.sort(key=lambda row: bool(QUIET.search(row[1])))
            if rows:
                loud = [row for row in rows if not QUIET.search(row[1])]
                return (loud or rows)[:limit]
        return []
