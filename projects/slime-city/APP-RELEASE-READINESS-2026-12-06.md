# Slime City apps: release readiness (2026-12-06 PT)

Private handoff for slime-city/t-118 and t-119. It records what is built and tested, and what only Silas can do. Nothing here has been signed for release, uploaded to a store or published.

Developer detail lives in kind_robots `docs/slime-city-native-apps.md`. Implementation: kind_robots PR #6634 (branch `claude/funny-lovelace-5b8py1`).

## Downloads page (owner's finish line)

Silas, 2026-12-06 PT: "a final completion is a tab on slime city webpage on kind robots that leads to links to download files in each version. Later we can work on uploading to the various stores."

- Game Settings > GET THE APP (website only; Silas moved it out of a dedicated header tab) links the Android APK and the portable Windows zip from the public `slime-city-apps` GitHub release, and shows Add to Home Screen steps for iPhone and iPad.
- Silas approved auto-publish on merge: when PR #6634 (or later app changes) merges to main, the "Slime City apps" workflow's publish job refreshes that release from the smoke-tested builds. Until then the pane says the downloads are not out yet.
- An installable iOS file is impossible without an Apple Developer account, so iPhone and iPad use the installable web app for now.

## Build matrix

| Platform | Artifact (CI, 14-day retention) | Agent verification | Still needs a human |
| --- | --- | --- | --- |
| Web (installable) | `/slime-city/manifest.webmanifest`, square icons | Chromium: no manifest or installability errors; site PWA unchanged | Install on a real phone from the browser |
| Bundled client | `slime-city-web` (~10 MB) | Booted at the Android WebView origin in Chromium: lands on the game, API calls pass CORS, offline sign shows and clears | none |
| Android | `app-debug.apk` (public as `SlimeCity-android.apk`), unsigned `app-release.aab` | Emulator (API 34): install, launch, deep link, background and resume | Sideload on a physical phone; Play upload key |
| iOS / iPadOS | simulator `App.app` | iPhone and iPad simulators: launch and deep link | Apple Developer team, signing, TestFlight, physical device |
| Windows | portable `SlimeCity-windows-x64.zip` (public), `SlimeCity-internal.msix` + test `.cer` | Windows runner: install, Start menu entry, launch, resize, full screen, protocol link, clean uninstall, portable launch | Code-signing certificate or Store association; Windows 10 and 11 desktops |

See the "Slime City apps" workflow run on PR #6634 for the artifact links and screenshots.

## Versioning

- App identity: `org.kindrobots.slimecity` (Android and iOS), `KindRobots.SlimeCity` (MSIX). These must not change after the first store upload.
- Version 1.0.0; Android `versionCode 1`; MSIX `1.0.0.0`. Bump all three together per release.

## Store listing drafts (for Silas to edit)

- **Name:** Slime City
- **Subtitle / short description:** Neon-gutter card brawls between six outrageous crews.
- **Description:** Six crews fight for a grungy neon megacity: punk bloodfairies, gene-riot catgirls, escaped lab lizards, an anarchy circus, the Undertow and the occult Meat Exchange. Build a deck, battle the CPU, climb the Tower, duel friends in turn-based PvP and earn Meat to open card packs. Every card is free to earn in play.
- **Category:** Games / Card. **Audience:** teens and adults; not directed at children.
- **Content notes:** cartoon violence, punk-rock and horror-comedy themes, user names in PvP. Randomized card packs bought with in-game Meat; odds are shown in the pack shop.

## Privacy and review checklist

- [x] No ads, no third-party analytics or tracking SDKs in the app shells.
- [x] Data collected: account username and email (sign-in), game progress, PvP moves and friend list. All stored on kindrobots.org; nothing sold or shared.
- [x] Android backup disabled so the sign-in token is not copied to cloud backups.
- [x] No remote web content gets the native bridge; links outside the game open in the system browser.
- [x] Randomized pack odds disclosed before purchase (Apple 3.1.1, Google Play loot-box policy).
- [x] iOS privacy manifest (`PrivacyInfo.xcprivacy`) in the App target, verified in the simulator bundle (KR #7143, 2026-12-11). The App Store privacy label is still entered by Silas in App Store Connect.
- [ ] Google Play Data safety form and content rating questionnaire.
- [x] Account deletion reachable from the app (Apple 5.1.1(v), Google Play): Settings > ACCOUNT & SAVE > DELETE ACCOUNT calls the existing self-delete endpoint after the player types their username (KR #7143, 2026-12-11). Play Console also needs a web deletion URL; kindrobots.org has no standalone page for it yet, so supply one at submission.
- [x] Fundraising link (Against Malaria) kept out of the store builds: the bundle ships only `/`, `/play/slime-city`, `/play/slime-city-pvp` and `/login`, none of which link to donations (checked 2026-12-11). Radio audio is not a link, but listen for donation calls before submission.
- [ ] Apple 4.2 review risk: the app is a bundled native client with lifecycle, deep links and offline handling, but approval is not guaranteed.

## Owner gates (not agent work)

1. Developer accounts: Google Play Console, Apple Developer Program, Microsoft Partner Center.
2. Release signing keys and certificates, and the App Links / Universal Links fingerprints that depend on them.
3. Store listings, ratings, privacy forms and submission.
4. Real-money Meat: price approval, merchant accounts, store products, provider credentials, the receipt-table migration and the production switch (t-121 to t-125, `MEAT-PURCHASES-2026-12-04.md`).
5. Physical-device testing on Silas's phones, tablet and PCs.
6. Public release (t-015).
