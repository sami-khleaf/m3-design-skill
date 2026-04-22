# Flutter M3 drift checklist

Each entry is a pattern to grep for, a severity, the rule it tests, and the fix. Scope to `lib/**`; exclude `.dart_tool/`, `build/`, `ios/`, `android/` (platform shells).

## Critical

### C1 — `useMaterial3: false`
- **Pattern**: `useMaterial3:\s*false`
- **Why**: explicitly opts out of M3. Components render with M2 metrics, colors, and shapes; the whole M3 machinery (`ColorScheme.fromSeed`, role tokens, dynamic color) no-ops.
- **Fix**: remove the `false` override (or change to `true`). `useMaterial3: true` is default since Flutter 3.16 — the explicit `true` self-documents intent.

### C2 — `primarySwatch:` on `ThemeData`
- **Pattern**: `primarySwatch:`
- **Why**: `primarySwatch` is M2. It doesn't produce a full M3 color scheme; many M3 role tokens end up derived badly from a swatch.
- **Fix**: `colorScheme: ColorScheme.fromSeed(seedColor: <brand>)`. If the project also sets `primarySwatch: Colors.blue` as a fallback for older code, remove the swatch now that `fromSeed` produces the scheme.

### C3 — `accentColor:` on `ThemeData`
- **Pattern**: `accentColor:`
- **Why**: deprecated M2 property. Replaced by `colorScheme.secondary` in M3.
- **Fix**: remove the line. If the user's code references `Theme.of(context).accentColor`, swap to `Theme.of(context).colorScheme.secondary`.

### C4 — Hard-coded `Colors.<name>` in widget code
- **Pattern**: `Colors\.(blue|red|green|orange|yellow|purple|pink|teal|amber|indigo|cyan|lime|brown|grey|black|white)` in `lib/**` (excluding the theme file)
- **Why**: hard-coded colors bypass the color scheme. Dynamic color (Android 12+ via `dynamic_color` package) and dark mode both fail silently on these call sites.
- **Fix**: replace with `Theme.of(context).colorScheme.<role>`, e.g., `primaryContainer`, `surface`, `onSurfaceVariant`. If the semantic is "accent", `tertiaryContainer` is the M3 idiom.
- **Don't flag**: `Colors.transparent` (valid and not theme-able); `Colors.<name>` inside `lib/theme/*.dart` (the scheme file is where brand values live).

### C5 — Hard-coded `Color(0x…)` in widget code
- **Pattern**: `Color\(0x[0-9A-Fa-f]{8}\)` outside `lib/theme/`
- **Why**: same as C4 with hex.
- **Fix**: same as C4 — swap for a role.

### C6 — M2-style `Theme(data: ThemeData(...), child: …)` wrapping
- **Pattern**: widgets that wrap a child in `Theme(data: ThemeData(...))` with ad-hoc theme data rather than extending the app theme
- **Why**: creates a nested theme that doesn't participate in the app's color scheme; dynamic color + dark mode break for descendants.
- **Fix**: use `Theme(data: Theme.of(context).copyWith(...), child: …)` if you must; prefer `ThemeExtension` for custom tokens instead of nested themes.

## Drift

### D1 — `FloatingActionButton(backgroundColor: …)` override
- **Pattern**: `FloatingActionButton\([^)]*backgroundColor:`
- **Why**: M3 FAB defaults to `primaryContainer` / `onPrimaryContainer` — a sensible brand-aware choice. Per-site overrides usually drift from that.
- **Fix**: remove the `backgroundColor` override. If a different role is needed (e.g., `tertiaryContainer` for a creative/accent FAB), set it once in `ThemeData.floatingActionButtonTheme`, not at every call site.

### D2 — `AppBar(backgroundColor: …)` override with a saturated color
- **Pattern**: `AppBar\([^)]*backgroundColor:\s*(Theme\.of\(context\)\.colorScheme\.primary|Colors\.[^,)]+|Color\(0x[0-9A-Fa-f]{8}\))`
- **Why**: M3 top app bars sit on `surface` / `surfaceContainer`; using a saturated primary color is M2 drift. On scroll, M3 tints the bar to `surfaceContainer` — overriding prevents that.
- **Fix**: remove the override; let it default. For a branded bar, set once in `ThemeData.appBarTheme` and use `scrolledUnderElevation: 3` + `surfaceTintColor: scheme.surfaceTint`.

