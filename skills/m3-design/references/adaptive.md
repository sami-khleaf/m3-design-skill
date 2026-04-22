# Adaptive Layouts & Canonical Layouts

How to build UIs that look right on phone, foldable, tablet, ChromeOS, and desktop — using M3's canonical layouts (list-detail, supporting pane, feed), window size classes, and posture awareness. Compose has the most mature first-party support; Android Views and Flutter require more manual work.

## Table of contents

- [Mental model](#mental-model)
- [Window size classes](#window-size-classes)
- [Device posture & foldables](#device-posture--foldables)
- [The three canonical layouts](#the-three-canonical-layouts)
  - [List-detail](#list-detail)
  - [Supporting pane](#supporting-pane)
  - [Feed](#feed)
- [Adaptive navigation (bar → rail → drawer)](#adaptive-navigation-bar--rail--drawer)
- [Compose — Material 3 Adaptive library](#compose--material-3-adaptive-library)
- [Android Views / XML](#android-views--xml)
- [Flutter](#flutter)
- [Cross-platform honesty](#cross-platform-honesty)

---

## Mental model

Adaptive UI is driven by **window size**, not device type. "Tablet" is not a layout decision — a phone in landscape, a foldable unfolded, and a desktop window at 700 dp all share the *medium* class and deserve the same response.

Three things drive the layout:

1. **Window size class** — how much horizontal room do I have *right now* (not what hardware this is)?
2. **Posture** — is the device flat, tabletop (hinge horizontal), book (hinge vertical), etc.? Only meaningful on foldables.
3. **Input mode** — touch, mouse, stylus. Material components accommodate all three, but cursor affordances (hover, scrollbars) only appear when relevant.

Adaptive *is not* "tablet mode". It's a continuous design response: fewer panes on compact, more panes on expanded, nav bar → rail → drawer as width grows, graceful fallback of multi-pane layouts into single-pane navigation when space is tight.

---

## Window size classes

The authoritative breakpoints (Jetpack `WindowSizeClass` / Material 3 guidelines):

| Class | Width (dp) | Height (dp) | Typical device & orientation |
|---|---|---|---|
| **Compact** | `< 600` | any | Phone portrait |
| **Medium** | `≥ 600` and `< 840` | any | Phone landscape, small tablet portrait, foldable unfolded |
| **Expanded** | `≥ 840` and `< 1200` | any | Tablet, foldable large |
| **Large** | `≥ 1200` and `< 1600` | any | Large tablet, small desktop window |
| **Extra-large** | `≥ 1600` | any | Desktop, large external display |

**Large** and **Extra-large** are recent additions (Compose `material3-adaptive:1.2.0+`). Older code only branched on compact/medium/expanded — if you find that, extend rather than replace so nothing regresses.

### Recommended layout response per class

| Class | Panes | Navigation | Margins | Max content width |
|---|---|---|---|---|
| Compact | 1 | Nav bar (bottom) | 16 dp | — |
| Medium | 1–2 | Nav rail | 24 dp | — |
| Expanded | 2 | Nav rail or wide rail | 24 dp | ~840 dp (body) |
| Large | 2–3 | Nav drawer (persistent) | 32 dp | ~1040 dp |
| Extra-large | 2–3 + | Nav drawer | 32 dp | ~1200 dp |

**Don't** let body content use the full width at Large/Extra-large — long line lengths kill readability. Constrain text columns to ~60–80 characters.

---

## Device posture & foldables

Postures matter when the device folds. The key states:

- **Flat** — fully open or fully closed; treat like a non-folding device at that window size.
- **Half-opened** — hinge is at 90° or similar; likely laid on a surface. Two subtypes:
  - **Tabletop** (hinge horizontal) — top half becomes a "display surface", bottom half a "control surface". Classic example: video on top, controls on bottom.
  - **Book** (hinge vertical) — two pages of reading; think ebook reader.

In Compose, posture is exposed via `WindowAdaptiveInfo.posture`, which holds a list of `HingeInfo`:

```kotlin
val info = currentWindowAdaptiveInfo()
val posture = info.posture
val isTabletop = posture.isTabletop
val isBook     = posture.isBookPosture
```

Every hinge has `bounds: Rect` (screen coordinates), `isFlat: Boolean`, and `orientation: VERTICAL/HORIZONTAL`. You can use `bounds` to **avoid drawing content across the hinge** (the `PaneScaffoldDirective.excludedBounds` parameter does this automatically in `ListDetailPaneScaffold`).

**Rule of thumb**: `tabletop` posture should move primary content above the hinge and secondary controls below. `book` posture is a natural fit for list-detail (list on left page, detail on right page).

---

## The three canonical layouts

M3 defines three canonical layouts. Pick based on **what relationship the content has**, not on screen size — the layout adapts the same relationship across sizes.

### List-detail

**Relationship**: a list of peer items, each with additional information to view.

**Examples**: email inbox + message, contact list + profile, file browser + preview, search results + detail.

**Anatomy**: two panes. Optional third pane (supporting) appears on very wide screens.

**Behavior by size**:
- **Compact / Medium** — one pane visible at a time. Selecting an item from the list navigates to the detail; back returns to the list.
- **Expanded+** — both panes side-by-side (typically list ~40%, detail ~60%). Selecting a list item updates the detail pane in place without navigation.
- **Transition** — when rotating from expanded to compact while a detail is open, the detail pane takes the screen (user keeps context). When rotating back, both reappear with the current selection highlighted.

**When NOT to use**
- Secondary content is independent or equally important (use supporting pane or tabs instead).
- List items don't produce a detail view (it's just a list — use a plain scrollable list).

### Supporting pane

**Relationship**: one primary content area, with a **supporting** panel whose content is only meaningful *in relation to* the primary content.

**Examples**: document + comments/reviewer panel, video player + related videos, map + filters/overlay controls, editor + tools palette.

**Anatomy**: main pane (2/3 width on expanded, full width on compact) + supporting pane (1/3 width on expanded, or a bottom/side sheet on compact).

**Behavior by size**:
- **Compact** — main content full-screen. Supporting content opens as a modal bottom sheet or side sheet, accessed via a button.
- **Medium** — both visible, roughly 50/50.
- **Expanded+** — main ~70%, supporting ~30%.

**When NOT to use**
- Secondary content makes sense on its own (then it's its own screen, not a supporting pane).
- Content has a master-detail relationship (use list-detail instead).

### Feed

**Relationship**: many equivalent peer items that users scan and browse.

**Examples**: news feed, photo grid, product catalog, social timeline.

**Anatomy**: single scrolling container with a grid of items. Emphasis comes from varying item size (cards that span 2 cols, hero items that span full width).

**Behavior by size**:
- **Compact** — single column (feels like a list).
- **Medium** — 2 columns.
- **Expanded+** — 3+ columns; adapts to available width rather than fixed counts.

**When NOT to use**
- Content has a strong hierarchy (use list-detail).
- Content is tightly sequential / step-based (use a full-screen wizard).

---

## Adaptive navigation (bar → rail → drawer)

Navigation components change as window size grows. M3's canonical mapping:

| Window size class | Nav component |
|---|---|
| Compact | `NavigationBar` (bottom) |
| Medium | `NavigationRail` (left) |
| Expanded | `NavigationRail`, or `WideNavigationRail` when label legibility matters |
| Large | `PermanentNavigationDrawer` (persistent) |
| Extra-large | `PermanentNavigationDrawer` |

On Android with Compose, `NavigationSuiteScaffold` applies this mapping automatically. On Flutter you switch manually based on `MediaQuery.sizeOf()`. On Android Views you wire it up yourself with the three separate widgets.

**The tabletop posture exception**: when a foldable is in tabletop posture, navigation goes on the bottom half regardless of size class — the top half is for content. Compose's `NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(...)` handles this.

---

## Compose — Material 3 Adaptive library

First-party, most complete implementation. Three artifacts:

```kotlin
dependencies {
    // Core primitives: WindowAdaptiveInfo, Posture, HingeInfo
    implementation("androidx.compose.material3.adaptive:adaptive:1.2.0")            // stable (Oct 2025)
    // ThreePaneScaffold, ListDetailPaneScaffold, SupportingPaneScaffold
    implementation("androidx.compose.material3.adaptive:adaptive-layout:1.2.0")
    // Navigable* variants with predictive back
    implementation("androidx.compose.material3.adaptive:adaptive-navigation:1.2.0")
    // NavigationSuiteScaffold (bar/rail/drawer auto-switcher)
    implementation("androidx.compose.material3:material3-adaptive-navigation-suite:1.5.0-alpha17")

    // Alpha line for cutting-edge: drag-to-resize, reflow/levitate strategies, Large/XL support
    // implementation("androidx.compose.material3.adaptive:adaptive:1.3.0-alpha10")
    // implementation("androidx.compose.material3.adaptive:adaptive-layout:1.3.0-alpha10")
    // implementation("androidx.compose.material3.adaptive:adaptive-navigation:1.3.0-alpha10")
}
```

### Window info primitives

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
val info: WindowAdaptiveInfo = currentWindowAdaptiveInfo()
val sizeClass = info.windowSizeClass
val posture   = info.posture

// Width check
val isExpandedOrWider = sizeClass.isWidthAtLeastBreakpoint(WIDTH_DP_EXPANDED_LOWER_BOUND)

// Foldable check
val isBook     = posture.isBookPosture
val isTabletop = posture.isTabletop
```

**Migration note (1.3.0-alpha10+)**: `currentWindowAdaptiveInfo()` is being deprecated in favor of a V2. When you see both, use V2 for new code.

### NavigationSuiteScaffold (adaptive navigation)

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveNavigationSuiteApi::class)
@Composable
fun MainScaffold() {
    var destination by rememberSaveable { mutableStateOf(AppDestination.HOME) }

    NavigationSuiteScaffold(
        navigationSuiteItems = {
            AppDestination.entries.forEach { d ->
                item(
                    selected = d == destination,
                    onClick  = { destination = d },
                    icon     = { Icon(if (d == destination) d.filledIcon else d.outlinedIcon, contentDescription = stringResource(d.labelRes)) },
                    label    = { Text(stringResource(d.labelRes)) },
                )
            }
        },
    ) {
        when (destination) {
            AppDestination.HOME      -> HomeScreen()
            AppDestination.FAVORITES -> FavoritesScreen()
            AppDestination.SHOPPING  -> ShoppingScreen()
            AppDestination.PROFILE   -> ProfileScreen()
        }
    }
}
```

The scaffold automatically picks `NavigationBar` (compact or tabletop), `NavigationRail` (medium/expanded), or `PermanentNavigationDrawer` (large+).

#### Forcing a specific type at certain widths

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveNavigationSuiteApi::class)
val adaptiveInfo = currentWindowAdaptiveInfo()
val customLayoutType = with(adaptiveInfo) {
    if (windowSizeClass.isWidthAtLeastBreakpoint(WIDTH_DP_EXPANDED_LOWER_BOUND)) {
        NavigationSuiteType.NavigationDrawer   // use drawer starting at Expanded, not waiting for Large
    } else {
        NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(adaptiveInfo)
    }
}

NavigationSuiteScaffold(
    layoutType = customLayoutType,
    navigationSuiteItems = { /* ... */ },
) { /* content */ }
```

### ListDetailPaneScaffold (canonical list-detail)

Use the **Navigable variant** — it integrates predictive back automatically:

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
@Composable
fun InboxListDetail() {
    val navigator = rememberListDetailPaneScaffoldNavigator<String>()

    NavigableListDetailPaneScaffold(
        navigator = navigator,
        listPane = {
            AnimatedPane {
                MessageList(
                    messages = messages,
                    onSelect = { id ->
                        navigator.scope.launch {
                            navigator.navigateTo(ListDetailPaneScaffoldRole.Detail, id)
                        }
                    },
                )
            }
        },
        detailPane = {
            AnimatedPane {
                val id = navigator.currentDestination?.contentKey
                if (id != null) MessageDetail(id = id) else EmptyDetailPlaceholder()
            }
        },
    )
}
```

`navigator.navigateTo(role, key)` suspends; the scaffold animates between single-pane and dual-pane transitions using the motion scheme.

**Back behavior**: by default, back pops until the scaffold value changes (e.g., closes the detail pane on compact, goes back to the list). Override with `backNavigationBehavior = BackNavigationBehavior.PopUntilContentChange` if you want classic single-step back.

#### Drag-to-resize (1.1.0+)

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
val expansionState = rememberPaneExpansionState(
    anchors = listOf(
        PaneExpansionAnchor.Proportion(0.25f),
        PaneExpansionAnchor.Proportion(0.5f),
        PaneExpansionAnchor.Proportion(0.75f),
    )
)

NavigableListDetailPaneScaffold(
    navigator = navigator,
    listPane = { /* ... */ },
    detailPane = { /* ... */ },
    expansionState = expansionState,    // enables drag-to-resize between list and detail
)

// In a pane, to attach the drag handle:
Modifier.paneExpansionDraggable(expansionState, interactionSource = remember { MutableInteractionSource() })
```

### SupportingPaneScaffold

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
@Composable
fun EditorWithPalette() {
    val navigator = rememberSupportingPaneScaffoldNavigator()

    NavigableSupportingPaneScaffold(
        navigator = navigator,
        mainPane = {
            AnimatedPane { DocumentCanvas() }
        },
        supportingPane = {
            AnimatedPane { ToolsPalette() }
        },
    )
}

// To reveal the supporting pane programmatically (e.g., on compact):
LaunchedEffect(wantTools) {
    if (wantTools) navigator.navigateTo(SupportingPaneScaffoldRole.Supporting)
    else           navigator.navigateBack()
}
```

### Feed layout (LazyVerticalGrid, adaptive)

```kotlin
LazyVerticalGrid(
    columns = GridCells.Adaptive(minSize = 180.dp),   // columns auto-fit
    contentPadding = PaddingValues(16.dp),
    horizontalArrangement = Arrangement.spacedBy(8.dp),
    verticalArrangement = Arrangement.spacedBy(8.dp),
) {
    // Full-width header
    item(span = { GridItemSpan(maxLineSpan) }) {
        Text("Latest", style = MaterialTheme.typography.headlineSmall)
    }
    // Variable-span hero card
    item(span = { GridItemSpan(maxLineSpan) }) {
        HeroCard(items.first())
    }
    // Regular grid items
    items(items.drop(1)) { item ->
        FeedCard(item)
    }
}
```

`GridCells.Adaptive(minSize)` is the right default for most feeds — columns fit to the minSize and the count adjusts with width, so you get 1 column on compact and 4+ on expanded automatically.

### Adaptation strategies (1.2.0+)

When horizontal space isn't enough for all requested panes, the scaffold chooses a strategy:

- **Hide** (default) — hide the lowest-priority pane; the navigator tracks it.
- **Reflow** — stack the hidden pane below the visible one, so the user can scroll to it.
- **Levitate** — float the hidden pane as a popup over the primary (optional scrim).

Pass `adaptStrategies = ThreePaneScaffoldDefaults.adaptStrategies(secondaryPaneAdaptStrategy = ...)` to customize.

### Predictive back (Android 14+)

The `Navigable*` variants handle predictive back automatically. If you build a custom adaptive scaffold, wrap it with `ThreePaneScaffoldPredictiveBackHandler(navigator)` — it provides the peek animation as the user drags the back gesture.

---

## Android Views / XML

**M3 canonical-layout APIs are Compose-only.** On Views you assemble equivalents manually:

### List-detail via SlidingPaneLayout

```xml
<androidx.slidingpanelayout.widget.SlidingPaneLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/sliding_pane"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <!-- List pane -->
    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/list"
        android:layout_width="280dp"
        android:layout_height="match_parent"
        android:layout_weight="1"/>

    <!-- Detail pane -->
    <androidx.fragment.app.FragmentContainerView
        android:id="@+id/detail_container"
        android:layout_width="300dp"
        android:layout_height="match_parent"
        android:layout_weight="1"/>
</androidx.slidingpanelayout.widget.SlidingPaneLayout>
```

`SlidingPaneLayout` shows both panes when there's room (≥ 580 dp combined) and slides the detail over the list on narrow screens.

### Window size class on Views

Use `androidx.window:window` + the compat WindowSizeClass helper:

```kotlin
val metrics = WindowMetricsCalculator.getOrCreate().computeCurrentWindowMetrics(activity)
val widthDp = metrics.bounds.width() / resources.displayMetrics.density
val sizeClass = WindowWidthSizeClass.compute(widthDp)
```

Branch your layout / nav swap on `sizeClass`.

### Adaptive navigation on Views

No `NavigationSuiteScaffold` equivalent — you swap components manually in onConfigurationChanged or via resource qualifiers (`layout/`, `layout-w600dp/`, `layout-w840dp/`).

```
res/
├── layout/          # compact — activity_main.xml with BottomNavigationView
├── layout-w600dp/   # medium — activity_main.xml with NavigationRailView
└── layout-w840dp/   # expanded — activity_main.xml with NavigationView (persistent drawer)
```

Reassemble the activity on config change to swap (or use `Activity.recreate()` if simpler).

### Foldable support on Views

Use `WindowInfoTracker.getOrCreate(context).windowLayoutInfo(activity)` to observe `FoldingFeature` — the hinge-aware primitive. It gives you bounds and `State.HALF_OPENED` / `FLAT` plus `Orientation.HORIZONTAL/VERTICAL` so you can layout around the hinge in list-detail.

### Honest status

If your Views app seriously needs canonical layouts, consider a **Compose island** for just those screens and keep the rest in Views. The Compose adaptive library is the right tool and the XML side is never going to catch up.

---

## Flutter

Flutter used to have two official paths — the `flutter_adaptive_scaffold` package and `LayoutBuilder` + `MediaQuery` — but the package path is no longer a safe default. Neither approach maps 1:1 to M3's canonical layouts — you build the pattern yourself.

### `flutter_adaptive_scaffold` — **discontinued**

The `flutter_adaptive_scaffold` package on pub.dev (publisher `flutter.dev`, last published version `0.3.3+1`) is now **officially marked discontinued** by the Flutter team with the banner "This project has been discontinued, and will not receive further updates."

**Recommendation:** Don't start new projects on this package. If an existing project depends on it, it still works for the breakpoints it covers, but plan a migration path to a maintained alternative or hand-rolled adaptive code. Community packages exist; evaluate maintenance and test coverage before adopting.

```dart
import 'package:flutter_adaptive_scaffold/flutter_adaptive_scaffold.dart';

AdaptiveScaffold(
  destinations: const [
    NavigationDestination(icon: Icon(Icons.inbox_outlined),  selectedIcon: Icon(Icons.inbox),  label: 'Inbox'),
    NavigationDestination(icon: Icon(Icons.send_outlined),   selectedIcon: Icon(Icons.send),   label: 'Sent'),
    NavigationDestination(icon: Icon(Icons.archive_outlined),selectedIcon: Icon(Icons.archive),label: 'Archive'),
  ],
  selectedIndex: selectedIndex,
  onSelectedIndexChange: (i) => setState(() => selectedIndex = i),

  // Body per breakpoint — small gets one pane, medium+ gets two panes via secondaryBody
  smallBody: (ctx) => InboxList(),
  body: (ctx) => InboxList(),
  smallSecondaryBody: AdaptiveScaffold.emptyBuilder,  // hide secondary on compact
  secondaryBody: (ctx) => MessageDetail(),
);
```

Breakpoints (`Breakpoints.small / medium / mediumLarge / large / extraLarge`) align with M3 window size classes.

### Manual adaptive layout

```dart
class AdaptiveInbox extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final w = MediaQuery.sizeOf(context).width;
    if (w < 600) {
      // Compact: full-screen list or detail via Navigator
      return const InboxListScreen();
    } else if (w < 1200) {
      // Medium/Expanded: list + detail side by side
      return Scaffold(
        body: Row(children: [
          const SizedBox(width: 360, child: InboxList()),
          const VerticalDivider(width: 1),
          const Expanded(child: MessageDetail()),
        ]),
      );
    } else {
      // Large: nav drawer + list + detail
      return Scaffold(
        body: Row(children: [
          const SizedBox(width: 280, child: PermanentDrawer()),
          const VerticalDivider(width: 1),
          const SizedBox(width: 360, child: InboxList()),
          const VerticalDivider(width: 1),
          const Expanded(child: MessageDetail()),
        ]),
      );
    }
  }
}
```

Use `LayoutBuilder` instead of `MediaQuery` when the widget is inside a constrained region (e.g., a dialog or a pane) — `LayoutBuilder` reflects the *available* size, `MediaQuery` reflects the *window* size.

### Feed layout in Flutter

```dart
GridView.builder(
  gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
    maxCrossAxisExtent: 300,   // columns fit at min 300dp each
    mainAxisSpacing: 8,
    crossAxisSpacing: 8,
    childAspectRatio: 1.0,
  ),
  itemCount: items.length,
  itemBuilder: (ctx, i) => FeedCard(items[i]),
);
```

`SliverGridDelegateWithMaxCrossAxisExtent` is Flutter's `GridCells.Adaptive` — cells auto-fit, no hardcoded column counts.

### Foldable / posture awareness

```dart
// Physical display (two screens of a foldable)
final display = View.of(context).display;
// Window region (what your app actually has)
final window  = MediaQuery.sizeOf(context);
```

Flutter does not ship a first-party hinge API. The `dual_screen` plugin (community) and `display_feature` data from `MediaQuery.of(context).displayFeatures` expose hinges if the platform reports them. Use `displayFeatures` to avoid drawing content across a hinge:

```dart
final hinges = MediaQuery.of(context).displayFeatures
    .where((f) => f.type == DisplayFeatureType.fold || f.type == DisplayFeatureType.hinge);
```

### Honest status

Flutter can build list-detail, supporting pane, and feed patterns — but you're the one writing the adaptive scaffold every time. There's no one-line `ListDetailPaneScaffold` equivalent. For serious adaptive work, plan the additional scaffolding time into the project estimate.

---

## Cross-platform honesty

| Capability | Compose | Views / XML | Flutter |
|---|---|---|---|
| First-class canonical layouts | ✅ (material3-adaptive) | ❌ (manual with SlidingPaneLayout) | ❌ (`flutter_adaptive_scaffold` is discontinued — hand-rolled only) |
| List-detail with predictive back | ✅ (NavigableListDetailPaneScaffold) | ❌ (manual) | ❌ |
| Supporting pane scaffold | ✅ | ❌ | ❌ (manual) |
| Adaptive navigation (bar/rail/drawer auto-switch) | ✅ (NavigationSuiteScaffold) | ❌ (resource qualifiers + manual) | ❌ (manual; no maintained first-party equivalent) |
| Drag-to-resize panes | ✅ (1.1.0+) | ❌ | ❌ |
| Reflow / Levitate strategies | ✅ (1.2.0+) | ❌ | ❌ |
| Hinge / posture API | ✅ (Posture, HingeInfo) | ✅ (`FoldingFeature` via androidx.window) | ⚠️ (`MediaQuery.displayFeatures`, basic) |
| Large / Extra-large window classes | ✅ (1.2.0+) | ⚠️ (manual branching) | ⚠️ (manual branching) |

### Recommendation

- **New Android app with adaptive requirements** → Compose + `material3-adaptive`. No contest.
- **Existing Views app** → introduce Compose islands for canonical layouts; leave the rest in Views.
- **Flutter** → `flutter_adaptive_scaffold` is discontinued, so plan to roll your own with `LayoutBuilder` + `MediaQuery` + `GridView`. Budget extra time for the adaptive layer that Compose gives you for free.

---

## Common mistakes

1. **Branching on device type instead of window size.** `if (isTablet)` is wrong — the same user can run your app in a 600 dp window on a desktop. Always branch on `windowSizeClass`.
2. **Hard-coding column counts in a feed.** Use `GridCells.Adaptive(minSize)` / `SliverGridDelegateWithMaxCrossAxisExtent(maxCrossAxisExtent:)`.
3. **Letting body content stretch to full width on large screens.** Wrap in a `Box(Modifier.widthIn(max = 840.dp))` / `ConstrainedBox(maxWidth: 840)` for reading-heavy content.
4. **Locking orientation on foldables.** `SystemChrome.setPreferredOrientations(...)` in Flutter / `android:screenOrientation="portrait"` in the manifest causes letterboxing when the device unfolds. Don't do it.
5. **Treating tabletop posture like a regular landscape window.** The hinge is a real physical line on screen; content that crosses it looks broken. Use `PaneScaffoldDirective.excludedBounds` (Compose) or split content above/below the hinge (manually elsewhere).
6. **Navigating with the list-detail navigator for single-screen tasks.** If the detail is a separate task (e.g., editing a contact), use regular navigation — not `navigator.navigateTo(Detail, …)` — so the back stack reflects the user's intent.
