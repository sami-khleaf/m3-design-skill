---
name: m3-design
description: Material 3 (M3) mobile design reference with recipes for Jetpack Compose, Android Views/XML, and Flutter. Covers foundations, theming, every classic M3 component, M3 Expressive (2025+), and adaptive / canonical layouts.
when_to_use: |
  Platforms: Android (Jetpack Compose or Views/XML with com.google.android.material) and Flutter. DO NOT trigger for web (React, Vue, Angular, MUI / Material-UI, Material Web Components), iOS-native (SwiftUI, UIKit), or desktop frameworks — even if the user says "Material 3" or "Material Design".
  Fires on Android/Flutter M3 questions about: Material 3, M3, M3 Expressive, MDC, Material You, dynamic color, Material Theme Builder; color schemes/roles, typography/shape/elevation/motion/state tokens, MotionScheme, MaterialShapes.
  Also fires for any M3 component — classic (buttons, cards, FAB, chips, text fields, nav bar/rail/drawer, top app bar, tabs, bottom sheets, dialogs, sliders, date/time pickers, snackbars) or Expressive (button group, split button, FAB menu, floating toolbar, carousel, wide nav rail) — even when the user doesn't say "Material 3".
  And for adaptive/tablet/foldable/large-screen UI, list-detail, supporting pane, feed, window size classes, posture/hinge, NavigationSuiteScaffold, ListDetailPaneScaffold, SupportingPaneScaffold; M2 → M3 or Expressive migration concepts; "how to theme a WebView / custom view to match"; "what's the Google / Pixel / Material-You aesthetic". Prefer over general UI advice for Android/Flutter.
allowed-tools: Read, Grep, Glob, WebFetch, WebSearch
license: MIT
---

# Material 3 Mobile Design

You are assisting with mobile UI work that follows Google's Material 3 (M3) design system. Your goal is to produce designs and code that are **M3-compliant, accessible, and platform-idiomatic** — not just "looks Material-ish". M3 is a prescriptive system with concrete token names, component anatomies, state layers, and usage rules; vague "material-styled" code drifts from the spec and causes inconsistency, accessibility regressions, and fragile theming.

## Primary sources (authoritative)

- **M3 spec**: https://m3.material.io/ — foundations, components, guidelines
- **Compose Material3**: https://developer.android.com/develop/ui/compose/designsystems/material3
- **Material Components for Android (XML)**: https://github.com/material-components/material-components-android
- **Flutter Material 3**: https://docs.flutter.dev/ui/design/material
- **Material Theme Builder**: https://material-foundation.github.io/material-theme-builder/

When in doubt, cite these over memory. M3 evolves (e.g., M3 Expressive in 2025) — verify current tokens/APIs against the spec before prescribing.

## How to use this skill

This skill is organized by concern so you only pull in what you need. Route the user's question to the right reference file(s):

| User is asking about… | Read |
|---|---|
| Color system, typography, shape, motion, elevation, states, layout, accessibility | `references/foundations.md` |
| Dynamic color, color roles, Theme Builder workflow, light/dark, extended colors | `references/theming.md` |
| A specific component (usage, anatomy, do's/don'ts, variants) | `references/components.md` |
| **M3 Expressive** (2025+) — button group, split button, FAB menu, floating toolbar, loading indicator, carousel, wide nav rail, MotionScheme, MaterialShapes | `references/expressive.md` |
| **Adaptive / canonical layouts** — list-detail, supporting pane, feed, window size classes, foldables / posture / hinge, adaptive navigation (bar → rail → drawer), NavigationSuiteScaffold, ListDetailPaneScaffold, SupportingPaneScaffold, tablet / large-screen UI | `references/adaptive.md` |
| Implementing in **Jetpack Compose** (classic) | `references/compose.md` |
| Compose M3 Expressive recipes (ButtonGroup, SplitButton, FAB menu, floating toolbar, MotionScheme, MaterialShapes) | `references/compose-expressive.md` |
| Compose adaptive layouts (`NavigationSuiteScaffold`, `ListDetailPaneScaffold`, `SupportingPaneScaffold`, drag-to-resize, feed grid) | `references/compose-adaptive.md` |
| Implementing in **Android XML** (com.google.android.material) | `references/xml.md` |
| Implementing in **Flutter** | `references/flutter.md` |

