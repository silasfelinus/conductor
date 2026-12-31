# Guided 3D audit of the existing Rainbow campaign

**Task:** rainbow-bullet-hell-space-princess/t-070  
**Date:** 2026-12-31 PT  
**Kind Robots main:** `28c745cd5f7cc24666688b5365a34993de38c23c`  
**Adaptation spec:** [GUIDED-3D-ADAPTATION.md](GUIDED-3D-ADAPTATION.md), [guided3dRoute.json](guided3dRoute.json)

This audit records what the shipped 2D campaign actually contains. It does not claim a playable 3D slice; that is t-071.

## Method

Inspected Kind Robots `main` at the commit above: arcade loader, cabinet co-op, pilots, bosses, checkpoints, saves, allegiance, achievements, public art/audio, and the Conductor route validator. No WebXR, Three.js or Babylon module exists under `utils/arcade/games/rainbow*`.

Commands actually run:

- `python3 projects/rainbow-bullet-hell-space-princess/validate_route.py` → PASS (14 nodes, 16 routes, every route ends at S09)
- Counted `public/rainbow-princess-*` files on that Kind Robots commit: 453 files, including 29 boss plates and per-Act flight/boss audio starting at Act I
- Read `utils/arcade/games.ts` loader, `createRainbowPrincessPreview`, nine boss modules, `rainbowCheckpoints.ts`, `rainbowSaveSlots.ts`, `rainbowLocalCoop.ts`, `rainbowAllegiance.ts`, `rainbowAchievements.ts`, `arcade-cabinet.vue` seat handling, `tests/rainbowFlightSaves.test.ts`

## Cast and plot retained

| Contract | Evidence |
| --- | --- |
| Maribel / Biscuit, Petal Wing | `rainbowPilots.ts` seat 0 |
| Azure / Comet, Prism Lance | `rainbowPilots.ts` seat 1 |
| Solenne / Butter, Halo Fin | `rainbowPilots.ts` seat 2 |
| Vivi / Glitch, Comet Crown | `rainbowPilots.ts` seat 3 |
| C.A.T.S. squadron | `RAINBOW_SQUADRON` |
| Lilt-7 liaison | Act V turn lines in `rainbowAllegiance.ts`; finale dialogue in `rainbowEclipseFinale.ts` |
| Liberation / colonization | Motherland collars, Act V flown rebel/loyal choice, rebel flagship vs loyal Crown in `rainbowEclipseCrown.ts` |
| DOGS withdrawn | No DOGS faction in current pilot/boss modules; VR-REVIVAL.md forbids reintroduction |

## Code, bosses, paths, progression

The cabinet loads `import('./games/rainbowPrincessPreview')`. The preview is a deterministic 60 Hz 2D combat layer (`createRainbowPrincessPreview`, 10,582 lines) covering Acts I–VIII, four detours and the finale.

| Boss | Module | Base HP | Phases |
| --- | --- | --- | --- |
| B01 Pearl Seahorse | `rainbowPinkwakeBoss.ts` | 150 | 3; 36-frame telegraph; 3/5/7 aimed fans |
| B02 Aurelia Array | `rainbowMoonjellyBoss.ts` | 210 | 3; 36-frame warning |
| B03 Clawburst | `rainbowClawburst.ts` | 180 | 3; locked rail lane; crack window |
| B04 Delphion | `rainbowDelphion.ts` | 195 | 3; twin cross, leap, exposed coupling |
| B05 Sawtooth Regent | `rainbowSawtooth.ts` | 205 | 3; jaw charge, escorts, hinge window |
| B06 Lantern Ray | `rainbowLanternRay.ts` | 215 | 3; shadow lanes, nurseries, beacon |
| B07 Glass Eel | `rainbowGlassEel.ts` | 220 | 3; ghost vs outlined core |
| B08 Prism Leviathan | `rainbowPrismLeviathan.ts` | 230 | 3; tidal gap, four locks, gem |
| B09 Eclipse Crown | `rainbowEclipseCrown.ts` | 240 | Crown or flagship, then escape gaps |

Shared hull scaling: `rainbowBossHp` = 2.5 shares for the first pilot and 2 for each extra pilot. Phases turn at two-thirds and one-third hull (`rainbowBossPhase`).

Route graph: Conductor `rainbowRoute.json` matches the shipped flags `rescuedNemi`, `rescuedCourier`, `stoppedRelay`, `noContinue`, `rescuedNavigator`. In-Act forks remain trench vault/safe, wreck depot/armory, reef relay/cache. Alternate Acts X1–X4 are implemented as independent flights with their own checkpoint fields (`nursery*`, `comet*`, `lighthouse*`, `shoal*`).

Progression flags on `RainbowCheckpoint`: station, Nemi, courier, depot pods, relay, navigator, captives, allegiance, medals via hangar. Achievements include first-light, rebel-road, loyal-road, three finale endings, no-continue, full-squadron.

## Co-op and saves

- Local seats: `boundedCoopSeats` clamps 1–4. Cabinet title screen selects player count; seats 3–4 use a gamepad or touch cluster each (`arcade-cabinet.vue`).
- Halo Harbor revive is Solenne-only and never revives a benched seat (`haloRevive`).
- Enemy health adds `floor((seats-1)/2)` (`coopEnemyHealth`).
- Online co-op remains retired (Kind Robots issue #4146, Silas 2026-11-19 PT). The play page's `online` listener is look-sync, not netcode.
- Saves: three slots; slot 0 key `rainbow-bullet-hell-space-princess`; hangar `v: 1`; portable backup `kr-rainbow-flight`. `tests/rainbowFlightSaves.test.ts` covers cloud slot fencing and backup round-trip.
- Checkpoints sit at Act start, authored sections and the boss. Continue rewinds the Act clock (`resumeTick`).

## Assets

`public/rainbow-princess-art`, portraits, audio and video ship beside the cabinet. Boss plates `b01`–`b09` include three phase images each for the eight Act bosses. Conductor `ASSET-COVERAGE.md` remains the art ledger; this audit did not re-score images.

Admin route `/admin/rainbow-bullet-hell-space-princess` currently 301s to `/play/rainbow-bullet-hell-space-princess`. Public Play publication stays a separate human gate; this task adds no public surface.

## Gaps the 3D mode must not paper over

1. There is no guided 3D path, independent aim, or VR comfort layer yet.
2. Existing 2D saves and hangar must stay on the current keys. A 3D mode needs its own namespace.
3. Optional conversation bosses (Meowpocalypse and the rest) stay unused unless they fit canon; they must not replace B01–B09.
4. t-069 art-tournament renders are still in review; t-071 can reuse current original 2D/raster assets until a style winner lands.
5. Physical headset evidence is out of scope for this audit.

## Verdict

The 2D campaign, cast, nine bosses, route flags, local 1–4 co-op and three-slot saves are present in Kind Robots `main` and are the contracts the guided 3D mode must preserve. t-071 should implement the S01 + B01 slice in [GUIDED-3D-ADAPTATION.md](GUIDED-3D-ADAPTATION.md) without rewriting those 2D modules.
