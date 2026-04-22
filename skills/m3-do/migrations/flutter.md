# Flutter M2 → M3 migration table

Mechanical, semantic, judgment tiers. Scope to `lib/**`; exclude `.dart_tool/`, `build/`, platform shells (`ios/`, `android/`, `macos/`, `windows/`, `linux/`, `web/`).

Flutter's M2 → M3 story is more subtle than Android's: there's no package rename. The switch is driven by `useMaterial3: true` on `ThemeData`, and the changes are behavioral defaults rather than symbol substitutions. Most work is in ThemeData / ColorScheme construction and in catching widgets whose M3 defaults changed (FAB colors, AppBar tint, Card elevation, etc.).

## Mechanical

### Flag + scheme construction

| M2 | M3 |
|---|---|
| `useMaterial3: false` | `useMaterial3: true` (default since Flutter 3.16 — remove the `false` override entirely) |
| `primarySwatch: Colors.<swatch>` | `colorScheme: ColorScheme.fromSeed(seedColor: Colors.<swatch>)` |
| `accentColor: <color>` | *(remove)* — use `colorScheme.secondary` where referenced. |
| `backgroundColor: ...` on `ThemeData` | `colorScheme.surface` — M3 merges background into the surface family. |
| `colorScheme: ColorScheme(...).copyWith(primary: ...)` with manual role construction | `ColorScheme.fromSeed(seedColor: <brand>)` and override specific roles afterwards if needed. |
| `Theme.of(context).accentColor` in widget code | `Theme.of(context).colorScheme.secondary` |
| `Theme.of(context).backgroundColor` in widget code | `Theme.of(context).colorScheme.surface` |
| `Theme.of(context).primaryColor` in widget code | `Theme.of(context).colorScheme.primary` |

### Deprecated widgets

| M2 | M3 |
|---|---|
| `BottomNavigationBar(items: [BottomNavigationBarItem(...), ...])` | `NavigationBar(destinations: [NavigationDestination(...), ...])` — API is different (children named `destinations`, items are `NavigationDestination` with `selectedIcon` + `icon`). |
| `BottomNavigationBarItem` | `NavigationDestination` |
| `TabBarTheme` `indicatorColor` only | TabBar has dedicated M3 default indicator styling; in most cases, remove per-site overrides. |

### Text theme field rename

| M2 | M3 |
|---|---|
| `textTheme: TextTheme(headline1: ...)` | `textTheme: TextTheme(displayLarge: ...)` |
| `TextTheme.headline1` | `TextTheme.displayLarge` |
| `TextTheme.headline2` | `TextTheme.displayMedium` |
| `TextTheme.headline3` | `TextTheme.displaySmall` |
| `TextTheme.headline4` | `TextTheme.headlineMedium` |
| `TextTheme.headline5` | `TextTheme.headlineSmall` |
| `TextTheme.headline6` | `TextTheme.titleLarge` |
| `TextTheme.subtitle1` | `TextTheme.titleMedium` |
| `TextTheme.subtitle2` | `TextTheme.titleSmall` |
| `TextTheme.bodyText1` | `TextTheme.bodyLarge` |
| `TextTheme.bodyText2` | `TextTheme.bodyMedium` |
| `TextTheme.caption` | `TextTheme.bodySmall` |
| `TextTheme.button` | `TextTheme.labelLarge` |
| `TextTheme.overline` | `TextTheme.labelSmall` |

(The legacy names still work but are deprecated; rename mechanically.)

## Semantic (auto-apply with `// TODO(m3-migration):` comment)

