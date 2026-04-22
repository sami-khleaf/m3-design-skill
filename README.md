<p align="center">
  <img src="assets/cover.png" alt="M3 Design Skill — Agentic UI/UX Design with M3 Method: Mindset, Method, Mastery" width="100%">
</p>

<h1 align="center">m3-mobile-design</h1>

<p align="center">
  <strong>A Claude Code plugin for the full Material 3 mobile-UI lifecycle.</strong><br>
  Design reference + action orchestrator for Jetpack Compose, Android Views/XML, and Flutter.
</p>

<p align="center">
  <a href="https://github.com/sami-khleaf/m3-design-skill/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
  <a href="https://github.com/sami-khleaf/m3-design-skill/blob/main/.claude-plugin/plugin.json"><img alt="Version" src="https://img.shields.io/badge/version-1.0.0-green.svg"></a>
  <img alt="Skills" src="https://img.shields.io/badge/skills-2-7c3aed.svg">
  <img alt="Workflows" src="https://img.shields.io/badge/workflows-5-7c3aed.svg">
  <img alt="Platforms" src="https://img.shields.io/badge/platforms-Compose%20%7C%20Views%2FXML%20%7C%20Flutter-orange.svg">
  <a href="https://m3.material.io/"><img alt="Material 3" src="https://img.shields.io/badge/spec-Material%203-4285F4.svg"></a>
</p>

<p align="center">
  <a href="#the-two-skills">Skills</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#example-prompts">Examples</a> ·
  <a href="#troubleshooting">Troubleshooting</a> ·
  <a href="#verification">Verification</a>
</p>

---

> Two Claude Code skills powering the full Material 3 mobile-UI lifecycle across Android (Jetpack Compose + Views/XML) and Flutter. Designed around the Claude Code convention of *one skill per distinct capability* (read-only knowledge vs. write actions), with progressive disclosure inside each skill. Content is verified against live Google / Compose / MDC / Flutter documentation.

## Table of contents

