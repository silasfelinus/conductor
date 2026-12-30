# Playtest handoff, 2026-12-29

The atlas is private. It sits on the Kind Robots admin page
`/admin/timeline-of-everything`. Nothing was published, uploaded or paid for, and
this note does not approve a public release.

## What is there

- 5,034 events from the Big Bang to today, each with a source, all checked by
  agents against Wikipedia, with live disputes shown and not decided.
- Freely licensed, credited pictures on all but 22 events.
- A map that follows the coastlines back 540 million years, several projections
  and either pole up.
- Layers, filters, search, event addresses and saved events.
- Reports for wrong or missing events, with a review queue.
- Three tours of 76, about 250 and 5,034 stops, and an exporter for a private
  video.

## What was measured

Figures for 5,034 events and for a synthetic 20,000 are in kind_robots
`docs/design/timeline-of-everything-data.md`, "Speed, accessibility and limits".
At the 95th percentile, script time for one step was at most 49 ms with 5,034
events and 94 ms with 20,000. A second run with 20,000 reached 110 ms, and its
memory reading was 69 MB against 239 MB in the first, so take both as rough.

An automatic accessibility check found no faults left on eight screens.

## What was not checked

- The live page while signed in, account sync on a live account, and the report
  queue on the live database. All three are covered by code tests only.
- A slow phone. The browser used here has no graphics chip, and its phone-sized
  window ran on a normal processor.
- A screen reader, and reduced motion in a real browser. Reduced motion was read
  in the code only.
- The 5,034-stop tour was run by a test, not watched. The 76-stop tour was played
  from start to end in a browser.

## Known limits

- Every event has been read against Wikipedia twice. About 3 in 100 may still hold
  a wrong detail (see `research/corpus-audit.md`).
- Oceania, Antarctica and the early Americas are thin, and 119 historical states
  have no event.
- Deep-time map outlines come from a plate model whose exact revision is not
  recorded.
- Pictures load from Wikimedia and one can vanish. The card keeps its text.

## If it grows

Fill the thin regions first. Up to about 10,000 events the single download is
fine. Beyond that, split the data by chapter and load it as the time bar comes
near. The atlas uses no paid service, so the cost of growth is reading time.
