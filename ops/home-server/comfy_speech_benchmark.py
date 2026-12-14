"""Offline fixtures for Serendipity t-027. Never launches or contacts an engine.

Use only with an isolated, authorized GPU benchmark window. The pinned node
can download models automatically; stage weights and enforce offline mode
before any future live execution. Fixture generation is not inference.
"""
import argparse
import hashlib
import json
from pathlib import Path

NODE_COMMIT = "d8122a8ba835b65fd65c113d2b273b1ad1579293"
NODE_REPO = "https://github.com/1038lab/ComfyUI-QwenTTS"
NODE = "AILab_Qwen3TTSCustomVoice_Advanced"
MODELS = {
    "0.6B": {
        "repo": "Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice",
        "revision": "85e237c12c027371202489a0ec509ded67b5e4b5",
        "weight_sha256": "bc3c7e785eb961179c25450d1acff03f839e0002f2f3a5aeb67b5735c0fa2adb",
    },
    "1.7B": {
        "repo": "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",
        "revision": "0c0e3051f131929182e2c023b9537f8b1c68adfe",
        "weight_sha256": "38b1d5971bdbd982b561cccec982669a53b0537c3cf5e9bd4778ed07bb2f5137",
    },
}
LINES = {
    "reply": "Hello! The relay is awake, and your next request is ready.",
    "podcast": "Welcome to Kind Radio. Tonight we meet a tiny robot with a big "
               "idea: painting a mural for the neighborhood. Stay with us for "
               "the story, a little science, and a surprise.",
}
SPEAKERS = ("Ryan", "Aiden")


def workflow(size, line, speaker, seed=7, keep_warm=False):
    """Fixed synthetic text and speaker IDs. No references or personal audio."""
    if size not in MODELS or line not in LINES or speaker not in SPEAKERS:
        raise ValueError("unknown benchmark fixture")
    if type(seed) is not int or not 0 <= seed < 2**32:
        raise ValueError("invalid benchmark seed")
    return {
        "1": {"class_type": NODE, "inputs": {
            "text": LINES[line], "speaker": speaker, "model_size": size,
            "device": "cuda", "precision": "bf16", "language": "English",
            "instruct": "", "do_sample": False, "max_new_tokens": 1024,
            "attention": "sdpa", "unload_models": not keep_warm, "seed": seed,
        }},
        "2": {"class_type": "SaveAudio", "inputs": {
            "audio": ["1", 0], "filename_prefix": "serendipity-bench/" +
            size + "-" + line + "-" + speaker + "-" + str(seed),
        }},
    }


def validate_graph(graph, object_info):
    """Check pinned graph inputs against a saved isolated /object_info receipt."""
    if not isinstance(object_info, dict):
        raise ValueError("missing object_info")
    for row in graph.values():
        spec = object_info.get(row["class_type"])
        if not isinstance(spec, dict):
            raise ValueError("required node unavailable: " + row["class_type"])
        schema = spec.get("input", {})
        required = schema.get("required", {})
        inputs = {**required, **schema.get("optional", {})}
        for key in required:
            if key not in row["inputs"]:
                raise ValueError("missing required input: " + key)
        for key, value in row["inputs"].items():
            if key not in inputs:
                raise ValueError("unknown input: " + key)
            kind = inputs[key][0]
            if isinstance(kind, list) and value not in kind:
                raise ValueError("unsupported option: " + key)
    if "AUDIO" not in object_info[NODE].get("output", []):
        raise ValueError("speech node does not expose audio")
    return True


def weight_verified(size, path):
    """Hash a local weight file in bounded chunks; no model is loaded."""
    if size not in MODELS:
        raise ValueError("unknown model")
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest() == MODELS[size]["weight_sha256"]


def plan():
    return {
        "schemaVersion": 1,
        "node": {"repo": NODE_REPO, "revision": NODE_COMMIT, "license": "GPL-3.0"},
        "models": MODELS, "model_license": "Apache-2.0",
        "staging_root": "D:/comfy-speech-benchmark",
        "production_modified": False, "launch_authorized": False,
        "workloads": [
            {"size": size, "line": line, "speaker": speaker,
             "graph": workflow(size, line, speaker)}
            for size in MODELS for line in LINES for speaker in SPEAKERS
        ],
        "metrics": ["cold_load_s", "first_audio_s", "full_render_s",
                    "audio_duration_s", "real_time_factor", "peak_vram_mib",
                    "min_free_ram_mib", "release_verified"],
        "limitations": [
            "No inference or staged dependency lock verified.",
            "Weight SHA256 covers main model only; full snapshot integrity pending.",
            "SaveAudio receipt is complete audio, not streaming first audio.",
            "Compare to native SAPI with the same text; do not claim equivalent voice.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--object-info", type=Path)
    parser.add_argument("--verify-weight", nargs=2, metavar=("SIZE", "PATH"))
    args = parser.parse_args()
    report = plan()
    if args.object_info:
        spec = json.loads(args.object_info.read_text(encoding="utf-8"))
        for item in report["workloads"]:
            validate_graph(item["graph"], spec)
        report["node_schema_verified"] = True
    if args.verify_weight:
        size, path = args.verify_weight
        report["main_weight_verified"] = weight_verified(size, path)
    print(json.dumps(report, indent=2))
    return 1 if report.get("main_weight_verified") is False else 0


if __name__ == "__main__":
    raise SystemExit(main())
