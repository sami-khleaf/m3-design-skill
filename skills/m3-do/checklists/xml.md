# Android Views / XML M3 drift checklist

Each entry is a pattern to grep for, a severity, the rule it tests, and the fix. Scope to `app/src/main/res/` and `app/src/main/java/` (or `kotlin/`). Exclude `build/`, `.gradle/`, generated sources.

## Critical

### C1 — Theme parent is `Theme.MaterialComponents.*`
- **Pattern**: `parent="Theme\.MaterialComponents` in any `values*/themes.xml` or `styles.xml`
- **Why**: `Theme.MaterialComponents.*` is M2. Components inherit M2 styling, M3 color roles (`?attr/colorSurfaceContainer*`, `?attr/colorSecondaryContainer`) aren't resolved, and M3 widgets fall back to generic defaults.
- **Fix**: change to `parent="Theme.Material3.DayNight.NoActionBar"` (or the appropriate `Theme.Material3.*` variant). Re-export the scheme from Material Theme Builder since M3 has additional roles (`surfaceContainer*`, etc.) that M2 didn't require.

### C2 — M2 widget styles (`Widget.MaterialComponents.*`)
- **Pattern**: `style="@style/Widget\.MaterialComponents`
- **Why**: M2 widget styles don't pick up M3 color/shape tokens. Buttons, text fields, cards render with M2 metrics (shape, padding, elevation).
- **Fix**: swap to the M3 equivalent — `Widget.Material3.Button`, `Widget.Material3.TextInputLayout.OutlinedBox`, `Widget.Material3.CardView.Filled`, etc. See `../../m3-design/references/xml.md` for the full mapping.

### C3 — Hard-coded color attribute in a view layout
- **Pattern**: `android:(background|textColor|tint)="#[0-9A-Fa-f]{6,8}"` in `res/layout/*.xml`
- **Why**: hex in a layout file overrides any theme-driven color; dark mode and dynamic color can't take effect on that view.
- **Fix**: use a `?attr/color*` role, e.g., `?attr/colorPrimary`, `?attr/colorOnSurface`, `?attr/colorSurfaceContainer`. Or, if it's a one-off, put it in `colors.xml` as a named `@color/…`.
- **Don't flag**: hex values inside `res/values/colors.xml` — that's where scheme values belong.

### C4 — `colorPrimaryVariant` / `colorSecondaryVariant` in a theme
- **Pattern**: `colorPrimaryVariant` or `colorSecondaryVariant` in any `themes.xml`
- **Why**: these are M2-only tokens. M3 uses `colorPrimaryContainer` / `colorOnPrimaryContainer` (and equivalent secondary) for the same semantic.
- **Fix**: remove the `*Variant` lines; add `colorPrimaryContainer` / `colorOnPrimaryContainer` (and secondary) if not already present.

### C5 — `com.google.android.material:material:<1.12.0` pinned
- **Pattern**: `com\.google\.android\.material:material:(1\.[0-9]\.|1\.10\.|1\.11\.)` in `build.gradle*`
- **Why**: pre-1.12 MDC doesn't have the full M3 Expressive surface (1.13.0+) and may lack color tokens. 1.12 is the classic-M3 baseline.
- **Fix**: bump to `1.13.0` for Expressive, or `1.12.0` as the classic-M3 floor. Never pin below 1.12 for new M3 work.

## Drift

### D1 — Missing M3 surface container tokens in the theme
- **Pattern**: theme doesn't define `colorSurfaceContainer` / `colorSurfaceContainerHigh` / `colorSurfaceContainerLow` etc.
- **Why**: M3 uses these for tonal-elevation surfaces (top app bar on scroll, nav bar, dialog). Without them, components fall back to `colorSurface` and lose the elevation-tint effect.
- **Fix**: add all five — `colorSurfaceContainerLowest`, `colorSurfaceContainerLow`, `colorSurfaceContainer`, `colorSurfaceContainerHigh`, `colorSurfaceContainerHighest` — in `themes.xml`.

