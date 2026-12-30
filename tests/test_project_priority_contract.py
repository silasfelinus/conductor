from pathlib import Path

import yaml

from scripts.audit_roadmaps import audit


ROOT = Path(__file__).resolve().parents[1]
PRIORITY = ROOT / "projects" / "priority.yaml"
OVERRIDES = ROOT / "project-overrides.yaml"


def test_lead_projects_are_the_ones_silas_named():
    """The top of this list is a human decision, and only a human moves it.

    On 2026-08-25 Silas explicitly said Mandarin Tutor and Cthulhuquarium should be the
    two top non-continuous projects, with Mandarin Tutor leading and Cthulhuquarium
    pinned immediately behind it. That superseded the prior Cthulhuquarium/Kapowarr pair
    from 2026-08-24.

    Updated 2026-09-11 on a named human decision, as the rule below requires. Silas
    accepted Mandarin Tutor in session -- "mandarin is acceptable. layout confirmed
    good." -- closing t-021 and flipping the project to `finished`. A finished project is
    a historical record and does not belong in the selectable queue, so it is removed
    here. Cthulhuquarium inherits the lead because that is where Silas already put it in
    the same 2026-08-25 call; no agent invented a new ordering. Kapowarr stays directly
    behind it, also unchanged from his decision.

    Updated again 2026-09-11, same sweep, same rule. Silas confirmed Kapowarr's last gate
    from his own environment -- "Kapowarr has had successful Sab downloads, pretty sure
    torrents as well. Confirmed." -- taking it to 71/71 and `finished`; and closed
    AI Art Academy as-is ("an outdated project to test things ... I don't see it becoming
    an app"). Both leave the selectable queue. Kind Economy inherits second place, which is
    where it already sat behind Kapowarr, so again no agent invented an ordering.

    Updated 2026-09-19, same rule, opposite direction. Silas reopened Mandarin Tutor in
    session -- "i want an evolution of the mandarin project ... a tutorial page for each of
    the words that we teach, and a system where we only show flashcards after showing the
    instruction ... We should also add a point system." That names it as live work again, so
    it returns to the queue. He did NOT restate the lead position his 2026-08-25 call gave
    it, so it deliberately does NOT go back to order[0]; it sits behind the two projects he
    marked HIGH on 2026-09-18. Restoring its old lead would be an agent inventing an
    ordering from a stale decision, which is exactly what this test exists to prevent.

    Updated 2026-10-07, same rule. Silas, in session, verbatim: "Make kind pinball in arcade its own
    project. I want it, zuzu-lair, arcade, and the zuzu fighting game to be our high priority
    projects." Those four now lead, in the order he named them: kind-pinball, zuzu-lair, kr-arcade,
    zuzu-showdown. Everything that used to lead keeps its relative order directly behind them, so
    Cthulhuquarium and Kind Economy are now fifth and sixth rather than first and second. No agent
    invented that ordering; it is his list followed by the old list.

    Updated 2026-10-19 after Silas spent an extended story-design session on Ecotone:
    "for it to be a high priority on conductor agent work." This is an explicit NEW
    human priority direction. Ecotone is placed fifth immediately after the
    four previously pinned arcade/Zuzu projects, preserving their exact order;
    Cthulhuquarium and Kind Economy move to sixth and seventh respectively.
    Projects with older high-priority intent are not reordered relative to
    each other, and scheduled commitments still preempt the finite queue.

    Updated 2026-10-21, on Silas's explicitly named creative focus:
    Ecotone, Emperor of Dust, Zuzu Gamebook, Shifting Lands, Shifting Desks,
    Rainbow Space Princess, and Save the Plumber. This is an unranked focus
    group. For deterministic scheduling, maintain those seven in their former
    relative queue order at the front. The older four-project lead follows
    unchanged; finished/paused members are not resurrected.

    Updated 2026-10-22 in Silas's named new-project request: "New project: an
    evolution of memory dungeon. Add to conductor projects, high priority."
    Memory Dungeon is inserted after the seven creative focus and earlier
    four-project historical band, ahead of the previously ordered
    Cthulhuquarium and Kind Economy pair. Those two retain relative order.
    It remains active and high priority, without silently reprioritizing
    the protected creative focus or earlier arcade projects.

    Updated 2026-11-14 PT on Silas's named playtest handoff (2026-11-13 PT: "help wrap
    up Shifting Lands ... Last step is to flip the project to playtest"): Shifting
    Lands leaves the focus group for the playtest lifecycle, which removes a game from
    high-priority development rotation. The other six keep their relative order, and
    every band behind them moves up one slot unchanged.

    Updated 2026-11-15 PT on Silas's named playtest handoff ("Help us get Zuzu Gamebook
    through the final lap ... the project on kind robots will be set to 'playtest' and
    normal"): Zuzu Gamebook leaves the focus group the same way. The other five keep their
    relative order, and every band behind them moves up one more slot unchanged.

    Updated 2026-11-17 PT: Silas explicitly authorized Downward Mobility (formerly
    Shifting Desks) to open for early human playtesting, moving it out of the
    protected high-priority development band. The other four preserve their order.

    Updated 2026-11-18 PT on Silas's named playtest handoff ("Work on wrapping up
    Ecotone ... the kind robots project can be switched to 'normal' and 'playtest'"):
    Ecotone (weird-humboldt) leaves the focus group the same way. The other three keep
    their relative order, and every band behind them moves up one more slot unchanged.

    Updated 2026-11-19 PT on Silas's named playtest handoff ("You're responsible for
    getting slime city ready for human playtesting ... the kind robots project should be
    normal priority and set for 'playtest'"): Slime City, which he had elevated to rank 1
    on 2026-11-09 PT, leaves the lead for the playtest lifecycle. The focus group behind
    it keeps its order and now leads again; nothing else moves.

    Updated 2026-11-22 PT on Silas's named playtest handoff for Emperor of Dust (session
    2026-11-21 PT: "the kind robots project should be swapped to normal 'playtest'
    priority"): it leaves the focus tier, which keeps its order and still leads.

    Updated 2026-11-28 PT on Silas's named playtest handoff for Rainbow Bullet Hell Space
    Princess (session 2026-11-28 PT: "close rainbow ... and be ready for human playtests"):
    it leaves the focus tier; Save the Plumber keeps leading and every band behind it moves
    up one slot unchanged.

    Updated 2026-12-25 PT on Silas's named direction to finish Save the Plumber's last four
    roadmap tasks, the fourth being its playtest handoff (2026-12-24: "Run all four in
    order"): it leaves the focus tier, which is now empty. The four-project band he named on
    2026-10-07 leads again and every band behind it moves up one slot unchanged.

    The point of this test is unchanged: an agent tidying priority.yaml must not quietly
    reorder the top, and changing it means editing this test with a named human decision
    in the docstring.
    """
    data = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = data.get("order") or []

    # 2026-11-19 PT: slime-city (rank 1 from 2026-11-09) graduated to playtest; the
    # named tier that sat behind it led again, unchanged. 2026-11-22 PT:
    # emperor-of-dust graduated the same way, 2026-11-28 PT rainbow did too, and
    # 2026-12-25 PT save-the-plumber, the last of the tier.
    assert len(order) >= 12
    assert order[:4] == ["kind-pinball", "zuzu-lair", "kr-arcade", "zuzu-showdown"]
    assert order[4] == "memory-dungeon"
    assert order[5:7] == ["cthulhuquarium", "kind-economy"]
    assert order.index("shifting-desks") > order.index("zuzu-shifting-lands")
    assert order.index("weird-humboldt") > order.index("shifting-desks")
    assert order.index("slime-city") > order.index("weird-humboldt")
    for finished in ("kapowarr", "ai-art-academy"):
        assert finished not in order

    # Reopened 2026-09-19 (see docstring): present, but not the lead.
    assert "mandarin-tutor" in order
    assert order.index("mandarin-tutor") > order.index("art-archive")


