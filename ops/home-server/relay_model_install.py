"""The 3D model lane of kr-download: finished GLBs for Holodeck's 3D assets.

A session puts a small record of the file (hash and size, never its name) on
Conductor's main branch, then hands the file itself to Kind Robots, which takes
only bytes that match a record. This lane fetches what is waiting there, checks
the record, the hash and the model for itself, and saves it in the 3D assets
folder. Nothing already in that folder is ever replaced. See MODEL-INSTALLS.md.
"""
import hashlib
import json
import os
import re
import struct
import urllib.error
import urllib.request
from pathlib import Path

RECORDS = ("https://raw.githubusercontent.com/silasfelinus/conductor/main/"
           "ops/home-server/model-installs/")
MAX_BYTES = 64 * 1024 * 1024
MAX_JSON_BYTES = 8 * 1024 * 1024
SHA256 = re.compile(r"[0-9a-f]{64}")
DEVICE_NAME = re.compile(r"(?i)(?:con|prn|aux|nul|com\d|lpt\d)(?:\.|$)")


class Refused(ValueError):
    """These bytes can never be installed, so trying again won't help."""


def _rows(doc, key):
    rows = doc.get(key, [])
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise Refused(f"its list of {key} is damaged")
    return rows


def _has(rows, index):
    return type(index) is int and 0 <= index < len(rows)


def inspect_glb(data):
    """Refuse anything but one whole, self-contained GLB with a shape in it.
    Skeletons and moves are welcome; what they hold is counted, not changed."""
    if len(data) > MAX_BYTES:
        raise Refused("it is larger than 64 MiB")
    if len(data) < 28 or data[:4] != b"glTF":
        raise Refused("it is not a GLB file")
    version, size, length, kind = struct.unpack_from("<IIII", data, 4)
    if version != 2 or size != len(data):
        raise Refused("it is cut short or not a version 2 GLB")
    end = 20 + length
    if kind != 0x4E4F534A or not 0 < length <= MAX_JSON_BYTES or length % 4 or end + 8 > size:
        raise Refused("its description is damaged")
    binary, binary_kind = struct.unpack_from("<II", data, end)
    if binary_kind != 0x004E4942 or not 0 < binary <= size - end - 8:
        raise Refused("its shape data is missing")
    try:
        doc = json.loads(data[20:end])
    except (ValueError, RecursionError) as error:
        raise Refused("its description is damaged") from error
    if not isinstance(doc, dict) or not isinstance(doc.get("asset"), dict) or doc["asset"].get("version") != "2.0":
        raise Refused("its description is damaged")

    buffers, views, accessors, images, meshes, nodes, skins, moves = (
        _rows(doc, key) for key in ("buffers", "bufferViews", "accessors", "images",
                                    "meshes", "nodes", "skins", "animations"))
    if any("uri" in row for row in buffers + images):
        raise Refused("it needs other files that are not inside it")
    if not buffers or type(buffers[0].get("byteLength")) is not int or not 0 < buffers[0]["byteLength"] <= binary:
        raise Refused("its shape data is missing")
    for view in views:
        start, count = view.get("byteOffset", 0), view.get("byteLength")
        if not _has(buffers, view.get("buffer")) or type(start) is not int or type(count) is not int or start < 0 or count < 1:
            raise Refused("its shape data is damaged")
        if view["buffer"] == 0 and start + count > buffers[0]["byteLength"]:
            raise Refused("its shape data is cut short")
    if any("bufferView" in row and not _has(views, row["bufferView"]) for row in accessors + images):
        raise Refused("its shape data is damaged")

    shapes = [shape for mesh in meshes for shape in _rows(mesh, "primitives")]
    if not shapes or not all(isinstance(shape.get("attributes"), dict)
                             and _has(accessors, shape["attributes"].get("POSITION")) for shape in shapes):
        raise Refused("there is no shape in it")
    joints = set()
    for skin in skins:
        bones = skin.get("joints")
        if not isinstance(bones, list) or not bones or not all(_has(nodes, bone) for bone in bones):
            raise Refused("its skeleton is damaged")
        joints.update(bones)
    for move in moves:
        samplers, channels = _rows(move, "samplers"), _rows(move, "channels")
        if not channels or not all(_has(samplers, channel.get("sampler")) for channel in channels) or not all(
                _has(accessors, sampler.get(side)) for sampler in samplers for side in ("input", "output")):
            raise Refused("its moves are damaged")
    return {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data),
            "joints": len(joints), "moves": len(moves)}


