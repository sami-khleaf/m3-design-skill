# Workflow: setup (theme scaffolding)

Scaffold a complete M3 theme in a new or existing Android (Compose or Views/XML) or Flutter project. Generates theme files from a brand seed color — color scheme (light + dark), typography scale, shape scale, theme entry point — using M3 role tokens and wiring dynamic color on Android 12+.

For design rationale (why these color roles, what tokens mean, how dynamic color works), cross-reference `../../m3-design/references/theming.md` and `../../m3-design/references/foundations.md`.

## Before writing any files

Confirm these inputs with the user (ask concisely if missing):

1. **Target platform**: Jetpack Compose, Android Views/XML, or Flutter.
2. **Brand seed color**: a hex (e.g., `#6750A4`). If they don't have one, point them at `https://material-foundation.github.io/material-theme-builder/` to pick one.
3. **Dynamic color opt-in** (Android only): pick up the user's wallpaper palette on Android 12+? Default **yes** unless they want a locked brand scheme.
4. **Project layout**: glob for an existing theme directory (`ui/theme/`, `res/values/`, `lib/theme/`). If there's an existing `Theme.kt` / `themes.xml` / `theme.dart`, STOP and confirm before overwriting.

Ask once if something's missing, then proceed.

## Platform-specific flows

Read the matching template set and copy-and-substitute into the user's project. All templates use `{{SEED_HEX}}` (raw hex, no `#` prefix) and `{{SEED_INT}}` (`0xFF` + hex) as placeholders.

### Jetpack Compose

Templates: `../templates/compose/` — `Color.kt`, `Type.kt`, `Shape.kt`, `Theme.kt`.

1. Pick the target package (default `com.<app>.ui.theme`).
2. Write the four files into `<package_path>/ui/theme/`.
3. Substitute `{{SEED_HEX}}` (raw hex) and `{{SEED_INT}}` (`0xFF`-prefixed Kotlin literal).
4. If dynamic color is off, remove the `dynamicLightColorScheme` / `dynamicDarkColorScheme` branches from `Theme.kt`.
5. Verify `androidx.compose.material3:material3:1.4.0` (or newer) in `build.gradle.kts`. **Flag** if missing — don't silently edit Gradle.
6. Tell the user to wrap their root composable in `AppTheme { }`.

### Android Views / XML

Templates: `../templates/xml/` — `colors.xml`, `colors-night.xml`, `themes.xml`, `themes-night.xml`.

1. Write `colors.xml` + `themes.xml` to `res/values/`; `colors-night.xml` as `res/values-night/colors.xml`, `themes-night.xml` as `res/values-night/themes.xml`.
2. Substitute `{{SEED_HEX}}` (raw hex).
3. If dynamic color is on, tell the user to add `DynamicColors.applyToActivitiesIfAvailable(this)` in `Application.onCreate()` — verify `com.google.android.material:material:1.13.0` (or newer). Don't add silently.
4. Update `AndroidManifest.xml` `android:theme` on `<application>` to `@style/Theme.App`. Flag if the manifest already has a theme that would need swapping.

### Flutter

Template: `../templates/flutter/app_theme.dart`.

1. Write `lib/theme/app_theme.dart`.
2. Substitute `{{SEED_HEX}}` as `0xFF` + hex.
3. Add `dynamic_color: ^1.8.1` to `pubspec.yaml` — show the diff, let the user apply.
4. Tell the user to wrap `App()` → `MaterialApp` with the generated `buildTheme(...)` function.
5. `useMaterial3: true` is default on Flutter ≥ 3.16; the template sets it explicitly for clarity.

## Color-scheme generation rule — IMPORTANT

**Never invent hex values for the 29+ M3 color roles.** This is the workflow's single worst failure mode. Use one of these three paths in priority order:

### A — Platform runtime seeding (preferred)

- **Flutter**: `ColorScheme.fromSeed(seedColor: brandSeed, brightness: ...)` — already wired. Ship only the seed; scheme is computed at runtime.
- **Compose on Android 12+**: `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)` — already wired in `Theme.kt`. Pre-Android-12 falls back to the static schemes.

### B — Paste a Material Theme Builder export

For the Compose pre-Android-12 fallback, or any XML project (no `fromSeed` at runtime), the templates ship M3 reference-palette defaults for roles other than `primary`/`inversePrimary`. These defaults will LOOK reasonable but WON'T match brand.

Honest workflow: tell the user to open https://material-foundation.github.io/material-theme-builder/ with the seed, export Compose / Android Views values, and paste over the defaults. The template file has a comment at the top reminding them.

### C — Seed only, accept M3 defaults for derived roles

If the user says "just set up and I'll tune later", that's fine — the templates work as-is with seed-only primary. Be explicit in the warnings that ONLY `primary` / `inversePrimary` reflect their brand in the static fallback. Dynamic color on Android 12+ will be correct regardless.

**Never do**: silently generate 28 hex values that look plausibly seed-derived. If you can't derive properly (A) or get a paste (B), use defaults (C) and tell the user.

## Output — plan / apply / report

Follow the shared format spec (`../../_shared/output-format.md`). Three phases separated by `---`.

### Plan (only if the user gave all inputs; otherwise ask first)

```
Scaffold plan: <N new files> | Platform: <Compose|XML|Flutter> | Seed: #<hex> | Dynamic color: <on|off>

## Files to write
  [NEW] <absolute path>
  ...

## Decisions (if any)
  <situation> — options: (A) / (B) / (C)

## Warnings
  [!] <title>
      <one-sentence context>

## Pre-flight
  [ ] Verify no existing theme files at target paths (else [SKIPPED] with reason)
  [ ] Gradle / pubspec has material3 / dynamic_color pinned correctly
  [ ] Ready to proceed? (Y / N)
```

---

### Apply

Use `Write` for each new file. Each write logged as `[NEW] <path>`. Skip existing files with `[SKIPPED]` + reason (don't overwrite without user approval).

---

### Report

```
Scaffolded: <N files> | Platform: <...> | Seed: #<hex> | Dynamic color: <on|off>

## Files written
  [NEW] <path>
  ...

## Next steps
  [ ] Wrap root composable in `AppTheme { }` / apply manifest theme / wire MaterialApp
  [ ] Verify `<library>:<version>` in <build file>
  [ ] Build + run; confirm buttons render in the seed color

## Warnings (if any)
  [!] Dark scheme uses M3 reference defaults, not seed-derived. Paste a Theme Builder export over DarkScheme for brand-accurate dark mode.
```

Target ≤ 30 lines of prose + the generated file contents.

## Non-negotiables

- Never overwrite existing theme files without asking.
- Never silently edit `build.gradle.kts` / `pubspec.yaml` / `AndroidManifest.xml`.
- Never hard-code hex outside the theme's scheme definition.
- Always generate both light and dark schemes.
- Always declare `useMaterial3: true` in Flutter even though it's default.
- Never use `primarySwatch` / `accentColor` (Flutter M2) or `Theme.MaterialComponents.*` (XML M2).
