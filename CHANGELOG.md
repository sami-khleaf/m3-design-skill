# Changelog

All notable changes to the `m3-mobile-design` plugin are documented here. Versions follow semver (`MAJOR.MINOR.PATCH`).

## [1.0.0] — 2026-04-22

First public release. A Claude Code plugin bundling two skills for the full Material 3 (M3) mobile-UI lifecycle across Android (Jetpack Compose and Views/XML) and Flutter.

### Skills

- **`m3-design`** — read-only knowledge reference. Answers M3 questions (foundations, theming, components, Expressive, adaptive layouts). Progressive disclosure via 10 reference files. `allowed-tools: Read, Grep, Glob, WebFetch, WebSearch`.
- **`m3-do`** — action orchestrator. Five internal workflows (setup / review / implement / refactor / migrate) routed from the user's verb. Dry-run plan first for every write. `allowed-tools: Read, Write, Edit, Grep, Glob`. Review workflow is policy-only read-only — tool grant includes writes for the other four workflows, but `workflows/review.md` instructs the skill not to use them during an audit.

### Coverage

- **Foundations** — color roles + tonal palettes, M3 type scale, shape scale (including M3 Expressive `*Increased` / `extraExtraLarge`), elevation + surface tints, state layers, motion tokens, window size classes, accessibility, Material Symbols variable-font setup, haptics (Android 14+ tiering), skeletons, empty states, RTL, localization.
- **Theming** — dynamic color on Android 12+, seed-based color schemes, Material Theme Builder workflow, light/dark pairing, extended / brand color tokens via `ThemeExtension` / `CompositionLocal` / XML attrs, contrast levels (Android 14+ `UiModeManager.contrast`), per-component theme overrides, M2 → M3 migration notes.
- **Components** — full classic M3 catalog with when-to-use, anatomy, do's, don'ts, accessibility, variants: buttons, icon buttons, FAB, extended FAB, segmented buttons; cards, dialogs, bottom sheets, lists, dividers; top app bar (4 sizes), bottom app bar, navigation bar/rail/drawer, tabs, search; chips (all 4 variants), checkboxes, radios, switches, menus, date/time pickers; text fields; snackbars, tooltips, progress indicators, badges, sliders, pull-to-refresh, swipe-to-dismiss.
- **M3 Expressive (2025+)** — `MotionScheme` (standard vs expressive; spatial vs effects tokens), `MaterialShapes` polygonal library with morphing, and components: button group, split button, FAB menu, expressive loading indicator, floating / docked toolbar, carousels (3 variants), wide navigation rail, app bar with search, secure text fields, text auto-size. Honest platform availability matrix — Compose first-class, MDC 1.13+, Flutter community-only.
- **Adaptive layouts** — three canonical M3 patterns (list-detail, supporting pane, feed); window size classes; foldable posture, hinge awareness; adaptive navigation (bar → rail → drawer); first-party APIs where they exist (Compose `ListDetailPaneScaffold`, `SupportingPaneScaffold`, `NavigationSuiteScaffold` with drag-to-resize + predictive back; XML `SlidingPaneLayout` + `FoldingFeature`; Flutter manual `LayoutBuilder` + `MediaQuery` patterns since `flutter_adaptive_scaffold` is officially discontinued).
- **Platform recipes** on all three platforms — Compose (split into `compose.md` core + `compose-expressive.md` + `compose-adaptive.md`), Android Views/XML (`com.google.android.material`), Flutter (`useMaterial3`, `dynamic_color`). Every code path uses theme tokens, never hard-coded hex.

### Verified (as of 2026-04-21)

Every version pin, API name, and design-token value was verified against live documentation:

- `androidx.compose.material3:material3:1.4.0` stable / `1.5.0-alpha17` alpha
- `androidx.compose.material3.adaptive:*:1.2.0` stable / `1.3.0-alpha10` alpha
- `com.google.android.material:material:1.13.0` stable (Expressive)
- Flutter `dynamic_color: ^1.8.1`
- `flutter_adaptive_scaffold` — officially discontinued (flagged in the skill)
- Design tokens cross-checked against Compose `MotionTokens.kt` / `StateTokens.kt` / `ElevationTokens.kt` / `ShapeTokens.kt` in the AndroidX source tree

