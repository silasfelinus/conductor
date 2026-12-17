import io

from PIL import Image
import pytest

from scripts.inspect_serendipity_motion import inspect_webp


def clip_bytes(loop=0):
    frames = [Image.new("RGB", (8, 8), (i % 3 * 60, 0, 0)) for i in range(32)]
    output = io.BytesIO()
    frames[0].save(output, format="WEBP", save_all=True, append_images=frames[1:],
                   duration=[62, 63] * 16, loop=loop, lossless=True)
    return output.getvalue()


def test_inspected_candidate_is_not_approved():
    result = inspect_webp(clip_bytes(), (8, 8), 16, 2)
    assert result["frames"] == 32
    assert result["durationMs"] == 2000
    assert result["maxAdjacentDifference"] > 0
    assert result["visualReviewRequired"] is True
    assert len(result["sha256"]) == 64


def test_rejects_wrong_size_and_finite_loop():
    with pytest.raises(ValueError, match="dimensions"):
        inspect_webp(clip_bytes(), (9, 8), 16, 2)
    with pytest.raises(ValueError, match="loop mode"):
        inspect_webp(clip_bytes(loop=1), (8, 8), 16, 2)


def test_rejects_static_and_malformed_bytes():
    output = io.BytesIO()
    Image.new("RGB", (8, 8)).save(output, format="WEBP")
    with pytest.raises(ValueError, match="animated"):
        inspect_webp(output.getvalue(), (8, 8), 16, 2)
    with pytest.raises(OSError):
        inspect_webp(b"not a webp", (8, 8), 16, 2)