def test_ecotone_graduated_to_playtest_normal():
    """Silas 2026-10-19 made Ecotone high-priority development; 2026-11-18 PT he directed
    its playtest handoff ("switched to 'normal' and 'playtest'") once the roadmap was done."""
    priority = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = priority.get("order") or []
    assert order.count("weird-humboldt") == 1
    # Beside the other playtest games, out of the protected focus band.
    assert order.index("weird-humboldt") > order.index("shifting-desks")

    raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {item["slug"]: item for item in raw.get("overrides", [])}
    assert overrides["weird-humboldt"]["status"] == "playtest"
    assert overrides["weird-humboldt"]["priority"] == "normal"


def test_slime_city_back_in_playtest_at_normal_after_app_gates():
    """Silas 2026-11-09 PT made Slime City the top project; 2026-11-19 PT he directed its
    playtest handoff ("normal priority and set for 'playtest'") once every non-human task
    was handled. 2026-12-09 PT he reactivated it for finite standalone app completion at
    normal priority, keeping its existing queue position. 2026-12-11 PT he asked to close
    its roadmap issue once agent work reached human gates, so it returns to playtest."""
    priority = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = priority.get("order") or []
    assert order.count("slime-city") == 1
    # Beside the other playtest games, no longer the lead.
    assert order[0] != "slime-city"
    assert order.index("slime-city") > order.index("weird-humboldt")

    raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {item["slug"]: item for item in raw.get("overrides", [])}
    assert overrides["slime-city"]["status"] == "playtest"
    assert overrides["slime-city"]["priority"] == "normal"
    assert not overrides["slime-city"].get("keep_master_issue_open")


