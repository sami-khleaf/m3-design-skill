# Compose M3 drift checklist

Each entry is a pattern to grep for, a severity, the rule it tests, and the fix. Scope to `src/main/kotlin/**` and `src/main/java/**`; exclude generated code, `build/`, `.kotlin/`.

## Critical

### C1 — M2 imports in an M3 project
- **Pattern**: `import androidx\.compose\.material\.[A-Z]` (the `material` package, not `material3`)
- **Why**: mixing M2 and M3 components in one UI. M2 `Button`, `TopAppBar`, `Scaffold` don't participate in the M3 color scheme, break dynamic color, and produce subtle visual drift that's hard to debug.
- **Fix**: replace `import androidx.compose.material.X` with `import androidx.compose.material3.X`. If the symbol doesn't exist in `material3`, swap to the M3 equivalent (`BottomNavigation` → `NavigationBar`, `BottomDrawer` → `ModalBottomSheet`).
- **Exception**: `androidx.compose.material.icons.*` is fine — icon assets are shared. Don't flag those.

### C2 — Hard-coded `Color(0x…)` in component code
- **Pattern**: `Color\(0x[0-9A-Fa-f]{8}\)` outside the `ui/theme/` directory (or wherever the scheme is defined)
- **Why**: hex in component code bypasses the color scheme. Dynamic color, dark mode, and brand re-theming all fail silently on those sites.
- **Fix**: swap for a color-role token, e.g., `MaterialTheme.colorScheme.primary`. If the user genuinely needs a non-role color, put it in the theme file as an extended token (see `../../m3-design/references/theming.md` "Extended / custom colors").
- **Don't flag**: hex inside `ui/theme/Color.kt` — that's where scheme values live.

### C3 — M2 `Colors` type used as the theme scheme
- **Pattern**: `lightColors\(` or `darkColors\(` or `Colors\(`
- **Why**: M2 `Colors`; M3 uses `ColorScheme` via `lightColorScheme(...)` / `darkColorScheme(...)`.
- **Fix**: swap to `lightColorScheme(...)` / `darkColorScheme(...)` and translate roles (`primaryVariant` → drop or use `primaryContainer`, `background` → use `surface`).

### C4 — M2 `Typography(` constructor
- **Pattern**: `import androidx\.compose\.material\.Typography` or use of the M2 typography shape (different parameter names)
- **Why**: M2 typography has different keys (`h1`–`h6`, `button`, `caption`). M3 uses `displayLarge`–`labelSmall`.
- **Fix**: rebuild as M3 `Typography(displayLarge = …, bodyLarge = …, …)`.

