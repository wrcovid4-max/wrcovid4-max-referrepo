# Cash Memer Holiday Decorations Reference

**Status:** Implemented in the two consuming repositories; native builds and tests were not run as part of the recorded change.  
**Last updated:** 2026-11-30

This document records the seasonal decoration/audio separation added to Cash Memer Android and iOS. The intent is to keep holiday behavior independently switchable, with Halloween and Christmas configuration kept separate from app UI call sites.

## Configuration and defaults

Both platforms expose four independent switches:

| Behavior | Default |
|---|---:|
| Halloween visual decorations | Off |
| Christmas visual decorations | On |
| Halloween sound effects | Off |
| Christmas background music | On |

Visual switches and audio switches are intentionally independent. Turning off Christmas artwork must not implicitly disable Christmas music, and turning off Christmas music must not suppress Halloween sound effects.

### Android

Central configuration:
- `core/src/main/java/com/cashmemer/core/ui/theme/Holiday.kt`

Relevant declarations:
- `HALLOWEEN_DECORATIONS`
- `CHRISTMAS_DECORATIONS`
- `HALLOWEEN_SOUND_EFFECTS`
- `CHRISTMAS_MUSIC`

Backwards-compatible `HALLOWEEN` and `CHRISTMAS` aliases remain available.

Christmas tree/string-light artwork:
- `app/src/main/java/com/cashmemer/ui/effects/ChristmasDecor.kt`

The old `HalloweenDecor.kt` location is retained as a compatibility placeholder. Christmas audio gating is in `app/src/main/java/com/cashmemer/audio/AppSounds.kt`; visual overlay wiring and resume behavior are in `app/src/main/java/com/cashmemer/MainActivity.kt`.

### iOS

Central configuration:
- `Shared/Theme/HolidayDecorations.swift`

Relevant declarations:
- `Holiday.halloweenDecorations`
- `Holiday.christmasDecorations`
- `Holiday.halloweenSoundEffects`
- `Holiday.christmasMusic`

Backwards-compatible `Holiday.halloween` and `Holiday.christmas` computed aliases remain available.

Christmas tree/string-light artwork:
- `Shared/Theme/ChristmasDecor.swift`

The old `HalloweenDecor.swift` name remains as a compatibility typealias. The previous embedded `Holiday` enum was removed from `Theme.swift`. Audio gating is in `Shared/Audio/AppSounds.swift`; visual overlay wiring is in `CashMemer/App/RootView.swift`. `project.yml` includes the new shared holiday configuration in the explicit watchOS source list.

## Consumer repository changes

### Android — CashMemerAS

Repository: https://github.com/wrcovid4-max/CashMemerAS

Recorded commit:
- `afa5b14202306ac90d2b7d3099bc5b6eef2cf27b`
- https://github.com/wrcovid4-max/CashMemerAS/commit/afa5b14202306ac90d2b7d3099bc5b6eef2cf27b

### iOS — cashmemerios

Repository: https://github.com/wrcovid4-max/cashmemerios

Recorded commit:
- `b9e8c730919e3e6b79287a3ab99dc46bee4a5f38`
- https://github.com/wrcovid4-max/cashmemerios/commit/b9e8c730919e3e6b79287a3ab99dc46bee4a5f38

## Important scope notes

- This change creates a central holiday switchboard and separates the Christmas tree/string-light artwork into Christmas-named source files.
- It does **not** consolidate every Halloween drawable into one physical source file. Existing Halloween-related drawable sources were preserved.
- Some seasonal supporting effects retain legacy source filenames; their display is controlled by the Christmas decoration switch where wired.
- Do not claim that every seasonal asset has been physically reorganized into a single Halloween file and a single Christmas file.
- The commits were recorded as pushed to each app's `main` branch. Android and Xcode builds/tests were not run for this change; verify both consumers before treating the change as build-validated.

## Maintenance guidance

1. Change holiday defaults only in the central configuration files.
2. Keep visual and audio switches independent.
3. When adding a new seasonal overlay, gate it at the app integration point with the matching visual switch.
4. When adding seasonal audio, gate it with the matching audio switch rather than a visual decoration flag.
5. Preserve compatibility aliases until all consumers have migrated.
6. Update this reference when defaults, source paths, or consumer commits change.


## Approved Christmas version (CashMemerAS)

The approved Christmas artwork is saved in `examples/cashmemer-christmas-decor/` (trees and lights, Santa and
reindeer flyby, Santa on a rope, snowfall). It shows until 29 December; the New Year theme takes over on 30 December
(`Holiday.isNewYearSeason()`). If an older or different Christmas version appears in the app, restore these files.