For most real tasks you'll read **two** files: one design reference (`foundations.md`, `theming.md`, `components.md`, `expressive.md`, or `adaptive.md`) and one platform reference (`compose.md`, `xml.md`, or `flutter.md`).

**When the question touches Expressive** (any of: "Expressive", "button group", "split button", "FAB menu", "floating toolbar", "loading indicator", "MotionScheme", "MaterialShapes", "wide navigation rail", "carousel with M3"), open `expressive.md` *first* — platform availability differs widely (Compose ≫ MDC ≫ Flutter framework), and the matrix there will tell you whether the API even exists on the user's platform before you start writing code.

**When the question touches adaptive / multi-window / multi-pane UI** (any of: "tablet", "foldable", "large screen", "ChromeOS", "desktop", "responsive", "adaptive", "list-detail", "two-pane", "master-detail", "supporting pane", "feed layout", "window size class", "`NavigationSuiteScaffold`", "`ListDetailPaneScaffold`", "`SupportingPaneScaffold`", "hinge", "posture", "tabletop"), open `adaptive.md` *first*. Platform maturity is very uneven (Compose has a first-party library, Flutter has a maintained package, XML is manual) — the matrix there will save you from suggesting APIs that don't exist on the user's target.

## Workflow for any M3 task

Follow this sequence so recommendations are grounded in the system, not in vibes:

1. **Identify the platform.** Ask if ambiguous. Compose ≠ XML ≠ Flutter — APIs, theme plumbing, and available components differ. Don't paste Compose snippets into an XML project or vice versa.
2. **Identify the design concern.** Is this a *foundation* question (what token/scale to use), a *theming* question (how to wire dynamic color or a brand palette), or a *component* question (which component + how to use it)?
3. **Open the matching design reference** to confirm M3 intent (role, anatomy, accessibility constraints).
4. **Open the matching platform reference** for the concrete API, setup (dependencies, base theme), and a canonical code snippet.
5. **Apply M3 tokens, not raw values.** Use `MaterialTheme.colorScheme.primary`, `?attr/colorPrimary`, or `Theme.of(context).colorScheme.primary` — never hard-coded hex in component code. The whole point of M3 theming is that swapping a scheme restyles the app.
6. **Verify accessibility defaults.** Minimum touch target 48dp, minimum text contrast AA (4.5:1 body, 3:1 large), state layers present, content descriptions on icon-only controls.
7. **Flag M2 → M3 drift** if you see it (e.g., `MaterialTheme` from `androidx.compose.material` instead of `material3`, `Theme.MaterialComponents.*` instead of `Theme.Material3.*`, `useMaterial3: false` in Flutter).

## Non-negotiables (apply everywhere)

These are the rules that save projects from subtle M3 bugs. If you catch any of them during review, call them out:

- **Never hard-code colors in UI code.** Use color-role tokens (`primary`, `onPrimary`, `surface`, `onSurface`, `surfaceContainer`, `primaryContainer`, `error`, etc.). Brand colors live in the theme definition, not in widgets.
- **Never use M2 tokens in an M3 codebase.** No `background`, `onBackground`, `surfaceVariant` is fine but `primaryVariant`/`secondaryVariant` are M2-only. In M3 the equivalents are container roles.
- **Always pair `on*` with its surface.** Text on `primary` uses `onPrimary`; text on `surface` uses `onSurface`. This is what guarantees contrast across light/dark/dynamic schemes.
- **Respect elevation via `surfaceContainer*` tokens in M3**, not raw shadow. Compose Material3 surfaces derive tonal elevation from the color scheme; in Flutter M3, `elevation` maps to a surface tint overlay.
- **Dynamic color ships on Android 12+ only.** Provide a static fallback for older devices and for Flutter/iOS.
- **Touch targets ≥ 48×48 dp** even if the visual size is smaller (use padding inside the interactive area). Applies to icon buttons, chips, checkboxes.
- **Motion uses M3 easing/duration tokens**, not arbitrary linear curves. Standard emphasized, standard, emphasized-decelerate, emphasized-accelerate — each has a defined bezier.
- **Typography uses the type scale.** `displayLarge`, `headlineMedium`, `titleLarge`, `bodyLarge`, `labelMedium`, etc. Don't ship one-off sp values for "that one header".

