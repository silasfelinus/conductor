"""Serendipity's hands on the home computer: reading everywhere she may, and
changing things only inside a folder with full access. All files are made up."""
import io
import json
import os
import sys
import time
import zipfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import files_change as fc
import files_index as fx
import folder_agent as fa

ME = "companion:serendipity"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


@pytest.fixture
def box(tmp_path, monkeypatch):
    """Two made-up drives and a share. Only D's Plan and the share's notes have
    full access."""
    d, c, share = tmp_path / "D", tmp_path / "C", tmp_path / "S"
    write(d / "Plan/ideas/greenhouse.md", "# Greenhouse\n\nThe vents open at 24 degrees.\n")
    write(d / "Plan/list.txt", "milk\r\neggs\r\n")
    write(d / "Plan/hello.py", "import sys, os\nprint('hi', sys.argv[1:], os.environ.get('KR_RELAY_TOKEN'))\n")
    write(d / "Other/budget.txt", "Tickets cost less in March.")
    write(d / "Other/node_modules/x/readme.md", "vents vents vents")
    write(c / "Users/me/Downloads/lease.txt", "The lease ends in June.")
    write(c / "Users/me/AppData/app/log.txt", "lease lease lease")
    write(share / "notes/comics.md", "Issue 12 is missing.")
    places = [
        {"id": "drive-c", "name": "C drive", "label": "C:", "root": str(c), "change": None},
        {"id": "drive-d", "name": "D drive", "label": "D:", "root": str(d), "change": "full"},
        {"id": "share-pc", "name": "Alexandria pc", "label": "Alexandria\\pc", "root": str(share), "change": "write"},
    ]
    monkeypatch.setenv("KR_FOLDERS_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("KR_FOLDERS_PLACES", json.dumps(places))
    monkeypatch.setenv("KR_RELAY_TOKEN", "not-for-programs")
    fa.save_json(fa.home_file("map-places.json"), [place["id"] for place in places])
    monkeypatch.setattr(fa, "step_aside", lambda: None)
    fa.keep_map(once=True, pace=0)
    made = fa.Reader(lambda *_: {})
    allow(made)
    return tmp_path, made


READ = [{"id": key, "except": []} for key in ("drive-c", "drive-d", "share-pc")]
FULL = [{"id": "w1", "place": "drive-d", "path": "Plan"}, {"id": "w2", "place": "share-pc", "path": "notes"}]


def allow(made, read=READ, full=FULL, revision=3):
    made.policy, made.policy_at = fa.parse_policy({"revision": revision, "read": read, "full": full}), made.clock()


def ask(made, kind, persona=ME, **more):
    shapes = {
        "look": {"words": [], "files": [], "folders": [], "within": [], "list": False},
        "browse": {}, "resolve": {"want": "any", "under": None}, "read": {}, "progress": {},
        "change": {"key": "m1", "spot": None, "to": None, "text": "", "edits": [], "arguments": [], "script": None,
                   "keys": []},
    }
    request = fa.parse_request({"id": "q1", "epoch": "e", "persona": persona, "kind": kind, "seconds": 10,
                                **shapes[kind], **more})
    assert request, more
    return made.handle(request, made.clock() + 10)


def spot(path, place="drive-d"):
    return {"place": place, "path": path}


def change(made, action, path, key="m1", place="drive-d", **more):
    answer = ask(made, "change", action=action, spot=spot(path, place) if path is not None else None, key=key, **more)
    assert answer["state"] == "ok", answer
    return answer["change"]


def test_reads_every_place_and_names_the_file(box):
    _, made = box
    answer = ask(made, "look", words=["greenhouse", "vents"])
    assert [(row["place"], row["file"]) for row in answer["matches"]] == [("drive-d", "Plan/ideas/greenhouse.md")]
    assert "24 degrees" in answer["matches"][0]["text"] and answer["complete"]
    # Files that programs made for themselves come after his own.
    assert [row["file"] for row in ask(made, "look", words=["lease"])["matches"]][0] == "Users/me/Downloads/lease.txt"
    assert ask(made, "look", words=["issue", "missing"])["matches"][0]["place"] == "share-pc"


def test_a_folder_by_name_by_path_and_a_file_by_path(box):
    _, made = box
    named = ask(made, "look", words=["lease"], folders=["downloads"])
    assert named["where"] == [spot("Users/me/Downloads", "drive-c")] and len(named["matches"]) == 1
    listed = ask(made, "look", within=[spot("Plan")], list=True)
    assert [(row["name"], row["folder"]) for row in listed["entries"]][:1] == [("ideas", True)]
    assert listed["files"] == 2
    direct = ask(made, "look", within=[spot("Plan/list.txt")])
    assert direct["matches"][0]["text"] == "milk\neggs"
    assert ask(made, "look", words=["x"], folders=["submarine"])["missing"] == ["submarine"]
    # A folder that isn't on the map can still be opened by its path.
    assert ask(made, "look", within=[spot("Other/node_modules/x/readme.md")])["matches"][0]["text"]


def test_the_top_of_a_share_that_windows_cannot_describe(box, monkeypatch):
    tmp, made = box
    real = os.lstat

    def lstat(path, *arguments, **more):
        if str(path) == str(tmp / "S"):
            raise OSError("no such name")
        return real(path, *arguments, **more)

    monkeypatch.setattr(fa.os, "lstat", lstat)
    listed = ask(made, "look", within=[spot("", "share-pc")], list=True)
    assert [row["name"] for row in listed["entries"]] == ["notes"] and not listed["missing"]


def test_alexandria_is_reached_by_whichever_address_opens(monkeypatch):
    asked = []

    def scan(root):
        asked.append(root)
        return ([], []) if root.startswith("\\\\100.") else None

    monkeypatch.setattr(fa, "_answers", lambda host: host != "alexandria")
    monkeypatch.setattr(fa, "_share_hosts", {})
    monkeypatch.setattr(fa.fx, "scan", scan)
    assert fa.share_root("pc") == "\\\\100.89.251.10\\pc"
    assert fa.share_root("pc") == "\\\\100.89.251.10\\pc" and len(asked) == 1
    assert fa._same_share("\\\\alexandria\\pc\\a.txt", "\\\\100.89.251.10\\pc")
    assert not fa._same_share("\\\\alexandria\\other\\a.txt", "\\\\100.89.251.10\\pc")


def test_a_place_that_was_taken_back_or_kept_from_someone(box):
    _, made = box
    allow(made, read=READ[1:])
    assert ask(made, "look", words=["lease"])["matches"] == []
    assert ask(made, "look", within=[spot("Users", "drive-c")]) == {"state": "denied"}
    assert ask(made, "read", spot=spot("Users/me/Downloads/lease.txt", "drive-c")) == {"state": "denied"}
    allow(made, read=[{"id": "drive-d", "except": ["companion:sabrina"]}])
    assert ask(made, "look", persona="companion:sabrina", words=["vents"]) == {"state": "denied"}
    assert ask(made, "look", words=["vents"])["matches"]


def test_taking_a_place_back_stops_a_search_and_clears_the_map(box, monkeypatch):
    _, made = box
    real = fa.read_file

    def take_back_first(*arguments, **more):
        allow(made, read=[])
        return real(*arguments, **more)

    monkeypatch.setattr(fa, "read_file", take_back_first)
    assert ask(made, "look", words=["vents"]) == {"state": "denied"}
    monkeypatch.setattr(fa, "read_file", real)
    made.post = lambda *_: {"policy": {"revision": 4, "read": READ[1:], "full": []}}
    made.poll()
    fa.keep_map(once=True, pace=0)
    assert {row[0] for row in made.file_map.db.execute("SELECT DISTINCT place FROM dirs")} == {"drive-d", "share-pc"}


def test_old_choices_open_nothing(box):
    _, made = box
    made.policy_at -= fa.POLICY_FRESH_S + 1
    assert ask(made, "look", words=["vents"]) == {"state": "denied"}
    assert made.full_access(ME) == []


def test_keys_and_passwords_are_found_but_not_opened(box):
    tmp, made = box
    write(tmp / "D/Plan/lagoon passwords.txt", "lagoon hunter2")
    write(tmp / "D/Plan/lagoon.md", "The lagoon box.\npassword: hunter22\nAPI_KEY=abcd1234efgh5678\nDone.")
    answer = ask(made, "look", words=["lagoon"])
    found = {row["file"]: row for row in answer["matches"]}
    assert found["Plan/lagoon passwords.txt"]["text"] is None and found["Plan/lagoon passwords.txt"]["closed"]
    assert "hunter22" not in json.dumps(answer) and "abcd1234" not in json.dumps(answer)
    assert "Done." in found["Plan/lagoon.md"]["text"]
    assert ask(made, "read", spot=spot("Plan/lagoon passwords.txt")) == {"state": "gone"}
    for name in (".ssh/id_rsa", "x/.env", "AppData/Chrome/Login Data", "a/Microsoft/Protect/x.txt", "vault.kdbx"):
        assert fx.private(name), name
    for name in ("Plan/monkey.md", "keyboard notes.txt", "Key West trip.md"):
        assert not fx.private(name), name


def test_names_kept_away_from_her(box, monkeypatch):
    tmp, made = box
    monkeypatch.setattr(fx, "APART_WORDS", frozenset({fx.apart_digest("qix")}))
    monkeypatch.setattr(fx, "APART_PIECES", {fx.apart_digest("zorbl"): 5})
    fx._apart.cache_clear()
    apart = ("S/shop/zorbles/index.txt", "D/Plan/My Zorbles Ltd/plan.txt", "D/Plan/QIX-notes.md", "D/Plan/ideas/QixPlan.md")
    for path in apart:
        write(tmp / path, "pelican pelican")
    write(tmp / "S/shop/radio/notes.txt", "pelican")
    # Learned before the rule was there: gone from the map, words included.
    made.file_map.store("drive-d", "Plan", [("QIX-notes.md", 15, 1)], 1)
    made.file_map.db.execute("INSERT INTO body(rowid, words) VALUES(900, 'pelicanish')")
    assert ask(made, "look", words=["pelican"])["matches"] == []
    made.file_map.note("rules", "older")
    fa.keep_map(once=True, pace=0)
    assert not made.file_map.db.execute("SELECT 1 FROM body WHERE body MATCH 'pelicanish'").fetchall()
    assert [row["file"] for row in ask(made, "look", words=["pelican"])["matches"]] == ["shop/radio/notes.txt"]
    everything = str(made.file_map.db.execute("SELECT path FROM dirs UNION SELECT name FROM files").fetchall()).lower()
    assert "zorbl" not in everything and "qix" not in everything
    # Asked for by path or by name, listed, browsed, given or changed: no.
    assert ask(made, "look", within=[spot("Plan/QIX-notes.md")])["kept"]
    assert ask(made, "look", within=[spot("shop/zorbles", "share-pc")], list=True)["kept"]
    assert ask(made, "look", folders=["zorbles"], list=True)["kept"]
    assert "QIX" not in json.dumps(ask(made, "look", within=[spot("Plan")], list=True))
    assert ask(made, "browse", spot=spot("Plan"))["folders"] == ["ideas"]
    assert ask(made, "browse", spot=spot("Plan/My Zorbles Ltd")) == {"state": "gone"}
    assert ask(made, "read", spot=spot("Plan/QIX-notes.md")) == {"state": "gone"}
    assert ask(made, "resolve", name="QIX-notes.md")["found"] == []
    for number, (action, path, more) in enumerate((
        ("delete", "Plan/QIX-notes.md", {}), ("add", "Plan/QIX-notes.md", {"text": "x"}),
        ("copy", "Plan/QIX-notes.md", {"to": spot("Plan/free.md")}), ("create", "Plan/zorbles.txt", {}),
        ("move", "Plan/list.txt", {"to": spot("Plan/My Zorbles Ltd/list.txt")}),
    )):
        assert "kept that away" in change(made, action, path, key=f"k{number}", **more)["why"]
    allow(made, full=[{"id": "a", "place": "drive-d", "path": "Plan/My Zorbles Ltd"},
                      {"id": "b", "place": "share-pc", "path": ""}])
    assert made.report()["full"] == ["b"]
    # A folder that holds some of it isn't copied, moved or deleted as a whole.
    assert "all of it alone" in change(made, "delete", "shop", key="z", place="share-pc")["why"]
    assert "kept that away" in made.changes.run("r1", str(tmp / "D/Plan/hello.py"), ["D:\\Qix\\a.txt"])["why"]
    assert all((tmp / path).exists() for path in apart)
    assert not any(map(fx.left_out, ("C:\\Users\\me\\glassqix\\a.txt", "E:\\quixote\\zorb.txt")))


def test_a_closed_share_with_one_folder_opened(box):
    tmp, made = box
    write(tmp / "S/apps/radio/settings.txt", "The pelican station plays at nine.")
    write(tmp / "S/apps/keysafe/users.txt", "pelican pelican")
    fa.keep_map(once=True, pace=0)
    assert len(ask(made, "look", words=["pelican"])["matches"]) == 2

    def choose(opened, read=("drive-c", "drive-d"), full=()):
        made.take_policy({"revision": 4, "read": [{"id": key, "except": []} for key in read], "full": list(full),
                          "open": [{"id": key, "place": "share-pc", "path": path, "except": []} for key, path in opened]})
        fa.keep_map(once=True, pace=0)

    # Closed as a whole: she forgets it, and nothing in it opens.
    choose([])
    assert not made.file_map.db.execute("SELECT 1 FROM dirs WHERE place LIKE 'share%'").fetchall()
    assert ask(made, "look", words=["pelican"])["matches"] == []
    assert ask(made, "read", spot=spot("apps/radio/settings.txt", "share-pc")) == {"state": "denied"}
    # He can still pick a folder in it on the page. That gives her nothing.
    assert ask(made, "browse", spot=spot("apps", "share-pc"))["folders"] == ["keysafe", "radio"]
    assert ask(made, "look", within=[spot("apps", "share-pc")], list=True) == {"state": "denied"}

    choose([("open-1", "apps/radio"), ("open-2", "apps/gone"), ("open-3", "../D")])
    report = made.report()
    assert report["confirmed"] == ["drive-c", "drive-d", "open-1"] and report["opens"]
    assert [row["id"] for row in report["refused"]] == ["open-2"]
    found = ask(made, "look", words=["pelican"])["matches"]
    assert [(row["place"], row["file"]) for row in found] == [("open-1", "settings.txt")]
    assert report["places"][-1]["label"] == "Alexandria\\pc\\apps\\radio"
    assert ask(made, "read", spot=spot("apps/keysafe/users.txt", "open-1")) == {"state": "gone"}
    assert fa._spot(spot("../keysafe/users.txt", "open-1")) is None  # not even a question
    # Full access works inside it, down from its top, and stops there.
    choose([("open-1", "apps/radio")], full=[{"id": "w", "place": "open-1", "path": ""}])
    assert change(made, "add", "settings.txt", place="open-1", text="And at ten.")["spot"] == spot("settings.txt", "open-1")
    assert "don't have full access" in change(made, "delete", "apps/keysafe/users.txt", key="m2", place="share-pc")["why"]
    # Taken back: gone at once, and off the map.
    choose([])
    assert ask(made, "read", spot=spot("settings.txt", "open-1")) == {"state": "denied"}
    assert not made.file_map.db.execute("SELECT 1 FROM dirs WHERE place='open-1'").fetchall()


def test_documents_give_their_words():
    def packed(files):
        raw = io.BytesIO()
        with zipfile.ZipFile(raw, "w") as archive:
            for name, text in files.items():
                archive.writestr(name, text)
        return raw.getvalue()

    word = 'xmlns:w="w"'
    assert fx.document_text("docx", packed({"word/document.xml":
        f"<w:d {word}><w:p><w:r><w:t>The vents</w:t></w:r><w:r><w:t> open.</w:t></w:r></w:p><w:p/></w:d>"})) == "The vents open."
    assert fx.document_text("xlsx", packed({
        "xl/sharedStrings.xml": '<s xmlns="s"><si><t>Rent</t></si></s>',
        "xl/worksheets/sheet1.xml": '<s xmlns="s"><row><c t="s"><v>0</v></c><c><v>900</v></c></row></s>'})) == "Rent | 900"
    assert fx.document_text("rtf", rb"{\rtf1{\fonttbl{\f0 Arial;}}\f0 The vents\par open.}").split() == ["The", "vents", "open."]
    assert fx.document_text("docx", b"broken") is None


def test_the_map_follows_changes_and_survives_a_lost_drive(box):
    tmp, made = box
    write(tmp / "D/Other/budget.txt", "Submarines cost more.")
    os.remove(tmp / "D/Plan/list.txt")
    fa.keep_map(once=True, pace=0)
    assert ask(made, "look", words=["submarines"])["matches"][0]["file"] == "Other/budget.txt"
    names = made.file_map.db.execute("SELECT count(*) FROM names WHERE names MATCH 'list'").fetchone()[0]
    assert names == 0
    os.rename(tmp / "D", tmp / "Away")
    fa.keep_map(once=True, pace=0)
    assert made.file_map.db.execute("SELECT count(*) FROM dirs WHERE place='drive-d'").fetchone()[0] > 3


# ---------------------------------------------------------------- changes


def test_create_edit_add_and_undo(box):
    tmp, made = box
    made_it = change(made, "create", "Plan/new/trip.md", text="# Trip\n")
    assert made_it["state"] == "done" and made_it["spot"] == spot("Plan/new/trip.md")
    assert ask(made, "look", words=["trip"])["matches"][0]["file"] == "Plan/new/trip.md"
    # The same request again, after a lost answer, does nothing twice.
    assert change(made, "create", "Plan/new/trip.md", text="# Other\n") == made_it
    assert change(made, "create", "Plan/new/trip.md", key="m2", text="x")["state"] == "refused"
    edited = change(made, "edit", "Plan/list.txt", key="m3", edits=[{"find": "milk\neggs", "replace": "oats\neggs"}])
    assert edited["state"] == "done" and (tmp / "D/Plan/list.txt").read_bytes() == b"oats\r\neggs\r\n"
    change(made, "add", "Plan/list.txt", key="m4", text="tea")
    assert (tmp / "D/Plan/list.txt").read_bytes() == b"oats\r\neggs\r\ntea\r\n"
    assert change(made, "undo", None, key="m5", keys=["m4", "m3"])["undid"] == "edit"
    assert (tmp / "D/Plan/list.txt").read_bytes() == b"oats\r\neggs\r\n"
    change(made, "undo", None, key="m6", keys=["m4", "m3"])
    assert (tmp / "D/Plan/list.txt").read_bytes() == b"milk\r\neggs\r\n"
    change(made, "undo", None, key="m7", keys=["m1"])
    assert not (tmp / "D/Plan/new").exists()
    assert change(made, "undo", None, key="m8", keys=["m1", "m3", "m4"])["state"] == "refused"


def test_an_unclear_edit_changes_nothing(box):
    tmp, made = box
    change(made, "edit", "Plan/list.txt", key="m0", edits=[{"find": "milk", "replace": ""}])
    assert (tmp / "D/Plan/list.txt").read_bytes() == b"eggs\r\n"
    write(tmp / "D/Plan/twice.txt", "a\na\n")
    for key, find in (("m1", "a"), ("m2", "zebra")):
        answer = change(made, "edit", "Plan/twice.txt", key=key, edits=[{"find": find, "replace": "b"}])
        assert answer["state"] == "refused"
    assert (tmp / "D/Plan/twice.txt").read_text() == "a\na\n"


def test_move_copy_delete_and_back(box):
    tmp, made = box
    assert change(made, "move", "Plan/list.txt", to=spot("Plan/old/list.txt"))["from"] == spot("Plan/list.txt")
    assert change(made, "undo", None, key="m2", keys=["m1"])["state"] == "done"
    assert (tmp / "D/Plan/list.txt").exists()
    # Copying out of a folder she can only read is fine; moving out of it isn't.
    assert change(made, "copy", "Other/budget.txt", key="m3", to=spot("Plan/budget.txt"))["state"] == "done"
    assert change(made, "move", "Other/budget.txt", key="m4", to=spot("Plan/b.txt"))["state"] == "refused"
    assert change(made, "delete", "Plan/ideas", key="m5")["state"] == "done"
    assert not (tmp / "D/Plan/ideas").exists()
    assert not [row for row in ask(made, "look", words=["greenhouse"])["matches"]]
    assert change(made, "undo", None, key="m6", keys=["m5"])["state"] == "done"
    assert (tmp / "D/Plan/ideas/greenhouse.md").exists()


def test_nothing_changes_outside_full_access(box):
    tmp, made = box
    (tmp / "D/Plan/way out").symlink_to(tmp / "D/Other", target_is_directory=True)
    before = sorted(str(path) for path in tmp.rglob("*") if "home" not in path.parts)
    tries = [
        ("create", "Other/x.txt", "drive-d"), ("delete", "Other/budget.txt", "drive-d"),
        ("delete", "Plan", "drive-d"), ("delete", "Plans", "drive-d"), ("create", "Users/me/x.txt", "drive-c"),
        ("create", "Plan/way out/x.txt", "drive-d"), ("delete", "Plan/way out/budget.txt", "drive-d"),
        ("delete", "Plan/way out", "drive-d"), ("create", "Plan/con.txt", "drive-d"),
        ("create", "Plan/a:b.txt", "drive-d"), ("create", "Plan/.git/hooks/x", "drive-d"),
        ("run", "notes/comics.md", "share-pc"), ("create", "Plan/x.docx", "drive-d"),
    ]
    for number, (action, path, place) in enumerate(tries):
        assert change(made, action, path, key=f"k{number}", place=place)["state"] == "refused", path
    allow(made, full=[])
    assert change(made, "delete", "Plan/list.txt", key="z")["state"] == "refused"
    assert sorted(str(path) for path in tmp.rglob("*") if "home" not in path.parts) == before
    assert change(made, "add", "notes/comics.md", key="y", place="share-pc", text="x")["state"] == "refused"
    allow(made)
    assert change(made, "add", "notes/comics.md", key="w", place="share-pc", text="x")["state"] == "done"


def test_undo_needs_the_access_too_and_leaves_newer_work_alone(box):
    tmp, made = box
    change(made, "add", "Plan/list.txt", text="tea")
    allow(made, full=[])
    assert "any more" in change(made, "undo", None, key="m2", keys=["m1"])["why"]
    allow(made)
    write(tmp / "D/Plan/list.txt", "his own newer words")
    assert "changed again" in change(made, "undo", None, key="m3", keys=["m1"])["why"]
    assert (tmp / "D/Plan/list.txt").read_text() == "his own newer words"


def test_a_folder_that_can_never_have_full_access(box):
    tmp, made = box
    (tmp / "D/link").symlink_to(tmp / "C", target_is_directory=True)
    allow(made, full=[
        {"id": "a", "place": "drive-c", "path": "Users/me"}, {"id": "b", "place": "drive-d", "path": ""},
        {"id": "c", "place": "drive-d", "path": "link"}, {"id": "d", "place": "drive-d", "path": "missing"},
        {"id": "e", "place": "drive-z", "path": "x"}, {"id": "f", "place": "share-pc", "path": ""},
        {"id": "g", "place": "drive-d", "path": "../C"},
    ])
    report = made.report()
    assert report["full"] == ["f"] and {row["id"] for row in report["refused"]} == {"a", "b", "c", "d", "e"}
    assert ask(made, "browse", spot=spot(""))["why"]


def test_her_own_program_stays_out_of_reach(box, monkeypatch):
    tmp, made = box
    monkeypatch.setattr(fc, "HERE", str(tmp / "D/Plan/ideas"))
    assert change(made, "delete", "Plan/ideas/greenhouse.md")["state"] == "refused"
    assert change(made, "delete", "Plan/ideas", key="m2")["state"] == "refused"
    assert (tmp / "D/Plan/ideas/greenhouse.md").exists()


def finished(made, key):
    for _ in range(100):
        row = ask(made, "progress", key=key)["change"]
        if row["state"] != "running":
            return row
        time.sleep(0.05)
    raise AssertionError("still running")


def test_runs_a_program_without_a_shell_or_our_keys(box):
    tmp, made = box
    change(made, "run", "Plan/hello.py", arguments=["two words", "x"])
    row = finished(made, "m1")
    assert row["state"] == "done" and row["code"] == 0
    assert row["output"] == "hi ['two words', 'x'] None"
    assert change(made, "run", "Plan/hello.py", key="m2", arguments=["$(touch x)"])["state"] == "refused"
    assert change(made, "run", "Plan/list.txt", key="m3")["state"] == "refused"
    write(tmp / "D/Plan/slow.py", "import time; print('go', flush=True); time.sleep(60)")
    limit, fc.RUN_SECONDS = fc.RUN_SECONDS, 0.5
    try:
        change(made, "run", "Plan/slow.py", key="m4")
        assert finished(made, "m4")["state"] == "stopped"
    finally:
        fc.RUN_SECONDS = limit


def test_old_versions_are_let_go_after_30_days_and_nothing_else(box):
    tmp, made = box
    change(made, "delete", "Plan/list.txt")
    roots = [str(tmp / "D")]
    made.changes.tidy(roots)
    assert list((tmp / "D" / fc.KEPT).iterdir())
    made.changes.tidy(roots, now=time.time() + 31 * 86_400)
    assert not list((tmp / "D" / fc.KEPT).iterdir()) and (tmp / "D/Plan/hello.py").exists()


def test_finding_what_a_change_is_about(box):
    tmp, made = box
    assert ask(made, "resolve", name="list.txt")["found"] == [{**spot("Plan/list.txt"), "folder": False}]
    assert ask(made, "resolve", name="the greenhouse".split()[1])["found"][0]["path"] == "Plan/ideas/greenhouse.md"
    assert ask(made, "resolve", name="plan", want="folder")["found"][0]["path"] == "Plan"
    assert ask(made, "resolve", name="budget.txt") == {"state": "ok", "found": [], "full": 2}
    write(tmp / "D/Plan/ideas/list.txt", "x")
    assert len(ask(made, "resolve", name="list")["found"]) == 2
    assert len(ask(made, "resolve", name="ideas/list.txt")["found"]) == 1
    assert len(ask(made, "resolve", name="list.txt", under=spot("Plan/ideas"))["found"]) == 1
    assert ask(made, "resolve", name="list.txt", under=spot("Other"))["found"] == []


# ---------------------------------------------------------------- the site


@pytest.mark.parametrize("more", [
    {"kind": "shell"}, {"persona": ""}, {"seconds": 0}, {"words": "vents"}, {"words": ["a"] * 9}, {"list": 1},
    {"within": [{"place": "drive-d", "path": "../x"}]}, {"within": [{"place": "D:\\", "path": ""}]}, {"extra": 1},
])
def test_unexpected_requests_are_refused(more):
    good = {"id": "q", "epoch": "e", "persona": ME, "kind": "look", "seconds": 9, "words": ["a"], "files": [],
            "folders": [], "within": [], "list": False}
    assert fa.parse_request(good)
    assert fa.parse_request({**good, **more}) is None


def test_a_check_in_says_what_is_there_without_real_paths(box):
    tmp, made = box
    sent = []

    def post(path, body, _timeout):
        sent.append((path, body))
        return {"policy": {"revision": 5, "read": READ, "full": FULL}, "requests": [
            {"id": "q", "epoch": made.epoch, "persona": ME, "kind": "look", "seconds": 9, "words": ["vents"], "files": [],
             "folders": [], "within": [], "list": False}]}

    made.post = post
    made.poll()
    made.report()
    request, until = made.work["long"].get()
    made.answer(request, made.handle(request, until))
    assert sent[-1][1]["outcome"]["matches"] and str(tmp) not in json.dumps(sent)
    report = made.report()
    assert report["policyRevision"] == 5 and report["full"] == ["w1", "w2"]
    assert all(row["ready"] and row["mapped"] for row in report["places"])


def test_the_check_run_at_setup_passes_here():
    assert fa.safety_check()
