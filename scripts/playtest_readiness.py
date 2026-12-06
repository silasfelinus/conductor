"""Evidence-based handoff policy for games entering the playtest lifecycle.

A playtest project has shipped its finite authored content and verification work.
Only explicitly recurring iterative polish and independent non-build approvals may remain.
A genuine subjective fun verdict or separate publication approval is not a finite
production task even when its legacy task is still marked waiting.
Human playtesting and a subjective verdict happen AFTER the roadmap is closed.
The handoff does not authorize publication, sharing, or wider promotion.
"""
from __future__ import annotations


def pending_agent_owned_task_ids(tasks: list[dict]) -> list[str]:
    return [
        str(task.get("id", "<unknown>"))
        for task in tasks
        if isinstance(task, dict)
        and not task.get("recurring")
        and not task.get("playtest_iteration")
        and task.get("status") not in ("done", "cancelled")
        and not (
            task.get("gate_human") is True
            and (
                task.get("gate_reason") in ("subjective-acceptance", "publish")
                or (
                    task.get("gate_reason") == "creative-approval"
                    and task.get("status") == "needs-human"
                )
            )
        )
    ]


def playtest_readiness_errors(tasks: list[dict]) -> list[str]:
    if not tasks:
        return ["roadmap has no tasks"]

    errors = []
    if not any(
        isinstance(task, dict)
        and task.get("status") == "done"
        and not task.get("recurring")
        and not task.get("playtest_iteration")
        for task in tasks
    ):
        errors.append("no completed finite production task")
    malformed = [index for index, task in enumerate(tasks, 1) if not isinstance(task, dict)]
    if malformed:
        errors.append("malformed roadmap tasks at positions: " + ", ".join(map(str, malformed[:12])))
    outstanding = pending_agent_owned_task_ids(tasks)
    if outstanding:
        errors.append("agent-owned tasks still open: " + ", ".join(outstanding[:12]))

    return errors


# Opt-in main-game-standard evidence (conductor/t-218). Roadmaps may declare a
# top-level `game_standard:` block; when present, a playtest handoff also needs
# concrete evidence for the standard's surfaces, not just closed tasks.
GAME_STANDARD_KEYS = (
    "sidebar_entry",
    "delivered_art",
    "endings",
    "achievements",
    "save_store_key",
)
MIN_ACHIEVEMENTS = 12  # docs/agents/main-game-standard.md "Achievements: 12 or more"


def _non_empty_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _count(value: object) -> int | None:
    if isinstance(value, bool) or not isinstance(value, int):
        return None
    return value


def game_standard_errors(roadmap: dict) -> list[str]:
    """Validate an opt-in `game_standard:` evidence block; absent block -> no errors.

    Expected shape::

        game_standard:
          sidebar_entry: components/tutorial/sidebar/my-game.ts   # tutorial sidebar registration
          delivered_art: [https://.../hero.webp, ...]             # delivered image URLs/paths
          endings: 3                                              # authored endings (>= 1)
          achievements: 12                                        # achievements (>= 12)
          achievements_exception: "..."                           # optional documented exception
          save_store_key: my-game-save-v1                         # persisted progress key
    """
    if not isinstance(roadmap, dict) or "game_standard" not in roadmap:
        return []
    block = roadmap.get("game_standard")
    if not isinstance(block, dict):
        return ["game_standard must be a mapping of evidence fields"]

    errors = []
    missing = [key for key in GAME_STANDARD_KEYS if key not in block or block.get(key) in (None, "", [])]
    if missing:
        errors.append("game_standard evidence missing: " + ", ".join(missing))

    if "sidebar_entry" not in missing and not _non_empty_text(block.get("sidebar_entry")):
        errors.append("game_standard.sidebar_entry must be a tutorial sidebar path")
    if "save_store_key" not in missing and not _non_empty_text(block.get("save_store_key")):
        errors.append("game_standard.save_store_key must be a non-empty string")

    if "delivered_art" not in missing:
        art = block.get("delivered_art")
        if not isinstance(art, list) or not all(_non_empty_text(item) for item in art):
            errors.append("game_standard.delivered_art must be a list of delivered image URLs or paths")
        else:
            svg = [item for item in art if item.strip().lower().split("?")[0].endswith(".svg")]
            if svg:
                errors.append("game_standard.delivered_art must be generated raster art, not SVG: " + ", ".join(svg[:5]))

    if "endings" not in missing:
        endings = _count(block.get("endings"))
        if endings is None or endings < 1:
            errors.append("game_standard.endings must be a positive integer count")
    if "achievements" not in missing:
        achievements = _count(block.get("achievements"))
        exception = _non_empty_text(block.get("achievements_exception"))
        minimum = 1 if exception else MIN_ACHIEVEMENTS
        if achievements is None or achievements < minimum:
            errors.append(
                f"game_standard.achievements must be at least {minimum}"
                + ("" if exception else " (main-game standard; record achievements_exception for a documented exception)")
            )

    return errors
