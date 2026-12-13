# Kind Daily Riddle — Design Brief

date: 2026-12-13
status: ready to build; pitch approved by Silas 2026-10-05 (`pitches/2026-10-05-kind-daily-riddle.md`), scope confirmed (t-002 done)
author: claude

## What it is

One hand-written riddle a day, chosen by date from a bundled calendar of 365. Three gentle hints
unlock over the day, and the right answer reveals a pre-made illustration. Streaks count quietly,
and a missed day never erases anything already earned. No LLM runs while you play.

## Who it serves

A Kind Robots visitor who wants one small, kind puzzle with their morning coffee: thirty seconds
to a few minutes, no account or API key needed, something worth coming back for tomorrow. It
also suits a family reading the riddle aloud together, so every riddle is all-ages.

## Why it exists

Much of Kind Robots needs LLM API access. This is free to play. Riddles, hints and art are made
ahead of time and shipped as static content, so a visitor costs nothing to serve.

## Core loop

1. Open the page. Today's riddle is chosen from the calendar by local date (day of year, with
   29 February reusing 28 February's slot).
2. Type a guess. Matching is forgiving: case, punctuation, a leading "a/an/the" and listed
   alternative answers all count. A wrong guess gives a soft nudge and costs nothing.
3. Hints unlock as the day goes on (default: one on arrival, one after a first wrong guess or
   an hour, one after three wrong guesses or three hours). The visitor can always choose
   "show me the answer".
4. Solving or revealing shows the answer card with its illustration and a one-line note on
   the wordplay.
5. A quiet tally records the streak and the total solved. A missed day pauses the streak; it
   never resets the total, and badges once earned stay earned.

## MVP scope (first slice, t-003)

- Thirty riddles in a typed content file (`id`, `riddle`, `answers[]`, `hints[3]`,
  `explanation`, `art`), plus the 365-slot calendar that cycles through them until the full
  set is written.
- Pure date-picker, answer-matcher and hint-ladder logic in `utils/` with DB-free tests.
- A single riddle page with the guess box, hint ladder and one answer reveal (illustration or
  the shared frame).
- Local per-viewer progress (streak, total, today's state). Every storage access is wrapped in
  try/catch, and the page works without it.
- Checked at 375, 768 and 1280 widths, safe with reduced motion, usable from the keyboard.

## Shape

- Home is kind_robots. The admin-only interactive preview comes first under an `/admin/` route
  with an ADMIN tab, a contextual tutorial and server authorization (t-004). A public `/play`
  route waits for explicit promotion (t-005).
- A Pinia store owns state; components never call APIs. Content and art manifests live under
  `public/` with prompt and model metadata.

## Art plan

Sixty answer illustrations to start, made through ArtJobs under one style bible. Riddles without
their own illustration use a shared illustrated frame. Generated art is pre-approved, but it
follows the Krea 2 prompt contract in ART-PROMPTS.md: concrete nouns first, no negations. No SVG
art.

## Out of scope / guardrails

- No LLM or generation call in the player path. No payments. No publishing, deploy or public
  route without Silas's explicit approval (t-005 gate).
- Accounts are optional. Local progress must never need one. Syncing saves to an account
  is later work, not part of the MVP.
- All-ages riddles only. No riddle relies on cultural knowledge narrow enough to feel like a
  trick.
- Additive migrations only, and none are expected.

## Open questions (none block development)

- Hint timing above is the agent default. Silas can redirect with a one-line edit.
- Whether solved riddles form a browsable archive is optional later polish, not MVP.
