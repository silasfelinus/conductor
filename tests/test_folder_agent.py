"""Serendipity's folder reader: only allowed folders, only what is really in them."""
import json
import os
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
import folder_agent as fa


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def box(tmp_path, monkeypatch):
    """Two offered folders beside one that never was, all made up."""
    monkeypatch.setattr(fa.Path, "home", classmethod(lambda cls: tmp_path / "home"))
    write(tmp_path / "Plan/ideas/greenhouse.md", "# Greenhouse\n\nThe vents open at 24 degrees.\n\n## Watering\n\nWater on Mondays.\n")
    write(tmp_path / "Plan/budget.txt", "Tickets cost less in March.")
    write(tmp_path / "Plan/photo.png", "not text")
    write(tmp_path / "Code/README.md", "How the lantern game is built.")
    write(tmp_path / "Code/node_modules/x/readme.md", "lantern lantern lantern")
    write(tmp_path / "Private/diary.md", "The greenhouse vents are a secret.")
    listing = tmp_path / "list.json"
    plan = fa.offer_folder(str(tmp_path / "Plan"), path=listing)
    code = fa.offer_folder(str(tmp_path / "Code"), path=listing)
    return tmp_path, listing, plan, code


def question(folders, words=(), files=(), listing=False, **more):
    return {"id": "q1", "epoch": "", "persona": "companion:serendipity", "folders": [row["id"] for row in folders],
            "words": list(words), "files": list(files), "list": listing, "seconds": 10, **more}


def reader(listing, allowed, **more):
    made = fa.Reader(lambda *_: {}, listing, **more)
    grants = [{"id": row["id"], "expiresAt": (time.time() + 600) * 1000, "except": list(blocked)}
              for row, blocked in allowed]
    made.policy, made.policy_at = fa.parse_policy({"revision": 3, "allowed": grants}), made.clock()
    return made


def ask(made, *arguments, **more):
    request = fa.parse_request(question(*arguments, **more))
    assert request
    return made.handle(request, made.clock() + 10)


def test_answers_from_an_allowed_folder_and_names_the_file(box):
    _, listing, plan, _ = box
    answer = ask(reader(listing, [(plan, ())]), [plan], ["greenhouse", "vents"])
    assert answer["state"] == "ok" and answer["complete"]
    assert [row["file"] for row in answer["matches"]] == ["ideas/greenhouse.md"]
    assert "24 degrees" in answer["matches"][0]["text"]


def test_nothing_is_open_until_it_is_allowed(box):
    _, listing, plan, code = box
    assert ask(fa.Reader(lambda *_: {}, listing), [plan], ["vents"]) == {"state": "denied"}
    # One closed folder closes the whole question, rather than a quiet half answer.
    assert ask(reader(listing, [(plan, ())]), [plan, code], ["vents"]) == {"state": "denied"}


def test_a_companion_can_be_kept_out(box):
    _, listing, plan, _ = box
    made = reader(listing, [(plan, ["companion:sabrina"])])
    assert ask(made, [plan], ["vents"], persona="companion:sabrina") == {"state": "denied"}
    assert ask(made, [plan], ["vents"])["state"] == "ok"


def test_taking_a_folder_back_stops_a_search_that_is_under_way(box, monkeypatch):
    _, listing, plan, _ = box
    made = reader(listing, [(plan, ())])
    real = fa.read_text

    def take_back_first(*arguments):
        made.policy = fa.parse_policy({"revision": 4, "allowed": []})
        return real(*arguments)

    monkeypatch.setattr(fa, "read_text", take_back_first)
    assert ask(made, [plan], ["vents"]) == {"state": "denied"}


def test_old_or_expired_choices_open_nothing(box):
    _, listing, plan, _ = box
    now = [100.0]
    made = reader(listing, [(plan, ())], clock=lambda: now[0])
    now[0] += fa.POLICY_FRESH_S + 1
    assert made.allowed(plan["id"], "companion:serendipity") is None
    late = reader(listing, [(plan, ())], wall=lambda: time.time() + 3600)
    assert ask(late, [plan], ["vents"]) == {"state": "denied"}


def test_links_out_of_a_folder_are_not_followed(box):
    tmp, listing, plan, _ = box
    (tmp / "Plan/more").symlink_to(tmp / "Private", target_is_directory=True)
    (tmp / "Plan/copy.md").symlink_to(tmp / "Private/diary.md")
    answer = ask(reader(listing, [(plan, ())]), [plan], ["secret"])
    assert answer["matches"] == []
    root = plan["path"]
    for name in ("more/diary.md", "copy.md", "../Private/diary.md"):
        assert fa.read_text(root, name) is None


