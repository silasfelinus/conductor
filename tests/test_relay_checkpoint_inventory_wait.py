"""A stale checkpoint snapshot gets one bounded wait for its refresh."""

import importlib.util
import sys
import threading
import time
from pathlib import Path

HOME_SERVER = Path(__file__).resolve().parent.parent / "ops" / "home-server"


def load_relay():
    sys.path.insert(0, str(HOME_SERVER))
    spec = importlib.util.spec_from_file_location(
        "relay_agent_inventory_wait", HOME_SERVER / "relay_agent.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


INFO = {
    "CheckpointLoaderSimple": {
        "input": {"required": {"ckpt_name": [["a.safetensors", "b.safetensors"]]}}
    }
}


def prime(relay, monkeypatch, at):
    monkeypatch.setattr(relay, "_object_info_cache", {"at": at, "data": INFO})
    monkeypatch.setattr(
        relay, "_checkpoint_inventory_refresh", {"thread": None, "requested_at": 0.0}
    )


def test_fresh_snapshot_is_advertised_without_a_refresh(monkeypatch):
    relay = load_relay()
    prime(relay, monkeypatch, time.time())
    monkeypatch.setattr(
        relay, "warm_object_info_async", lambda: (_ for _ in ()).throw(AssertionError)
    )
    assert len(relay.checkpoint_inventory_for_claim()["digests"]) == 2


def test_stale_snapshot_is_refreshed_before_the_claim(monkeypatch):
    relay = load_relay()
    prime(relay, monkeypatch, time.time() - 3600)

    def refresh():
        def run():
            relay._object_info_cache["at"] = time.time()

        thread = threading.Thread(target=run, daemon=True)
        thread.start()
        return thread

    monkeypatch.setattr(relay, "warm_object_info_async", refresh)
    assert len(relay.checkpoint_inventory_for_claim()["digests"]) == 2


def test_slow_refresh_does_not_hold_the_claim(monkeypatch):
    relay = load_relay()
    prime(relay, monkeypatch, time.time() - 3600)
    monkeypatch.setattr(relay, "_CHECKPOINT_INVENTORY_WAIT_SECONDS", 0.05)
    release = threading.Event()

    def refresh():
        thread = threading.Thread(target=release.wait, daemon=True)
        thread.start()
        return thread

    monkeypatch.setattr(relay, "warm_object_info_async", refresh)
    started = time.time()
    assert relay.checkpoint_inventory_for_claim() is None
    assert time.time() - started < 2
    # The running refresh is reused, not restarted.
    monkeypatch.setattr(
        relay, "warm_object_info_async", lambda: (_ for _ in ()).throw(AssertionError)
    )
    assert relay.checkpoint_inventory_for_claim() is None
    release.set()
