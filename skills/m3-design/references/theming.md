# M3 Theming

How to wire an M3 color scheme into your app: dynamic color, seed-based generation, Material Theme Builder export, light/dark pairing, and extended/brand tokens.

## Table of contents

- [The mental model](#the-mental-model)
- [Dynamic color (Android 12+)](#dynamic-color-android-12)
- [Seed-based schemes](#seed-based-schemes)
- [Material Theme Builder workflow](#material-theme-builder-workflow)
- [Light/dark pairing](#lightdark-pairing)
- [Extended / custom colors](#extended--custom-colors)
- [Contrast levels (M3 2024+)](#contrast-levels-m3-2024)
- [Per-component theming](#per-component-theming)
- [Migrating Material 2 → Material 3](#migrating-material-2--material-3)

---

## The mental model

An M3 theme has three moving parts:

1. **Color scheme** — concrete colors for every role (primary, onPrimary, surface, …) for **both** light and dark.
2. **Typography** — the type scale (displayLarge..labelSmall). Usually identical across light/dark.
3. **Shapes** — the shape scale (extraSmall..extraLarge). Usually identical across light/dark.

At runtime, the framework resolves `MaterialTheme.colorScheme.primary` to the light or dark scheme's `primary` depending on system setting. Your code stays scheme-agnostic.

There are three viable sources for the color scheme:

| Source | When to use |
|---|---|
| **Dynamic color** (Material You) | Android 12+ apps that want to match the user's wallpaper |
| **Seed color** generation | Brand-driven apps; you provide one brand color and M3 generates a full scheme |
| **Hand-picked scheme** (e.g., via Theme Builder export) | Brand-driven apps with specific color requirements that deviate from seed output |

In practice, most production apps combine: dynamic color *when available and user opts in*, seeded brand scheme as fallback.

---

## Dynamic color (Android 12+)

Dynamic color extracts a palette from the user's wallpaper and generates a full M3 scheme. **Android 12 (API 31) and up only**. Has no effect on iOS or older Android.

**Compose:**
```kotlin
@Composable
fun AppTheme(
    useDynamicColor: Boolean = true,
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit
) {
    val colorScheme = when {
        useDynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> {
            val ctx = LocalContext.current
            if (darkTheme) dynamicDarkColorScheme(ctx) else dynamicLightColorScheme(ctx)
        }
        darkTheme -> DarkColorScheme   // your static fallback
        else -> LightColorScheme
    }
    MaterialTheme(
        colorScheme = colorScheme,
        typography = AppTypography,
        shapes = AppShapes,
        content = content
    )
}
```

**XML (Material Components):** add `DynamicColors.applyToActivitiesIfAvailable(application)` in `Application.onCreate`, and use a `Theme.Material3.DynamicColors.DayNight` base theme. Older devices automatically fall back to your non-dynamic parent theme.

**Flutter:** use the `dynamic_color` package.
```dart
DynamicColorBuilder(
  builder: (lightDynamic, darkDynamic) {
    return MaterialApp(
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: lightDynamic ?? ColorScheme.fromSeed(seedColor: brandSeed),
      ),
      darkTheme: ThemeData(
        useMaterial3: true,
        colorScheme: darkDynamic ?? ColorScheme.fromSeed(
          seedColor: brandSeed,
          brightness: Brightness.dark,
        ),
      ),
    );
  },
)
```

### Do's and don'ts — dynamic color

**Do**
- Always provide a static fallback. Dynamic color is unavailable on older Android, iOS, and Android auto/TV variants that don't expose wallpaper tokens.
- Let the user opt out via app settings — some users dislike their UI changing with wallpaper.

**Don't**
- Don't rely on a specific dynamic-color output. You can't predict the user's wallpaper — test with several.
- Don't mix dynamic color with hard-coded brand colors side-by-side — either the user's palette wins or your brand does, pick per screen.

---

## Seed-based schemes

Given a single seed color, M3 generates all five tonal palettes and all 29+ color roles for light *and* dark.

**Compose:**
```kotlin
// Manual seed-based scheme (Material3 1.2+)
import androidx.compose.material3.dynamicLightColorScheme  // device-based
// or define static:
private val LightColorScheme = lightColorScheme(
    primary = Color(0xFF6750A4),
    onPrimary = Color(0xFFFFFFFF),
    primaryContainer = Color(0xFFEADDFF),
    onPrimaryContainer = Color(0xFF21005D),
    // ... full 29+ roles
)
```

For a true seed-based generation, use the `material-color-utilities` Kotlin/KMP library or import Theme Builder output (below).

**Flutter:**
```dart
ThemeData(
  useMaterial3: true,
  colorScheme: ColorScheme.fromSeed(
    seedColor: const Color(0xFF6750A4),
    brightness: Brightness.light,
  ),
)
```

`ColorScheme.fromSeed` is the canonical Flutter M3 theming call. It produces a balanced scheme; use `ColorScheme.fromImageProvider` if you want the seed derived from an asset.

### Do's and don'ts — seeds

**Do**
- Start with `fromSeed` using your brand primary; review the generated `secondary`/`tertiary`/`surface` tones before committing.
- If the seed output doesn't match brand exactly, override specific roles after generation (e.g., keep generated surfaces but replace `primary`/`primaryContainer` with exact brand hex).

**Don't**
- Don't hand-author all 29+ roles from scratch — you'll get contrast wrong. Start from Theme Builder or `fromSeed`.

---

## Material Theme Builder workflow

The Theme Builder (https://material-foundation.github.io/material-theme-builder/) is the fastest path from brand colors to a production-ready scheme.

### Steps

1. **Choose core colors.** Pick at minimum your primary; optionally override secondary, tertiary, neutral. The tool shows you the full light + dark palette instantly.
2. **Preview.** The tool renders dozens of components so you can see how the scheme looks on real M3 UI.
3. **Extended colors (optional).** Add custom named color roles you can't express via primary/secondary/tertiary (e.g., `success`, brand-specific `warning`).
4. **Export** for your platform:
   - **Android (Jetpack Compose)** — downloads a `.kt` file with `lightColorScheme(...)`, `darkColorScheme(...)`, plus typography and theme definitions.
   - **Android (XML Views)** — downloads `res/values/colors.xml`, `themes.xml`, `themes-night.xml`.
   - **Flutter** — downloads a Dart file with `ColorScheme` constants for light/dark.
   - **Web (CSS)** — CSS custom properties.

### Where to place the export

**Compose:** put the generated file as `ui/theme/Color.kt` (and optionally merge/rename). Wrap your root Composable with:
```kotlin
MaterialTheme(
    colorScheme = if (isSystemInDarkTheme()) darkScheme else lightScheme,
    typography = AppTypography,
    content = content
)
```

**XML:** drop the generated files into `res/values/` and `res/values-night/`. Set `android:theme="@style/Theme.YourApp"` in the manifest. Base on `Theme.Material3.DayNight.NoActionBar` (or `.DarkActionBar` / a variant).

**Flutter:** import the generated class and pass its scheme to `ThemeData`:
```dart
MaterialApp(
  theme: ThemeData(useMaterial3: true, colorScheme: MaterialTheme.lightScheme()),
  darkTheme: ThemeData(useMaterial3: true, colorScheme: MaterialTheme.darkScheme()),
)
```

### Do's and don'ts — Theme Builder

**Do**
- Re-export when brand colors change — the tool regenerates all derived roles consistently.
- Commit the generated files; don't rebuild on the fly.

**Don't**
- Don't edit individual roles in the exported file over time; re-export from the tool so your source of truth is the seed, not a drift-prone hand-maintained scheme.

---

## Light/dark pairing

Every M3 role exists in both light and dark schemes. Rules:

- **System-driven**: default to `isSystemInDarkTheme()` / `MediaQuery.platformBrightness`. Don't force a scheme.
- **User override**: allow Light / Dark / System in settings. Persist and apply at app start.
- **Contrast preservation**: the `on*` role for a given key role is computed for that scheme; don't reuse light-mode `onPrimary` in dark mode.
- **Elevation overlays** are already baked into the dark scheme's `surfaceContainer*` roles — don't add an extra dark overlay on top.
- **Images and illustrations** may need a dark-scheme variant when they have light backgrounds; use `?attr/colorSurface` as the canvas where possible.

### Do's and don'ts — dark mode

**Do**
- Test every screen in both modes before shipping — dark-mode regressions are easy to miss.
- For status-bar and nav-bar colors on Android, match them to the top/bottom surface of your app and update the icon tint (`WindowInsetsControllerCompat.isAppearanceLightStatusBars`) when the scheme switches.

**Don't**
- Don't invert a light scheme to get dark — use the M3-generated dark scheme; the tonal math differs.
- Don't use pure black (`#000`) as your dark surface — M3 dark uses a tonal near-black (typically ~#1C1B1F for `surface`). Pure black removes elevation cues.

---

## Extended / custom colors

Brand systems often need named roles M3 doesn't have out of the box — `success`, `warning`, `info`, `brand1`, `brand2`. The Theme Builder supports extended colors, which export as an additional color set you reference alongside `colorScheme`.

### Compose pattern

```kotlin
@Immutable
data class ExtendedColors(
    val success: Color,
    val onSuccess: Color,
    val successContainer: Color,
    val onSuccessContainer: Color,
    val warning: Color,
    val onWarning: Color,
    val warningContainer: Color,
    val onWarningContainer: Color,
)

val LocalExtendedColors = staticCompositionLocalOf {
    ExtendedColors(
        success = Color.Unspecified, onSuccess = Color.Unspecified,
        successContainer = Color.Unspecified, onSuccessContainer = Color.Unspecified,
        warning = Color.Unspecified, onWarning = Color.Unspecified,
        warningContainer = Color.Unspecified, onWarningContainer = Color.Unspecified,
    )
}

@Composable
fun AppTheme(darkTheme: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {
    val extended = if (darkTheme) ExtendedDark else ExtendedLight
    CompositionLocalProvider(LocalExtendedColors provides extended) {
        MaterialTheme(colorScheme = if (darkTheme) DarkScheme else LightScheme, content = content)
    }
}

// Usage: MaterialTheme.extendedColors.success
val MaterialTheme.extendedColors: ExtendedColors
    @Composable get() = LocalExtendedColors.current
```

### Flutter pattern

Use `ThemeExtension`:

```dart
@immutable
class BrandColors extends ThemeExtension<BrandColors> {
  const BrandColors({required this.success, required this.onSuccess, required this.warning, required this.onWarning});
  final Color success, onSuccess, warning, onWarning;
  @override BrandColors copyWith({...}) => BrandColors(...);
  @override BrandColors lerp(ThemeExtension<BrandColors>? other, double t) => ...;
}

ThemeData(
  useMaterial3: true,
  colorScheme: scheme,
  extensions: const [BrandColors(success: ..., onSuccess: ..., warning: ..., onWarning: ...)],
)

// usage: Theme.of(context).extension<BrandColors>()!.success
```

### XML pattern

Add attrs in `attrs.xml`, reference in theme, consume via `?attr/colorSuccess`:

```xml
<!-- attrs.xml -->
<declare-styleable name="BrandColors">
    <attr name="colorSuccess" format="color"/>
    <attr name="colorOnSuccess" format="color"/>
    <attr name="colorSuccessContainer" format="color"/>
    <attr name="colorOnSuccessContainer" format="color"/>
</declare-styleable>

<!-- themes.xml -->
<style name="Theme.App" parent="Theme.Material3.DayNight.NoActionBar">
    <item name="colorSuccess">@color/success</item>
    <item name="colorOnSuccess">@color/on_success</item>
    ...
</style>
```

### Do's and don'ts — extended colors

**Do**
- Name extended roles semantically (`success`, `warning`), not by hue (`green`, `amber`).
- Pair every extended role with its `on*` so text is always legible.

**Don't**
- Don't reuse `error` for warning. `error` means "invalid/failed"; warning is for "caution, not destructive".

---

## Contrast levels (M3 2024+)

M3 introduced **contrast level** as a scheme dimension:

- Standard (default, contrast ≈ 0.0)
- Medium (~0.5)
- High (~1.0)

Higher contrast increases `on*` / container contrast for low-vision users. Android 14+ (API 34+) exposes the user's preferred contrast via system Settings → Accessibility → Display → Contrast.

### Reading the user's preferred contrast

**Android (Compose or Views)** — `UiModeManager.contrastLevel` on API 34+:

```kotlin
import android.app.UiModeManager
import android.content.Context

fun Context.preferredContrast(): Float = when {
    Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE -> {
        (getSystemService(Context.UI_MODE_SERVICE) as UiModeManager).contrast
    }
    else -> 0f  // pre-14 devices — no system preference available; default to standard
}
```

`.contrast` returns a float in `[-1.0, 1.0]` — negative isn't used in practice; treat `>= 0.67` as High, `>= 0.33` as Medium, otherwise Standard.

**Compose** — on `material3:1.4.0+` the `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)` functions already consume the system contrast preference automatically on API 34+ devices. For *static* schemes (brand-locked or pre-Android-12 fallback), you pick the scheme yourself:

```kotlin
@Composable
fun AppTheme(darkTheme: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {
    val ctx = LocalContext.current
    val preferredContrast = remember { ctx.preferredContrast() }
    val colorScheme = when {
        useDynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> {
            if (darkTheme) dynamicDarkColorScheme(ctx) else dynamicLightColorScheme(ctx)
        }
        darkTheme && preferredContrast >= 0.67f -> DarkSchemeHighContrast   // from Theme Builder
        darkTheme && preferredContrast >= 0.33f -> DarkSchemeMediumContrast
        darkTheme                                -> DarkScheme
        preferredContrast >= 0.67f -> LightSchemeHighContrast
        preferredContrast >= 0.33f -> LightSchemeMediumContrast
        else                        -> LightScheme
    }
    MaterialTheme(colorScheme = colorScheme, ...) { content() }
}
```

**Flutter** — `MediaQuery` exposes `highContrast` as a boolean (not a 3-level spectrum). Use it for a binary standard-vs-high switch:

```dart
final highContrast = MediaQuery.of(context).highContrast;
final scheme = highContrast
    ? ColorScheme.fromSeed(seedColor: brandSeed, brightness: brightness, contrastLevel: 1.0)
    : ColorScheme.fromSeed(seedColor: brandSeed, brightness: brightness);
```

`ColorScheme.fromSeed` on Flutter has a `contrastLevel` parameter (0.0 default, 1.0 = high).

### Exporting multi-contrast schemes from Material Theme Builder

Theme Builder exports three variants when you toggle the contrast setting: `LightScheme` / `LightSchemeMediumContrast` / `LightSchemeHighContrast` (and the dark triplet). Ship all six in your `Color.kt` and pick at runtime per the code above.

### Do's

- Default to the system preference; don't force standard contrast.
- Offer a manual override in app Settings for users on pre-Android-14 devices (where the system preference doesn't exist).
- Test all three contrast levels in dark mode too — contrast preference applies across brightness.

### Don'ts

- Don't hard-code contrast. Users with vision accessibility needs rely on the system-level toggle; overriding it breaks their workflow.
- Don't assume High is "better" — it's higher contrast but can feel harsh for users who prefer the default. Respect the preference, don't nudge it.

---

## Per-component theming

M3 components expose theme overrides so you can customize appearance without breaking the whole system.

**Compose:**
- Most components accept a `colors: ButtonColors` / `TextFieldColors` / etc. parameter. Use `ButtonDefaults.buttonColors(...)`, `TextFieldDefaults.colors(...)` to override specific states.
- For shape: `shape = RoundedCornerShape(...)` or `MaterialTheme.shapes.medium`.
- For elevation: `elevation = ButtonDefaults.buttonElevation(defaultElevation = 2.dp, ...)`.

**XML:**
- Per-widget: `style="@style/Widget.App.Button"` inheriting from `Widget.Material3.Button`.
- Global: set `?attr/materialButtonStyle` in the theme to point at your custom style.
- Component theme attributes: e.g., `shapeAppearanceSmallComponent`, `shapeAppearanceMediumComponent` for shape scale.

**Flutter:**
- Theme-wide: `ThemeData(buttonTheme: ..., cardTheme: CardTheme(...), appBarTheme: AppBarTheme(...))`.
- Per-widget: pass `style:` (for buttons) or direct params.
- Token overrides are centralized in `ThemeData` subthemes — prefer those over per-site overrides.

### Do's and don'ts — overrides

**Do**
- Override at the theme level (one place) so all instances match.
- Override only what differs from defaults; inherit the rest.

**Don't**
- Don't override per-instance on dozens of call sites — you'll drift.
- Don't copy an entire default style just to change one property — use theme-based overrides.

---

## Migrating Material 2 → Material 3

Mechanical changes when migrating an Android app:

### Compose

| M2 | M3 |
|---|---|
| `androidx.compose.material.*` | `androidx.compose.material3.*` |
| `MaterialTheme` (material) | `MaterialTheme` (material3) |
| `Colors` | `ColorScheme` |
| `primaryVariant` | use `primaryContainer` for emphasis or remove |
| `background` / `onBackground` | `surface` / `onSurface` (background is deprecated in M3 guidance) |
| `TopAppBar` (material) | `TopAppBar` / `CenterAlignedTopAppBar` / `MediumTopAppBar` / `LargeTopAppBar` (material3) |
| `BottomNavigation` | `NavigationBar` |
| `BottomDrawer` | `ModalBottomSheet` |
| `Scaffold` topBar takes M3 app bar | same, but colors/behavior change |

### XML

| M2 base theme | M3 base theme |
|---|---|
| `Theme.MaterialComponents.DayNight.*` | `Theme.Material3.DayNight.*` |
| `colorPrimaryVariant` | drop or use `colorPrimaryContainer` |
| Styles: `Widget.MaterialComponents.*` | `Widget.Material3.*` |

### Flutter

- Set `useMaterial3: true` (default since Flutter 3.16). Remove conditional M2 paths.
- Replace `primarySwatch` with `colorScheme: ColorScheme.fromSeed(...)`.
- Replace `accentColor` (deprecated) with `colorScheme.secondary`.
- Review components that changed defaults significantly: buttons (new style/shape), `AppBar` (elevation, center title behavior), `Card` (elevation default changed), `FloatingActionButton` (shape default changed).

### Visual review pass after migration

- Corner radii (M3 is rounder).
- Elevations (tonal overlays visible).
- Button heights and padding (M3 buttons are slightly taller).
- Icon fills on selected nav destinations.
- Top app bar color (M3 defaults differ, especially on scroll).
- Text sizes (M3 scale is very close but not identical to M2).
