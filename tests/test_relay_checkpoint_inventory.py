import hashlib
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "relay_checkpoint_inventory",
    ROOT / "ops" / "home-server" / "relay_checkpoint_inventory.py",
)
inventory = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(inventory)


def test_exact_full_filename_and_separator_normalization():
    result = inventory.checkpoint_inventory(
        ["pony/hero.safetensors", "pony\\hero.safetensors", "sdxl/hero.safetensors"],
        1000.25,
        1001,
    )
    expected = sorted([
        hashlib.sha256(b"pony/hero.safetensors").hexdigest(),
        hashlib.sha256(b"sdxl/hero.safetensors").hexdigest(),
    ])
    assert result == {"sampledAtMs": 1000250, "digests": expected}


def test_stale_unreported_or_malformed_is_unknown():
    assert inventory.checkpoint_inventory(None, 1000, 1001) is None
    assert inventory.checkpoint_inventory(["hero"], 1000, 1901) is None
    assert inventory.checkpoint_inventory(["hero"], 1000, 999) is None
    assert inventory.checkpoint_inventory(["hero"] * 4097, 1000, 1001) is None
    assert inventory.checkpoint_inventory(["hero", None], 1000, 1001) is None
    assert inventory.checkpoint_inventory(["bad\nname"], 1000, 1001) is None


def test_empty_complete_inventory_does_not_look_unknown():
    assert inventory.checkpoint_inventory([], 1000, 1001) == {
        "sampledAtMs": 1000000,
        "digests": [],
    }
