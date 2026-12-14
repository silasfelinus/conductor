# Dream Studio: human playtest handoff, 2026-12-14

The finite agent roadmap is done (t-001 to t-013). This handoff says the Studio is ready for human playtesting. It is not a creative verdict and not a launch decision.

- **Where:** kindrobots.org → Projects → Dream Studio (`/daily-dream-studio`). Create, Pitches and Art Sets need the Family role or admin. Digest is open to every signed-in user, but each viewer only sees what they are allowed to.
- **Master issue:** silasfelinus/kind_robots#7096.
- **Final implementation:** kind_robots#7305, merged as `5e013188e3102a123f04232bc3bb4b2bb468cc72`. All 24 latest-head checks passed, including TypeScript, the four contract shards, the MariaDB migration replay and the production image build. Tab copy follow-up: kind_robots#7312.

## Goal check

| Goal (Silas, 2026-12-13 PT quality pass) | Verified evidence |
| --- | --- |
| Full integration with the Daily Dream | Delivered Studio creations become Daily Dream rows linked to their catalog resources. In one run, a Pitch dream and a Location dream were linked by a CONTAINS relation. The dated archive shows them next to the historical dreams. |
| Reports in the dream digest, visible to admin and Family | The Daily Dream digest and archive show Studio creations to Family members and admins. Each one is credited "Dream Studio · by &lt;name&gt;" and carries Private/Mature badges. Its art comes from a guarded Family route. The Studio's own Digest view opens on today when yesterday is empty. |
| Private and mature pitches reach the digest | Private and mature creations do reach the digest for Family and admins. Mature content still requires the viewer's own adult preference, and CHILD accounts never see it. Checked on a throwaway MariaDB with four accounts: admin, Family adult with mature on, Family child, and an ordinary visitor. The admin and the adult saw the private mature creation and its art (200). The child, the visitor and anonymous viewers got nothing from the archive, and 404 from the art and thumbnail routes. |
| Reactions to pitches | Each viewer can leave one changeable reaction per pitch; sending none clears it. On a public request, Family members (the child included) can react, and visitors get 403. On a private request only the owner can react; everyone else gets 404. The Pitches view shows the Family's public pitches next to your own rounds. Leases never leak to other viewers. |
| Integration with the art and text generators | **Text:** an agent request opens an AGENT Todo. `conductor/scripts/dream_studio_agent.py` claims it, plans the work, completes it and releases it (runbook: `projects/daily-dream-studio/AGENT-WORKER.md`). Pitch and direct paths, plus a crash with retry and backoff, were run end to end locally. **Art:** delivery queues ArtJobs per output, and a delivery reconcile marks the request DELIVERED. A 50-image Art Set plan saved idempotently (a replay returned the same id) without queuing art. |
| Updated and remodelled Resources browser | "Resources browser" is read here as the catalog resource cards (characters, rewards and so on) shown in `kr-gallery`. The Create view's reference picker is a modal `kr-gallery` with a random option. The Art Set console now uses Resources kind pills, a search box, a "Surprise me" card and `kr-gallery` cards. Fixed references fall back to a row's own public image. |
| Art-first, single-screen interface, no nested scrolls or filler text | Create, Pitches, Digest and Art Sets each take one screen. Each pane uses `kr-panes` with a single scroll owner and container-query breakpoints; the layout contract check passes. Explanatory paragraphs were cut. Screenshots were taken at 1440, 768 and 390 px. |

## Not verified by agents

- **Production.** All the checks above ran on a local server with a throwaway database. The merge was done when this handoff was written, but the production image publish and deploy, and the additive migration `20261214210000_daily_dream_pitch_reactions` on the live schema, had not yet been confirmed.
- **Local text engine.** It needs Ollama, which the cloud session does not have.
- **Live art rendering.** The local ArtJobs were marked done by hand with seeded images. Commissioned card art for some catalog rows is missing locally.
- **Real devices.** Only automated Chromium was used.

## Optional human playtest checklist

- As a Family adult, submit a request: pick a few resources, add a reference from the Resources browser, ask for pitches, choose some, and watch for the creation in the next morning's Daily Dream digest.
- Mark one request private and mature. Check that it appears in the digest for you and for Silas, and that it does not appear on a child or non-Family account.
- React to another Family member's public pitches. Leave a comment from the shared workshop.
- Plan an Art Set from fixed and random resources. Check how it reads on a phone.
- Optional design feedback (not blocking): the tone of the pitches, and whether the digest credit line reads well.

Future fixes are bounded `playtest_iteration` tasks. This handoff does not authorize public release, new paid generation or promotion.
