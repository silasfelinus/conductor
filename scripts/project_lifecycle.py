from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROJECT_LIFECYCLE_STATUSES = ("active", "playtest", "continuous", "paused", "finished", "retired")
WORKABLE_PROJECT_STATUSES = ("active", "playtest", "continuous")


# libyaml's CSafeLoader returns the same objects as SafeLoader for Conductor's
# roadmaps/ledgers about 10x faster; fall back when PyYAML lacks libyaml.
_SAFE_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _safe_load(stream):
    return yaml.load(stream, Loader=_SAFE_LOADER)


def load_project_overrides(path: Path) -> dict[str, dict[str, Any]]:
    if not path.exists():
        return {}
    data = _safe_load(path.read_text(encoding="utf-8")) or {}
    entries = data.get("overrides") or []
    if isinstance(entries, dict):
        return {str(slug): cfg for slug, cfg in entries.items() if isinstance(cfg, dict)}
    if isinstance(entries, list):
        return {
            str(entry["slug"]): entry
            for entry in entries
            if isinstance(entry, dict) and isinstance(entry.get("slug"), str)
        }
    return {}


def parent_slug(overrides: dict[str, dict[str, Any]], slug: str) -> str | None:
    """The project this one is a member of (e.g. a Daily Dream Workshop app), or None."""
    value = overrides.get(slug, {}).get("parent")
    return str(value) if value else None


def member_slugs(overrides: dict[str, dict[str, Any]], parent: str) -> list[str]:
    return sorted(slug for slug in overrides if parent_slug(overrides, slug) == parent)


def lifecycle_status(overrides: dict[str, dict[str, Any]], slug: str) -> str:
    value = str(overrides.get(slug, {}).get("status", "active"))
    return value if value in PROJECT_LIFECYCLE_STATUSES else "active"


def ordered_workable_slugs(order: list[str], overrides: dict[str, dict[str, Any]]) -> list[str]:
    known = set(overrides)
    ordered = [slug for slug in order if slug in known]
    ordered += sorted(slug for slug in known if slug not in set(ordered))
    active = [slug for slug in ordered if lifecycle_status(overrides, slug) == "active"]
    ongoing = [slug for slug in ordered if lifecycle_status(overrides, slug) in ("playtest", "continuous")]
    return [*active, *ongoing]
