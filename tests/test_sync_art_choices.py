"""A render chosen in Kind Robots' Art Slots gets delivered into its game.

Silas, 2026-12-04 PT: "is this still useful and being tracked? Will my clicking these things do
something?" and then "Yes on the conductor step that reads my choices".
"""

import subprocess
from datetime import datetime, timedelta, timezone

import yaml

import scripts.sync_art_choices as choices

NOW = datetime(2026, 12, 5, 12, 0, tzinfo=timezone.utc)


def _row(slot="slime-city/cards/welder", image=284866, job=81234, others=((283508, 80111),), **extra):
    return {
        "slotKey": slot,
        "projectSlug": slot.split("/")[0],
        "label": "Welder",
        "artImageId": image,
        "artJobId": job,
        "source": "conductor-ledger",
        "sourceRef": "projects/slime-city/art/ROUND-1.yaml#welder@krea",
        "selectedAt": "2026-12-05T01:00:00.000Z",
        "approved": True,
        "available": True,
        "reviewState": "chosen",
        "others": [{"artImageId": i, "artJobId": j} for i, j in others],
        **extra,
    }


def _repo(tmp_path, files):
    repo = tmp_path / "kind_robots"
    repo.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True)
    return repo


def _sort(row, repo=None, requests=None, receipts=None):
    refs = choices.find_references(repo, choices.evidence_numbers([row]))
    return choices.classify(row, refs, requests or {}, receipts or {})


# ----------------------------------------------------------------------------- reading


def test_fetch_follows_the_cursor_and_quotes_it():
    calls = []

    def get(path):
        calls.append(path)
        if "after=" not in path:
            return 200, {"success": True, "data": {"slots": [{"slotKey": "a/one@2"}], "nextAfter": "a/one@2"}}
        return 200, {"success": True, "data": {"slots": [{"slotKey": "b/two"}], "nextAfter": None}}

    outcome, rows = choices.fetch_choices(get)
    assert outcome == "ok" and [row["slotKey"] for row in rows] == ["a/one@2", "b/two"]
    assert calls[1].endswith("after=a%2Fone%402")


def test_an_undeployed_endpoint_is_unavailable_not_an_error():
    assert choices.fetch_choices(lambda path: (404, None)) == ("unavailable", [])
    assert choices.fetch_choices(lambda path: (500, {"message": "boom"}))[0] == "error"


# ----------------------------------------------------------------------------- held


def test_only_an_approved_settled_available_choice_is_delivered():
    # The candidate sync selects a request's recorded job when a slot is empty: a default, which
    # must never be "delivered" over a later redo.
    assert _sort(_row(approved=False)) == {"state": "unapproved"}
    assert _sort(_row(reviewState="new-renders")) == {"state": "awaiting_review"}
    assert _sort(_row(available=False)) == {"state": "unavailable"}
    assert choices.evidence_numbers([_row(approved=False)]) == set()


# ----------------------------------------------------------------------------- evidence


def test_manifest_naming_another_render_is_a_swap(tmp_path):
    repo = _repo(tmp_path, {"utils/slimeCity/artManifest.ts": "export const ART = {\n  welder: 283508,\n}\n"})
    verdict = _sort(_row(), repo)
    assert verdict["state"] == "pending" and verdict["kind"] == "swap"
    assert verdict["wired"] == [{"art_image_id": 283508, "where": ["utils/slimeCity/artManifest.ts:2"]}]


def test_manifest_naming_the_chosen_render_is_in_use(tmp_path):
    repo = _repo(tmp_path, {"utils/slimeCity/artManifest.ts": "export const ART = {\n  welder: 284866,\n}\n"})
    assert _sort(_row(), repo) == {"state": "in_use", "evidence": "utils/slimeCity/artManifest.ts:2"}


def test_a_file_listing_every_render_does_not_hide_a_manifest_that_wires_the_other(tmp_path):
    repo = _repo(tmp_path, {
        "utils/slimeCity/receipts.json": '{"welder": [283508, 284866]}\n',
        "utils/slimeCity/artManifest.ts": "export const ART = { welder: 283508 }\n",
    })
    verdict = _sort(_row(), repo)
    assert verdict["kind"] == "swap"
    assert verdict["wired"][0]["where"] == ["utils/slimeCity/artManifest.ts:1"]
    # Once the manifest names the chosen render, the listing file is no longer a reason to wait.
    (repo / "utils/slimeCity/artManifest.ts").write_text("export const ART = { welder: 284866 }\n")
    subprocess.run(["git", "-C", str(repo), "add", "-A"], check=True)
    assert _sort(_row(), repo)["state"] == "in_use"


