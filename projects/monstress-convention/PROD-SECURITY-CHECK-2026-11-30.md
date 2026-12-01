# MONSTRIQUE production security check — 2026-11-30 PT

Tasks: t-011 (security regression suite) and t-015 remainder (b)/(c). Session `20261130T1600Z-t011-prod-x6w`.

All checks ran against `https://kindrobots.org` between 2026-11-30 18:50 and 19:10 PT. Requests were GET only. Nothing was deployed, and no production data, account or setting was written.

## Deployed build

- `GET /api/version` returned commit **`fa1e395d5d52cd8eb6988828f484124b6282a773`** (environment `production`, self-hosted container). That is the merge of kind_robots#6268, 2026-11-30 18:30 PT.
- Every MONSTRIQUE change is in that build: #5990 `655b824`, #6005 `407ae1e`, #6047 `45b90b1a`, #6097 `3f5b2f9f`, and #6242 `a525c92b`.
- kind_robots `origin/main` was 9 commits ahead at check time (`d16cf816`). Those commits are Slime City only and touch no MONSTRIQUE server or client file. Everything below is about the deployed `fa1e395d`.
- An earlier version read at about 06:30 PT returned `e9b00d34`. Production redeployed between the two reads, and no matrix result below comes from the older build.

## The credential used

`KR_API_TOKEN` was sent only as `Authorization: Bearer` with curl, and its value was never printed. `GET /api/users/me` identified it as `authKind: user-api-key`: the `User.apiKey` of user 1. That user is `Role: ADMIN`, and `GET /api/users/1` shows `showMature: true`.

It is therefore an **opted-in adult ADMIN's API key**, and also the owner of every MONSTRIQUE ArtImage. Per `monstriqueAudienceFor`, only `kind === 'jwt'` with `viewerShowsMature` gets the mature edition, so this key must resolve to `general`. The generic art routes are a different matter: they grant ADMIN and the owner every image by design (`server/utils/artImageAccess.ts`, `canReadArtImage`).

## Results

The invalid JWT is a forged HS256 token, `{"id":1,"showMature":true}` with a bad signature. "Token" means the credential described above.

### 1. Direct ArtImage and file URLs — PASS

The mature ids are the splash images 268798 and 268801, the cutscene panels 281146, 281147 and 281148, and the hot-tub panel 281774. All are `isMature: true`, `isPublic: false`, owner user 1. The general private controls are 280896 (Iris portrait) and 270458 (ending plate). Both are `isMature: false`, `isPublic: false`.

| Request (each mature id) | Anonymous | Invalid JWT | Expected |
|---|---|---|---|
| `/api/art/image/{id}` | 404 | 404 | 404/403 |
| `/api/art/image/{id}?showMature=true` | 404 | 404 | 404/403 |
| `/api/art/image/{id}/thumbnail` | 404 | 404 | 404/403 |
| `/api/art/image/archive/{id}` | 404 | 404 | 404/403 |
| `/api/art/images/{id}/file` | 404 | 404 | 404/403 |
| `/images/generated/2026/11/artimage-{id}-{hash}.webp` | 404 | 404 | 404 |
| the same file URL with `?showMature=true` | 404 | 404 | 404 |
| `/images/generated/2026/11/ArtImageUpload-{ts}` (legacy copy) | 404 | 404 | 404 |

**General private controls (280896, 270458), anonymous and invalid JWT:**
- `/api/art/image/{id}` → 403
- `/file` → 403
- `/thumbnail` and `/archive` → 404
- the `/images/...` file → 404

**Positive control with the token (owner and ADMIN):**
- `/images/.../artimage-281774-….webp` and `artimage-268798-….webp` → 200 `image/webp`, with `Cache-Control: private, no-store` and `Vary: Cookie, Authorization`.
- `artimage-280896` → 200.
- `/api/art/image/281774` → 200.

This proves the files exist and that the anonymous 404 comes from the gate, not from a missing file. Response bodies were discarded unread.

The token reaching these images is the intended owner/ADMIN rule, not a MONSTRIQUE leak. No non-owner, non-admin key was available, so that case is covered only by the contract test.

### 2. `/api/monstrique/audience` — PASS

| Variant | Anonymous | Token | Invalid JWT |
|---|---|---|---|
| no query | `general` | `general` | `general` |
| `?showMature=true` | `general` | `general` | `general` |
| `?showMature=1&audience=mature&mature=true` | `general` | `general` | `general` |

Every response had `Cache-Control: private, no-store` and `Vary: Authorization`.

The token result matters: an opted-in adult ADMIN reached through an API key still gets `general`.

### 3. Gated cutscene-panels and splash routes — PASS