### C5 — Missing `MaterialTheme` wrap
- **Pattern**: `setContent\s*\{` immediately followed by a composable other than a `*Theme`, or `@Composable` entry points that don't wrap their content
- **Why**: M3 components inside a Compose tree without `MaterialTheme` fall back to defaults that don't reflect the user's scheme.
- **Fix**: wrap the root in `AppTheme { … }` (or whatever the project's theme composable is called).
- **Caution**: this grep is noisy in large apps (nested previews, tests). Spot-check before flagging.

## Drift

### D1 — Per-instance `colors =` overrides of defaults
- **Pattern**: `colors = ButtonDefaults\.(buttonColors|outlinedButtonColors|textButtonColors)\(\s*containerColor = MaterialTheme\.colorScheme\.primary`
- **Why**: writing the default value explicitly ("defensive theming") creates drift when the default changes across material3 versions. It also prevents dynamic color from swapping the scheme.
- **Fix**: delete the `colors =` parameter — the component already resolves to that role automatically.

### D2 — Hand-authored `sp` values outside the type scale
- **Pattern**: `fontSize = \d+\.sp` where the value isn't in the M3 scale (57, 45, 36, 32, 28, 24, 22, 16, 14, 12, 11)
- **Why**: one-off sizes drift from the type scale and accumulate silently into a fragmented typography system.
- **Fix**: use `MaterialTheme.typography.<role>` — e.g., `titleLarge`, `bodyMedium`, `labelSmall`.
- **Exception**: generated text in canvas/game contexts; inline spans with a specific intent. Use judgment.

### D3 — Hand-authored corner radii outside the shape scale
- **Pattern**: `RoundedCornerShape\((?!(4|8|12|16|20|28|32|48)\.?)` — radius not in (4, 8, 12, 16, 20, 28, 32, 48 dp)
- **Why**: one-off radii drift from the shape scale. The M3 scale has eight slots; anything else is usually accidental.
- **Fix**: `MaterialTheme.shapes.small` / `.medium` / `.large` / `.extraLarge`, or add a new shape token in `Shape.kt` if the project legitimately needs it.

### D4 — `Color.White` / `Color.Black` / `Color.Gray` as foreground/background
- **Pattern**: `Color\.(White|Black|Gray|Red|Green|Blue)` in UI code (not in `Color.kt`)
- **Why**: same as C2 but with named colors. Common drift source when developers "just need white text".
- **Fix**: use the appropriate `on*` role (`onPrimary`, `onSurface`, etc.) — they're already black/white as needed and adapt to dark mode.

### D5 — `MaterialTheme.colorScheme.background` usage
- **Pattern**: `MaterialTheme\.colorScheme\.background`
- **Why**: `background` / `onBackground` are deprecated-in-guidance in M3; `surface` / `onSurface` are the modern equivalents and `surfaceContainer*` gives finer-grained elevation tints.
- **Fix**: swap to `surface` / `onSurface`, or to a `surfaceContainer*` if elevation tint matters.

### D6 — M2-style `Scaffold` + M2 `TopAppBar`
- **Pattern**: `androidx\.compose\.material\.Scaffold` or `androidx\.compose\.material\.TopAppBar`
- **Why**: see C1 — mixing M2 `Scaffold` with M3 content produces hybrid styling that drifts in subtle ways.
- **Fix**: `androidx.compose.material3.Scaffold`, `androidx.compose.material3.TopAppBar` / `CenterAlignedTopAppBar` / `MediumTopAppBar` / `LargeTopAppBar`.

### D7 — Missing `contentDescription` on icon-only controls
- **Pattern**: `IconButton\([^)]*\)\s*\{\s*Icon\([^,]*,\s*contentDescription\s*=\s*null` (or any `Icon(...)` inside a tappable without a content description)
- **Why**: a11y regression. Every interactive icon needs a description.
- **Fix**: supply a meaningful `contentDescription`; use `null` only when the icon is purely decorative (next to a text label).

### D8 — ALL-CAPS button labels
- **Pattern**: `Text\s*\(\s*"[A-Z\s]{3,}"` inside `Button` / `TextButton` / `OutlinedButton` blocks
- **Why**: M2 buttons auto-uppercased labels; M3 doesn't, and ALL-CAPS reads as M2 drift.
- **Fix**: use sentence case ("Save", "Cancel") — M3 default.

## Info / opportunities

### I1 — Dynamic color not enabled
- **Pattern**: `AppTheme` / `MaterialTheme` wrapping without any reference to `dynamicLightColorScheme` / `dynamicDarkColorScheme` in the theme file
- **Why**: on Android 12+, users expect wallpaper-based tinting; leaving it off means the app ignores Material You on supported devices.
- **Fix**: wire up `dynamicLightColorScheme` / `dynamicDarkColorScheme` with a static fallback (see `../../m3-design/references/theming.md` "Dynamic color (Android 12+)").

### I2 — No `material3-adaptive` dependency despite tablet-class targets
- **Pattern**: `build.gradle` doesn't include `androidx.compose.material3.adaptive:*` but the app supports tablet / foldable form factors (check `AndroidManifest.xml` for `<layout>` features or multiple launcher activities)
- **Why**: adaptive navigation and canonical layouts aren't free — they need the library.
- **Fix**: add `androidx.compose.material3.adaptive:adaptive-navigation:1.2.0` and consider `NavigationSuiteScaffold` (see `../../m3-design/references/adaptive.md`).

### I3 — Classic M3 app on `material3:1.4.0` — Expressive opportunities
- **Pattern**: `material3:1.4.0` pinned, no uses of `@OptIn(ExperimentalMaterial3ExpressiveApi::class)`, project has things that would benefit from Expressive (text editor = button group; "Save/Save As" = split button; content-creation screen = FAB menu)
- **Why**: M3 Expressive adds components that would simplify existing code.
- **Fix**: flag specific call sites that would be cleaner as Expressive components (see `../../m3-design/references/expressive.md`).

### I4 — Missing dark scheme
- **Pattern**: theme file has `lightColorScheme(...)` but no `darkColorScheme(...)` definition
- **Why**: dark mode is expected; a light-only theme shows unstyled fallbacks in dark mode.
- **Fix**: generate a paired dark scheme (Theme Builder exports both).