def file_name(value):
    """One plain file name ending in .glb, or a refusal."""
    name = value if isinstance(value, str) else ""
    stem = name[:-4]
    if (not name.lower().endswith(".glb") or not 1 <= len(stem) <= 96
            or not stem[0].isalnum() or stem[-1] in " ."
            or not all(char.isalnum() or char.isprintable() and char not in '<>:"/\\|?*' for char in stem)
            or DEVICE_NAME.match(stem)):
        raise Refused("its name is not a plain file name ending in .glb")
    return stem + ".glb"


def assets_folder():
    """Holodeck's 3D assets folder, by the way to Alexandria that answers now."""
    configured = os.environ.get("KR_HOLODECK_MODELS_DIR", "").strip()
    if configured:
        return Path(configured)
    import folder_agent

    return Path(folder_agent.share_root("pc"), "kindrobots", "3d-assets")


def _read(path):
    try:
        return path.read_bytes() if path.stat().st_size <= MAX_BYTES else None
    except FileNotFoundError:
        return None


def install(folder, name, data):
    """Save the model under its own name, or a numbered one if that name holds
    something else. Returns the name, whether or not it was there already."""
    if not folder.is_dir():
        raise OSError("the 3D assets folder does not answer")
    stem = file_name(name)[:-4]
    for number in range(1, 100):
        target = folder / (f"{stem}.glb" if number == 1 else f"{stem} ({number}).glb")
        if target.exists():
            if _read(target) == data:
                return target.name
            continue
        draft = folder / f".{hashlib.sha256(data).hexdigest()[:16]}.part"
        try:
            draft.write_bytes(data)
            if _read(draft) != data:
                raise OSError("the file did not arrive whole")
            draft.rename(target)
        finally:
            draft.unlink(missing_ok=True)
        return target.name
    raise Refused("that name is already used too many times")


def fetch(url, limit, bearer=None, timeout=300, opener=urllib.request.urlopen):
    request = urllib.request.Request(url, headers={"User-Agent": "kr-download/models"})
    if bearer:
        # Not sent on if the site answers with a redirect.
        request.add_unredirected_header("Authorization", f"Bearer {bearer}")
    with opener(request, timeout=timeout) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise OSError("the answer is longer than expected")
    return data


class ModelLane:
    """Ask for waiting models and bring them home, one look per poll."""

    def __init__(self, base_url, token, api, log, *, get=fetch, folder=assets_folder):
        self.base = f"{base_url}/api/model-installs"
        self.token, self.api, self.log = token, api, log
        self.get, self.folder = get, folder
        self.said = {}

    def _say_once(self, key, message):
        if self.said.get(key) != message:
            self.said[key] = message
            self.log(message)

    def _bring(self, model):
        sha = model["sha256"]
        record = json.loads(self.get(f"{RECORDS}{sha}.json", 4096))
        if not isinstance(record, dict) or record.get("sha256") != sha or type(record.get("bytes")) is not int:
            raise Refused("Conductor has no record of it")
        name = file_name(model.get("name"))
        data = self.get(f"{self.base}/{sha}/file", min(record["bytes"], MAX_BYTES), self.token)
        if len(data) != record["bytes"] or hashlib.sha256(data).hexdigest() != sha:
            raise OSError("the bytes do not match Conductor's record")
        facts = inspect_glb(data)
        return install(self.folder(), name, data), facts

    def process(self):
        """True if anything was settled. Trouble that may pass leaves the model
        waiting for the next poll; only bytes that can never work are refused."""
        status, answer = self.api("GET", self.base)
        if status != 200:
            return False
        models = ((answer or {}).get("data") or {}).get("models") or []
        settled = False
        for model in models:
            sha = model.get("sha256") if isinstance(model, dict) else None
            if not isinstance(sha, str) or not SHA256.fullmatch(sha):
                continue
            try:
                saved, facts = self._bring(model)
                result = {"status": "installed"}
                message = (f"3D model {sha[:12]}: saved as {saved} "
                           f"({facts['joints']} joints, {facts['moves']} moves)")
            except Refused as error:
                result = {"status": "refused", "reason": str(error)}
                message = f"3D model {sha[:12]}: refused, {error}"
            except (OSError, ValueError, KeyError) as error:
                self._say_once(sha, f"3D model {sha[:12]}: not yet, {error}")
                continue
            told, _ = self.api("POST", f"{self.base}/{sha}/result", result)
            if told == 200:
                self.said.pop(sha, None)
                self.log(message)
                settled = True
            else:
                self._say_once(sha, f"{message}; the site did not take the news (HTTP {told})")
        return settled