def test_emperor_of_dust_back_in_playtest_after_remaining_art():
    """Silas 2026-10-21 put Emperor of Dust in the creative focus tier; in the 2026-11-21 PT
    session he directed its playtest handoff once non-human work was done ("the kind robots
    project should be swapped to normal 'playtest' priority"). On 2026-12-10 PT Silas
    directed reopening incomplete roadmaps; concrete missing quest paintings require
    development. On 2026-12-11 PT every missing plate shipped and was verified live, so it
    returns to playtest. Keep the existing priority and queue placement."""
    priority = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = priority.get("order") or []
    assert order.count("emperor-of-dust") == 1
    assert order.index("emperor-of-dust") > order.index("slime-city")

    raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {item["slug"]: item for item in raw.get("overrides", [])}
    assert overrides["emperor-of-dust"]["status"] == "playtest"
    assert overrides["emperor-of-dust"]["priority"] == "normal"


def test_rainbow_space_princess_reopened_for_guided_vr_at_normal_priority():
    """Silas 2026-10-21 put Rainbow Space Princess in the creative focus tier; in the 2026-11-28 PT
    session he directed finishing its roadmap for human playtests. The finite roadmap is verified
    complete (projects/rainbow-bullet-hell-space-princess/READINESS-DOSSIER-2026-11-28.md).
    On 2026-12-29 PT Silas explicitly reopened development for the on-rails VR/flat revival;
    the prior 2D handoff is retained and priority remains normal."""
    priority = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = priority.get("order") or []
    assert order.count("rainbow-bullet-hell-space-princess") == 1
    assert order.index("rainbow-bullet-hell-space-princess") > order.index("emperor-of-dust")

    raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {item["slug"]: item for item in raw.get("overrides", [])}
    assert overrides["rainbow-bullet-hell-space-princess"]["status"] == "active"
    assert overrides["rainbow-bullet-hell-space-princess"]["priority"] == "normal"


def test_save_the_plumber_graduated_to_playtest_normal():
    """Silas 2026-10-21 put Save the Plumber in the creative focus tier; on 2026-12-24 he directed
    its last four roadmap tasks, ending in the playtest handoff ("Run all four in order"). The
    finite roadmap is verified complete (projects/save-the-plumber/PLAYTEST-HANDOFF-2026-12-25.md)."""
    priority = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = priority.get("order") or []
    assert order.count("save-the-plumber") == 1
    assert order.index("save-the-plumber") > order.index("rainbow-bullet-hell-space-princess")

    raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {item["slug"]: item for item in raw.get("overrides", [])}
    assert overrides["save-the-plumber"]["status"] == "playtest"
    assert overrides["save-the-plumber"]["priority"] == "normal"


def test_creative_focus_projects_all_graduated_to_playtest():
    """2026-10-21: do not let creative focus silently become a label-only promise.

    2026-11-14 PT: zuzu-shifting-lands left the tier for playtest on Silas's
    direction (2026-11-13 PT, "flip the project to playtest"); the other six stay.
    2026-11-15 PT: zuzu-gamebook left the same way ("the project on kind robots will be
    set to 'playtest' and normal"); the other five stay.
    2026-11-17 PT: Downward Mobility joins playtest at the owner's explicit
    early-access direction. The remaining four stay active/high.
    2026-11-18 PT: Ecotone (weird-humboldt) joins playtest on Silas's direction
    ("switched to 'normal' and 'playtest'"). The remaining three stay.
    2026-11-19 PT: Slime City, which led the queue ahead of this tier, joins playtest on
    Silas's direction ("normal priority and set for 'playtest'"). The three stay and lead.
    2026-11-22 PT: Emperor of Dust joins playtest on Silas's direction ("swapped to
    normal 'playtest' priority"). The remaining two stay and lead.
    2026-11-28 PT: Rainbow Bullet Hell Space Princess joins playtest on Silas's direction
    ("close rainbow ... and be ready for human playtests"). Save the Plumber stays and leads.
    2026-12-25 PT: Save the Plumber joins playtest on Silas's direction ("Run all four in
    order", the last of the four being its handoff). The tier is empty; none may return to
    high-priority development without a new named decision.
    """
    raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {row["slug"]: row for row in raw.get("overrides", [])}
    for slug in (
        "emperor-of-dust",
        "save-the-plumber",
        "zuzu-gamebook",
        "zuzu-shifting-lands",
    ):
        assert overrides[slug]["status"] == "playtest", slug
        assert overrides[slug]["priority"] == "normal", slug
    # 2026-12-29 PT: explicit owner reopening is normal-priority, not creative-focus elevation.
    assert overrides["rainbow-bullet-hell-space-princess"]["status"] == "active"
    assert overrides["rainbow-bullet-hell-space-princess"]["priority"] == "normal"
    # 2026-12-10 PT: owner-directed reconciliation reopened the outstanding original scope;
    # the same day the verified t-048 finish-line audit handed it back to playtest.
    assert overrides["shifting-desks"]["status"] == "playtest"
    assert overrides["shifting-desks"]["priority"] == "normal"
    assert overrides["weird-humboldt"]["status"] == "playtest"
    assert overrides["weird-humboldt"]["priority"] == "normal"
    # 2026-12-11 PT: Slime City back in playtest at normal priority, outside the focus tier.
    assert overrides["slime-city"]["status"] == "playtest"
    assert overrides["slime-city"]["priority"] == "normal"
    assert not overrides["slime-city"].get("keep_master_issue_open")


