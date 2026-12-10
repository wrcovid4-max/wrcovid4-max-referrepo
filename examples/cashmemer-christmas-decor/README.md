# CashMemerAS: approved Christmas decor

This is the Christmas decoration that was approved for CashMemerAS. If a different or older version of the
Christmas artwork ever shows up in the app, replace it with these files. Do not mix in other versions.

| File | What it draws |
|---|---|
| `ChristmasDecor.kt` | Slim Christmas trees with lights; the trunk runs to the bottom of the screen over the tab bar |
| `SantaReindeerFlyby.kt` | Santa's sleigh led by the larger team of reindeer, gliding across the app |
| `SantaRopeDrop.kt` | Santa on a rope (only on screens at least 600 dp wide) |
| `ChristmasSnowfall.kt` | Larger, denser snowfall with soft snowballs. Also holds the no-op `leafPerch()` modifier that older code still calls |

Source: CashMemerAS at commit `8878e4e` (the last commit before the Christmas visuals were removed), restored to the
`app/src/main/java/com/cashmemer/ui/effects/` folder. These copies are byte for byte the same as the ones in the app.

## How it is wired (`MainActivity.kt`)

```kotlin
val newYearSeason = Holiday.isNewYearSeason()
val christmas = remoteFlags.christmasDecorations && !newYearSeason
if (christmas) ChristmasSnowfall()
if (christmas) SantaReindeerFlyby()
if (christmas) ChristmasDecor()
if (christmas && LocalConfiguration.current.screenWidthDp >= 600) SantaRopeDrop()
```

* Christmas shows until 29 December. From 30 December to 5 January the New Year theme (`NewYearDecor.kt`, kept in
  the app) takes over. `Holiday.isNewYearSeason()` holds that rule.
* The Santa cap on the splash screen shows when `Holiday.CHRISTMAS` is true.
* The background song is separate (`Holiday.HOLIDAY_MUSIC`) and plays in both themes.
* Remote switches: `cashmemer_christmas_decorations`, `cashmemer_new_year_decorations`, `cashmemer_holiday_music`.