def test_a_folder_swapped_for_a_link_is_closed(box):
    tmp, listing, plan, _ = box
    os.rename(tmp / "Plan", tmp / "Old")
    (tmp / "Plan").symlink_to(tmp / "Private", target_is_directory=True)
    answer = ask(reader(listing, [(plan, ())]), [plan], ["vents"])
    assert answer["matches"] == [] and not answer["complete"]


def test_keys_and_passwords_are_left_out(box):
    tmp, listing, plan, _ = box
    write(tmp / "Plan/passwords.txt", "lagoon hunter2")
    write(tmp / "Plan/.env", "LAGOON=1")
    write(tmp / "Plan/server.pem", "lagoon")
    write(tmp / "Plan/setup.md", "The lagoon box.\npassword: hunter22\nAPI_KEY=abcd1234efgh5678\nDone.")
    answer = ask(reader(listing, [(plan, ())]), [plan], ["lagoon"])
    assert [row["file"] for row in answer["matches"]] == ["setup.md"]
    text = answer["matches"][0]["text"]
    assert "hunter22" not in text and "abcd1234" not in text and "Done." in text


def test_a_named_file_and_a_folder_listing(box):
    _, listing, plan, code = box
    made = reader(listing, [(plan, ()), (code, ())])
    named = ask(made, [plan, code], files=["readme.md"])
    assert [(row["folder"], row["file"]) for row in named["matches"]] == [(code["id"], "README.md")]
    listed = ask(made, [plan], listing=True)
    assert [(row["name"], row["files"]) for row in listed["entries"]] == [
        ("ideas", 1), ("budget.txt", None), ("photo.png", None)]


def test_a_file_that_is_not_text_is_found_by_name_only(box):
    _, listing, plan, _ = box
    answer = ask(reader(listing, [(plan, ())]), [plan], ["photo"])
    assert [(row["file"], row["text"]) for row in answer["matches"]] == [("photo.png", None)]


@pytest.mark.parametrize("change", [
    {"folders": []}, {"folders": ["../x"]}, {"persona": ""}, {"path": "C:\\"}, {"seconds": 0}, {"words": "vents"},
    {"words": ["a"] * 9}, {"list": 1},
])
def test_unexpected_requests_are_refused(change):
    good = {**question([], ["vents"]), "folders": ["f_1"]}
    assert fa.parse_request(good)
    assert fa.parse_request({**good, **change}) is None


def test_places_that_can_never_be_offered(box):
    tmp, listing, plan, _ = box
    (tmp / "home/.ssh").mkdir(parents=True)
    (tmp / "Holds").mkdir()
    (tmp / "Holds/link").symlink_to(tmp / "Plan", target_is_directory=True)
    for raw in ("Plan", "/", str(tmp), str(tmp / "home"), str(tmp / "home/.ssh"), str(tmp / "Plan/ideas"),
                str(tmp / "Holds/link"), str(tmp / "missing"), "/etc"):
        with pytest.raises(fa.Refused):
            fa.offer_folder(raw, path=listing)
    fa.withdraw_folder("plan", listing)
    made = reader(listing, [(plan, ())])
    assert ask(made, [plan], ["vents"]) == {"state": "denied"}


def test_a_check_in_tells_the_site_names_but_never_paths(box):
    tmp, listing, plan, code = box
    sent = []

    def post(path, body, _timeout):
        sent.append((path, body))
        return {"policy": {"revision": 5, "allowed": [
            {"id": plan["id"], "expiresAt": (time.time() + 600) * 1000, "except": []}]},
            "requests": [question([plan], ["vents"], epoch=made.epoch), question([plan], ["vents"], epoch="older")]}

    made = fa.Reader(post, listing)
    made.poll()
    assert made.work.qsize() == 1
    assert str(tmp) not in json.dumps(sent)
    report = made.report()
    assert report["policyRevision"] == 5 and report["confirmed"] == [plan["id"]]
    request, until = made.work.get()
    made.answer(request, made.handle(request, until))
    path, body = sent[-1]
    assert path.endswith("/result") and body["outcome"]["matches"][0]["file"] == "ideas/greenhouse.md"
    assert str(tmp) not in json.dumps(body)


def test_the_check_run_at_setup_passes_here():
    assert fa.safety_check()
