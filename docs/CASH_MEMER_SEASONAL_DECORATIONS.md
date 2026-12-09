# Cash Memer Christmas and New Year Decorations Reference

**Status:** Android implementations archived from CashMemerAS `main`.  
**Reference updated:** 2026-12-10  
**Consumer repository:** https://github.com/wrcovid4-max/CashMemerAS

This reference preserves both seasonal visual systems as separate, independently controlled features. Christmas is enabled by default. New Year is retained in source but disabled by default.

## Behaviour and defaults

| Feature | Default | Runtime behaviour |
|---|---:|---|
| Christmas decorations | On | Snowfall, corner Christmas trees, top string lights, Santa/reindeer flyby; Santa rope animation on tablet-width layouts |
| New Year decorations | Off | Vertical 2027 lettering, Happy New Year script, decorative lights and periodic animated fireworks |
| Christmas background music | On at feature level | Existing bundled `kingdom_of_falling_snow` track; actual playback also requires the user's App Sounds preference |
| Halloween decorations | Off | Kept as a separate feature flag |
| Halloween sound effects | Off | Kept separate from Christmas music |

The app's Firebase Remote Config parameters are:
- `cashmemer_christmas_decorations=true`
- `cashmemer_new_year_decorations=false`
- `cashmemer_holiday_music=true`

Remote Config can override bundled defaults. The in-app App Sounds preference remains an additional user-controlled gate for music.

## Archived Android source snapshots

These are reference copies of the corresponding CashMemerAS source files, kept under this repository so the visual implementations can be reviewed or reused without depending on a historical app checkout.

| Archived file | Purpose |
|---|---|
| [ChristmasSnowfall.kt](../examples/android/seasonal-decorations/ChristmasSnowfall.kt) | Lightweight animated snowfall overlay |
| [ChristmasDecor.kt](../examples/android/seasonal-decorations/ChristmasDecor.kt) | Bottom-corner trees and top string of coloured lights |
| [SantaReindeerFlyby.kt](../examples/android/seasonal-decorations/SantaReindeerFlyby.kt) | Periodic Santa sleigh and reindeer animation |
| [SantaRopeDrop.kt](../examples/android/seasonal-decorations/SantaRopeDrop.kt) | Tablet-only Santa rope descent easter egg |
| [NewYearDecor.kt](../examples/android/seasonal-decorations/NewYearDecor.kt) | Vertical 2027, Happy New Year lettering, lights and periodic fireworks |

The snapshots retain the original package declaration `com.cashmemer.ui.effects`. They are reference copies, not a standalone library: New Year lettering uses the app's `greatvibes` and `cinzel_decorative_black` font resources, and the source files use Jetpack Compose.

## CashMemerAS source locations

- `app/src/main/java/com/cashmemer/ui/effects/ChristmasSnowfall.kt`
- `app/src/main/java/com/cashmemer/ui/effects/ChristmasDecor.kt`
- `app/src/main/java/com/cashmemer/ui/effects/SantaReindeerFlyby.kt`
- `app/src/main/java/com/cashmemer/ui/effects/SantaRopeDrop.kt`
- `app/src/main/java/com/cashmemer/ui/effects/NewYearDecor.kt`
- `core/src/main/java/com/cashmemer/core/ui/theme/Holiday.kt`
- `app/src/main/java/com/cashmemer/MainActivity.kt`
- `app/src/main/java/com/cashmemer/audio/AppSounds.kt`
- `REMOTE_CONFIG.md`

## Integration rules

1. Keep Christmas and New Year visual flags independent.
2. Gate Christmas overlays with `christmasDecorations`.
3. Gate New Year artwork with `newYearDecorations`, and keep it off during the splash screen.
4. Do not delete or rewrite the New Year source merely because its default is off.
5. Keep Christmas music controlled separately from the Christmas visual flag and respect the user's App Sounds setting.
6. Keep Santa rope animation tablet-gated (screen width at least 600dp).
7. If a consuming app adopts these snapshots, verify its own font/resource dependencies, Compose versions, lifecycle handling, and native build.

## Recorded CashMemerAS commits

- New Year size adjustment: `c60edf6`
- Christmas snowfall restoration: `97ae0f5f0cff3a9359e916c4891d46e1c338f012`
- Santa/reindeer flyby restoration: `61b0b1b2173590c00d60665250a36e452433851f`
- Santa rope restoration: `781697719bcb25d3c9b738a4641efd0f8d19cc97`
- Christmas trees/lights restoration: `acd2687d2082b5bcc02203c8c9f5c3547bf47464`
- Holiday defaults and flags: `e10a81ef44940c14dbe40911e81aaa0343953439`
- Remote Config defaults: `0b94d7b256fe7050d91ddcf01e1364e3ce5a91b1`, `2cb41216f5cf9b073ab88642e1516174ebe67a10`
- MainActivity integration: `939f0c651b3265703e1c51373818c50a2311e039`
- Christmas music gate: `fa3b013fdbf351f4cee2aac9a769e7d216bde0ae`
- Remote Config documentation: `0fb947dcd752efac9b708004c3183661e69ec046`

## Verification status

The files and integration references were retrieved from CashMemerAS `main` before being archived. This archive operation does not constitute an Android build or runtime test. Build and test each consuming app independently before claiming adoption or compatibility.
