# Compose screen-implementation scaffolds

Canonical screen shell + abstract-term → M3-component mapping + navigation wiring patterns for Jetpack Compose.

## Screen shell (canonical)

Every new screen should follow this structure. `Scaffold` wires the M3 chrome (top app bar, bottom bar, FAB, snackbar host) with correct insets and surface color.

```kotlin
package com.app.<feature>

import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Add
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun <Feature>Screen(
    onNavigateBack: () -> Unit = {},
    // ... other callbacks / state hoists
) {
    val scrollBehavior = TopAppBarDefaults.enterAlwaysScrollBehavior()

    Scaffold(
        modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection),
        topBar = {
            TopAppBar(
                title = { Text("<Title>") },
                navigationIcon = {
                    IconButton(onClick = onNavigateBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back")
                    }
                },
                scrollBehavior = scrollBehavior,
            )
        },
        floatingActionButton = { /* optional FAB */ },
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding),
        ) {
            // ... feature content
        }
    }
}
```

## Abstract-term → M3 component mapping

When the user's spec uses an abstract term, pick the concrete M3 component like this. If two options apply, surface them in the plan — don't decide silently.

| User's term | M3 component | Notes |
|---|---|---|
| "button" (primary CTA) | `Button` (filled) | Only ONE filled button per screen. |
| "secondary button" | `OutlinedButton` | Companion to filled. |
| "tertiary / low-emphasis button" | `TextButton` | Low emphasis. |
| "tonal button" | `FilledTonalButton` | Secondary container color. |
| "icon button" | `IconButton` (± `Filled`/`FilledTonal`/`Outlined` variants) | Always add `contentDescription`. |
| "FAB" / "floating action button" | `FloatingActionButton` | One per screen, constructive action. |
| "FAB with label" | `ExtendedFloatingActionButton` | Use when the verb adds clarity. |
| "FAB menu" (creates multiple item types) | `FloatingActionButtonMenu` (M3 Expressive, 1.4.0+) | See `../../m3-design/references/expressive.md`. |
| "top app bar" | `TopAppBar` (small / center-aligned / medium / large) | Small is the default. |
| "bottom nav" | `NavigationBar` with `NavigationBarItem` | 3–5 destinations. |
| "nav rail" | `NavigationRail` | Medium window size class and up. |
| "nav drawer" | `ModalNavigationDrawer` (modal) / `PermanentNavigationDrawer` (expanded+) | |
| "tab bar" | `PrimaryTabRow` / `SecondaryTabRow` | 2–6 tabs. |
| "search" | `SearchBar` with expand-to-view behavior | Or `AppBarWithSearch` in material3 1.5.0-alpha*. |
| "card" | `Card` (filled default), `ElevatedCard`, `OutlinedCard` | Filled is the default. |
| "list" (simple items) | `LazyColumn` of `ListItem` composables | Use `supportingContent` / `leadingContent` / `trailingContent`. |
| "list of cards" | `LazyColumn` of `Card` items | Default `Card(Filled)`; add `Modifier.clickable` for tappable cards. |
| "grid / feed" | `LazyVerticalGrid(GridCells.Adaptive(minSize = 180.dp))` | Adaptive columns. |
| "dialog" | `AlertDialog` | Basic dialogs only; full-screen tasks use full-screen routes. |
| "bottom sheet" | `ModalBottomSheet` (modal) / `BottomSheetScaffold` (standard) | Modal for actions; standard for persistent surfaces. |
| "date picker" | `DatePicker` (inside `DatePickerDialog`) | For single-date selection. |
| "date range picker" | `DateRangePicker` (inside `DatePickerDialog`) | For check-in/check-out. |
| "time picker" | `TimePicker` or `TimeInput` | Inside an `AlertDialog` (no dedicated dialog yet). |
| "calendar" (browsable month/week/day view) | **Custom composable required — M3 doesn't ship a browsable calendar**. See "Calendar implementations" below. |
| "snackbar" | `SnackbarHost` in `Scaffold(snackbarHost = ...)` | Coroutine-driven `.showSnackbar(...)`. |
| "chip" (filter) | `FilterChip` | |
| "chip" (input — e.g., email recipient) | `InputChip` | With `onClick` for remove (trailing `Close` icon). |
| "chip" (suggestion) | `SuggestionChip` | |
| "chip" (assist / action) | `AssistChip` | |
| "slider" | `Slider` / `RangeSlider` | |
| "switch" / "toggle" | `Switch` | For on/off state that applies immediately. |
| "checkbox" (in a list / form) | `Checkbox` (`TriStateCheckbox` for indeterminate) | |
| "radio" | `RadioButton` (inside `.selectable` modifier group) | |
| "progress bar" | `LinearProgressIndicator` / `CircularProgressIndicator` | Determinate or indeterminate. |
| "badge" (on an icon) | `BadgedBox` wrapping the icon | |