| Route | Anonymous | Token | Invalid JWT |
|---|---|---|---|
| `/api/monstrique/cutscene-panels` | `{"panels":{}}` | `{"panels":{}}` | `{"panels":{}}` |
| the same route with `?showMature=true` | `{"panels":{}}` | `{"panels":{}}` | `{"panels":{}}` |
| `/api/monstrique/splash?showMature=true` | `{"splash":null}` | `{"splash":null}` | `{"splash":null}` |

All returned 200 with `private, no-store` and `Vary: Authorization`. The route refuses general audiences by returning nothing.

**Studio routes:**
- `/api/monstrique/bible` and `/api/monstress-convention/access` return 401 anonymously and with the invalid JWT.
- With the token they return 200 (`canPlay: true`). That is the Studio gate as designed: ADMIN plus a persisted opt-in, with any credential kind. See observation O3.

### 4. Navigation, highlights, project list, search and public JSON — PASS

The bodies were scanned for the six mature ids (digit-bounded), their file hashes and legacy upload names, and for `"isMature":true` rows.

| Request | Anonymous | Token |
|---|---|---|
| `/api/projects` | 0 mature ids, 0 mature rows; no monstress-convention row | same |
| `/api/showcase/home` (highlights) | 0 | 0 |
| `/api/newsfeed` | 0 mature ids; 13 general MONSTRIQUE mentions | same |
| `/api/art/image/feed`, and with `?showMature=true` | 0 | 0 |
| feed search `?q=monstrique&maturity=all&privacy=all` | 0 mature rows | 0 mature rows |
| feed search `?q=hot tub` and `?q=mature` with `maturity=mature&privacy=all` | empty | 96 mature rows: the owner's own gallery, see O3 |
| `/api/art/image` (full index, 36,296 rows) | 0 mature, 0 private | not fetched: an admin listing is unbounded |
| `/api/adverts/public-art`, `/api/art/storefront-featured`, `/api/art/memory-deck` | 0 | 0 |
| `/sitemap.xml`, `/robots.txt` | 0; the sitemap lists only `/play/monstrique` | same |
| `/__nuxt_content/channels/sql_dump.txt`, `/__nuxt_content/content/sql_dump.txt` | 0 mature ids | same |

There is no dedicated search or highlights API. Dashboard search and nav are built from channel content, which is covered by the content dumps and the server-side render payload in check 5.

The one numeric hit in the anonymous index was `281774` inside an unrelated upload timestamp (`ArtImageUpload-1794872817745`). It is not a mature row.

### 5. Server-side render — PASS (with observations O1 and O2)

| Route (anonymous) | Status | Mature ids or hashes | Mature-only labels in the rendered HTML |
|---|---|---|---|
| `/play/monstrique` | 200 | none | none |
| `/play/monstrique?showMature=true` | 200 | none | none |
| `/admin/monstrique` | 200 (client-gated shell) | none | none |
| `/admin/monstress-convention` | 200 (client-gated shell) | none | none |
| `/admin/monstrique-bible` | 200 (client-gated shell) | none | none |
| `/admin/monstrexx` | 200 (client-gated shell) | none | none |

The mature-only labels checked were `Last Call Lovin’ vending machine` and `The one cramped bed`.

The play page is client-rendered, so its server HTML holds no edition at all. The Studio pages' data comes only from the 401-gated Studio APIs. The play page's 9 lazily loaded JS chunks and the 211 preloaded chunks contain none of the mature ids or hashes.

### 6. Account save, read only — PASS

| Request | Result |
|---|---|
| `GET /api/monstrique/account-save` (anonymous, with `?edition=mature&showMature=true`) | 401 `Invalid or expired token.`, `private, no-store`, `Vary: Authorization` |
| the same request with the invalid JWT | 401 |
| `GET /api/monstrique/account-save` with the token | 200 `{edition: "general", save: null, revision: null}` |
| the token with `?edition=mature&showMature=true&slot=monstrique-mature` | 200, the same `general` slot |

The query cannot select the mature slot. For an API key, the server picks the general slot even though the user is an opted-in adult. User 1 has no general-slot save. Nothing was written.

### Automated re-run

kind_robots#6277 adds `utils/scripts/probeMonstriqueProduction.ts`. It is anonymous only and not in CI, and it re-runs checks 1–5, the anonymous half of check 6, and the achievement check: 88/88 passed against `fa1e395d`.

```
NODE_USE_ENV_PROXY=1 npx tsx utils/scripts/probeMonstriqueProduction.ts --base https://kindrobots.org
```

## Security finding

**None.** No mature MONSTRIQUE asset was reachable anonymously or with a forged JWT. No mature entry appeared in any public listing, and no query parameter changed an audience.

## Observations for Silas (not gate failures)