- [The two skills](#the-two-skills)
- [Quick start](#quick-start)
- [What's covered](#whats-covered)
- [Example prompts](#example-prompts)
- [Troubleshooting](#troubleshooting)
- [Repository layout](#repository-layout)
- [Frontmatter & discoverability](#frontmatter--discoverability)
- [Verification](#verification)
- [Contributing](#contributing)
- [License](#license)

---

## The two skills

| Skill | Kind | Triggers on | What it does |
|---|---|---|---|
| **`m3-design`** | Knowledge (read-only) | "what / how / which / explain / tell me about" — M3 **questions** | Answers questions about M3 foundations, theming, components (classic + Expressive), and adaptive layouts. Progressive disclosure via 10 reference files. `allowed-tools: Read, Grep, Glob, WebFetch, WebSearch`. |
| **`m3-do`** | Actions (writes + edits) | "set up / scaffold / implement / build / add / review / audit / summarize / refactor / fix / extract / migrate / upgrade" — M3 **actions** | Orchestrator with five internal workflows routed from the user's verb: **setup** (new theme from seed), **review** (drift audit, read-only within this workflow), **implement** (new screen/component/feature from natural-language spec), **refactor** (fix drift in existing M3 code), **migrate** (Material 2 → Material 3). Dry-run plan first for every write. `allowed-tools: Read, Write, Edit, Grep, Glob`. |

Each skill has its own frontmatter with distinct trigger keywords so Claude invokes the right one based on the verb of the request. They share knowledge via cross-references into `m3-design/references/` rather than duplicating content.

## Quick start

### Install as a Claude Code plugin

```bash
git clone https://github.com/sami-khleaf/m3-design-skill.git ~/.claude/plugins/m3-mobile-design
```

Then enable via `/plugin` in Claude Code. Both skills auto-discover.

### Updating or pinning to a specific release

**Update to the latest `main`:**

```bash
cd ~/.claude/plugins/m3-mobile-design
git pull
```

**Pin to a specific release** (recommended for stable environments — avoids surprise changes if `main` moves):

```bash
git clone --branch v1.0.0 --depth 1 \
  https://github.com/sami-khleaf/m3-design-skill.git \
  ~/.claude/plugins/m3-mobile-design
```

See [Releases](https://github.com/sami-khleaf/m3-design-skill/releases) for the version history; [`CHANGELOG.md`](CHANGELOG.md) describes what's in each.

### Single-skill install (reference-only)

If you only want the read-only reference:

```bash
cp -r skills/m3-design ~/.claude/skills/m3-design
```

`m3-design` is fully self-contained. **Don't install `m3-do` alone** — its workflow files cross-reference `../../m3-design/references/*.md` for design rationale on decision points. Without `m3-design` present those links 404 silently and the output loses its "why" sidebar. Install both (plugin default) or stick to just `m3-design`.

### Try it

```text
> "What color role should a FAB use by default in M3?"
> "Set up a Material 3 theme for my new Compose project. Brand color #0B57D0, package com.acme.inbox."
> "Refactor ShiftCard.kt so the magic sp values come from AcmeTheme.typography. Keep backward compatibility."
```

First is a question → fires `m3-design`. Second and third are actions → fire `m3-do`.

## What's covered

<details>
<summary><strong>Foundations</strong> — color, typography, shape, motion, elevation, a11y</summary>

- Color roles and tonal palettes
- M3 type scale (display / headline / title / body / label × large / medium / small)
- Shape scale (including M3 Expressive additions: `largeIncreased` / `extraLargeIncreased` / `extraExtraLarge`)
- Elevation + surface tints (surface containers L / M / H / lowest / highest)
- State layers (verified against Compose `StateTokens.kt` — 0.08 / 0.10 / 0.10 / 0.16)
- Motion tokens (verified against `MotionTokens.kt` — all cubic-bezier triples)
- Window size classes (compact / medium / expanded / large / extra-large)
- Accessibility (touch targets, contrast, content descriptions, TalkBack)
- Iconography + Material Symbols variable-font setup (weight / fill / grade / optical size)
- Haptics (Android 14+ `HapticFeedbackConstants` tiering)
- Skeletons + empty states
- RTL support (Compose `Icons.AutoMirrored`, Views `autoMirrored`, Flutter `Directionality`)
- Localization (plurals, locale-dependent typography, layout elasticity)

</details>

<details>
<summary><strong>Theming</strong> — dynamic color, Material Theme Builder, contrast levels</summary>

- Dynamic color (Android 12+)
- Seed-based color schemes
- Material Theme Builder export workflow (Jetpack Compose / Android Views / Flutter)
- Light/dark scheme pairing
- Extended / brand color tokens via `ThemeExtension` / `CompositionLocal` / XML attrs
- Contrast levels (Android 14+ `UiModeManager.contrast`, Flutter `MediaQuery.highContrast`)
- Per-component theme overrides
- M2 → M3 migration notes

</details>

<details>
<summary><strong>Components</strong> — full classic M3 catalog</summary>

- **Actions**: buttons (5 variants), icon buttons, FAB, extended FAB, segmented buttons
- **Containment**: cards, dialogs, bottom sheets, lists, dividers
- **Navigation**: top app bar (4 sizes), bottom app bar, navigation bar/rail/drawer, tabs, search
- **Selection**: chips (all 4 variants), checkboxes, radios, switches, menus, date/time pickers
- **Text input**: filled + outlined text fields
- **Feedback**: snackbars, tooltips, progress indicators, badges, sliders, pull-to-refresh, swipe-to-dismiss

Each with: when-to-use, anatomy, do's, don'ts, accessibility, variants.

</details>

<details>
<summary><strong>M3 Expressive (2025+)</strong> — motion system, shape library, new components</summary>

- `MotionScheme` (standard vs expressive; spatial vs effects tokens)
- `MaterialShapes` polygonal library with morphing
- **Components**: button group, split button, FAB menu, expressive loading indicator, floating / docked toolbar, carousels (3 variants), wide navigation rail, app bar with search, secure text fields, text auto-size
- **Honest platform availability matrix** — Compose (most complete, some APIs still alpha) ≫ Android Views/MDC (1.13.0+) ≫ Flutter (framework support paused; community packages only)

</details>

<details>
<summary><strong>Adaptive layouts</strong> — canonical layouts + foldables + adaptive nav</summary>

- Three canonical M3 patterns: list-detail, supporting pane, feed
- Window size classes with behavior per class
- Foldable posture, hinge awareness, `DisplayFeatures`
- Adaptive navigation (bar → rail → drawer)
- First-party APIs where they exist:
  - **Compose**: `ListDetailPaneScaffold`, `SupportingPaneScaffold`, `NavigationSuiteScaffold` with drag-to-resize + predictive back
  - **XML**: `SlidingPaneLayout` + `FoldingFeature` via `androidx.window`
  - **Flutter**: manual `LayoutBuilder` + `MediaQuery` patterns (`flutter_adaptive_scaffold` is discontinued)

</details>

<details>
<summary><strong>Platform recipes</strong> — Compose · Views/XML · Flutter</summary>

- **Jetpack Compose** — split into `compose.md` (core) + `compose-expressive.md` + `compose-adaptive.md` for fast progressive disclosure
- **Android Views/XML** — `com.google.android.material:material` recipes
- **Flutter** — `useMaterial3` + `dynamic_color` wiring

Every code path uses theme tokens — never hard-coded hex, never magic `sp`/`dp` where a scale role exists. Compose Expressive snippets include the required `@OptIn(ExperimentalMaterial3ExpressiveApi::class)` annotation.

</details>

## Example prompts

### Knowledge — `m3-design` (ask questions)

```text
> "What color role should a FAB use by default in M3?"
> "Show me the Compose recipe for a list-detail layout on tablet + foldable."
> "Explain the M3 type scale."
> "How do I theme a WebView to match my Compose palette?"
```

### Actions — `m3-do` (do work)

**Setup:**
```text
> "Set up a Material 3 theme for my new Compose project. Brand #0B57D0, package com.acme.inbox, dynamic color on Android 12+."
> "Scaffold an M3 theme for Flutter using seed #6750A4."
```

**Review:**
```text
> "Read Theme.kt and Color.kt. Summarize how theming works here and flag anything that drifts from M3."
> "Audit this Flutter app for hard-coded colors and M2 leftovers."
```

**Implement:**
```text
> "Implement a new screen opened from WelcomeActivity with a calendar header (month/week/day), a FAB, and a list of cards."
> "Build a Compose settings screen with toggle switches for notifications."
```

**Refactor:**
```text
> "Refactor ShiftPositionAndTimeColumnView.kt so positionTextSize = 38.sp and timeTextSize = 75.sp come from TeamHubTheme.typography instead of being magic numbers."
```

**Migrate:**
```text
> "Migrate my Compose theme from androidx.compose.material to material3. Dry-run first."
> "Convert my Android XML theme from Theme.MaterialComponents.* to Theme.Material3.*."
```

> **Rule of thumb**: ask a question → `m3-design`; do something → `m3-do`. `m3-do` routes the verb to the matching workflow internally — you don't name the workflow.

## Troubleshooting

<details>
<summary><strong>A skill doesn't fire when I expected it to</strong></summary>

1. **Confirm it's enabled.** Run `/plugin` in Claude Code, find `m3-mobile-design`, make sure it's on.
2. **Check your prompt's verb.** `m3-design` fires on questions; `m3-do` fires on actions. *"What's the color role for a FAB?"* → `m3-design`. *"Add a FAB to my screen"* → `m3-do`. Mixed prompts lean toward `m3-do` because code will be written.
3. **Mention the platform explicitly if it's vague.** *"Make my app look modern"* has no platform signal — the skill has platform-negative scope (excludes web / iOS-native / desktop) and hesitates on pure vibes without mobile context. Adding "Compose", "Flutter", or "Android" anchors it.
4. **For audits, use clear review verbs.** *"Read Theme.kt and flag drifts"* works; *"look at this file"* is softer.

</details>

<details>
<summary><strong>The wrong sub-workflow fires inside `m3-do`</strong></summary>

`m3-do` routes internally to one of five workflows. If you wanted `review` but got `refactor`, the most common cause is combining symptom-spotting with fix-application in one prompt. Both are legitimate interpretations.

- To force **review** (no writes): add *"don't change anything yet"* or *"just audit / walk me through"*.
- To force **refactor**: lead with an action verb (*"refactor this file…"*, *"extract these magic values…"*).
- To force **implement** (new code): use creation verbs (*"build"*, *"create"*, *"add a new"*).

</details>

<details>
<summary><strong>It fires on web / iOS / desktop (false positive)</strong></summary>

It shouldn't — both skills explicitly exclude React, Vue, Angular, MUI, Material-UI, SwiftUI, UIKit, Vuetify, React Native, and desktop frameworks. If you see a false positive, file it — the eval suite guards against this. A new failure case belongs in `evals/evals.json` as a negative-control entry.

</details>

<details>
<summary><strong>Validating the plugin after edits</strong></summary>

```bash
python3 scripts/validate_frontmatter.py
```

Checks:

- Combined `description + when_to_use` for each skill is under the 1,536-character cap.
- Required and recommended frontmatter fields are present.
- Every `../something.md` cross-reference in a `SKILL.md` resolves on disk.
- `plugin.json` keywords have no duplicates.

Exit code 0 means all skills pass. Pre-commit / CI friendly.

</details>

<details>
<summary><strong>Filing a real miss</strong></summary>

If a prompt legitimately should have fired one of the skills but didn't:

1. Add the prompt as a new entry in `evals/evals.json` with a concrete right-answer checklist.
2. Extend the relevant skill's `when_to_use` with the missing trigger phrase — carefully, because both skills are near the 1,536-character cap. Run the validator after.

</details>

## Repository layout

```text
m3-mobile-design/
├── .claude-plugin/
│   └── plugin.json                      plugin manifest (name, version, keywords, license)
├── skills/
│   ├── _shared/
│   │   └── output-format.md             shared visual language for both skills
│   ├── m3-design/                       knowledge (read-only)
│   │   ├── SKILL.md                     frontmatter + routing table + output expectations
│   │   └── references/
│   │       ├── foundations.md           color · typography · shape · elevation · motion · a11y · symbols · haptics · RTL · localization
│   │       ├── theming.md               dynamic color · Theme Builder · extended tokens · contrast levels · M2→M3 migration
│   │       ├── components.md            classic M3 catalog with anatomy + do's/don'ts
│   │       ├── expressive.md            MotionScheme · MaterialShapes · Expressive components · platform availability matrix
│   │       ├── adaptive.md              list-detail · supporting pane · feed · foldables · window size classes
│   │       ├── compose.md               core Compose recipes (pull-to-refresh, swipe-to-dismiss, insets, M2→M3)
│   │       ├── compose-expressive.md    Compose Expressive recipes
│   │       ├── compose-adaptive.md      Compose adaptive-library recipes
│   │       ├── xml.md                   Android Views / MDC recipes
│   │       └── flutter.md               Flutter recipes
│   └── m3-do/                           actions (writes + edits) — one skill, five workflows
│       ├── SKILL.md                     thin router: user verb → workflow file
│       ├── workflows/                   setup · review · implement · refactor · migrate
│       ├── templates/                   compose (Color/Type/Shape/Theme.kt) · xml (colors + themes) · flutter (app_theme.dart)
│       ├── checklists/                  drift patterns per platform (used by review)
│       ├── scaffolds/                   new-screen shells + component mapping (used by implement)
│       ├── refactors/                   drift-fix recipes per platform (used by refactor)
│       └── migrations/                  M2 → M3 substitution tables (used by migrate)
├── evals/
│   └── evals.json                       20 regression prompts covering both skills
├── scripts/
│   └── validate_frontmatter.py          pre-commit validator (cap + fields + cross-refs + keyword dedupe)
├── .gitignore
├── CHANGELOG.md                         v1.0.0 release notes
├── LICENSE                              MIT
└── README.md                            this file
```

## Frontmatter & discoverability

Every skill uses the current Claude Code skill frontmatter spec (`name`, `description`, `when_to_use`, `allowed-tools`, `license`). Combined `description + when_to_use` stays under the 1,536-character skill-listing cap.

**Trigger discipline** keeps the skills from colliding:

- `m3-design` fires on **questions** ("what", "how", "which", "why", "is this OK").
- `m3-do` fires on **action verbs** — setup / scaffold, review / audit, implement / build, refactor / hoist, migrate / upgrade. Internally it routes the verb to the matching workflow file in `m3-do/workflows/`.

**`allowed-tools` follows intent**:

- `m3-design` (read-only knowledge) → `Read, Grep, Glob, WebFetch, WebSearch`. Web tools enable verifying live version pins mentioned in the "Version freshness" section.
- `m3-do` (actions) → `Read, Write, Edit, Grep, Glob`. The review workflow is **policy-only read-only** — tool capability allows writes, but `workflows/review.md` instructs the skill not to use Write/Edit during an audit. Cross-workflow trust boundary, not tool-grant boundary.

## Verification

Version pins, API names, and design-token values in this plugin were verified on **2026-04-21** against:

- [`developer.android.com/jetpack/androidx/releases/compose-material3`](https://developer.android.com/jetpack/androidx/releases/compose-material3) — `1.4.0` stable / `1.5.0-alpha17` alpha
- [`developer.android.com/jetpack/androidx/releases/compose-material3-adaptive`](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive) — `1.2.0` stable / `1.3.0-alpha10` alpha
- Compose token source — `MotionTokens.kt`, `StateTokens.kt`, `ElevationTokens.kt`, `ShapeTokens.kt`
- [`pub.dev/packages/dynamic_color`](https://pub.dev/packages/dynamic_color) — `1.8.1`
- [`pub.dev/packages/flutter_adaptive_scaffold`](https://pub.dev/packages/flutter_adaptive_scaffold) — discontinued banner confirmed
- [`github.com/material-components/material-components-android/releases`](https://github.com/material-components/material-components-android/releases) — MDC `1.13.0` stable

If you find a claim in the skill that contradicts current docs, trust the current docs and flag the drift.

## Contributing

- **Catch a miss?** File an issue with the exact prompt and expected behavior, or open a PR adding a regression entry to `evals/evals.json`.
- **Before committing**, run `python3 scripts/validate_frontmatter.py` from the plugin root.
- **Never edit `when_to_use` without measuring the cap afterward** — the validator will catch overruns, but the warning is easier to act on during editing than in code review.

## License

[MIT](LICENSE) — see `LICENSE`.

---

<p align="center"><sub>Built with <a href="https://claude.com/claude-code">Claude Code</a> · Design spec: <a href="https://m3.material.io/">m3.material.io</a></sub></p>
