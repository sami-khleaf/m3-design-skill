# M3 Expressive (2025+)

Material 3 Expressive is an **expansion** of Material Design 3 announced at Google I/O 2025. It is **not** "Material 4" — existing M3 theming, color roles, and typography continue to work. Expressive adds new components, an expanded shape library, a physics-based motion system, and refined defaults for some existing components to enable more emotional, high-energy UI.

Before recommending any Expressive API, verify the user's target platform supports it — **availability differs widely** between Compose (most complete), Android Views/MDC (partial), and Flutter (framework support is paused; community packages only).

## Table of contents

- [Platform availability matrix](#platform-availability-matrix)
- [Motion system (MotionScheme)](#motion-system-motionscheme)
- [MaterialShapes library](#materialshapes-library)
- [New components](#new-components)
  - [Button group](#button-group)
  - [Split button](#split-button)
  - [FAB menu](#fab-menu)
  - [Loading indicator (Expressive)](#loading-indicator-expressive)
  - [Floating toolbar / docked toolbar](#floating-toolbar--docked-toolbar)
  - [Carousels](#carousels)
  - [Wide navigation rail](#wide-navigation-rail)
  - [Expressive list items](#expressive-list-items)
  - [App bar with search](#app-bar-with-search)
- [Updated defaults on existing components](#updated-defaults-on-existing-components)
- [When to use Expressive](#when-to-use-expressive)

---

## Platform availability matrix

Use this table to set expectations before prescribing an API. Versions as of mid-2026.

| Component / API | Compose (material3) | Android Views (MDC) | Flutter |
|---|---|---|---|
| `MotionScheme` (standard/expressive) | Stable in 1.5.0-alpha15+, implementation rolled into components in 1.4.0 | partial (some component motion) | ❌ |
| `MaterialShapes` library | 1.4.0-alpha10+ (still alpha in 1.5.0 line — ⚠️ experimental) | partial tokens | ❌ |
| **Button group** | 1.5.0-alpha09+ | `MaterialButtonGroup` in 1.13.0+ | ❌ framework · community pkg (`button_group_m3e`) |
| **Split button** | `SplitButton` 1.4.0+ | `MaterialSplitButton` in 1.13.0+ | ❌ framework · community pkg (`m3e_buttons`) |
| **FAB menu** | `FloatingActionButtonMenu` 1.4.0+ | ❌ | ❌ framework · community |
| **Loading indicator** | `LoadingIndicator` 1.4.0+ | `LoadingIndicator` 1.13.0+ | ❌ framework |
| **Floating toolbar** | `HorizontalFloatingToolbar` / `VerticalFloatingToolbar` 1.5.0-alpha06+ | `FloatingToolbarLayout` 1.13.0+ | ❌ |
| **Docked toolbar** | ❌ (use `BottomAppBar`) | `DockedToolbarLayout` 1.13.0+ | ❌ |
| **Carousels** | `HorizontalMultiBrowseCarousel`, `HorizontalUncontainedCarousel`, `HorizontalCenteredHeroCarousel` (stable 1.5.0-alpha11+) | ❌ | `CarouselView` (Flutter 3.24+, not full Expressive) |
| **Wide navigation rail** | `WideNavigationRail` 1.5.0-alpha14+ | ❌ | ❌ |
| **Expressive list items** | 1.5.0-alpha11+ | ❌ | ❌ |
| **App bar with search** | `AppBarWithSearch` 1.5.0-alpha02+ (replaces `TopSearchBar`) | ❌ | ❌ |
| **New menu APIs** (toggleable/selectable items, groups) | 1.5.0-alpha09+ | ❌ | ❌ |

**Flutter users**: as of the framework statement from the Flutter team (2025), M3 Expressive is not actively being developed in the Flutter framework. Material and Cupertino libraries are being decoupled into standalone packages; Expressive work will land there later. For now, either (a) accept that your Flutter app will stay on classic M3 components, or (b) pull in community packages (`m3e_buttons`, `button_group_m3e`) — with the caveat that these are unofficial and maintenance/quality varies.

**Stable vs alpha (Compose)**: `material3:1.4.0` (Sep 2025) is the last stable that shipped a chunk of Expressive. `material3:1.5.0-alpha*` carries the bulk of newer APIs (ButtonGroup, FloatingToolbar, WideNavigationRail, AppBarWithSearch, new menu APIs). Recommending alpha APIs is fine for greenfield apps that can track alphas, but flag the status — API can shift between alphas.

---

## Motion system (MotionScheme)

Expressive replaces arbitrary easing/duration with a **spring-based motion scheme**. Components read their motion from `MaterialTheme.motionScheme` rather than calling raw `tween` / `cubicBezier`.

### Schemes

Two named schemes at the top level — choose once per theme:

- `MotionScheme.standard()` — calmer springs, more damped. Default. Use for productivity apps, utilities, dense UI.
- `MotionScheme.expressive()` — bouncier, more energetic springs. Use for consumer/media/creative apps where motion personality matters.

### Tokens

Each scheme exposes 6 spring specs across two axes × three speeds:

| Axis | Use for | Fast | Default | Slow |
|---|---|---|---|---|
| **Spatial** (size, position) | Layout changes, enter/exit, translate | `fastSpatialSpec` | `defaultSpatialSpec` | `slowSpatialSpec` |
| **Effects** (color, opacity, alpha) | Fades, color cross-fades, highlight | `fastEffectsSpec` | `defaultEffectsSpec` | `slowEffectsSpec` |

Rule of thumb:
- Moving something that takes up space → Spatial.
- Changing how something looks without moving → Effects.

Example component usage from the library: the bottom sheet uses **fast-effects** to hide or collapse, and **default-spatial** to expand.

### Compose API

```kotlin
// Theme setup
MaterialTheme(
    colorScheme = scheme,
    typography  = AppTypography,
    motionScheme = MotionScheme.expressive(),   // or .standard()
) { /* content */ }

// Using tokens in a custom component
val density = LocalDensity.current
val offset by animateDpAsState(
    targetValue = if (expanded) 120.dp else 0.dp,
    animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec(),
)
```

Access in modifiers:
```kotlin
// From a Modifier.Node
val scheme = currentValueOf(MotionTheme.LocalMotionScheme)
```

### Do's and don'ts — motion

**Do**
- Pick one scheme (`standard` or `expressive`) at the theme level and commit to it. Mixing produces inconsistent feel.
- Use `fast*` for micro-interactions (<200 ms feel), `default*` for standard transitions, `slow*` for deliberate/cinematic moments.

**Don't**
- Don't hand-spec `spring(dampingRatio = …, stiffness = …)` for every animation — those are ad hoc numbers; use the scheme so theming propagates.
- Don't use spatial specs for pure color/alpha changes. The overshoot of a spring is wrong for a fade.

---

## MaterialShapes library

Classic M3 had 5 shape tokens on a corner-radius scale (extraSmall through extraLarge). Expressive adds a library of ~35 **named polygonal shapes** (`MaterialShapes.*`) that are full `RoundedPolygon` objects — they support **morphing** between each other for expressive animations.

### Available shapes (`androidx.compose.material3.MaterialShapes`)

Examples from the library: `Circle`, `Square`, `Slanted`, `Arch`, `Fan`, `Arrow`, `SemiCircle`, `Oval`, `Pill`, `Triangle`, `Diamond`, `ClamShell`, `Pentagon`, `Gem`, `Sunny`, `VerySunny`, `Cookie4Sided`, `Cookie6Sided`, `Cookie7Sided`, `Cookie9Sided`, `Cookie12Sided`, `Ghost-ish`, `Flower`, `Burst`, `Boom`, `SoftBurst`, `Puffy`, `PuffyDiamond`, `Pixel4`, `Pixel9` — plus others. Consult the current `MaterialShapes` reference for the complete, exact list; the set has grown through alpha releases.

### How to use

```kotlin
import androidx.compose.material3.MaterialShapes

// Clip something to a polygonal shape
Box(
    modifier = Modifier
        .size(96.dp)
        .background(
            color = MaterialTheme.colorScheme.primaryContainer,
            shape = MaterialShapes.Cookie9Sided.toShape(),
        ),
)

// Morph between two shapes (useful for selection / press feedback)
val morph = remember { Morph(start = MaterialShapes.Square, end = MaterialShapes.Clover) }
val progress by animateFloatAsState(if (selected) 1f else 0f)
Box(Modifier.size(64.dp).clip(MorphedShape(morph, progress)))
```

`toShape()` converts a `RoundedPolygon` into a Compose `Shape` you can pass anywhere a shape is accepted (backgrounds, cards, clips). Morphing is what unlocks the "shape-shifting" feel of Expressive.

### Core corner scale — what changed

The classic shape scale (extraSmall=4 / small=8 / medium=12 / large=16 / extraLarge=28) **still exists and is the default** for most components. Two tweaks under Expressive:

- Many component defaults moved to rounder shapes (e.g., buttons trend pill-shaped on press/select).
- "Fully rounded" now resolves to a `CornerSize(50.dp)`-equivalent "full" token rather than a literal 50% — aligns with the RoundedPolygon-based pill.

### Do's and don'ts — shapes

**Do**
- Use polygonal shapes sparingly for hero moments: a selected nav indicator, a FAB on a splash, a decorative profile avatar.
- Keep body UI (buttons, cards, text fields) on the regular shape scale to maintain consistency.

**Don't**
- Don't apply `Cookie12Sided`/`Burst` to frequent UI — novelty turns to noise.
- Don't morph shapes on user input that happens dozens of times per screen; reserve for genuine state transitions.

---

## New components

### Button group

Groups 2–5 related buttons into a connected cluster. Visually similar to segmented buttons but distinct in role: **button groups are for actions**, segmented buttons are for selection.

Connected behavior: on press, the pressed button grows slightly and its neighbors squish away — a signature Expressive interaction that communicates group membership.

**Use when**
- You have 2–5 equally-weighted actions that belong together (e.g., text formatting Bold / Italic / Underline; media controls Prev / Play / Next).
- The user may invoke several of them in quick succession.

**Compose** (`material3:1.5.0-alpha09+`, experimental):
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
ButtonGroup(
    overflowIndicator = { menuState -> /* overflow button */ },
) {
    customItem(buttonGroupContent = {
        FilledIconButton(onClick = { /* bold */ }) { Icon(Icons.Default.FormatBold, contentDescription = "Bold") }
    }, menuContent = { /* item for overflow */ })
    customItem(buttonGroupContent = { /* italic */ }, menuContent = { /* ... */ })
    customItem(buttonGroupContent = { /* underline */ }, menuContent = { /* ... */ })
}
```

**XML (MDC 1.13.0+)**:
```xml
<com.google.android.material.button.MaterialButtonGroup
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    app:innerCornerSize="4dp"
    app:overflowMode="menu">
    <com.google.android.material.button.MaterialButton
        style="@style/Widget.Material3.Button.IconButton.Filled"
        app:icon="@drawable/ic_format_bold" android:contentDescription="@string/bold"/>
    <!-- more -->
</com.google.android.material.button.MaterialButtonGroup>
```

**Flutter**: no framework widget. Community `button_group_m3e` exists — use with the caveat that it's third-party.

**Do**
- Use for action clusters; show ≤5 at rest and overflow the rest into a menu.
- Let neighbors animate (squish) on press — don't disable the motion.

**Don't**
- Don't use for single-select (that's segmented buttons).
- Don't mix filled and outlined variants inside one group.

---

### Split button

A two-segment button where the **leading** segment is a primary action and the **trailing** segment opens a menu of alternatives. Think GitHub's "Clone" + dropdown, or a Save / Save As pattern.

**Use when**
- There's a clear primary action, plus 2–4 related variants that would clutter the UI as separate buttons.
- The user rarely needs the alternatives but you don't want to hide them entirely behind an overflow.

**Compose** (`material3:1.4.0+`):
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
var menuOpen by remember { mutableStateOf(false) }
SplitButtonLayout(
    leadingButton = {
        SplitButtonDefaults.LeadingButton(onClick = { /* Save */ }) {
            Text("Save")
        }
    },
    trailingButton = {
        SplitButtonDefaults.TrailingButton(
            checked = menuOpen,
            onCheckedChange = { menuOpen = it },
        ) {
            Icon(
                imageVector = if (menuOpen) Icons.Default.KeyboardArrowUp else Icons.Default.KeyboardArrowDown,
                contentDescription = "More save options",
            )
        }
    },
)
DropdownMenu(expanded = menuOpen, onDismissRequest = { menuOpen = false }) {
    DropdownMenuItem(text = { Text("Save as…") }, onClick = { /* ... */; menuOpen = false })
    DropdownMenuItem(text = { Text("Save a copy") }, onClick = { /* ... */; menuOpen = false })
}
```

**XML (MDC 1.13.0+)**:
```xml
<com.google.android.material.button.MaterialSplitButton
    android:layout_width="wrap_content"
    android:layout_height="wrap_content">
    <Button
        style="?attr/materialSplitButtonLeadingFilledStyle"
        android:id="@+id/save"
        android:text="@string/save"/>
    <Button
        style="?attr/materialSplitButtonTrailingFilledStyle"
        android:id="@+id/save_menu"
        android:contentDescription="@string/more_save_options"/>
</com.google.android.material.button.MaterialSplitButton>
```

**Do**
- Make the primary action's label clear on its own — the menu shouldn't change what "Save" means.
- Keep the menu to 2–5 items.

**Don't**
- Don't use a split button where the alternatives would be better as a segmented button, tab, or settings toggle.
- Don't hide destructive actions in the split menu; those deserve explicit confirmation, not a dropdown.

---

### FAB menu

A FAB that, when tapped, expands into a small vertical stack of related actions. Think of the compose FAB that reveals "Email", "Chat", "Call" options.

**Use when**
- The primary constructive action has 3–5 common variants that are worth surfacing together.
- Users prefer picking from a small set over going through a dialog.

**Compose** (`material3:1.4.0+`, experimental):
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
var fabExpanded by remember { mutableStateOf(false) }
FloatingActionButtonMenu(
    expanded = fabExpanded,
    button = {
        ToggleFloatingActionButton(
            checked = fabExpanded,
            onCheckedChange = { fabExpanded = it },
        ) {
            Icon(
                imageVector = if (fabExpanded) Icons.Default.Close else Icons.Default.Add,
                contentDescription = if (fabExpanded) "Close menu" else "Create",
            )
        }
    },
) {
    FloatingActionButtonMenuItem(onClick = { /* email */; fabExpanded = false }, icon = { Icon(Icons.Default.Email, null) }, text = { Text("Email") })
    FloatingActionButtonMenuItem(onClick = { /* chat */;  fabExpanded = false }, icon = { Icon(Icons.Default.Chat, null) },  text = { Text("Chat") })
    FloatingActionButtonMenuItem(onClick = { /* call */;  fabExpanded = false }, icon = { Icon(Icons.Default.Call, null) },  text = { Text("Call") })
}
```

**Do**
- Keep items ≤ 5. Beyond that, users lose the shortcut value.
- Use `ToggleFloatingActionButton` for the trigger so the expanded state has a clear close affordance.

**Don't**
- Don't put the primary action *inside* the menu — the FAB itself should perform the primary. The menu is for variants.

---

### Loading indicator (Expressive)

An animated indicator for brief loading moments (1–4 seconds) that feels more alive than a plain spinner — it morphs between shapes using the MaterialShapes library.

**Use when**
- A short, known-unknown wait (fetching, re-rendering).
- You want personality during a brief pause without blocking interaction elsewhere.

**Compose** (`material3:1.4.0+`):
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
LoadingIndicator(
    modifier = Modifier.size(48.dp),
    // Uses MotionScheme for morphing cadence and MaterialShapes for shape set.
)

// Determinate variant
LoadingIndicator(progress = { uploadFraction })
```

**XML (MDC 1.13.0+)**: `com.google.android.material.loadingindicator.LoadingIndicator`.

**Do**
- Use the Expressive indicator where a classic spinner would feel flat (brand moments, hero loaders).
- Use `showDelay` / `minHideDelay` (available in some versions) to avoid flash-on-fast-loads.

**Don't**
- Don't replace every `CircularProgressIndicator` with this one. Use for moments where character adds value.
- Don't use for long or unbounded tasks (>~4 s); switch to a determinate bar or skeleton.

---

### Floating toolbar / docked toolbar

A toolbar that **floats above content** on its own surface (not edge-to-edge like a top/bottom app bar). Comes in horizontal and vertical orientations; docked variant stays pinned to an edge.

**Use when**
- Tool-heavy screens (image/video editor, drawing, map filters) where a persistent set of tools is needed but shouldn't consume a full bar row.
- The tools should move with content or follow a scroll.

**Compose** (`material3:1.5.0-alpha06+`, experimental):
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
HorizontalFloatingToolbar(
    expanded = true,
    leadingContent = { Icon(Icons.Default.FormatBold, contentDescription = "Bold") },
    trailingContent = { Icon(Icons.Default.MoreVert, contentDescription = "More") },
    content = {
        IconButton(onClick = { /* italic */ }) { Icon(Icons.Default.FormatItalic, contentDescription = "Italic") }
        IconButton(onClick = { /* underline */ }) { Icon(Icons.Default.FormatUnderlined, contentDescription = "Underline") }
    },
)
```

**XML (MDC 1.13.0+)**:
- Floating: `com.google.android.material.floatingtoolbar.FloatingToolbarLayout`
- Docked: `com.google.android.material.dockedtoolbar.DockedToolbarLayout`

**Do**
- Use when you have 3–7 persistent tools and want them visible over content.
- Collapse/morph on scroll if the toolbar obstructs content.

**Don't**
- Don't use floating toolbars as primary navigation. Navigation is a separate pattern (bar/rail/drawer).
- Don't stack a floating toolbar with a bottom app bar — pick one.

---

### Carousels

A scrollable row of content items with M3-prescribed layouts. Three variants in Compose (all stable as of `material3:1.5.0-alpha11+`):

- `HorizontalMultiBrowseCarousel` — multiple fully-visible items at once; items shrink slightly near edges to hint at scroll. Great for browsing media posters, product cards.
- `HorizontalUncontainedCarousel` — items flow past the screen edge without size change. Editorial / hero content.
- `HorizontalCenteredHeroCarousel` (1.4.0) — one large centered item with smaller items peeking on either side.

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
HorizontalMultiBrowseCarousel(
    state = rememberCarouselState { items.size },
    preferredItemWidth = 186.dp,
    itemSpacing = 8.dp,
) { i ->
    Card(modifier = Modifier.size(186.dp, 200.dp)) {
        AsyncImage(model = items[i].url, contentDescription = items[i].title)
    }
}
```

**XML**: no equivalent M3 carousel component — a `RecyclerView` with `SnapHelper` and custom layout manager is the workaround.

**Flutter**: `CarouselView` (Flutter 3.24+). Similar in spirit but does not implement every M3 Expressive variant.

**Do**
- Pick `MultiBrowse` for grids of comparable items, `Uncontained` for magazine-style content, `CenteredHero` for "today's pick".
- Add generous item spacing; Expressive carousels breathe.

**Don't**
- Don't use a carousel where a vertical list would serve the user better (reading, scanning).

---

### Wide navigation rail

A wider navigation rail variant for tablets and foldables that can include both icon + full label and a header FAB. Part of M3's adaptive navigation continuum (bar → rail → wide rail → drawer).

**Compose** (`material3:1.5.0-alpha14+`, experimental):
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
WideNavigationRail(
    header = { /* logo, FAB */ },
) {
    destinations.forEachIndexed { i, (label, outlined, filled) ->
        WideNavigationRailItem(
            selected = i == selected,
            onClick  = { selected = i },
            icon     = { Icon(if (i == selected) filled else outlined, null) },
            label    = { Text(label) },
        )
    }
}
```

**Do**
- Use on medium/expanded window sizes where a standard `NavigationRail` feels too narrow for labels.

**Don't**
- Don't use on phones — it's too wide to coexist with meaningful content.

---

### Expressive list items

A richer list item with **segmented visual styling** — the tappable row can present distinct sections with subtle dividers and stronger interaction feedback. Part of the Expressive drive to make dense lists feel more tactile.

**Compose** (`material3:1.5.0-alpha11+`, experimental). API surface evolves across alphas; check the current release notes.

**Do**
- Consider for lists where items have multiple distinct regions (content + metadata + actions).

**Don't**
- Don't blindly replace all `ListItem` usage. Classic `ListItem` remains the correct default for most cases.

---

### App bar with search

Unifies a top app bar with an integrated expand-to-search interaction. Replaces the earlier `TopSearchBar` composable as of `material3:1.5.0-alpha02+`.

Use when a screen needs both an app bar identity and a prominent search entry point.

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
AppBarWithSearch(
    title = { Text("Inbox") },
    navigationIcon = { IconButton(onClick = { /* nav */ }) { Icon(Icons.Default.Menu, null) } },
    actions = { IconButton(onClick = { /* ... */ }) { Icon(Icons.Default.Refresh, null) } },
    // expands into a search view on tap
)
```

---

## Updated defaults on existing components

Under Expressive, some existing components gained refined defaults — subtle but worth verifying when migrating:

- **Buttons** — press interaction now includes a **spring-based radius squish** (the button briefly rounds more on press); shape can morph on toggleable states.
- **NavigationBar / NavigationRail** — **active label color changed from `onSurface` to `secondary`** (Compose 1.4.0). If you overrode colors manually before 1.4.0, re-review.
- **Medium FAB** — a new size between small (40 dp) and default (56 dp).
- **Menus** — redesigned to use a visible gap between the anchor and the menu ("mind the gap"), plus new item types: toggleable items, selectable items with supporting text, grouped items.
- **Bottom sheets** — use `fastEffects` motion when hiding/collapsing and `defaultSpatial` when expanding. No API change for consumers, but feel differs.
- **DragHandle** — `VerticalDragHandle` composable + `DragHandleSizes` / `DragHandleColors` / `DragHandleShapes` tokens available from `material3:1.4.0`.
- **TextField (secure variants)** — `SecureTextField` / `OutlinedSecureTextField` (`material3:1.4.0`) — purpose-built for passwords/PII with secure obfuscation; prefer over manual `PasswordVisualTransformation` where available.
- **Text auto-size** — `Text.autoSize` parameter (`material3:1.4.0`) lets `Text` pick a size within a range to fit its container. Useful for hero headlines and responsive cards.

---

## When to use Expressive

Expressive is not automatic — you opt into it through component choice and the `MotionScheme.expressive()` scheme. Don't apply it indiscriminately.

**Lean into Expressive when**
- The product's brand is consumer, creative, media, or social.
- Personality, delight, and emotional engagement move the needle.
- The user is on a phone (Android 16+) where the system feel is already Expressive.

**Hold back when**
- The product is enterprise, finance, productivity, or safety-critical — calm, predictable motion is an asset, not a liability.
- Accessibility-first users (reduced motion, high contrast) make up a large portion of the audience. Always honor `Settings.Global.TRANSITION_ANIMATION_SCALE` / `MediaQuery.accessibleNavigation` and provide reduced-motion fallbacks.
- You're on Flutter today — the framework doesn't ship Expressive yet. Don't pretend it does; stick with the classic M3 components in `references/flutter.md` and note the gap to stakeholders.

### The honest take

Expressive is genuinely useful — the motion scheme and shape library solve real problems (arbitrary easing values, repetitive rectangular UI) — but it's also the area of M3 that moves fastest and has the widest platform disparity. Tell users what stable means (`material3:1.4.0`), what's alpha (`1.5.0-alpha*`), and what isn't there at all (Flutter framework). Don't write code referencing experimental APIs without an opt-in annotation (`@OptIn(ExperimentalMaterial3ExpressiveApi::class)`) — missing it is a compile error in Compose.
