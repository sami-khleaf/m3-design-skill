# M3 Foundations

The foundational design tokens that every M3 component is built from. If you get these right, components compose correctly; if you bypass them, theming breaks.

## Table of contents

- [Color system](#color-system)
- [Typography](#typography)
- [Shape](#shape)
- [Elevation & surfaces](#elevation--surfaces)
- [States & state layers](#states--state-layers)
- [Motion](#motion)
- [Layout & window size classes](#layout--window-size-classes)
- [Accessibility](#accessibility)
- [Iconography](#iconography)
- [Material Symbols — variable-font setup per platform](#material-symbols--variable-font-setup-per-platform)
- [Haptics](#haptics)
- [Skeleton loaders & empty states](#skeleton-loaders--empty-states)

---

## Color system

M3 color is **role-based**, not palette-based. You don't pick "blue 500" and apply it — you pick a color role (`primary`, `onSurface`, `errorContainer`, …) and the theme resolves it to a concrete color from a tonal palette.

### The five key colors

A complete M3 color scheme is generated from five key colors:

| Key color | Purpose |
|---|---|
| **Primary** | Main brand expression, key components (FAB, filled buttons, active nav) |
| **Secondary** | Less prominent brand accents (filter chips, less-emphasized components) |
| **Tertiary** | Contrasting creative/attention accent (can be opposite hue to primary) |
| **Neutral** | Surfaces and high-emphasis text |
| **Neutral variant** | Surface variants, outlines, medium-emphasis text |

Each key color expands to a **tonal palette** of 13 tones (0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 99, 100) where 0 is black and 100 is white. Theme Builder and `ColorScheme.fromSeed` generate these automatically.

### Color roles (the names you actually use)

Each role has an "on" pair that guarantees readable contrast. Always pair them.

**Primary family** — key actions, selected states:
- `primary` / `onPrimary` — FAB background, filled button container
- `primaryContainer` / `onPrimaryContainer` — less prominent filled surfaces, selected chip
- `inversePrimary` — primary color for use on `inverseSurface` (e.g., snackbar action)

**Secondary family** — supporting accents:
- `secondary` / `onSecondary`
- `secondaryContainer` / `onSecondaryContainer` — filter chip selected background, nav bar indicator

**Tertiary family** — contrasting accent:
- `tertiary` / `onTertiary`
- `tertiaryContainer` / `onTertiaryContainer`

**Error family** — destructive/invalid states:
- `error` / `onError`
- `errorContainer` / `onErrorContainer`

**Surface family** — backgrounds:
- `surface` / `onSurface` — base surface; text on top uses `onSurface`
- `surfaceVariant` / `onSurfaceVariant` — alternate surface for differentiation, outline-style text fields, dividers' adjacent text
- `surfaceContainerLowest`, `surfaceContainerLow`, `surfaceContainer`, `surfaceContainerHigh`, `surfaceContainerHighest` — the M3 elevation system (added to the role set; use these instead of `background` which is deprecated in M3 guidance)
- `surfaceTint` — the color used for tonal elevation overlays (typically = `primary`)
- `inverseSurface` / `inverseOnSurface` — for contrasting surfaces like snackbars

**Outline family** — borders, dividers:
- `outline` — focus rings, outlined button border, outlined text field border
- `outlineVariant` — dividers, less-emphasized borders

**Scrim**:
- `scrim` — modal overlay behind dialogs and modal bottom sheets (typically black at low opacity)

### Color role usage cheat sheet

| Component/situation | Container role | Content role |
|---|---|---|
| FAB | `primaryContainer` | `onPrimaryContainer` |
| Filled button | `primary` | `onPrimary` |
| Tonal (filled-tonal) button | `secondaryContainer` | `onSecondaryContainer` |
| Outlined button | transparent | `primary` |
| Text button | transparent | `primary` |
| Top app bar (default) | `surface` or `surfaceContainer` | `onSurface` |
| Navigation bar | `surfaceContainer` | `onSurface` / `onSecondaryContainer` for active |
| Nav bar selection indicator | `secondaryContainer` | `onSecondaryContainer` |
| Card (filled) | `surfaceContainerHighest` | `onSurface` |
| Card (elevated) | `surfaceContainerLow` | `onSurface` |
| Card (outlined) | `surface` + `outlineVariant` border | `onSurface` |
| Dialog | `surfaceContainerHigh` | `onSurface` (title + body) |
| Snackbar | `inverseSurface` | `inverseOnSurface` + `inversePrimary` for action |
| Text field (filled) | `surfaceContainerHighest` | `onSurface` + `onSurfaceVariant` label |
| Text field (outlined) | transparent | `onSurface` + `outline` border |
| Error text/icon | — | `error` |

### Do's and don'ts — color

**Do**
- Use color roles consistently across a feature — same role = same meaning.
- Use `primaryContainer`/`secondaryContainer` for "this is important but not the single key action".
- Let light/dark switch automatically via theme; don't inline dark-mode overrides.

**Don't**
- Hard-code hex in component code.
- Use primary on primary (no contrast); always use an `on*` pair.
- Re-use `primary` for every emphasized thing — the hierarchy collapses. Reserve `primary` for *the* key action per screen.
- Use `error` as a brand accent. It means "something went wrong" to the user.

---

## Typography

M3 has 15 type styles across 5 roles × 3 sizes.

| Role | Large | Medium | Small | Typical use |
|---|---|---|---|---|
| **Display** | 57/64 | 45/52 | 36/44 | Hero marketing text, expressive headers |
| **Headline** | 32/40 | 28/36 | 24/32 | Screen titles in large app bars, section heads |
| **Title** | 22/28 | 16/24 medium | 14/20 medium | Card titles, dialog titles, top app bar titles |
| **Body** | 16/24 | 14/20 | 12/16 | Main reading text, list supporting text |
| **Label** | 14/20 medium | 12/16 medium | 11/16 medium | Buttons, chips, tabs, nav items |

Format is `size/line-height` in sp; label and title-medium/small use medium weight (500), the rest regular (400).

Default typeface is **Roboto**; brand can substitute a display font for display/headline while keeping Roboto for body/label.

### Do's and don'ts — typography

**Do**
- Use `bodyLarge` as default body text on mobile (16sp is readable, meets a11y minimum).
- Use `labelLarge` for button text (this is what M3 buttons use by default).
- Respect user font-scale preferences — don't override with fixed dp sizes.

**Don't**
- Don't ship arbitrary sp values. If you need a size that isn't in the scale, extend the scale in one place, don't one-off it.
- Don't use `displayLarge` for a regular screen title — that's what `headlineMedium`/`headlineSmall` are for, or `titleLarge` inside a top app bar.
- Don't mix weights arbitrarily. Medium weight is reserved for title/label roles.

---

## Shape

M3 shape uses a scale of corner-radius tokens. Each component has a default shape; variants sometimes override.

Values below are the current `androidx.compose.material3` `ShapeTokens` (the authoritative source):

| Token | Radius | Used by |
|---|---|---|
| `none` | 0 dp | Full-bleed surfaces |
| `extraSmall` | 4 dp | Snackbars, small text fields |
| `small` | 8 dp | Chips, small cards, dialog buttons, some text fields |
| `medium` | 12 dp | Cards (default), buttons (M3 Expressive defaults), large text fields |
| `large` | 16 dp | FAB (default), extended FAB, bottom sheets (top corners), navigation drawer |
| `largeIncreased` | 20 dp | Expressive variant of `large` for slightly rounder hero shapes |
| `extraLarge` | 28 dp | Dialogs, large FAB, expressive hero cards |
| `extraLargeIncreased` | 32 dp | Expressive variant for very prominent surfaces |
| `extraExtraLarge` | 48 dp | Very prominent / hero Expressive surfaces |
| `full` | `CircleShape` | Pill / circular shapes — circular FAB, icon buttons, filter chips |

**M3 Expressive (2025)** added the `*Increased` and `extraExtraLarge` tokens and moved some component defaults to rounder shapes (e.g., buttons using `large` in certain contexts, pill-shaped press states). Check the current spec for a component's default shape before hand-overriding. Note that `full` resolves to `CircleShape` in Compose, not a literal 50% corner — it's the same thing for squares but consistent for any aspect ratio.

### Do's and don'ts — shape

**Do**
- Use asymmetric corners only with intent (e.g., bottom sheet = `large` top corners, 0 bottom).
- Keep shape consistent across a component type within a screen (don't mix 12dp and 16dp cards side by side).

**Don't**
- Don't use `extraLarge` (28dp) on small components — the content looks cramped.
- Don't use `full` on rectangular components — reserve it for pill/circular shapes.

---

## Elevation & surfaces

M3 expresses elevation primarily via **tonal color** (surface tints), with a soft shadow layered on top. There are six elevation levels:

| Level | dp | Tint behavior | Typical use |
|---|---|---|---|
| 0 | 0 | `surface` | Flat surfaces (default background) |
| 1 | 1 | `surfaceContainerLow` | Cards (elevated resting), search bar |
| 2 | 3 | `surfaceContainer` | Top app bar on scroll, bottom app bar |
| 3 | 6 | `surfaceContainerHigh` | FAB, dialogs, menus, modal bottom sheet |
| 4 | 8 | `surfaceContainerHighest` | Navigation drawer, pressed FAB |
| 5 | 12 | `surfaceContainerHighest` + more shadow | Modal sheets, picked-up drag states |

The tint is `surfaceTint` (= `primary` by default) blended into `surface` at an opacity that grows with elevation. This means elevated surfaces look subtly primary-tinted — a defining M3 trait.

### Do's and don'ts — elevation

**Do**
- Use the `surfaceContainer*` tokens directly when the surface is static; use `elevation`/`tonalElevation` parameters when the component animates between levels (e.g., app bar scroll, FAB press).
- Keep elevation meaningful: resting components at 0–1, momentarily-raised (pressed, dragged) at higher levels.

**Don't**
- Don't stack multiple high-elevation surfaces — it flattens the hierarchy visually.
- Don't use raw black shadows — M3 shadows are paired with tint. On Compose Material3 and Flutter M3, just set the elevation parameter; the framework draws both.

---

## States & state layers

Every interactive M3 component has state variants: `enabled`, `hovered`, `focused`, `pressed`, `dragged`, `disabled`.

Instead of per-state colors, M3 uses **state layers**: a translucent overlay of the content color applied on top of the container. Opacity depends on the state:

| State | State-layer opacity |
|---|---|
| Hovered | 8% |
| Focused | 10% |
| Pressed | 10% |
| Dragged | 16% |

Disabled uses a different mechanism: the content goes to `onSurface` at 38% opacity, and the container (if any) to `onSurface` at 12% opacity. **Do not** apply a state layer plus an opacity — one or the other.

Frameworks compute state layers for you on all standard components; you only think about this when building a custom M3 component.

### Do's and don'ts — states

**Do**
- Make sure every clickable area has a ripple/state layer — silent touch feedback is an M3 smell.
- Focus indicators (keyboard nav, TV) are required — don't remove them.

**Don't**
- Don't reduce disabled to just "gray out the icon" — use the 38%/12% pattern so it matches other M3 components.
- Don't apply hover on mobile-only surfaces (hover events are only meaningful on pointer devices).

---

## Motion

M3 motion has **duration tokens** and **easing tokens**. Use named tokens, not raw ms + cubic-bezier.

### Easing tokens

Values below are the current `androidx.compose.material3` `MotionTokens` — the authoritative source. `standard` and `emphasized` share the same curve in the current tokens file; they're kept as distinct names so that the recommendation ("use emphasized by default") can evolve if the spec diverges them later. M3 Expressive introduces spring-based motion on top of these curves; see `expressive.md` for `MotionScheme`.

| Token | Curve | When to use |
|---|---|---|
| `emphasized` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Most transitions where a component enters & exits the screen (recommended default) |
| `emphasizedAccelerate` | `cubic-bezier(0.3, 0.0, 0.8, 0.15)` | Exit-only (element leaving the screen) |
| `emphasizedDecelerate` | `cubic-bezier(0.05, 0.7, 0.1, 1.0)` | Enter-only (element arriving on screen) |
| `standard` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Simple state changes within a component |
| `standardAccelerate` | `cubic-bezier(0.3, 0.0, 1.0, 1.0)` | Exit for small state-change components |
| `standardDecelerate` | `cubic-bezier(0.0, 0.0, 0.0, 1.0)` | Enter for small state-change components |
| `linear` | `cubic-bezier(0.0, 0.0, 1.0, 1.0)` | Continuous effects (progress, parallax) only |
| `legacy` | `cubic-bezier(0.4, 0.0, 0.2, 1.0)` | M1/M2 compatibility; avoid for new M3 work |
| `legacyAccelerate` | `cubic-bezier(0.4, 0.0, 1.0, 1.0)` | M1/M2 compatibility |
| `legacyDecelerate` | `cubic-bezier(0.0, 0.0, 0.2, 1.0)` | M1/M2 compatibility |

### Duration tokens

- Short1..4 — 50/100/150/200 ms (small state changes: selection, hover)
- Medium1..4 — 250/300/350/400 ms (component in/out)
- Long1..4 — 450/500/550/600 ms (full-screen transitions, shared element)
- Extra-long1..4 — 700/800/900/1000 ms (hero/choreographed sequences)

### Do's and don'ts — motion

**Do**
- Use `emphasized` for the majority of enter/exit animations; the asymmetric curve feels natural.
- Match duration to travel distance: small state change = short, full screen = long.

**Don't**
- Don't use `linear` easing for UI transitions; it feels mechanical.
- Don't animate everything. M3 motion should draw attention to meaningful changes.

---

## Layout & window size classes

M3 defines **window size classes** for responsive layout. Mobile-relevant ones:

| Class | Width (dp) | Height (dp) | Example |
|---|---|---|---|
| Compact | < 600 | any | Phone portrait |
| Medium | 600–839 | any | Small tablet / phone landscape, foldable unfolded |
| Expanded | 840–1199 | any | Tablet, foldable large |
| Large | 1200–1599 | any | Large tablet, small desktop |
| Extra-large | ≥ 1600 | any | Desktop |

### Navigation recommendations by size class

| Size | Nav component |
|---|---|
| Compact | **Navigation bar** (bottom, 3–5 destinations), or **navigation drawer** modal if >5 |
| Medium | **Navigation rail** (vertical, left) |
| Expanded+ | **Navigation drawer** (persistent) or rail with drawer overlay |

### Spacing

M3 uses a 4 dp base grid; common increments: 4, 8, 12, 16, 24, 32, 48, 64. Margins are typically 16 dp on compact, 24 dp on medium+, 32+ dp on expanded+.

### Do's and don'ts — layout

**Do**
- Choose the nav pattern based on the current size class, not just "phone vs tablet" — a phone in landscape is medium.
- Keep touch targets ≥ 48dp regardless of visual size (use padding within the target).

**Don't**
- Don't put a nav bar at the bottom on tablet/expanded — switch to rail/drawer.
- Don't exceed 5 destinations in a nav bar; move overflow into "More".

---

## Accessibility

M3 components ship accessible by default, but you can break this with custom styling.

### Mandatory

- **Touch targets ≥ 48×48 dp** (applies to icon buttons, chips, checkboxes, anything tappable).
- **Text contrast** — AA: 4.5:1 for body, 3:1 for large (18sp+ or 14sp+ bold). M3 color roles pair `on*` to meet this automatically; if you use custom colors verify with a contrast checker.
- **Non-text contrast ≥ 3:1** for icons, focus indicators, interactive borders.
- **Content descriptions** on every icon-only button (`contentDescription` in Compose, `android:contentDescription` in XML, `semanticsLabel`/`Semantics(label:)` in Flutter).
- **Keyboard/focus order** matches visual order; don't trap focus in bottom sheets without a dismiss affordance.
- **Respect system text scaling** — don't freeze font size at a fixed dp/px.

### Good-to-have

- Use `semantics`/`role` to communicate component identity to screen readers (e.g., a custom list item should announce as a button, not as static text).
- Provide both icon + text for nav bar destinations where space allows; icon-only is acceptable but icon + label is more accessible.
- Live regions for snackbars/toasts so screen readers announce them.

### Platform-specific accessibility notes

- **Compose**: `Modifier.semantics { contentDescription = "…" }`, `Modifier.minimumInteractiveComponentSize()` (applied automatically by most material3 components).
- **XML**: `android:contentDescription`, `android:focusable`, `android:importantForAccessibility`. Touch targets enforced by `ViewCompat.ensureAccessibilityDelegateCompat`.
- **Flutter**: `Semantics` widget, `ExcludeSemantics`, `MergeSemantics`. Minimum tap area via `InkWell`'s default or wrap in `SizedBox(width: 48, height: 48)`.

---

## Iconography

M3 uses **Material Symbols** (the evolution of Material Icons). Each symbol is a variable font with four axes:

- **Weight** (100–700) — stroke thickness
- **Fill** (0/1) — outlined vs filled
- **Grade** (-25/0/200) — subtle weight tuning for dark backgrounds
- **Optical size** (20/24/40/48) — adjusts stroke for rendered size

Default mobile size is **24 dp**, weight **400**, grade **0**, fill **0** (outlined).

### When to fill

- Filled variant: selected states (nav bar active destination, toggle-on state).
- Outlined variant: default/inactive states.

This fill-switch on selection is a signature M3 pattern — a filled home icon on the active nav destination, outlined on the others.

### Sizing

| Context | Size |
|---|---|
| Nav bar / icon button in app bar | 24 dp |
| FAB | 24 dp (small/medium FAB), 36 dp (large FAB) |
| Empty states / illustrations | 36–48 dp |

### Do's and don'ts — icons

**Do**
- Use symbols from the Material Symbols set when possible — they're metrically consistent.
- Flip fill on selection state, don't swap icons.

**Don't**
- Don't mix outlined and filled icons in the same row without a selection meaning.
- Don't stretch icons — 24 dp is the norm; use a larger weight/grade for legibility at small sizes rather than scaling down.

---

## Material Symbols — variable-font setup per platform

Material Symbols is the icon font Material 3 apps ship with. It's a **single variable font** with four axes: **weight** (100–700), **fill** (0/1), **grade** (-25 to 200), **optical size** (20/24/40/48). Default axis values per platform map to: weight 400, fill 0 (outlined), grade 0, optical size 24.

### Compose

Simplest path — use `androidx.compose.material:material-icons-extended`:

```kotlin
implementation("androidx.compose.material:material-icons-extended:<ver>")
```

Then `Icons.Default.Home`, `Icons.Filled.Home`, `Icons.Outlined.Home`. The extended pack is a **curated subset** of Material Symbols as separate `ImageVector` assets (not the variable font), so you get a fixed optical-size 24 and can't tune axes at runtime.

For full axis control, ship the Material Symbols variable font as an asset and render with `FontFamily`:

```kotlin
val MaterialSymbolsRounded = FontFamily(
    Font(R.font.material_symbols_rounded, FontWeight.Normal, FontStyle.Normal, variationSettings = FontVariation.Settings(
        FontVariation.weight(400),
        FontVariation.Setting("FILL", 0f),
        FontVariation.Setting("GRAD", 0f),
        FontVariation.Setting("opsz", 24f),
    ))
)

Text("home", fontFamily = MaterialSymbolsRounded, fontSize = 24.sp)   // "home" is the ligature name
```

Toggle `FILL` 0 → 1 on selection state to get the signature M3 "filled on active nav" behavior without swapping icons.

### Android Views / XML

Ship the variable font in `res/font/` and reference via `android:fontFamily`. For per-element axis control, use `android:fontVariationSettings`:

```xml
<TextView
    android:fontFamily="@font/material_symbols_rounded"
    android:fontVariationSettings="'wght' 400, 'FILL' 0, 'GRAD' 0, 'opsz' 24"
    android:textSize="24sp"
    android:text="home"/>
```

### Flutter

Use the `material_symbols_icons` package (community, widely adopted):

```yaml
dependencies:
  material_symbols_icons: ^4.x
```

```dart
import 'package:material_symbols_icons/material_symbols_icons.dart';

Icon(Symbols.home, fill: 1, weight: 400, grade: 0, opticalSize: 24);
```

Or ship the variable font yourself via `pubspec.yaml` `fonts:` and use `Text` with `FontVariation`.

### Do's

- Pair fill 0 (outlined) for inactive states with fill 1 (filled) for selected states — that's the M3 nav-bar pattern.
- Pick **one style** (Outlined, Rounded, or Sharp) and stick with it across the app.

### Don'ts

- Don't mix extended-icons `ImageVector` usage with Material Symbols font — you'll get subtly different stroke weights side-by-side.
- Don't tune `grade` globally; it's a fine adjustment for specific surfaces (dark mode often benefits from `GRAD -25`, light mode from `GRAD 0`).

---

## Haptics

Haptic feedback in mobile UIs is not optional; it's how touch input feels confirmed. M3 guidance is to use the platform's built-in haptic vocabulary, not raw vibrations.

### Android — `HapticFeedbackConstants` tiering (Android 14+ best practice)

```kotlin
view.performHapticFeedback(HapticFeedbackConstants.CONFIRM)               // success of an action
view.performHapticFeedback(HapticFeedbackConstants.REJECT)                // rejected / error
view.performHapticFeedback(HapticFeedbackConstants.GESTURE_START)         // start of a swipe / drag
view.performHapticFeedback(HapticFeedbackConstants.GESTURE_END)           // end of same
view.performHapticFeedback(HapticFeedbackConstants.TOGGLE_ON / TOGGLE_OFF)// switch state change
view.performHapticFeedback(HapticFeedbackConstants.LONG_PRESS)            // long-press menu
view.performHapticFeedback(HapticFeedbackConstants.VIRTUAL_KEY)           // keyboard / button tap
view.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)            // rotary / ordinal steps
```

Android 14 (API 34) added `CONFIRM` / `REJECT` / `GESTURE_*` / `TOGGLE_*`. Pre-14, fall back to `VIRTUAL_KEY` for confirms, `LONG_PRESS` for long presses, `KEYBOARD_TAP` for small steps.

### Compose

```kotlin
val haptic = LocalHapticFeedback.current
haptic.performHapticFeedback(HapticFeedbackType.LongPress)
haptic.performHapticFeedback(HapticFeedbackType.TextHandleMove)
```

Compose exposes a small set via `HapticFeedbackType`. For the full Android 14+ vocabulary, use `View.performHapticFeedback` on the root view through a `LocalView.current`.

### Flutter

```dart
HapticFeedback.selectionClick();     // small tick, like list-item selection
HapticFeedback.lightImpact();        // subtle confirm
HapticFeedback.mediumImpact();       // standard confirm
HapticFeedback.heavyImpact();        // "attention" confirm
HapticFeedback.vibrate();            // fallback raw vibration — avoid
```

Flutter doesn't expose Android 14's `CONFIRM`/`REJECT` semantics directly; map `lightImpact` → confirm and `heavyImpact` → reject for now, or use `MethodChannel` to call `performHapticFeedback` if exact parity matters.

### Do's

- Haptic ON success (`CONFIRM`) and failure (`REJECT`). Not on every tap.
- Haptic the **start and end** of drag / long-press / swipe gestures — users expect the "latched" feel.
- Respect `Settings.System.HAPTIC_FEEDBACK_ENABLED` — the system-level toggle suppresses all haptics automatically when the user disabled them.

### Don'ts

- Don't haptic on every scroll tick or keystroke — users feel it as noise.
- Don't use raw `Vibrator.vibrate(…)` with made-up millisecond patterns — you'll ignore user settings and produce off-brand feel. Use `HapticFeedbackConstants` / `HapticFeedback` APIs.

---

## Skeleton loaders & empty states

### Skeleton placeholders (loading states)

M3 guidance: show skeleton shapes that match the layout of the incoming content. Don't show a generic spinner for list/grid content that will arrive in <2s — flash = noise; skeleton = expected shape.

**Compose** — build with `Modifier.background` + a simple shimmer via `infiniteTransition`, or use a community library (`accompanist-placeholder` was deprecated; consider `google/accompanist` successors or roll your own with 15 lines of `animateColorAsState` + a `LinearGradient`).

**XML** — Facebook's `shimmer-android` (`com.facebook.shimmer:shimmer:0.5.0+`) is the de facto standard; apply to placeholder view shapes that mirror your final layout.

**Flutter** — `shimmer` package (`shimmer: ^3.x`) wraps any widget in a shimmer gradient.

### Do's

- Match the skeleton shape to the real content — same list-item height, same card dimensions, same number of visible items.
- Use `surfaceContainerHigh` as the skeleton base and animate a lighter gradient across; don't use `primary` (too saturated for placeholder content).

### Don'ts

- Don't skeleton-wrap things that load in under ~200 ms — a flash of skeleton is worse than a brief blank.
- Don't skeleton for forms or dialogs; those should have determinate progress if they take time.

### Empty states

When there's no content to show (empty inbox, no search results, first-run dashboard), M3 guidance is to show a centered block with:

1. **Icon** — 48–64 dp Material Symbol in `onSurfaceVariant`.
2. **Title** — `titleLarge`, `onSurface` color.
3. **Body** — 1–2 lines, `bodyMedium`, `onSurfaceVariant`.
4. **Action** — optional `Button` or `FilledTonalButton` (e.g., "Compose first message").

Center horizontally; vertical position depends on the surrounding chrome (e.g., list empty state sits ~30% from the top of the content area, not dead center).

### Don'ts

- Don't use illustrations that don't adapt to dark mode. If using SVG, source two variants or use a palette that works in both.
- Don't make the empty-state action a FAB — FABs are screen-level primary actions; empty-state CTAs sit inline with the empty message.

---

## RTL (right-to-left) support

Material 3 components flip correctly in RTL locales by default, but custom layouts and icons need explicit handling. The rule of thumb: use directional vocabulary (`start` / `end`) everywhere, and pick `AutoMirrored` icon variants where the glyph has left/right semantics.

### Compose

**Layout direction**:
- Most components pick up the platform locale automatically via `LocalLayoutDirection`.
- Force a specific direction for a subtree with `CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) { … }` — useful for previews.
- Always use directional padding modifiers: `Modifier.padding(start = 16.dp, end = 0.dp)` (not `left` / `right`). `Arrangement.Start` / `Alignment.Start` / `TextAlign.Start` all auto-flip.

**Mirrored icons** — the `material-icons-extended` package has `AutoMirrored` variants for glyphs that should flip (arrows, chevrons, back, forward, send, list bullets, undo/redo):

```kotlin
// Good — flips in RTL:
Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back")
Icon(Icons.AutoMirrored.Filled.Send, contentDescription = "Send")
Icon(Icons.AutoMirrored.Filled.List, contentDescription = "List")

// Bad — does NOT flip in RTL (stays pointing right):
Icon(Icons.Default.ArrowBack, contentDescription = "Back")
```

If migrating older code, greping for `Icons.Default.ArrowBack` / `.ArrowForward` / `.Send` / `.List` / `.FormatAlignLeft` is a solid RTL lint.

### Android Views / XML

- Enable RTL support in the manifest: `<application android:supportsRtl="true" ...>` (Android 4.2+ is effectively all modern apps).
- Use `android:layout_marginStart` / `android:paddingStart` / `android:gravity="start"` — never `Left`/`Right`.
- Use `android:autoMirrored="true"` on vector drawables that have directional meaning:
  ```xml
  <vector android:autoMirrored="true" ...>
  ```
- For per-view overrides, `android:layoutDirection="locale"` / `"ltr"` / `"rtl"` / `"inherit"`.

### Flutter

- `Directionality.of(context)` returns the current `TextDirection` (inherited from the locale).
- Use `EdgeInsetsDirectional.only(start: 16)` instead of `EdgeInsets.only(left: 16)`.
- Use `AlignmentDirectional.centerStart` instead of `Alignment.centerLeft`.
- Mirrored icons: `Directionality`-aware `Icon` constructors exist in the community `material_symbols_icons` package; for stock `Icons.arrow_back`, wrap manually:
  ```dart
  final isRtl = Directionality.of(context) == TextDirection.rtl;
  Icon(isRtl ? Icons.arrow_forward : Icons.arrow_back);
  ```

### Bidi text handling

Text with mixed LTR/RTL content (e.g., an Arabic sentence with English technical terms, or a phone number in a Hebrew form) should use Unicode bidi control characters sparingly. Trust the platform's bidi algorithm first; add `‪` (LRE) / `‫` (RLE) / `‬` (PDF) only when the default produces wrong visual order.

### Do's

- Always test every screen in an RTL locale before shipping. Arabic (`ar`) or Hebrew (`iw`) locales in emulator settings.
- Use `start`/`end` not `left`/`right` in every layout API. The discipline extends across padding, margins, alignment, gravity, text-align.

### Don'ts

- Don't mirror icons that represent something with inherent directionality (a fast-forward on a media control, a locale flag, a logo). Only arrows / chevrons / send / list-bullet-style glyphs should flip.
- Don't hard-code `TextDirection.ltr` in code unless you're rendering something whose content genuinely must stay LTR (e.g., a Base64 string, a code snippet inside a chat message).

---

## Localization

M3 doesn't prescribe localization APIs — it expects you to use the platform's (Android string resources, Flutter `flutter_localizations`, etc.). The M3-specific guidance is about **typography** and **layout elasticity**.

### Typography per locale

The M3 type scale ships with Roboto by default, tuned for Latin scripts. For other scripts, line heights and letter spacing differ:

| Script | Notable adjustment |
|---|---|
| Arabic / Hebrew | Line height ~1.2× Roboto default (tall diacritics on top, descenders deep). Use `Noto Naskh Arabic` / `Noto Sans Hebrew` for body; `Noto Kufi Arabic` for display where the brand permits. |
| CJK (Chinese, Japanese, Korean) | Line height ~1.4×. Use `Noto Sans CJK SC/TC/JP/KR` or the platform default (`PingFang` on iOS, `Yu Gothic` / `Hiragino Kaku Gothic` on macOS, platform-sans on Android). |
| Thai / Lao | Line height ~1.6× — these scripts stack up AND down heavily. Roboto clips diacritics; ship a Thai-specific font. |
| Devanagari / Indic | ~1.3× line height. Prefer `Noto Sans Devanagari` / `Noto Sans Tamil` / etc. |

In Compose, use `TextStyle(lineHeight = …)` and `FontFamily` per-locale. On XML, use `values-<locale>/` overrides for text styles. On Flutter, ship locale-specific `fontFamily` and `height` values in your `textTheme`.

### String externalization per platform

- **Android Views / Compose**: `res/values/strings.xml` + `res/values-<locale>/strings.xml`. Use `<plurals>` for counts, not `String.format` with if-statements. Use `<string-array>` for ordered lists that need translation.
- **Flutter**: `flutter_localizations` + ARB files. Run `flutter gen-l10n`. Use the generated `AppLocalizations.of(context)!.someString`.

### Layout elasticity

German / Finnish / Russian strings are often 30–50% longer than English; Chinese / Japanese are often 40% shorter. Components must accommodate both:

- Buttons and chips should allow wrapping to two lines or truncate with ellipsis, not overflow the container.
- Navigation bar / rail labels should use `maxLines = 1` with `overflow = TextOverflow.Ellipsis` and a reasonable font size (M3 default `labelMedium` 12sp works for most languages; German compounds may need `labelSmall` 11sp).
- Form fields: leave 30% horizontal padding headroom for label expansion.

### Plurals

Don't use `"$n items"` — many languages have more than two plural forms (Russian has 4, Arabic 6).

**Android**: `<plurals>` in `strings.xml`:
```xml
<plurals name="n_items">
    <item quantity="one">%d item</item>
    <item quantity="other">%d items</item>
</plurals>
```
Use: `resources.getQuantityString(R.plurals.n_items, count, count)`.

**Flutter**: ICU plural syntax in ARB:
```json
{
  "nItems": "{count, plural, =0{No items} =1{1 item} other{{count} items}}"
}
```

### Date / time / number formatting

Always use platform locale-aware formatters:
- Android: `DateTimeFormatter.ofLocalizedDate(FormatStyle.MEDIUM)`, `NumberFormat.getInstance()`.
- Flutter: `intl` package — `DateFormat.yMMMMd(locale)`, `NumberFormat.decimalPattern(locale)`.

Never `"$day/$month/$year"` — that's wrong in locales that use `.` separators, `year-month-day` order, or Arabic-Indic digits.

### Do's

- Externalize every string from day one, even pre-i18n. Retrofitting later is expensive.
- Test with a long pseudo-locale (Android emulator → Developer options → Pseudolocales → `en-XA` for accented expansion, `ar-XB` for RTL).

### Don'ts

- Don't concatenate translated strings with `+`. Build full sentences per locale; grammar varies.
- Don't use English as a fallback for untranslated keys in production — it looks broken in RTL. Use the default resource fallback chain and keep it complete.
