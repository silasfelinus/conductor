#!/usr/bin/env python3
"""Validate the guided 3D adaptation spec against the existing 2D route and canon."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SPEC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "guided3dRoute.json"
ROUTE = ROOT / "rainbowRoute.json"

REQUIRED_PILOTS = ("maribel", "azure", "solenne", "vivi")
REQUIRED_COPILOTS = ("Biscuit", "Comet", "Butter", "Glitch")
REQUIRED_BOSSES = (
    "Pearl Seahorse",
    "Aurelia Array",
    "Clawburst",
    "Delphion",
    "Sawtooth Regent",
    "Lantern Ray",
    "Glass Eel",
    "Prism Leviathan",
    "Eclipse Crown",
)
REQUIRED_COMFORT = (
    "speed-limit",
    "horizon-stabilize",
    "seated",
    "standing",
    "reduced-flashes",
    "non-color-cues",
    "no-forced-room-scale",
)
REQUIRED_RESCUES = (
    "rescuedStation",
    "rescuedNemi",
    "rescuedCourier",
    "stoppedRelay",
    "rescuedNavigator",
    "captivesFreed",
)


def load(path: Path) -> dict:
    return json.loads(path.read_text())


def main() -> int:
    spec = load(SPEC)
    route = load(ROUTE)
    errors: list[str] = []

    def check(ok: bool, msg: str) -> None:
        if not ok:
            errors.append(msg)

    preserve = spec.get("preserve") or {}
    check(preserve.get("campaign2d") is True, "2D campaign must be preserved")
    check(preserve.get("hangar") is True, "hangar must be preserved")
    check(preserve.get("localCoopSeats") == 4, "flat local co-op stays 1-4")
    check(preserve.get("onlineMultiplayer") is False, "online multiplayer stays waived")
    check(preserve.get("publicPlay") is False, "public Play stays gated")
    check(
        preserve.get("saveNamespace2d") == "rainbow-bullet-hell-space-princess",
        "2D save namespace must stay unchanged",
    )
    guided_ns = preserve.get("saveNamespaceGuided3d")
    check(
        isinstance(guided_ns, str)
        and guided_ns != preserve.get("saveNamespace2d")
        and guided_ns.startswith("rainbow-bullet-hell-space-princess-"),
        "guided 3D saves must use a separate namespace",
    )

    cast = spec.get("cast") or {}
    pilots = cast.get("pilots") or []
    check([p.get("key") for p in pilots] == list(REQUIRED_PILOTS), "four canon pilots")
    check(
        [p.get("copilot") for p in pilots] == list(REQUIRED_COPILOTS),
        "cat copilot squadron must stay Biscuit/Comet/Butter/Glitch",
    )
    check(cast.get("squadron") == "C.A.T.S.", "squadron remains C.A.T.S.")
    check(cast.get("liaison") == "Lilt-7", "Lilt-7 remains the liaison")
    check("DOGS" in (cast.get("withdrawn") or []), "DOGS stay withdrawn")

    sim = spec.get("simulation") or {}
    check(sim.get("hz") == 60, "guided sim stays 60 Hz")
    check(sim.get("aim") == "independent of flight heading", "aim is independent")
    check(set(sim.get("weapons") or []) >= {"tap", "charge", "intercept"}, "charge and intercept")
    check(set(REQUIRED_COMFORT) <= set(sim.get("comfort") or []), "comfort options missing")
    check(
        set(sim.get("flatInput") or []) >= {"mouse", "keyboard", "gamepad", "touch"},
        "flat input coverage",
    )

    route_nodes = {n["id"] for n in route["nodes"] if n["id"] != "start"}
    spec_nodes = {p["node"] for p in spec.get("paths") or []}
    check(route_nodes == spec_nodes, f"guided paths must cover the 2D route nodes: {route_nodes ^ spec_nodes}")

    bosses = spec.get("bosses") or []
    check([b.get("name") for b in bosses] == list(REQUIRED_BOSSES), "nine established bosses in order")
    for boss in bosses:
        phases = boss.get("phases") or []
        check(len(phases) == 3, f"{boss.get('id')} needs three giant phases")
        check(all(p.get("play") for p in phases), f"{boss.get('id')} phases need play descriptions")
        check(bool(boss.get("rescue")), f"{boss.get('id')} needs a rescue outcome")
        check(bool(boss.get("source")), f"{boss.get('id')} needs a source module")

    rescue_ids = {r.get("id") for r in spec.get("rescues") or []}
    check(set(REQUIRED_RESCUES) <= rescue_ids, f"rescue flags missing: {set(REQUIRED_RESCUES) - rescue_ids}")

    allegiance = spec.get("allegiance") or {}
    check(allegiance.get("node") == "S05", "allegiance stays at Act V")
    check(allegiance.get("tie") == "loyal", "co-op tie stays loyal")

    replay = spec.get("replay") or {}
    check(replay.get("separateFrom2dSaves") is True, "guided replay must not rewrite 2D saves")
    check(len(replay.get("hooks") or []) >= 3, "meaningful replay hooks")

    slice_ = spec.get("verticalSlice") or {}
    check(slice_.get("task") == "t-071", "vertical slice belongs to t-071")
    check(slice_.get("boss") == "B01", "slice starts with Pearl Seahorse")

    if errors:
        print("FAIL")
        for err in errors:
            print(f"- {err}")
        return 1
    print(
        f"PASS: {len(spec_nodes)} guided nodes, {len(bosses)} giant bosses, "
        f"2D campaign preserved, online multiplayer waived"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
