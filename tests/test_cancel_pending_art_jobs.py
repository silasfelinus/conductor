import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import cancel_pending_art_jobs as cancel  # noqa: E402


def test_cancels_only_pending(tmp_path, monkeypatch, capsys):
    listing = tmp_path / "list.yaml"
    listing.write_text("reason: test\njobs:\n- id: 1\n- id: 2\n- id: 3\n", encoding="utf-8")
    statuses = {1: "PENDING", 2: "RUNNING", 3: "DONE"}
    posts = []

    def fake_http_json(method, url, body=None, timeout=60):
        job_id = int(url.rstrip("/").split("/")[-1] if method == "GET" else url.split("/")[-2])
        if method == "GET":
            return 200, {"success": True, "data": {"job": {"id": job_id, "status": statuses[job_id]}}}
        posts.append(job_id)
        return 200, {"success": True}

    monkeypatch.setattr(cancel.consumer, "http_json", fake_http_json)
    monkeypatch.setattr(cancel.consumer, "KR_API_TOKEN", "x")
    monkeypatch.setattr(sys, "argv", ["cancel", str(listing), "--live"])
    assert cancel.main() == 0
    assert posts == [1]
    out = capsys.readouterr().out
    assert "2: skipped (RUNNING)" in out and "3: skipped (DONE)" in out


def test_dry_run_posts_nothing(tmp_path, monkeypatch):
    listing = tmp_path / "list.yaml"
    listing.write_text("jobs:\n- id: 7\n", encoding="utf-8")
    calls = []

    def fake_http_json(method, url, body=None, timeout=60):
        calls.append(method)
        return 200, {"success": True, "data": {"job": {"status": "PENDING"}}}

    monkeypatch.setattr(cancel.consumer, "http_json", fake_http_json)
    monkeypatch.setattr(sys, "argv", ["cancel", str(listing)])
    assert cancel.main() == 0
    assert calls == ["GET"]
