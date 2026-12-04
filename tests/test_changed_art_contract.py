import pytest

from scripts import check_changed_art_contract as preflight


def test_strict_live_rejects_missing_contract():
    with pytest.raises(RuntimeError, match="unavailable"):
        preflight.strict_live([{"id": 0}], runner=lambda rows: None)


def test_strict_live_rejects_incomplete_results():
    with pytest.raises(RuntimeError, match="incomplete"):
        preflight.strict_live([{"id": 0}], runner=lambda rows: [])


def test_ledger_preflight_receives_composed_prompt_and_skips_receipts():
    ledger = {
        "lanes": [{"key": "paint", "engine": "krea2", "prompt": "prose",
                   "suffix": "Rich brushwork as appropriate.", "cfg": 1, "steps": 8}],
        "subjects": [
            {"key": "new", "prompt_prose": "An empty felt tabletop."},
            {"key": "accepted", "prompt_prose": "An amber glass bowl.", "jobs": {"paint": 123}},
        ],
    }
    def live(rows):
        assert len(rows) == 1
        assert rows[0]["prompt"] == "An empty felt tabletop, Rich brushwork as appropriate."
        assert rows[0]["engine"] == "krea2"
        assert rows[0]["cfg"] == 1
        assert rows[0]["steps"] == 8
        return [{"id": 0, "violations": [{"rule": "conditional-instruction"}]}]
    failures, count = preflight.ledger_failures(ledger, live=live)
    assert count == 1
    assert len(failures) == 1
    assert "new [paint]" in failures[0]
    assert "conditional-instruction" in failures[0]