### D3 — Hand-authored `fontSize` off the M3 type scale
- **Pattern**: `fontSize:\s*\d+` where value isn't in {57, 45, 36, 32, 28, 24, 22, 16, 14, 12, 11}
- **Why**: off-scale type drifts from M3's 15-style system.
- **Fix**: `Theme.of(context).textTheme.titleLarge` (or the role that matches), or add to `textTheme` in `ThemeData` if a custom size is truly needed.

### D4 — `elevation: <number>` override on M3 surfaces
- **Pattern**: `elevation:\s*\d+(\.\d+)?` on `Card`, `AppBar`, `BottomAppBar`, `Dialog`, `Drawer`
- **Why**: M3 uses tonal elevation via `surfaceContainer*` roles + surface tint; raw elevation numbers drift from that system.
- **Fix**: remove the `elevation:` override; use `scrolledUnderElevation` on AppBar; set card/dialog surface color to the appropriate `surfaceContainer*` role.
- **Exception**: `elevation: 0` to explicitly flatten a surface — keep.

### D5 — `ThemeMode.light` or `.dark` forced
- **Pattern**: `themeMode:\s*ThemeMode\.(light|dark)` (not `ThemeMode.system`)
- **Why**: forcing a mode ignores the user's system preference. OK if the app has its own in-app toggle *and* respects system by default.
- **Fix**: default to `ThemeMode.system`; expose an in-app override if needed.

### D6 — Missing `showDragHandle` on `showModalBottomSheet`
- **Pattern**: `showModalBottomSheet\(` where the call doesn't include `showDragHandle: true`
- **Why**: M3 modal bottom sheets should show a drag handle — a signature M3 affordance.
- **Fix**: add `showDragHandle: true`.

### D7 — `SnackBarBehavior.fixed` for positive feedback
- **Pattern**: `SnackBarBehavior\.fixed` or no `behavior:` parameter on `SnackBar`
- **Why**: M3 prefers `SnackBarBehavior.floating` — it's the modern default and respects bottom padding (FAB, keyboard).
- **Fix**: set `behavior: SnackBarBehavior.floating` on the `SnackBar`, or centralize in `ThemeData.snackBarTheme`.

## Info / opportunities

### I1 — `dynamic_color` package not installed
- **Pattern**: `pubspec.yaml` has no `dynamic_color:` dependency AND the target includes Android
- **Why**: on Android 12+, users expect wallpaper-based tinting; leaving it off means the app ignores Material You.
- **Fix**: add `dynamic_color: ^1.8.1` and wrap `MaterialApp` in `DynamicColorBuilder` (see `../../m3-design/references/flutter.md` "Dynamic color integration").

### I2 — No dark theme variant
- **Pattern**: `MaterialApp(theme: …)` with no `darkTheme:` set
- **Why**: dark mode will fall back to Flutter defaults, not your brand scheme.
- **Fix**: add `darkTheme: ThemeData(useMaterial3: true, colorScheme: ColorScheme.fromSeed(seedColor: brand, brightness: Brightness.dark))`.

### I3 — Adaptive layout with no width-based branching
- **Pattern**: app targets tablet/desktop form factors (check `android/app/src/main/AndroidManifest.xml` or project targets `macos`, `windows`, `linux`) but no `LayoutBuilder` / `MediaQuery.sizeOf(...).width` branching in `lib/**`
- **Why**: the same layout running on a 360 dp phone and a 1400 dp tablet isn't adaptive.
- **Fix**: see `../../m3-design/references/adaptive.md` — Flutter section, `LayoutBuilder` + `MediaQuery` patterns (flutter_adaptive_scaffold is discontinued, roll your own).

### I4 — `BottomNavigationBar` used instead of `NavigationBar`
- **Pattern**: `BottomNavigationBar\(`
- **Why**: `BottomNavigationBar` is the legacy M2 widget. `NavigationBar` is the M3 replacement (different defaults, different API for destinations).
- **Fix**: swap for `NavigationBar` with `NavigationDestination` items; see `../../m3-design/references/flutter.md` "Navigation bar".