def test_no_id_anywhere_means_the_game_takes_the_file_by_key(tmp_path):
    repo = _repo(tmp_path, {"utils/slimeCity/cards.ts": "export const CARDS = ['welder']\n"})
    assert _sort(_row(), repo) == {"state": "pending", "kind": "deliver"}


def test_a_bare_number_is_not_a_job_but_a_job_map_is(tmp_path):
    # Old ArtImage ids share the ArtJob number range: 81234 in another game's image manifest is
    # not this render. Space Couch's alienArtJobs.ts is.
    stranger = _repo(tmp_path, {"utils/ecotone/artManifest.ts": "export const ART = { fern: 81234 }\n"})
    assert _sort(_row(), stranger) == {"state": "pending", "kind": "deliver"}
    couch = _repo(tmp_path / "b", {"utils/gameOfCaptains/alienArtJobs.ts": "  'aliens/welder': 81234,\n"})
    assert _sort(_row(), couch)["state"] == "in_use"
    # A job map naming the other render's job, and not the chosen one, is a swap.
    other = _repo(tmp_path / "c", {"utils/gameOfCaptains/alienArtJobs.ts": "  'aliens/welder': 80111,\n"})
    assert _sort(_row(), other)["kind"] == "swap"
    # An ArtImage id sitting in a job map is some other render's ArtJob.
    clash = _repo(tmp_path / "d", {"utils/gameOfCaptains/alienArtJobs.ts": "  'aliens/moth': 284866,\n"})
    assert _sort(_row(), clash) == {"state": "pending", "kind": "deliver"}


def test_prose_about_a_render_is_not_wiring(tmp_path):
    repo = _repo(tmp_path, {
        "docs/slime-city-art.md": "Round 1 shipped ArtImage 284866; 283508 was the first pass.\n",
        "utils/slimeCity/artManifest.ts": "export const ART = { welder: 283508 }\n",
    })
    assert _sort(_row(), repo)["kind"] == "swap"
    notes = _repo(tmp_path / "notes", {"docs/slime-city-art.md": "Round 1 shipped ArtImage 284866.\n"})
    assert _sort(_row(), notes) == {"state": "pending", "kind": "deliver"}


def test_a_test_file_wires_nothing(tmp_path):
    # Space Couch's verifier lists the ArtJobs of the renders it rejected. That is not the game
    # showing them: the job map names the chosen render's job, so the choice is in use.
    couch = _repo(tmp_path, {
        "utils/gameOfCaptains/alienArtJobs.ts": "  'aliens/welder': 81234,\n",
        "utils/scripts/verifyAlienArtJobs.test.ts": "const rejectedJobs = new Set([80111, 80112])\n",
    })
    assert _sort(_row(), couch) == {"state": "in_use", "evidence": "utils/gameOfCaptains/alienArtJobs.ts:1"}
    # A test naming the chosen render is not the game showing it either.
    pinned = _repo(tmp_path / "b", {"tests/art.spec.ts": "expect(art.welder).toBe(284866) // ArtImage\n"})
    assert _sort(_row(), pinned) == {"state": "pending", "kind": "deliver"}
    # When a manifest does wire the other render, the test pinning it is listed after it.
    both = _repo(tmp_path / "c", {
        "utils/slimeCity/towerArt.ts": "export const ART = { welder: 283508 }\n",
        "utils/scripts/verifyTowerArt.test.ts": "assert.equal(ART.welder, 283508) // ArtImage\n",
    })
    assert _sort(_row(), both)["wired"] == [{
        "art_image_id": 283508,
        "where": ["utils/slimeCity/towerArt.ts:1", "utils/scripts/verifyTowerArt.test.ts:1"],
    }]


def test_image_file_names_count_as_wiring(tmp_path):
    repo = _repo(tmp_path, {"utils/x/art.ts": "const src = '/images/generated/artimage-284866-ab12.webp'\n"})
    assert _sort(_row(), repo)["state"] == "in_use"


def test_request_slot_follows_the_request_row(tmp_path):
    row = _row(slot="ruler-hooked/characters/druid", source="conductor-request",
               sourceRef="art-prompts.yaml#rh-druid", others=((270001, 70001),))
    assert _sort(row, requests={"rh-druid": {"id": "rh-druid", "last_art_job_id": 81234}}) \
        == {"state": "in_use", "evidence": "request"}
    assert _sort(row, requests={"rh-druid": {"id": "rh-druid", "last_art_job_id": 70001}}) \
        == {"state": "pending", "kind": "request", "request": "rh-druid", "recorded_job": 70001}
    # A request row that is gone falls back to what kind_robots names.
    assert _sort(row, requests={}) == {"state": "pending", "kind": "deliver"}


