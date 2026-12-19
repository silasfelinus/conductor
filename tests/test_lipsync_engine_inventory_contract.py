"""Run the lip-sync engine inventory unit suite in the standard test tree."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from test_lipsync_engine_inventory import InventoryTests as TestLipsyncEngineInventory