### Safety model

- **Dry-run plan first** for every write workflow. The plan always precedes the edit; silent bulk rewrites are the failure mode this design prevents.
- **Never silently edit** `build.gradle*`, `pubspec.yaml`, `AndroidManifest.xml`, `nav_graph.xml`, `Podfile`. Flag required changes with `[!]`; let the user apply.
- **Never overwrite existing files without asking.** The setup workflow reads target paths first and offers concrete options (rename-and-replace / surgical merge / sibling dir / abort) if a theme already exists.
- **Never hard-code values in generated code.** Every color / font size / shape / spacing reads from a theme token. Verified by the `m3-do` implement workflow's end-to-end test.
- **Never invent version pins.** If a library version is needed, leave a `<current>` placeholder and flag it, or look it up live via `WebFetch`.
- **Honest about gaps.** When M3 doesn't ship a component (e.g., browsable multi-view calendar), options are surfaced rather than silently invented.

### Discoverability

The plugin passed two stress-test batteries before release:

- **29-prompt mixed-tier battery** — vibes, Compose vocab, token-fluent experts, sneaky edges. 28/29 correctly routed after trigger-surface hardening.
- **100-prompt battery** — platform-implicit, vibes without platform noun, informal component language, all 5 workflows, sophisticated token-fluent usage, Expressive-specific, adaptive-specific, sneaky edges (WebView-on-Android, Google-app mimicry), negative controls (React/MUI, Vue/Vuetify, SwiftUI, React Native, Flutter desktop, macOS). 98/100 correctly routed; 7/7 negative controls correctly declined.

Trigger discipline uses distinct verb surfaces (ask → `m3-design`, do → `m3-do`) and platform-negative scope (web frameworks, iOS-native, desktop explicitly excluded), with `WebView`/legacy-View theming explicitly called out as in-scope (Android, not web).

### Infrastructure

- **`evals/evals.json`** — 20 regression prompts covering classification + negative controls. Plugin-root scope (covers both skills).
- **`scripts/validate_frontmatter.py`** — pre-commit / CI validator. Checks: (1) combined `description + when_to_use` under the 1,536-char skill-listing cap, (2) required + recommended frontmatter fields present, (3) every `../path.md` cross-reference resolves on disk, (4) `plugin.json` keywords have no duplicates. Exits 0 on pass.
- **`skills/_shared/output-format.md`** — shared visual language across skills. Status line, severity markers (`[CRITICAL]` / `[DRIFT]` / `[INFO]` / `[OK]`), file-op markers (`[NEW]` / `[MODIFIED]` / `[SKIPPED]`), checklists (`[ ]` / `[x]`), warnings (`[!]`), finding blocks with indented `What:` / `Fix:` lines, `---` phase separators. No emojis — text-only markers for terminal / diff / accessibility friendliness.
- **End-to-end workflow validation** — three workflows (setup, implement, refactor) produced format-compliant Plan + Apply + Report output under realistic prompts. 27/27 format requirements met across the three runs; the refactor workflow demonstrably refuses to mechanically map values with matching magnitudes but wrong semantics (e.g., `fontSize = 28.sp` vs `headlineMedium`), offering options instead.

### Format

- Plugin manifest: `.claude-plugin/plugin.json` with `name`, `version`, `description`, `author`, 24 unique `keywords`, `license`, `homepage`.
- Skill frontmatter per the current Claude Code spec: `name`, `description`, `when_to_use`, `allowed-tools`, `license`. Combined `description + when_to_use` stays under the 1,536-character skill-listing cap with comfortable headroom (m3-design 62 chars, m3-do 104 chars).
- Directory layout matches the canonical plugin shape: `.claude-plugin/plugin.json` + `skills/<skill-name>/SKILL.md`, with plugin-level `evals/` and `scripts/` directories.