def test_a_receipt_settles_a_slot_until_the_choice_changes(tmp_path):
    directory = tmp_path / "art-choices-delivered"
    directory.mkdir()
    (directory / "slime-city.yaml").write_text(
        "slime-city/cards/welder:\n  art_image_id: 284866\n  where: kind_robots#6601\n"
        "slime-city/cards/plain: 284000\n"
    )
    receipts = choices.load_receipts(directory)
    assert receipts == {"slime-city/cards/welder": 284866, "slime-city/cards/plain": 284000}
    assert _sort(_row(), receipts=receipts) == {"state": "in_use", "evidence": "receipt"}
    assert _sort(_row(image=285999), receipts=receipts) == {"state": "pending", "kind": "deliver"}


# ----------------------------------------------------------------------------- report


def test_report_groups_pending_by_project_and_keeps_first_seen(tmp_path):
    rows = [
        _row(),
        _row(slot="slime-city/cards/medic", image=284900, job=81300, others=()),
        _row(slot="emperor-of-dust/cast/f021", image=280001, job=79001, approved=False),
    ]
    previous = {"pending": {"slime-city": [
        {"slot": "slime-city/cards/welder", "art_image_id": 284866, "first_seen": "2026-12-01"},
        {"slot": "slime-city/cards/medic", "art_image_id": 111, "first_seen": "2026-11-20"},
    ]}}
    report = choices.build_report(rows, {}, {}, {}, previous, NOW)
    assert report["totals"] == {
        "chosen": 3, "in_use": 0, "pending": 2, "unapproved": 1, "awaiting_review": 0, "unavailable": 0,
    }
    welder, medic = sorted(report["pending"]["slime-city"], key=lambda e: e["slot"], reverse=True)
    assert welder["first_seen"] == "2026-12-01" and welder["kind"] == "deliver"
    assert welder["source"] == "projects/slime-city/art/ROUND-1.yaml#welder@krea"
    # A different render chosen for the slot is a new delivery, dated today.
    assert medic["first_seen"] == "2026-12-05"
    assert "emperor-of-dust" not in report["pending"]

    path = tmp_path / "art-choices.yaml"
    choices.save_report(report, path)
    assert path.read_text().startswith("# Written by scripts/sync_art_choices.py")
    assert choices.load_report(path) == yaml.safe_load(yaml.safe_dump(report))
    assert choices.actionable(report, NOW) == ["deliver 2 chosen render(s) for slime-city (2 deliver)"]


def test_actionable_flags_a_stopped_sync_and_a_missing_endpoint():
    assert choices.actionable({}, NOW) == []
    fresh = {"generated_at": "2026-12-05T11:30:00Z", "endpoint": "ok", "pending": {}}
    assert choices.actionable(fresh, NOW) == []
    stale = {**fresh, "generated_at": "2026-12-05T02:00:00Z"}
    assert "stopped syncing choices" in choices.actionable(stale, NOW)[0]

    down = choices.mark_unavailable({"pending": {"slime-city": [{"slot": "s", "kind": "swap"}]}}, NOW - timedelta(hours=50))
    assert down["endpoint"] == "unavailable" and down["pending"]["slime-city"]
    again = choices.mark_unavailable(down, NOW)
    assert again["endpoint_unavailable_since"] == down["endpoint_unavailable_since"]
    items = choices.actionable(again, NOW)
    assert items[0] == "deliver 1 chosen render(s) for slime-city (1 swap)"
    assert "unavailable for over 48h" in items[1]
    # The first failed read is not yet a reason to page anyone.
    assert choices.actionable(choices.mark_unavailable({}, NOW), NOW) == []


def test_check_reads_the_committed_report(tmp_path, capsys):
    path = tmp_path / "art-choices.yaml"
    assert choices.check(path) == 2
    choices.save_report(choices.build_report([_row(approved=False)], {}, {}, {}, None, choices.rec.now_utc()), path)
    assert choices.check(path) == 0
    choices.save_report(choices.build_report([_row()], {}, {}, {}, None, choices.rec.now_utc()), path)
    assert choices.check(path) == 1
    assert "deliver 1 chosen render(s) for slime-city (1 deliver)" in capsys.readouterr().out
