# Adaptive layouts in Jetpack Compose

Compose recipes for M3 canonical layouts and adaptive navigation. For the design guidance (list-detail vs supporting pane vs feed, window size classes, foldable posture, cross-platform matrix), see the sibling `adaptive.md`. For classic M3 Compose recipes, see `compose.md`. For Expressive recipes, see `compose-expressive.md`.

---

Compose is the strongest platform for M3 canonical layouts — use the `material3-adaptive` library rather than rolling your own. Full design guidance (when to use list-detail vs supporting pane vs feed, window size classes, posture, cross-platform matrix) lives in `adaptive.md`; this section has the Compose-specific recipes.

### Library versions

- `androidx.compose.material3.adaptive:adaptive:1.2.0` (stable, Oct 2025)
- `androidx.compose.material3.adaptive:adaptive-layout:1.2.0`
- `androidx.compose.material3.adaptive:adaptive-navigation:1.2.0`
- `androidx.compose.material3:material3-adaptive-navigation-suite:1.5.0-alpha17`
- Alpha line: `1.3.0-alpha10` — drag-to-resize, reflow/levitate strategies, Large / Extra-large support

### Window size & posture

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
val info = currentWindowAdaptiveInfo()
val sizeClass = info.windowSizeClass
val posture   = info.posture

val isExpandedOrWider = sizeClass.isWidthAtLeastBreakpoint(WIDTH_DP_EXPANDED_LOWER_BOUND)
val isTabletop        = posture.isTabletop
val isBook            = posture.isBookPosture
```

### NavigationSuiteScaffold (auto-switches nav bar / rail / drawer)

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveNavigationSuiteApi::class)
NavigationSuiteScaffold(
    navigationSuiteItems = {
        destinations.forEachIndexed { i, (label, outlined, filled) ->
            item(
                selected = i == selected,
                onClick  = { selected = i },
                icon     = { Icon(if (i == selected) filled else outlined, contentDescription = label) },
                label    = { Text(label) },
            )
        }
    },
) {
    when (selected) {
        0 -> HomeScreen()
        1 -> SearchScreen()
        2 -> ProfileScreen()
    }
}
```

To force a specific layout at a given width:

```kotlin
val adaptiveInfo = currentWindowAdaptiveInfo()
val layoutType = with(adaptiveInfo) {
    if (windowSizeClass.isWidthAtLeastBreakpoint(WIDTH_DP_EXPANDED_LOWER_BOUND))
        NavigationSuiteType.NavigationDrawer
    else
        NavigationSuiteScaffoldDefaults.calculateFromAdaptiveInfo(adaptiveInfo)
}
NavigationSuiteScaffold(layoutType = layoutType, navigationSuiteItems = { /* ... */ }) { /* ... */ }
```

### ListDetailPaneScaffold (list-detail canonical layout)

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

The `Navigable*` variants handle predictive back automatically.

### SupportingPaneScaffold

```kotlin
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
@Composable
fun EditorWithPalette() {
    val navigator = rememberSupportingPaneScaffoldNavigator()
    NavigableSupportingPaneScaffold(
        navigator = navigator,
        mainPane = { AnimatedPane { DocumentCanvas() } },
        supportingPane = { AnimatedPane { ToolsPalette() } },
    )
}
```

### Drag-to-resize (1.1.0+)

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
    expansionState = expansionState,
)

// Attach drag affordance in a pane:
Modifier.paneExpansionDraggable(expansionState, interactionSource = remember { MutableInteractionSource() })
```

### Feed layout (LazyVerticalGrid, adaptive)

```kotlin
LazyVerticalGrid(
    columns = GridCells.Adaptive(minSize = 180.dp),
    contentPadding = PaddingValues(16.dp),
    horizontalArrangement = Arrangement.spacedBy(8.dp),
    verticalArrangement = Arrangement.spacedBy(8.dp),
) {
    item(span = { GridItemSpan(maxLineSpan) }) {
        Text("Latest", style = MaterialTheme.typography.headlineSmall)
    }
    items(items) { item -> FeedCard(item) }
}
```

`GridCells.Adaptive(minSize)` auto-adjusts columns — 1 on compact, more as width grows. Use `GridItemSpan(maxLineSpan)` for full-width headers or hero cards.

---

