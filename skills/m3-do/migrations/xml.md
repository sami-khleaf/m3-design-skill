# Android Views / XML M2 → M3 migration table

Mechanical, semantic, judgment tiers — same classification as Compose. Scope to `app/src/main/res/**` and `app/src/main/java/**` (or `kotlin/`). Exclude `build/`, `.gradle/`.

## Mechanical

### Theme parent

| M2 | M3 |
|---|---|
| `parent="Theme.MaterialComponents.DayNight.NoActionBar"` | `parent="Theme.Material3.DayNight.NoActionBar"` |
| `parent="Theme.MaterialComponents.DayNight.DarkActionBar"` | `parent="Theme.Material3.DayNight.DarkActionBar"` |
| `parent="Theme.MaterialComponents.Light.NoActionBar"` | `parent="Theme.Material3.Light.NoActionBar"` |
| `parent="Theme.MaterialComponents.NoActionBar"` | `parent="Theme.Material3.DayNight.NoActionBar"` |

Apply across `values/themes.xml`, `values-night/themes.xml`, `values/styles.xml`, and any `values-*/` variants.

### Widget styles

| M2 | M3 |
|---|---|
| `Widget.MaterialComponents.Button` | `Widget.Material3.Button` |
| `Widget.MaterialComponents.Button.OutlinedButton` | `Widget.Material3.Button.OutlinedButton` |
| `Widget.MaterialComponents.Button.TextButton` | `Widget.Material3.Button.TextButton` |
| `Widget.MaterialComponents.Button.UnelevatedButton` | `Widget.Material3.Button` (M3 filled is unelevated by default) |
| `Widget.MaterialComponents.Button.Icon` | `Widget.Material3.Button.IconButton.Filled` (or `Widget.Material3.Button.IconButton` if the visual was unfilled) |
| `Widget.MaterialComponents.CardView` | `Widget.Material3.CardView.Filled` (was the default visual); use `Widget.Material3.CardView.Elevated` if the M2 card had elevation > 0; `Widget.Material3.CardView.Outlined` for stroke-only cards |
| `Widget.MaterialComponents.BottomNavigationView` | `Widget.Material3.BottomNavigationView` |
| `Widget.MaterialComponents.NavigationRailView` | `Widget.Material3.NavigationRailView` |
| `Widget.MaterialComponents.NavigationView` | `Widget.Material3.NavigationView` |
| `Widget.MaterialComponents.Toolbar` | `Widget.Material3.Toolbar` |
| `Widget.MaterialComponents.Toolbar.Primary` | `Widget.Material3.Toolbar.OnSurface` (M3 default is surface-tinted, not primary) |
| `Widget.MaterialComponents.AppBarLayout.Primary` | `Widget.Material3.AppBarLayout` |
| `Widget.MaterialComponents.BottomAppBar` | `Widget.Material3.BottomAppBar` |
| `Widget.MaterialComponents.FloatingActionButton` | `Widget.Material3.FloatingActionButton.Primary` (M3 FAB defaults to primary-container colors) |
| `Widget.MaterialComponents.TabLayout` | `Widget.Material3.TabLayout` |
| `Widget.MaterialComponents.TextInputLayout.OutlinedBox` | `Widget.Material3.TextInputLayout.OutlinedBox` |
| `Widget.MaterialComponents.TextInputLayout.FilledBox` | `Widget.Material3.TextInputLayout.FilledBox` |
| `Widget.MaterialComponents.CompoundButton.CheckBox` | `Widget.Material3.CompoundButton.CheckBox` |
| `Widget.MaterialComponents.CompoundButton.RadioButton` | `Widget.Material3.CompoundButton.RadioButton` |
| `Widget.MaterialComponents.CompoundButton.Switch` | `Widget.Material3.CompoundButton.MaterialSwitch` (widget class renamed too — see below) |
| `Widget.MaterialComponents.Chip.*` | `Widget.Material3.Chip.Assist` / `.Filter` / `.Input` / `.Suggestion` (pick the matching M3 variant) |
| `Widget.MaterialComponents.Slider` | `Widget.Material3.Slider` |
| `Widget.MaterialComponents.ProgressIndicator.*` | `Widget.Material3.ProgressIndicator.*` |
| `Widget.MaterialComponents.Snackbar` | `Widget.Material3.Snackbar` |
| `Widget.MaterialComponents.MaterialAlertDialog` | `Widget.Material3.MaterialAlertDialog` |
| `TextAppearance.MaterialComponents.Headline1` | `TextAppearance.Material3.HeadlineLarge` |
| `TextAppearance.MaterialComponents.Headline2` | `TextAppearance.Material3.HeadlineMedium` |
| `TextAppearance.MaterialComponents.Headline3` | `TextAppearance.Material3.HeadlineSmall` |
| `TextAppearance.MaterialComponents.Headline4` | `TextAppearance.Material3.TitleLarge` |
| `TextAppearance.MaterialComponents.Headline5` | `TextAppearance.Material3.TitleMedium` |
| `TextAppearance.MaterialComponents.Headline6` | `TextAppearance.Material3.TitleSmall` |
| `TextAppearance.MaterialComponents.Subtitle1` | `TextAppearance.Material3.TitleMedium` |
| `TextAppearance.MaterialComponents.Subtitle2` | `TextAppearance.Material3.TitleSmall` |
| `TextAppearance.MaterialComponents.Body1` | `TextAppearance.Material3.BodyLarge` |
| `TextAppearance.MaterialComponents.Body2` | `TextAppearance.Material3.BodyMedium` |
| `TextAppearance.MaterialComponents.Button` | `TextAppearance.Material3.LabelLarge` |
| `TextAppearance.MaterialComponents.Caption` | `TextAppearance.Material3.BodySmall` |
| `TextAppearance.MaterialComponents.Overline` | `TextAppearance.Material3.LabelSmall` |

