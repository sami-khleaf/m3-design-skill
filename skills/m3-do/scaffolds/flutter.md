# Flutter screen-implementation scaffolds

New-screen scaffolding for a Flutter Material 3 project.

## Screen shell (canonical)

```dart
// lib/features/<feature>/<feature>_screen.dart
import 'package:flutter/material.dart';

class MyFeatureScreen extends StatelessWidget {
  const MyFeatureScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('My feature'),
        // M3 default: surface color + surfaceTint on scroll; don't override unless necessary.
      ),
      body: _MyFeatureBody(),
      floatingActionButton: FloatingActionButton(
        onPressed: () { /* primary action */ },
        child: const Icon(Icons.add),
      ),
    );
  }
}

class _MyFeatureBody extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    // ... feature content
    return const Center(child: Text('content'));
  }
}
```

For stateful screens (most non-trivial screens), use `StatefulWidget` + `State<...>`.

## Abstract-term → M3 widget mapping (Flutter)

| User's term | Flutter widget |
|---|---|
| "button" (primary) | `FilledButton` (or `ElevatedButton` if standing on busy background) |
| "secondary button" | `OutlinedButton` |
| "text button" | `TextButton` |
| "tonal button" | `FilledButton.tonal(...)` |
| "icon button" | `IconButton` (± `.filled` / `.filledTonal` / `.outlined` constructors) |
| "FAB" | `FloatingActionButton` |
| "FAB with label" | `FloatingActionButton.extended` |
| "top app bar" | `AppBar` (inside `Scaffold(appBar:)`); use `SliverAppBar.medium`/`.large` for large collapsing variants |
| "bottom nav" | `NavigationBar` with `NavigationDestination` items (not `BottomNavigationBar` — that's M2) |
| "nav rail" | `NavigationRail` with `NavigationRailDestination` |
| "nav drawer" | `NavigationDrawer` with `NavigationDrawerDestination` |
| "tabs" | `TabBar` + `TabBarView` (inside `DefaultTabController`) |
| "search" | `SearchAnchor` + `SearchBar` (expand-to-view built in) |
| "card" | `Card` (filled default), `Card.outlined(...)`, `Card.filled(...)` (Flutter 3.22+) |
| "list" | `ListView.builder` with `ListTile` items |
| "list of cards" | `ListView.builder` with `Card` items (wrap in `InkWell` for tappable cards) |
| "grid / feed" | `GridView.builder(gridDelegate: SliverGridDelegateWithMaxCrossAxisExtent(maxCrossAxisExtent: 300))` |
| "chip" | `ActionChip` / `FilterChip` / `InputChip` / `ChoiceChip` |
| "text field" | `TextField` / `TextFormField` inside a `Form` |
| "switch" | `Switch` / `SwitchListTile` |
| "checkbox" | `Checkbox` / `CheckboxListTile` |
| "radio" | `Radio<T>` / `RadioListTile<T>` |
| "slider" | `Slider` / `RangeSlider` |
| "progress" | `LinearProgressIndicator` / `CircularProgressIndicator` |
| "dialog" | `showDialog(context, builder: (_) => AlertDialog(...))` |
| "bottom sheet" | `showModalBottomSheet(context, ..., showDragHandle: true, builder: ...)` |
| "date picker" | `showDatePicker(context, firstDate, lastDate)` |
| "date range picker" | `showDateRangePicker(...)` |
| "time picker" | `showTimePicker(context, initialTime)` |
| "snackbar" | `ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: ..., behavior: SnackBarBehavior.floating))` |
| "carousel" | `CarouselView` (Flutter 3.24+) |
| "calendar" (browsable) | **Not shipped with full month/week/day modes** — see "Calendar implementations" below |

## Calendar implementations (Flutter)

M3 Flutter has `showDatePicker` + `CalendarDatePicker` (single-month calendar, embeddable), but no browsable multi-view (month/week/day) widget. Options:

1. **`CalendarDatePicker`** — embeddable month-grid calendar. Good for "pick a date inline".
2. **`TableCalendar` (community)** — `table_calendar` package on pub.dev, supports week/month/2-week modes, customizable styling.
3. **Custom widget** — build with `PageView` + day grid for month, `ListView` for week/day views.

Surface the options in the plan — don't decide silently.

## Navigation wiring

### Built-in `Navigator`

If the app uses plain `Navigator.push`:

```dart
// In the entry-point widget (e.g., WelcomeScreen):
FilledButton(
  onPressed: () {
    Navigator.of(context).push(
      MaterialPageRoute(builder: (_) => const MyFeatureScreen()),
    );
  },
  child: const Text('Open my feature'),
),
```

### Named routes

If the app uses named routes on `MaterialApp`:

```dart
// MaterialApp routes declaration — [MODIFIED]:
MaterialApp(
  routes: {
    '/welcome': (_) => const WelcomeScreen(),
    '/my-feature': (_) => const MyFeatureScreen(),    // <-- added
  },
);

// Usage from WelcomeScreen:
Navigator.of(context).pushNamed('/my-feature');
```

### `go_router`

If the app uses `go_router`:

```dart
// router.dart — [MODIFIED]:
final router = GoRouter(
  routes: [
    GoRoute(path: '/welcome', builder: (_, __) => const WelcomeScreen()),
    GoRoute(path: '/my-feature', builder: (_, __) => const MyFeatureScreen()),  // <-- added
  ],
);

// Usage:
context.go('/my-feature');  // or context.push('/my-feature') for a stack push
```

Identify the nav pattern during planning; the `[MODIFIED]` file in your plan is whichever router file needs the new route.

## Theme-token hygiene (non-negotiable)

Every color / typography / shape reference reads from `Theme.of(context)`:

```dart
// Color
Container(color: Theme.of(context).colorScheme.surfaceContainerHighest);
Text('Hello', style: TextStyle(color: Theme.of(context).colorScheme.onSurface));

// Typography — use the scale via textTheme
Text('Title', style: Theme.of(context).textTheme.titleLarge);

// Shape — use theme card theme / dialog theme etc. rather than hand-rolling borders
Card( /* uses ThemeData.cardTheme.shape automatically */ );
```

NEVER emit in new code:
- `Colors.blue` / `Color(0xFF...)` — use `Theme.of(context).colorScheme.X`.
- `TextStyle(fontSize: 20)` — use `Theme.of(context).textTheme.X`.
- `RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))` — use theme shape or project-level shape constants.
- `elevation: 4` on M3 widgets — use M3 tonal-elevation defaults; set `scrolledUnderElevation: 3` on `AppBar` if needed.

## State / data hygiene

If the spec mentions data (list of cards, calendar events), and the user hasn't provided the source, emit mock data inline with a TODO:

```dart
// TODO(m3-implement): replace mock data with real source (Riverpod / Bloc / API)
final mockItems = [
  (title: 'First item', subtitle: 'Description line one'),
  (title: 'Second item', subtitle: 'Description line two'),
];
```

## Example: mapping a full spec

User spec:
> "Implement a new screen opened from WelcomeActivity. This screen should have a calendar component as header with month / week / day options, a FAB with + icon, and a list of cards each with random 2 lines."

Note: "WelcomeActivity" is Android phrasing; on Flutter this maps to a `WelcomeScreen` widget.

| Spec element | Flutter mapping |
|---|---|
| "new screen opened from Welcome" | New `MyFeatureScreen` widget; add route to router (`MaterialApp` / `go_router`); add button in `WelcomeScreen` that navigates. |
| "calendar with month/week/day" | **Decision needed** — `CalendarDatePicker` (month only), `table_calendar` package (all modes), custom widget. Surface all three. |
| "FAB with + icon" | `FloatingActionButton(onPressed: ..., child: const Icon(Icons.add))` |
| "list of cards, 2 lines" | `ListView.builder` of `Card` → `Column` → `Text` (title) + `Text` (subtitle) with theme typography roles. Mock data inline with TODO. |
