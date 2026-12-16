"""Bounded read-only filename evidence for the existing Comfy relay poll."""

import hashlib
import math


def checkpoint_inventory(names, sampled_at, now):
    """Return exact separator-normalized filename hashes, not weight hashes.

    A missing or stale inventory is unknown, not an empty model list. Never
    truncate: an incomplete list could falsely say a model is not installed.
    """
    if (
        not isinstance(names, (list, tuple))
        or len(names) > 4096
        or not isinstance(sampled_at, (int, float))
        or not isinstance(now, (int, float))
        or not math.isfinite(sampled_at)
        or not math.isfinite(now)
        or sampled_at <= 0
        or not 0 <= now - sampled_at <= 900
    ):
        return None
    if any(
        not isinstance(name, str)
        or not name
        or len(name) > 512
        or any(ord(char) < 32 or ord(char) == 127 for char in name)
        for name in names
    ):
        return None
    try:
        digests = sorted({
            hashlib.sha256(name.replace("\\", "/").encode("utf-8")).hexdigest()
            for name in names
        })
    except UnicodeEncodeError:
        return None
    return {"sampledAtMs": int(sampled_at * 1000), "digests": digests}