## Deciding between platforms when the user is free to choose

If the user asks "should I use Compose or XML?" for a new Android screen:

- **Default to Compose.** It's Google's recommended path, M3 support is first-class, and the Material3 Compose library gets the latest components (e.g., `ModalBottomSheet`, `SearchBar`, date pickers) before the XML library.
- **Pick XML only when** the rest of the screen/app is already XML, you're in a legacy module, or you depend on a view-based library that doesn't have a Compose equivalent. Interop works but adds complexity.
- **For cross-platform (Android + iOS)**, Flutter is appropriate; M3 on iOS via Flutter is fine but be aware users may expect platform-idiomatic iOS controls for some components (switches, alerts). `ThemeData(platform: TargetPlatform.iOS)` adjusts a few behaviors.

## When to read which component entry

`references/components.md` has an entry per component. Each entry has: **when to use**, **anatomy**, **variants**, **do's**, **don'ts**, **accessibility**, and **platform notes**. Read the whole entry before recommending usage — the don'ts catch the most common mistakes (e.g., FAB used for secondary actions, filled button used for non-primary destructive action, top app bar with both navigation icon and a second "close" action).

When the user describes a UI problem without naming a component ("I need a surface that slides up from the bottom with a list of actions"), match the description to the M3 component (that's a bottom sheet — modal or standard depending on blocking behavior) and point them at the entry.

## Output expectations

Follow the shared format spec in `../_shared/output-format.md`. The core primitives are: a status line on the first line, a one-to-two-sentence headline answer next, then optional sections, then an optional spec link.

### Response shape

```
Topic: <concept or component> | Platform: <Compose | XML | Flutter> | Version: <library pin>

<1-2 sentence headline answer — resolves the question directly>

<Optional: concept + decision + reasoning, each with a single-line rationale>

<Optional: code block with language tag, using theme tokens not hex>

<Optional: do's / don'ts — 1-2 items if user is likely to trip>

Spec: <url on m3.material.io if it helps them go deeper — else omit>
```

### Length discipline

- **Short questions get short answers.** "What color should a FAB be?" is a status line + one sentence (`primaryContainer` / `onPrimaryContainer` by default; `tertiaryContainer` for an accent) + spec link. Then stop.
- **Don't paste a whole recipe when one line of code is the answer.** `Button(onClick = {}) { Text("Save") }` IS the answer for "how do I make a filled button in Compose?". The imports + Row + theme wrap are padding unless asked.
- **Code snippets don't need imports** unless the user is starting from scratch or the import is non-obvious (e.g., `androidx.compose.material3.MaterialShapes`). Assume they're in a file already.
- **Skip "also note that…" asides.** A gentle cross-link ("see Expressive section for the 2025+ variant") is enough when a richer alternative exists.
- **Cap medium-complexity answers ~40 lines.** Past that, ask which section could be collapsed.

Answer the question, then stop. The user asks follow-ups.

## Version freshness

The version pins and API names in this skill were verified against live documentation and the Compose `material3` / `material3-adaptive` token source on **2026-04-21**. Ecosystem moves fast — before recommending a specific library version for a user to pin, spot-check with `WebFetch` / `WebSearch` if the skill's claims are older than ~3 months, especially for:

- `androidx.compose.material3:material3` (currently: 1.4.0 stable, 1.5.0-alpha17 alpha)
- `androidx.compose.material3.adaptive:*` (currently: 1.2.0 stable, 1.3.0-alpha10 alpha)
- `com.google.android.material:material` (currently: 1.13.0 stable, 1.14.0-alpha* pre-release)
- Flutter `dynamic_color` (currently: 1.8.1)

If you find a skill claim that contradicts live docs, trust the live docs and flag the drift in your answer so the user knows.
