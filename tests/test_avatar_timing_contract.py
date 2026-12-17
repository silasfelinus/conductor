"""Run the offline avatar timing unit suite in the standard test tree."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ops/home-server"))
from test_avatar_timing_benchmark import TimingTests as TestAvatarTiming