| M2 | M3 | Why it's semantic |
|---|---|---|
| `FloatingActionButton(backgroundColor: ..., foregroundColor: ...)` without the colors specified | *(remove the overrides)* | M3 default is `primaryContainer` / `onPrimaryContainer`. If colors are hard-coded, ask (see Judgment). |
| `Card(elevation: 1, ...)` | `Card(elevation: 0, ...)` or remove `elevation` entirely | M3 default card elevation is 0 with `surfaceContainerHighest` color fill. `TODO: verify visual tier is still correct`. |
| `AppBar(backgroundColor: <primary>, ...)` | `AppBar(...)` without backgroundColor | M3 defaults to `surface` with `surfaceTint` overlay on scroll. `TODO: set scrolledUnderElevation: 3 if the scroll tint isn't visible`. |
| `ElevatedButton.styleFrom(primary: ..., onPrimary: ...)` | `ElevatedButton.styleFrom(backgroundColor: ..., foregroundColor: ...)` | `primary`/`onPrimary` are deprecated params. |
| `showBottomSheet(...)` / `showModalBottomSheet(...)` without `showDragHandle: true` | Add `showDragHandle: true` | M3 bottom sheets show a drag handle by default. `TODO: verify sheet feels right`. |
| `SnackBar(content: ...)` without `behavior` | Add `behavior: SnackBarBehavior.floating` | M3 snackbar default. `TODO: check floating spacing vs existing layout`. |

## Judgment (pause and ask)

| Situation | Ask | Common answer |
|---|---|---|
| `primarySwatch: Colors.<name>` set | "Use `ColorScheme.fromSeed(seedColor: Colors.<name>)` — keep the same swatch as seed?" | Yes. Or pick a more saturated shade from the swatch (e.g., `Colors.blue.shade700`) if the user wants a different tonal origin. |
| `accentColor: <color>` with a color that differs from `primary` | "Was this a deliberate accent, or M2 default drift? In M3, if different accents are needed, `tertiary` is the accent role. Map `accentColor` → `colorScheme.tertiary` or drop?" | Depends on brand. |
| Hard-coded `Colors.<named>` in many widget files | "Run the per-site migration now (we'll show a diff per file) or queue as a separate pass?" | Usually separate pass — this is per-site judgment. |
| `FloatingActionButton` with `backgroundColor: Colors.orange` (or similar bright hex) | "M3 FAB default is `primaryContainer`. Options: (1) remove override (use default), (2) map to `colorScheme.tertiaryContainer` (creative accent), (3) keep the hex (brand lock — extract to theme)." | Usually (1) or (2). |
| `ThemeData(brightness: Brightness.dark, ...)` only (no matching `ThemeData(brightness: Brightness.light, ...)`) | "Dark-only theme detected. Usually an oversight — generate a matching light theme?" | Usually yes. |
| `MaterialApp(theme: ..., )` with no `darkTheme:` | "Add a paired dark theme (`ColorScheme.fromSeed(seedColor: brand, brightness: Brightness.dark)`)?" | Usually yes. |
| `themeMode: ThemeMode.light` or `.dark` hard-coded | "Forcing a theme mode ignores system setting. Switch to `ThemeMode.system` (user's preference) or keep forced for a specific reason?" | Usually `.system`. |
| Custom `TextTheme(...)` with hand-authored font sizes | "Do these override deliberately, or drift from M3's type scale? (M3 scale: 57/45/36/32/28/24/22/16/14/12/11 sp)" | Case-by-case. |
| `ElevatedButton` used as the primary CTA | "In M3, `FilledButton` is the primary CTA — `ElevatedButton` is medium-emphasis (used on busy backgrounds). Change to `FilledButton`?" | Usually yes for primary actions. |

## Recommended pubspec updates (don't auto-edit)

In the report:

> Add or bump in `pubspec.yaml`:
> ```yaml
> dynamic_color: ^1.8.1   # for Android 12+ wallpaper-based scheme
> ```
> Then wrap `MaterialApp` in `DynamicColorBuilder` with a seed fallback. See `../../m3-design/references/flutter.md` "Dynamic color integration".

Don't add `flutter_adaptive_scaffold` — it's officially discontinued. For adaptive layouts, recommend the hand-rolled `LayoutBuilder` + `MediaQuery` pattern instead (see `../../m3-design/references/adaptive.md` Flutter section).

## Verification after edits

1. `flutter analyze` — catches deprecated API references.
2. `flutter test` — if tests exist.
3. `flutter run` — visually verify: FAB color, AppBar scroll tint, Card elevation, BottomNavigationBar → NavigationBar behavior, snackbar floating vs fixed.

M3's default changes are visual, not compile-time — the app may compile and run but look wrong in subtle ways. Budget a manual screen-by-screen pass after migration.