### D2 — `?attr/colorAccent` usage
- **Pattern**: `?attr/colorAccent` in layouts or styles
- **Why**: `colorAccent` is M2; M3 uses `colorSecondary` for accent and `colorPrimary` for primary key color.
- **Fix**: swap to `?attr/colorSecondary` (for accent) or `?attr/colorPrimary` (for primary).

### D3 — Off-scale corner radii
- **Pattern**: `app:cornerSize="[^"]*"` or `android:radius="[^"]*"` with values not in {4, 8, 12, 16, 20, 28, 32, 48}dp
- **Why**: shape scale drift. M3 defines a scale; ad-hoc radii create visual fragmentation.
- **Fix**: use `?attr/shapeAppearanceCornerSmall` / `Medium` / `Large` etc., or add a new shape appearance in `themes.xml` if the project legitimately needs a new slot.

### D4 — Non-`?attr` color refs on interactive widgets
- **Pattern**: `android:textColor="@color/…"` on `MaterialButton`, `MaterialTextInputLayout`, etc.
- **Why**: hard-coding a color resource (vs. a `?attr/color*` role) bypasses the state-list drawables that M3 widgets use for hover/focus/press/disabled.
- **Fix**: remove the override; let the widget default apply, or set `android:textColor="?attr/colorOnPrimary"` for the role you intend.

### D5 — ALL-CAPS button labels via `android:textAllCaps="true"`
- **Pattern**: `android:textAllCaps="true"` on M3 buttons
- **Why**: M2 buttons auto-uppercased labels. M3 doesn't. Forcing all-caps is an M2 holdover.
- **Fix**: remove the attribute and use sentence-case label strings.

### D6 — M2 `textAppearance*` references
- **Pattern**: `@style/TextAppearance\.MaterialComponents` or `?attr/textAppearanceButton` (M2-style)
- **Why**: M2 text appearances have a different naming and metric set than M3.
- **Fix**: `?attr/textAppearanceHeadlineSmall` / `textAppearanceBodyLarge` / `textAppearanceLabelLarge` etc. — see `../../m3-design/references/xml.md` "Typography".

## Info / opportunities

### I1 — Dynamic color not initialized
- **Pattern**: `DynamicColors` isn't referenced in `Application.onCreate()` AND `Theme.Material3.*DynamicColors*` isn't the theme parent
- **Why**: on Android 12+, the app could pick up the user's wallpaper palette for free.
- **Fix**: add `DynamicColors.applyToActivitiesIfAvailable(this)` in `Application.onCreate()` — or change the theme parent to `Theme.Material3.DynamicColors.DayNight.*`.

### I2 — No `values-night/` directory
- **Pattern**: `res/values/colors.xml` exists but `res/values-night/colors.xml` doesn't
- **Why**: dark mode fallback relies on M3 defaults only, which may not match brand dark.
- **Fix**: create `res/values-night/colors.xml` with dark-scheme values from Material Theme Builder.

### I3 — Expressive MDC components unused on 1.13+
- **Pattern**: `com.google.android.material:material:1.13` or newer in Gradle, project has formatting toolbars / action clusters that would benefit from `MaterialButtonGroup`, and no `MaterialButtonGroup` / `MaterialSplitButton` / `FloatingToolbarLayout` / `DockedToolbarLayout` / `LoadingIndicator` usages
- **Why**: Expressive components simplify existing code and give modern press/squish interactions for free.
- **Fix**: see `../../m3-design/references/expressive.md` and the Expressive section in `xml.md`.

### I4 — `android:theme` on `<application>` not set
- **Pattern**: `AndroidManifest.xml` `<application>` tag without `android:theme` attribute
- **Why**: activities may get the system default, which is likely not your M3 theme.
- **Fix**: `android:theme="@style/Theme.App"` (or whatever the app's theme style is named).
