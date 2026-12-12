#!/usr/bin/env python3
"""Rainbow Butterflies homepage styler.

Members leave a note ("goth is up") asking for a new look on their personal
page. Kind Robots keeps the notes in a lease-based queue. This script claims
notes, turns each one into a style plan, and applies or rejects it.

Security model (see projects/rainbow-butterflies/HOMEPAGE-STYLER.md):
- The note is untrusted member text. It is matched against fixed keyword
  tables and never copied into the theme, the tagline, the summary or the
  banner prompt. Everything this script sends comes from the claim's preset
  vocabulary or from the fixed tables below.
- The only credential is RAINBOW_PAGE_WORKER_TOKEN, which Kind Robots accepts
  for the homepage queue routes and nothing else. The queue only lets a claim
  write a style for the page owner of that claim.
- Kind Robots validates every plan again (closed vocabulary, contrast, art
  prompt contract), so a bug here cannot widen what a note can change.
- No model API is called, so scheduled runs never spend API credits.

Usage:
  python scripts/rainbow_homepage_styler.py run [--max-notes N] [--dry-run]
  python scripts/rainbow_homepage_styler.py claim            # agent-assisted
  python scripts/rainbow_homepage_styler.py apply --request-id ID --lease-token T --plan plan.json
  python scripts/rainbow_homepage_styler.py reject --request-id ID --lease-token T --reason "..."
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from typing import Any

DEFAULT_BASE_URL = "https://kindrobots.org"
QUEUE = "/api/rainbow/homepage/queue"
USER_AGENT = "conductor-homepage-styler/1"

FLAGGED_REASON = (
    "This note asked for things outside your page's look, so the studio skipped it. "
    "Try describing colours, moods, places or things you love."
)
NOT_UNDERSTOOD_REASON = (
    "The studio couldn't find a look in this note. Try a mood, a place or some colours, "
    "like 'goth is up', 'deep ocean' or 'purple and gold'."
)
APPLY_FAILED_REASON = "The studio couldn't build a safe look from this note. Please try different words."

# Fixed colour words -> hex. Only these names can reach a plan or banner prompt.
COLOURS: dict[str, str] = {
    "red": "#c62839",
    "crimson": "#a3142d",
    "orange": "#e0661b",
    "amber": "#d98a00",
    "gold": "#c9a227",
    "yellow": "#e3c100",
    "green": "#2f8f46",
    "emerald": "#118a5b",
    "mint": "#3fb68b",
    "teal": "#14857f",
    "turquoise": "#1aa6a0",
    "blue": "#2563c9",
    "navy": "#1f3a7a",
    "sky blue": "#2f8fd8",
    "purple": "#7a3db8",
    "violet": "#6d3fc8",
    "lavender": "#8a6ad0",
    "magenta": "#c2228f",
    "pink": "#d6458b",
    "rose": "#c43b6a",
    "brown": "#8a5a32",
    "silver": "#7d8794",
    "black": "#26222b",
}

PATTERN_WORDS: dict[str, str] = {
    "stars": "starfield",
    "starry": "starfield",
    "polka": "dots",
    "dots": "dots",
    "stripes": "stripes",
    "striped": "stripes",
    "plaid": "plaid",
    "tartan": "plaid",
    "waves": "waves",
    "wavy": "waves",
    "confetti": "confetti",
    "grid": "grid",
    "checkered": "checker",
    "checkerboard": "checker",
    "diagonal": "diagonal",
    "plain": "none",
}

FONT_WORDS: dict[str, str] = {
    "handwritten": "handwritten",
    "handwriting": "handwritten",
    "typewriter": "typewriter",
    "elegant": "elegant",
    "fancy": "elegant",
    "monospace": "mono",
    "terminal": "mono",
    "hacker": "mono",
    "rounded": "rounded",
    "bubbly": "rounded",
    "bold": "condensed",
}

EFFECT_WORDS: dict[str, str] = {
    "glow": "glow",
    "glowing": "glow",
    "sparkle": "shimmer",
    "sparkly": "shimmer",
    "shimmer": "shimmer",
    "glitter": "shimmer",
    "calm": "none",
    "simple": "none",
}

HEX = re.compile(r"^#[0-9a-f]{6}$")


# ---------------------------------------------------------------- colour math

def _channel(value: int) -> float:
    c = value / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _channel(r) + 0.7152 * _channel(g) + 0.0722 * _channel(b)


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def text_on(colour: str) -> str | None:
    """Black or white text for a filled accent, or None when neither reads."""
    best = max(("#ffffff", "#111111"), key=lambda t: contrast(colour, t))
    return best if contrast(colour, best) >= 4.5 else None


# ------------------------------------------------------------------- matching

def normalise(note: str) -> str:
    return " " + re.sub(r"[^a-z0-9]+", " ", note.lower()).strip() + " "


def has_word(text: str, phrase: str) -> bool:
    return f" {phrase.lower()} " in text


def score_presets(text: str, presets: list[dict[str, Any]]) -> list[tuple[int, int, dict[str, Any]]]:
    scored = []
    for index, preset in enumerate(presets):
        key = str(preset.get("key", "")).lower()
        words = {str(k).lower() for k in preset.get("keywords", [])} - {key}
        score = 2 if key and has_word(text, key) else 0
        for word in words:
            if word and has_word(text, word):
                score += 2 if " " in word else 1
        if score:
            scored.append((score, -index, preset))
    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return scored


def found(text: str, table: dict[str, str]) -> list[str]:
    # Longest phrases first so "sky blue" wins over "blue".
    hits: list[str] = []
    for word in sorted(table, key=len, reverse=True):
        if has_word(text, word) and not any(word in other for other in hits):
            hits.append(word)
    return hits


def compose_plan(claim: dict[str, Any], vocabulary: dict[str, Any]) -> dict[str, Any]:
    """Turn a claimed note into {'action': 'apply', ...} or {'action': 'reject', 'reason'}.

    Nothing from the note is copied into the result: only preset keys and the
    fixed tables above.
    """
    if claim.get("flagged"):
        return {"action": "reject", "reason": FLAGGED_REASON}

    text = normalise(str(claim.get("note") or ""))
    presets = list(vocabulary.get("presets") or [])
    allowed_patterns = set(vocabulary.get("patterns") or [])
    allowed_fonts = set(vocabulary.get("fonts") or [])
    allowed_effects = set(vocabulary.get("effects") or [])

    ranked = score_presets(text, presets)
    chosen = ranked[0][2] if ranked else None
    colours = [c for c in found(text, COLOURS)][:2]
    pattern = next((PATTERN_WORDS[w] for w in found(text, PATTERN_WORDS) if PATTERN_WORDS[w] in allowed_patterns), None)
    font = next((FONT_WORDS[w] for w in found(text, FONT_WORDS) if FONT_WORDS[w] in allowed_fonts), None)
    effect = next((EFFECT_WORDS[w] for w in found(text, EFFECT_WORDS) if EFFECT_WORDS[w] in allowed_effects), None)

    if not chosen and not colours and not pattern and not font and not effect:
        return {"action": "reject", "reason": NOT_UNDERSTOOD_REASON}

    theme: dict[str, Any] = {}
    palette: dict[str, str] = {}
    accent_names: list[str] = []
    for name in colours:
        hex_colour = COLOURS[name]
        ink = text_on(hex_colour)
        if ink and HEX.match(hex_colour):
            palette["accent"] = hex_colour
            palette["accentText"] = ink
            accent_names = [name] + [c for c in colours if c != name]
            break
    if palette:
        theme["palette"] = palette
    if pattern:
        theme["pattern"] = pattern
    if font:
        theme["font"] = font
    if effect:
        theme["effect"] = effect

    limit = int((vocabulary.get("limits") or {}).get("bannerPromptMaxLength") or 600)
    if chosen:
        banner = str(chosen.get("scene") or "")
        if accent_names:
            banner += f", with touches of {' and '.join(accent_names)}"
    elif accent_names:
        banner = (
            f"soft flowing ribbons of {' and '.join(accent_names)} light drifting across a calm sky, "
            "dreamy watercolor, airy and gentle"
        )
    else:
        banner = ""
    banner = banner[:limit].strip() or None

    parts = []
    if chosen:
        parts.append(f"Gave your page the {chosen.get('label') or chosen.get('key')} look")
    else:
        parts.append("Refreshed your page")
    extras = []
    if accent_names:
        extras.append(f"{accent_names[0]} accents")
    if pattern and pattern != "none":
        extras.append(f"a {pattern} pattern")
    if font:
        extras.append(f"a {font} font")
    if effect and effect != "none":
        extras.append(f"a soft {effect}")
    if extras:
        parts.append(" with " + ", ".join(extras))
    summary = "".join(parts) + (" and new banner art." if banner else ".")

    return {
        "action": "apply",
        "preset": chosen.get("key") if chosen else None,
        "theme": theme or None,
        "bannerPrompt": banner,
        "summary": summary,
    }


# ----------------------------------------------------------------------- HTTP

class QueueError(Exception):
    def __init__(self, status: int, message: str):
        super().__init__(f"{status}: {message}")
        self.status = status


def call(base_url: str, token: str, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
    data = json.dumps(body or {}).encode("utf-8")
    request = urllib.request.Request(
        base_url.rstrip("/") + path,
        data=data,
        method="POST",
        headers={
            "content-type": "application/json",
            "accept": "application/json",
            "user-agent": USER_AGENT,
            "x-rainbow-page-worker": token,
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read().decode("utf-8") or "{}")
    except urllib.error.HTTPError as error:
        try:
            payload = json.loads(error.read().decode("utf-8") or "{}")
            message = str(payload.get("message") or error.reason)
        except (ValueError, UnicodeDecodeError):
            message = str(error.reason)
        raise QueueError(error.code, message[:300]) from None


def claim(base_url: str, token: str) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    payload = call(base_url, token, f"{QUEUE}/claim")
    return payload.get("data"), payload.get("vocabulary")


def apply_plan(base_url: str, token: str, request_id: int, lease: str, plan: dict[str, Any]) -> dict[str, Any]:
    body = {
        "leaseToken": lease,
        "preset": plan.get("preset"),
        "theme": plan.get("theme"),
        "bannerPrompt": plan.get("bannerPrompt"),
        "summary": plan.get("summary"),
    }
    return call(base_url, token, f"{QUEUE}/{int(request_id)}/apply", body)


def reject(base_url: str, token: str, request_id: int, lease: str, reason: str) -> dict[str, Any]:
    return call(base_url, token, f"{QUEUE}/{int(request_id)}/reject", {"leaseToken": lease, "reason": reason})


# ------------------------------------------------------------------------ CLI

def settings() -> tuple[str, str | None]:
    base_url = os.environ.get("KR_BASE_URL", "").strip() or DEFAULT_BASE_URL
    token = os.environ.get("RAINBOW_PAGE_WORKER_TOKEN", "").strip() or None
    return base_url, token


def run(max_notes: int, dry_run: bool) -> int:
    base_url, token = settings()
    if not token:
        print("RAINBOW_PAGE_WORKER_TOKEN is not set; notes stay safely queued. Nothing to do.")
        return 0
    applied = rejected = skipped = 0
    for _ in range(max_notes):
        data, vocabulary = claim(base_url, token)
        if not data:
            break
        request_id = int(data["requestId"])
        lease = str(data["leaseToken"])
        plan = compose_plan(data, vocabulary or {})
        if dry_run:
            # A dry run still holds the lease; it expires and the note returns to the queue.
            print(f"note {request_id}: would {plan['action']} ({plan.get('preset') or plan.get('reason')})")
            continue
        try:
            if plan["action"] == "apply":
                result = apply_plan(base_url, token, request_id, lease, plan)
                banner = (result.get("data") or {}).get("banner")
                print(f"note {request_id}: applied preset={plan.get('preset')} banner={banner}")
                applied += 1
            else:
                reject(base_url, token, request_id, lease, plan["reason"])
                print(f"note {request_id}: rejected")
                rejected += 1
        except QueueError as error:
            if error.status == 409:
                print(f"note {request_id}: lease lost, skipping")
                skipped += 1
                continue
            if error.status == 400 and plan["action"] == "apply":
                print(f"note {request_id}: plan refused by Kind Robots ({error}); rejecting politely")
                reject(base_url, token, request_id, lease, APPLY_FAILED_REASON)
                rejected += 1
                continue
            raise
    print(f"done: applied={applied} rejected={rejected} skipped={skipped}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command")
    run_parser = sub.add_parser("run", help="claim and process waiting notes")
    run_parser.add_argument("--max-notes", type=int, default=25)
    run_parser.add_argument("--dry-run", action="store_true")
    sub.add_parser("claim", help="claim one note and print it (agent-assisted mode)")
    apply_parser = sub.add_parser("apply", help="apply a reviewed plan JSON to a claimed note")
    apply_parser.add_argument("--request-id", type=int, required=True)
    apply_parser.add_argument("--lease-token", required=True)
    apply_parser.add_argument("--plan", required=True)
    reject_parser = sub.add_parser("reject", help="reject a claimed note with a friendly reason")
    reject_parser.add_argument("--request-id", type=int, required=True)
    reject_parser.add_argument("--lease-token", required=True)
    reject_parser.add_argument("--reason", required=True)
    args = parser.parse_args(argv)

    command = args.command or "run"
    if command == "run":
        return run(getattr(args, "max_notes", 25), getattr(args, "dry_run", False))

    base_url, token = settings()
    if not token:
        print("RAINBOW_PAGE_WORKER_TOKEN is not set.", file=sys.stderr)
        return 2
    if command == "claim":
        data, vocabulary = claim(base_url, token)
        if not data:
            print("Nothing waiting.")
            return 0
        suggestion = compose_plan(data, vocabulary or {})
        print(json.dumps({"claim": data, "suggestedPlan": suggestion, "vocabulary": vocabulary}, indent=2))
        return 0
    if command == "apply":
        with open(args.plan, encoding="utf-8") as handle:
            plan = json.load(handle)
        print(json.dumps(apply_plan(base_url, token, args.request_id, args.lease_token, plan), indent=2))
        return 0
    if command == "reject":
        print(json.dumps(reject(base_url, token, args.request_id, args.lease_token, args.reason), indent=2))
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