## Calendar implementations (M3 doesn't ship one)

**M3 does NOT have a first-class "browsable calendar with month/week/day navigation"**. Options:

1. **Custom composable** — build using `LazyRow` of days + `SegmentedButton` for month/week/day mode + `DatePicker`-style date cells. Moderate effort.
2. **Community library** — `com.kizitonwose.calendar:compose:<current>` ([kizitonwose/Calendar](https://github.com/kizitonwose/Calendar)) is the most-used Compose calendar library. Well-maintained, supports week/month modes, heatmaps, multi-select.
3. **Use `DatePicker` or `DateRangePicker`** — if the actual need is date *selection*, these might suffice even though they're single-view (calendar month grid only).

In the plan, surface all three options so the user chooses based on their need.

## Navigation wiring

### Compose Navigation

If the project uses `androidx.navigation.compose`:

```kotlin
// In the app-level NavHost (usually AppNavigation.kt / NavGraph.kt):
NavHost(navController, startDestination = "welcome") {
    composable("welcome") {
        WelcomeScreen(onOpenShiftCalendar = { navController.navigate("shift-calendar") })
    }
    composable("shift-calendar") {          // <-- new destination added by implementation
        ShiftCalendarScreen(onNavigateBack = { navController.popBackStack() })
    }
}
```

Identify the app's `NavHost` during planning; the `[MODIFIED]` file in your plan is where the `composable(...)` entry is added.

### Activity-based entry point

If the user says "open from WelcomeActivity" and the app isn't Compose-Nav-only:

```kotlin
// In WelcomeActivity or a composable inside it:
Button(onClick = {
    startActivity(Intent(context, ShiftCalendarActivity::class.java))
}) { Text("Open calendar") }
```

Plus `AndroidManifest.xml` needs the new `<activity android:name=".ShiftCalendarActivity"/>` entry — **flag this, don't edit silently**. Show the user the exact XML to add.

## Theme-token hygiene (non-negotiable)

Every visual property in the new code uses theme tokens. Examples of the RIGHT patterns:

```kotlin
// Color
Surface(color = MaterialTheme.colorScheme.surfaceContainerHigh) { /* ... */ }
Text("Hello", color = MaterialTheme.colorScheme.onSurface)

// Typography — use the scale
Text("Title", style = MaterialTheme.typography.titleLarge)

// Shape — use the scale
Card(shape = MaterialTheme.shapes.medium) { /* ... */ }

// If the project has brand-extended tokens (e.g., TeamHubTheme.typography.shiftTime),
// USE them — this skill's job is to be theme-aware, not to restart from M3 defaults.
```

NEVER emit in new code:
- `Color(0xFF...)` / `Color.White` / `Color.Black` — use role tokens.
- `fontSize = 20.sp` inline — use `style = MaterialTheme.typography.X`.
- `RoundedCornerShape(14.dp)` — use `MaterialTheme.shapes.X`.
- `elevation = 4.dp` — use `Modifier.shadow` only when building a custom surface.

## Mock-data discipline

When the spec implies data that isn't specified ("a list of cards each with 2 lines of random content"), emit placeholder content with a visible TODO:

```kotlin
val mockItems = remember {
    listOf(
        "First card title" to "First card supporting line",
        "Second card title" to "Second card supporting line",
        // TODO(m3-implement): replace mock data with real source
    )
}

LazyColumn { items(mockItems) { (title, body) -> /* Card with title + body */ } }
```

Flag the TODO in the report so the user knows where to hook up the real state.

## Example: mapping a full spec

User spec:
> "Implement a new screen opened from WelcomeActivity. This screen should have a calendar component as header with month / week / day options for navigation and selection, a FAB with + icon, and a list of cards each written with random 2 lines."

Plan:

| Spec element | M3 mapping |
|---|---|
| "new screen opened from WelcomeActivity" | Add `ShiftCalendarScreen` composable; wire `Intent`-based open from `WelcomeActivity` OR (if Compose Nav) add `composable("shift-calendar")` to `NavHost`. |
| "calendar as header with month/week/day navigation" | **Decision needed** — no first-class M3 component. Options: (A) custom composable, (B) `kizitonwose/Calendar` library, (C) swap to `DatePicker` if selection is all that's needed. |
| "FAB with + icon" | `FloatingActionButton` with `Icons.Default.Add`, `contentDescription = "Add"`. |
| "list of cards, 2 lines each" | `LazyColumn` of `Card` (filled) with two `Text` lines — mock data inline with `// TODO(m3-implement)` marker. |
| "open from WelcomeActivity" | `[MODIFIED] WelcomeActivity.kt` — add a button/entry that navigates to the new screen. `[FLAG]` manifest entry if an Activity-based nav is used. |
