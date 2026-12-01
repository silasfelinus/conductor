# Bespoke Abode: human playtest checklist

For Silas (and superkate for the Request Desk), at `/admin/bespoke-abode` on kindrobots.org
after the next Force Update deploys kind_robots #6263. Admin-only until the t-017 release decision.
This is a handoff sheet, not a gate. It lists what to look at and what each thing should feel
like, so the verdict can be specific. It takes about 20 minutes on a phone and 10 on a desktop.

Automated evidence is in [STANDARD-AUDIT.md](STANDARD-AUDIT.md): 29 logic checks, and Playwright
at phone, tablet and desktop sizes with no overflow, missing art or page errors. The items below
are the ones a script can't judge, or that only a live deployed build shows.

## 1. First five minutes

- [ ] The title screen shows a live showcase room cycling through the six styles, with Continue, New home, Load and Settings.
      *Question: does it feel like a game's front page rather than a web app?*
- [ ] New home → pick a style. The starter steps along the bottom guide your first piece, a drag, a turn, a dye, a wallpaper change and a save.
- [ ] Music starts after your first tap. Each style has its own loop, and placing, turning and dyeing each make a sound.
      *Question: is the loop pleasant for a long session?*

## 2. Decorating

- [ ] Place, drag and turn a chair. At two of its four facings it shows its back, not a mirror of its front.
- [ ] Dye a piece's main, trim and accent channels. The colour stays inside each part; the custom-hue slider works.
- [ ] Use S, M and L sizes, and Longer on a sofa or table.
      Wall art hangs at three heights and fills its span.
      Small decor sits on table tops.
- [ ] Change the wall and floor textures. Each style has six or seven, and none shows a visible seam or tiling grid.
- [ ] Browse the catalog (251 entries): style filters, search, favourite hearts, NEW badges.
      *Question: does it feel abundant? Which styles feel thin?*

## 3. Saves and progress

- [ ] Save to a slot, reload the page, and Continue returns the same room.
- [ ] Signed in on two devices, an account save made on one restores on the other (not testable in CI).
- [ ] Quests: claim a daily and see the streak pip. Coins buy dye packs, room sizes and extra rooms in the Boutique.
- [ ] Achievement badges award on the deployed build and appear on the achievements wall.

## 4. Sharing, contests and the Lounge

- [ ] Share a home to the gallery. Visit another home and like it.
- [ ] Enter this week's contest and vote in a few pairs. A podium finish unlocks a trophy you can place on a table.
- [ ] The Abode Lounge chat opens from the title screen.

## 5. Request Desk (admin and superkate)

- [ ] `/abode-desk` (projects tab) files a feature, item, theme or bug request.
      The request appears in conductor's REQUEST-DESK.md and art/ITEM-REQUESTS.yaml on the next sync.

## 6. Settings and accessibility

- [ ] Volume, mute, reduced motion, Larger text, high contrast and colour-blind-safe markers all take effect at once and persist.

## Verdict

Note anything that felt wrong, thin or confusing. A broken behaviour goes back to agents as a
new task. Public release (public Play route, nav highlight, open gallery and contests) is the
separate t-017 decision.