def test_control_priority_band_matches_priority_queue():
    """CONTROL's human steering band must move atomically with priority.yaml."""
    report = audit()
    drifts = [
        finding
        for finding in report["findings"]
        if finding["code"] == "CONTROL_PRIORITY_DRIFT"
    ]

    assert not drifts, drifts[0]["message"] if drifts else "CONTROL priority drift"


def test_dream_cycle_ordinary_maintenance_remains_fallback():
    """Daily Dream production is schedule-driven; this list orders ordinary project work."""
    data = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = data.get("order") or []

    assert order[-1] == "dream-cycle"


def test_butterfly_gallery_leads_art_archive_and_both_are_high():
    """Silas 2026-09-18: both projects are high priority, Butterfly Gallery first."""
    data = yaml.safe_load(PRIORITY.read_text(encoding="utf-8")) or {}
    order = data.get("order") or []
    assert order.index("butterfly-gallery") < order.index("art-archive")

    overrides_raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    overrides = {
        row.get("slug"): row
        for row in (overrides_raw.get("overrides") or [])
        if isinstance(row, dict) and row.get("slug")
    }
    assert overrides["butterfly-gallery"]["priority"] == "high"
    assert overrides["art-archive"]["priority"] == "high"


def test_silas_october_high_priority_projects_have_high_registry_priority():
    """Keep Silas's priority call separate from his later acceptance decision.

    On 2026-10-12 Silas accepted kind-pinball/t-016, marking it finished.
    On 2026-10-21 workspace lifecycle synchronization paused Zuzu Lair and
    Zuzu Showdown, and set Lair's priority to normal. Those later explicit
    lifecycle records supersede this test's older active-only assumption.
    The arcade enters playtest at normal priority after its roadmap closes.
    """
    overrides_raw = yaml.safe_load(OVERRIDES.read_text(encoding="utf-8")) or {}
    entries = {
        item.get("slug"): item
        for item in (overrides_raw.get("overrides") or [])
        if isinstance(item, dict) and item.get("slug")
    }
    # Silas explicitly resubmitted exterior cabinet art on 2026-12-22.
    # Only this outstanding bounded task overrides the previous playtest handoff.
    arcade = yaml.safe_load(
        (ROOT / "projects" / "kr-arcade" / "roadmap.yaml").read_text(encoding="utf-8")
    )
    exterior = next(task for task in arcade["tasks"] if task["id"] == "t-193")
    arcade_status = (
        "playtest" if exterior["status"] in {"done", "cancelled"} else "active"
    )
    expected = {
        "kind-pinball": ("finished", "high"),
        "zuzu-lair": ("paused", "normal"),
        "kr-arcade": (arcade_status, "normal"),
        "zuzu-showdown": ("paused", "high"),
    }
    for slug, (status, priority) in expected.items():
        assert entries[slug]["status"] == status
        assert entries[slug]["priority"] == priority

    # A finished lifecycle must retain the concrete human finish-line approval.
    roadmap = yaml.safe_load(
        (ROOT / "projects" / "kind-pinball" / "roadmap.yaml").read_text(encoding="utf-8")
    )
    finish_line = next(task for task in roadmap["tasks"] if task["id"] == "t-016")
    assert finish_line["gate_human"] is True
    assert finish_line["approved_by_human"] is True
    # The approval quote may live in the note or, once archive_done_task_notes.py
    # has moved it verbatim (conductor/t-158 carve-out), in the project HISTORY.md.
    history = (ROOT / "projects" / "kind-pinball" / "HISTORY.md")
    archived = history.read_text(encoding="utf-8") if history.exists() else ""
    assert "Yes, it’s great!" in finish_line["note"] or (
        "HISTORY.md#t-016" in finish_line["note"] and "Yes, it’s great!" in archived
    )