### Widget class renames

| M2 | M3 |
|---|---|
| `<com.google.android.material.switchmaterial.SwitchMaterial ...>` | `<com.google.android.material.materialswitch.MaterialSwitch ...>` — new M3 switch with thumb icon. |
| `<com.google.android.material.navigation.NavigationView ...>` with header | *(keep)* — widget unchanged; restyle via `Widget.Material3.NavigationView`. |

## Semantic (auto-apply with `<!-- TODO(m3-migration): ... -->` comment)

### Theme attributes removed

Drop these from `themes.xml` (they don't exist in M3):

- `colorPrimaryVariant` → ask user per "Judgment" below
- `colorSecondaryVariant` → ask user per "Judgment" below

Add these if missing (M3 expects them):

- `colorPrimaryContainer`, `colorOnPrimaryContainer`
- `colorSecondaryContainer`, `colorOnSecondaryContainer`
- `colorTertiary`, `colorOnTertiary`, `colorTertiaryContainer`, `colorOnTertiaryContainer`
- `colorSurfaceVariant`, `colorOnSurfaceVariant`
- `colorSurfaceContainerLowest`, `colorSurfaceContainerLow`, `colorSurfaceContainer`, `colorSurfaceContainerHigh`, `colorSurfaceContainerHighest`
- `colorOutline`, `colorOutlineVariant`

### ShapeAppearance references

| M2 | M3 |
|---|---|
| `ShapeAppearance.MaterialComponents.SmallComponent` | `ShapeAppearance.Material3.Corner.Small` (plus newer `shapeAppearanceCornerSmall` attr) |
| `ShapeAppearance.MaterialComponents.MediumComponent` | `ShapeAppearance.Material3.Corner.Medium` |
| `ShapeAppearance.MaterialComponents.LargeComponent` | `ShapeAppearance.Material3.Corner.Large` |

M3 also exposes `ShapeAppearance.Material3.Corner.ExtraSmall` and `.ExtraLarge` which M2 didn't have — add them if components need them.

## Judgment (pause and ask)

| Situation | Ask | Common answer |
|---|---|---|
| Theme has `colorPrimaryVariant` / `colorSecondaryVariant` set | "These are M2-only. Map each to its `*Container` equivalent, or drop?" | Map. |
| Theme parent was `Theme.MaterialComponents.Bridge` / `.Bridge.*` | "Bridge themes transitioned AppCompat apps to Material. In M3, if you're fully on M3 widgets, use `Theme.Material3.*`. If you still have AppCompat-only screens, decide case by case." | Usually swap fully. |
| `<item name="android:textAllCaps">true</item>` on a button style | "M3 uses sentence case. Remove?" | Yes. |
| Hard-coded color refs in a layout (`android:background="#FF6A00"`) | "Move to theme or replace with a color role? (`?attr/colorPrimary` / `?attr/colorTertiaryContainer`, etc.)" | Depends; prefer role. |
| `<item name="android:statusBarColor">@color/primary</item>` | "M3 typically tints the status bar to `?attr/colorSurface`, not primary. Update?" | Usually yes. |
| `<item name="android:colorBackground">@color/…</item>` | "M3 surfaces live on `?attr/colorSurface`; `android:colorBackground` is the platform fallback. Keep in sync." | Set both to `@color/surface`. |

## Gradle recommendation (don't auto-edit)

If `build.gradle*` has:

```kotlin
implementation("com.google.android.material:material:<1.12.0")
```

Recommend in the report:

> Bump `com.google.android.material:material` to `1.13.0` (stable, ships Expressive components) or keep on `1.12.0` as the classic-M3 floor. **Never stay below 1.12** for new M3 work.

## Verification after edits

1. `./gradlew :<module>:processDebugResources` — catches theme / style reference errors first.
2. `./gradlew :<module>:assembleDebug` — catches the rest.
3. Run the app and scan screen-by-screen. M2 → M3 changes many visual defaults (corner radius, button padding, elevation tint, nav bar height, status bar color, FAB color); what compiles isn't always what renders correctly.