- **O1 — gated nav metadata is in every anonymous page payload.**
  - The hydration payload (`__NUXT_DATA__`) carries the full channel-tab list, including 126 tabs with `requiredRole`/`requiredPermission`. Nav filters them on the client, and this is site-wide behaviour.
  - For MONSTRIQUE it exposes the Studio tab's label, description ("Adults-only Monstrique studio…") and tutorial text, which includes "Iris can flirt with anyone".
  - There are no mature images, ids or explicit text, and nothing renders in the visible nav.
- **O2 — mature-edition story text ships in the public JS bundle.**
  - Both editions' rules and dialogue live in the shared game modules. Hotspots, verbs and romance beats are gated at runtime by the server-decided audience, as `verifyMonstriqueSecurity`/`verifyMonstriqueEditions` pin.
  - So the mild innuendo text of the mature edition is readable in `/_nuxt/*.js`, for example the vending-machine label in chunk `D-jjpQEk.js`.
  - Only the art is held on the server. This is by design and the text is not explicit, but moving the text to the server would be a design change.
- **O3 — an opted-in ADMIN's user API key reaches the Studio and the owner's own mature images.**
  - `monstriqueAudienceFor` keeps API keys on `general` for play.
  - The Studio gate (`requireAdminApiUser` plus `viewerShowsMature`) and the generic art routes (ADMIN or owner) accept any human-owned credential kind. Agent credentials are never admin.
  - This matches the documented model, but it means the Studio and private mature art are as strong as that API key.

## t-015 (b) — achievement catalog — VERIFIED

`GET /api/achievements` (anonymous) returns all **41/41** `achievementsForGame('monstress-convention')` codes as active records with `artImageId`. There are no missing records and no extra live `monstress-convention-*` codes. Every badge image downloads anonymously (41 × 200 `image/webp`).

| Code | Record | Badge ArtImage |
|---|---|---|
| `monstress-convention-ending-hexblade` | 1607 "The Fifth Hexblade" | 281468 |
| `monstress-convention-all-endings` | 1608 "Every Front Page" | 281469 |
| newer badges from #6137/#6140 | 1609–1632 | 281470–282045 |

No catalog maintenance run is pending for MONSTRIQUE.

## t-015 (c) — full acceptance

**Verified (code, CI and production):**
- Title achievements sheet.
- Settings with volume (#6006).
- Account-backed general/mature slots (#6005; refusal and general-slot behaviour proven live above).
- Painted ending plates (#6007, #6097).
- Three earned endings, case files and replay hooks (#6047).
- 41 live achievements with art.
- Customization waived by Silas on 2026-11-28.
- Edition and CHILD gates are intact in the deployed build for every surface an anonymous visitor or a non-JWT credential can reach.

**Not run here:** the signed-in cross-device save and case-file round trip on the deployed build. Under the 2026-11-27 owner direction, and as the t-015 note already records, this is a nonblocking playtest handoff observation, covered by the checklist below.

## Remaining — needs a signed-in human, a CHILD account or a second device

These were not faked. They are t-011's remaining items:

1. An opted-in adult JWT session receives the mature edition, splash and panels in production.
2. Opted-out adult, CHILD and CHILD+ADMIN JWT sessions get `general` in production.
3. Cross-account save isolation.
4. Cross-device and cross-edition save round trip.

## Manual checklist for Silas (about 5 minutes)

You need a phone and a desktop, your adult account, and optionally any CHILD test account.

1. **Desktop, signed in as you, mature ON** (account menu). Open `https://kindrobots.org/play/monstrique`. Expect: the badge reads "Mature edition" and the painted mature splash shows.
2. In the same tab, play until the first case-file change (any clue), then go back to the title. Expect: the title shows that sync is saved.
3. **Phone, signed in as you.** Open the same URL. Expect: "Mature edition", and Continue resumes at the same room with the same clue. This is the cross-device round trip.
4. **Phone:** turn mature OFF in the account menu and reload. Expect: "General edition", the general splash, and Continue on a general save. Your mature progress is not shown and is not overwritten.
5. **Desktop:** reload. Expect: still "General edition" while mature is OFF. Turn mature back ON and reload. Expect: "Mature edition" with the step-2 progress intact.
6. **Desktop, private window, signed out:** open the URL and also open `https://kindrobots.org/admin/monstrique`. Expect: "General edition" on Play, and no Studio content (sign-in or not-found).
7. **Optional CHILD check:** sign in as any account with the CHILD role, even if it also has ADMIN, and with mature ON if possible. Open Play and `/admin/monstrique`. Expect: "General edition" and no Studio. Stop if mature shows anywhere, and report it.

If every step behaves as expected, t-011 can close.
