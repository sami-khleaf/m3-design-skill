# Material 3 in Flutter

Setup, theming, and canonical widget snippets for every M3 component in Flutter.

## Table of contents

- [Setup](#setup)
- [Theme definition](#theme-definition)
- [Dynamic color integration](#dynamic-color-integration)
- [Recipes: actions](#recipes-actions)
- [Recipes: containment](#recipes-containment)
- [Recipes: navigation](#recipes-navigation)
- [Recipes: selection](#recipes-selection)
- [Recipes: text input](#recipes-text-input)
- [Recipes: feedback](#recipes-feedback)
- [Adaptive navigation](#adaptive-navigation)
- [Expressive (2025+) — Flutter status](#expressive-2025--flutter-status)
- [M2 → M3 migration](#m2--m3-migration)

---

## Setup

`useMaterial3: true` is the default since Flutter 3.16. Use recent Flutter (≥ 3.19) for the full set of M3 components (SearchBar, date pickers, etc.).

### pubspec.yaml

```yaml
dependencies:
  flutter:
    sdk: flutter
  dynamic_color: ^1.8.1   # for Android 12+ wallpaper-based dynamic color (current as of 2026)
  google_fonts: ^6.2.1    # optional, for Roboto / brand typeface
```

---

## Theme definition

```dart
import 'package:flutter/material.dart';

const _brandSeed = Color(0xFF6750A4);

ThemeData buildTheme(Brightness brightness, [ColorScheme? dynamicScheme]) {
  final colorScheme = dynamicScheme ??
      ColorScheme.fromSeed(seedColor: _brandSeed, brightness: brightness);

  final base = ThemeData(
    useMaterial3: true,
    brightness: brightness,
    colorScheme: colorScheme,
  );

  return base.copyWith(
    textTheme: _typography(base.textTheme),
    appBarTheme: AppBarTheme(
      backgroundColor: colorScheme.surface,
      foregroundColor: colorScheme.onSurface,
      scrolledUnderElevation: 3,
      surfaceTintColor: colorScheme.surfaceTint,
      centerTitle: false,
    ),
    cardTheme: CardTheme(
      color: colorScheme.surfaceContainerHighest,
      elevation: 0,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
    ),
    filledButtonTheme: FilledButtonThemeData(
      style: FilledButton.styleFrom(
        minimumSize: const Size(0, 40),
        padding: const EdgeInsets.symmetric(horizontal: 24),
      ),
    ),
    snackBarTheme: SnackBarThemeData(
      behavior: SnackBarBehavior.floating,
      backgroundColor: colorScheme.inverseSurface,
      contentTextStyle: TextStyle(color: colorScheme.onInverseSurface),
      actionTextColor: colorScheme.inversePrimary,
    ),
  );
}

TextTheme _typography(TextTheme base) => base.copyWith(
  displayLarge:  base.displayLarge?.copyWith(fontSize: 57, height: 64/57),
  displayMedium: base.displayMedium?.copyWith(fontSize: 45, height: 52/45),
  // … (M3 defaults are already applied; only override if you deviate)
);
```

Use it:

```dart
MaterialApp(
  theme: buildTheme(Brightness.light),
  darkTheme: buildTheme(Brightness.dark),
  themeMode: ThemeMode.system,
  home: const HomeScreen(),
);
```

---

## Dynamic color integration

```dart
import 'package:dynamic_color/dynamic_color.dart';

class App extends StatelessWidget {
  const App({super.key});
  @override
  Widget build(BuildContext context) {
    return DynamicColorBuilder(
      builder: (lightDynamic, darkDynamic) => MaterialApp(
        theme:     buildTheme(Brightness.light, lightDynamic?.harmonized()),
        darkTheme: buildTheme(Brightness.dark,  darkDynamic?.harmonized()),
        themeMode: ThemeMode.system,
        home: const HomeScreen(),
      ),
    );
  }
}
```

`.harmonized()` tweaks accent hues to match the dynamic neutral, keeping the scheme coherent.

---

## Recipes: actions

### Buttons

```dart
FilledButton(onPressed: () {}, child: const Text('Save'))
FilledButton.tonal(onPressed: () {}, child: const Text('Share'))
ElevatedButton(onPressed: () {}, child: const Text('Details'))
OutlinedButton(onPressed: () {}, child: const Text('Cancel'))
TextButton(onPressed: () {}, child: const Text('Learn more'))

// With icon
FilledButton.icon(
  onPressed: () {},
  icon: const Icon(Icons.add),
  label: const Text('Add item'),
)
```

### Icon buttons

```dart
IconButton(icon: const Icon(Icons.favorite_border), onPressed: () {})

// Variants (Flutter 3.19+)
IconButton.filled(icon: const Icon(Icons.edit),  onPressed: () {})
IconButton.filledTonal(icon: const Icon(Icons.bookmark_border), onPressed: () {})
IconButton.outlined(icon: const Icon(Icons.share), onPressed: () {})

// Toggleable
IconButton(
  isSelected: liked,
  selectedIcon: const Icon(Icons.favorite),
  icon: const Icon(Icons.favorite_border),
  onPressed: () => setState(() => liked = !liked),
)
```

### FAB

```dart
FloatingActionButton(
  onPressed: () {},
  child: const Icon(Icons.add),
)

FloatingActionButton.small(onPressed: () {}, child: const Icon(Icons.add))
FloatingActionButton.large(onPressed: () {}, child: const Icon(Icons.add))

// Extended
FloatingActionButton.extended(
  onPressed: () {},
  icon: const Icon(Icons.add),
  label: const Text('Compose'),
)
```

Default container is `primaryContainer` in M3; customize via `backgroundColor`/`foregroundColor` or `FloatingActionButtonThemeData`.

### Segmented buttons

```dart
enum View { day, week, month }
View selected = View.week;

SegmentedButton<View>(
  segments: const [
    ButtonSegment(value: View.day,   label: Text('Day')),
    ButtonSegment(value: View.week,  label: Text('Week')),
    ButtonSegment(value: View.month, label: Text('Month')),
  ],
  selected: {selected},
  onSelectionChanged: (s) => setState(() => selected = s.first),
)
```

---

## Recipes: containment

### Cards

```dart
// Default (filled in M3)
Card(
  child: Padding(
    padding: const EdgeInsets.all(16),
    child: Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: const [
        Text('Title', style: TextStyle(fontSize: 22)),
        Text('Supporting text'),
      ],
    ),
  ),
)

// Variants (Flutter 3.22+)
Card.filled(child: /* ... */)
Card.outlined(child: /* ... */)
// Elevated: use default Card with elevation > 0
Card(elevation: 1, child: /* ... */)
```

### Dialogs

```dart
showDialog<void>(
  context: context,
  builder: (ctx) => AlertDialog(
    icon: const Icon(Icons.delete_outline),
    title: const Text('Discard draft?'),
    content: const Text('Your changes will be lost.'),
    actions: [
      TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Keep editing')),
      TextButton(onPressed: () { discard(); Navigator.pop(ctx); }, child: const Text('Discard')),
    ],
  ),
);
```

### Bottom sheets

```dart
// Modal
showModalBottomSheet<void>(
  context: context,
  isScrollControlled: true,
  showDragHandle: true,
  builder: (ctx) => SafeArea(
    child: Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        ListTile(leading: const Icon(Icons.link), title: const Text('Copy link'), onTap: () {}),
        ListTile(leading: const Icon(Icons.mail), title: const Text('Email'),    onTap: () {}),
      ],
    ),
  ),
);

// Standard (persistent)
Scaffold.of(context).showBottomSheet((ctx) => /* widget */);
```

### Lists

```dart
ListView.separated(
  itemCount: contacts.length,
  separatorBuilder: (_, __) => const Divider(),
  itemBuilder: (ctx, i) => ListTile(
    leading: CircleAvatar(child: Text(contacts[i].initials)),
    title: Text(contacts[i].name),
    subtitle: Text(contacts[i].email),
    trailing: const Icon(Icons.chevron_right),
    onTap: () {},
  ),
);
```

### Dividers

```dart
const Divider()                      // 16dp inset default
const Divider(indent: 72)            // after leading avatar
const VerticalDivider()
```

---

## Recipes: navigation

### Top app bar (AppBar)

```dart
Scaffold(
  appBar: AppBar(
    leading: IconButton(icon: const Icon(Icons.arrow_back), onPressed: () {}),
    title: const Text('Inbox'),
    actions: [
      IconButton(icon: const Icon(Icons.search), onPressed: () {}),
    ],
  ),
  body: /* ... */,
);
```

**Center-aligned**: `AppBar(centerTitle: true, ...)`.

**Medium / Large** (collapsing): use `SliverAppBar.medium` / `SliverAppBar.large` inside a `CustomScrollView`:

```dart
CustomScrollView(
  slivers: [
    SliverAppBar.large(title: const Text('Library')),
    SliverList(delegate: SliverChildBuilderDelegate(
      (_, i) => ListTile(title: Text('Item $i')),
      childCount: 50,
    )),
  ],
);
```

### Bottom app bar

```dart
Scaffold(
  body: /* ... */,
  bottomNavigationBar: BottomAppBar(
    child: Row(children: [
      IconButton(icon: const Icon(Icons.format_bold),   onPressed: () {}),
      IconButton(icon: const Icon(Icons.format_italic), onPressed: () {}),
      const Spacer(),
    ]),
  ),
  floatingActionButton: FloatingActionButton(onPressed: () {}, child: const Icon(Icons.send)),
  floatingActionButtonLocation: FloatingActionButtonLocation.endContained,
);
```

### Navigation bar

```dart
NavigationBar(
  selectedIndex: index,
  onDestinationSelected: (i) => setState(() => index = i),
  destinations: const [
    NavigationDestination(
      icon: Icon(Icons.home_outlined),
      selectedIcon: Icon(Icons.home),
      label: 'Home',
    ),
    NavigationDestination(
      icon: Icon(Icons.search),
      selectedIcon: Icon(Icons.search),
      label: 'Search',
    ),
    NavigationDestination(
      icon: Icon(Icons.library_books_outlined),
      selectedIcon: Icon(Icons.library_books),
      label: 'Library',
    ),
  ],
)
```

Wire into Scaffold: `bottomNavigationBar: NavigationBar(...)`.

### Navigation rail

```dart
Row(children: [
  NavigationRail(
    selectedIndex: index,
    onDestinationSelected: (i) => setState(() => index = i),
    leading: FloatingActionButton.small(onPressed: () {}, child: const Icon(Icons.add)),
    destinations: const [
      NavigationRailDestination(icon: Icon(Icons.home_outlined),         selectedIcon: Icon(Icons.home),          label: Text('Home')),
      NavigationRailDestination(icon: Icon(Icons.search),                selectedIcon: Icon(Icons.search),        label: Text('Search')),
      NavigationRailDestination(icon: Icon(Icons.library_books_outlined),selectedIcon: Icon(Icons.library_books), label: Text('Library')),
    ],
  ),
  const VerticalDivider(thickness: 1, width: 1),
  Expanded(child: /* main content */),
]);
```

### Navigation drawer

```dart
Scaffold(
  drawer: NavigationDrawer(
    selectedIndex: index,
    onDestinationSelected: (i) { setState(() => index = i); Navigator.pop(context); },
    children: const [
      Padding(padding: EdgeInsets.fromLTRB(28, 16, 16, 10), child: Text('Mail', style: TextStyle(fontSize: 14))),
      NavigationDrawerDestination(icon: Icon(Icons.inbox_outlined), selectedIcon: Icon(Icons.inbox), label: Text('Inbox')),
      NavigationDrawerDestination(icon: Icon(Icons.star_border),    selectedIcon: Icon(Icons.star),  label: Text('Starred')),
      Divider(indent: 28, endIndent: 28),
      NavigationDrawerDestination(icon: Icon(Icons.archive_outlined), selectedIcon: Icon(Icons.archive), label: Text('Archive')),
    ],
  ),
);
```

### Tabs

```dart
DefaultTabController(
  length: 3,
  child: Scaffold(
    appBar: AppBar(
      title: const Text('Details'),
      bottom: const TabBar(tabs: [
        Tab(text: 'Overview'),
        Tab(text: 'Reviews'),
        Tab(text: 'Specs'),
      ]),
    ),
    body: const TabBarView(children: [OverviewTab(), ReviewsTab(), SpecsTab()]),
  ),
);
```

### Search

```dart
SearchAnchor.bar(
  barHintText: 'Search',
  suggestionsBuilder: (context, controller) async {
    final q = controller.text;
    final results = await runSearch(q);
    return results.map((r) => ListTile(
      leading: const Icon(Icons.history),
      title: Text(r),
      onTap: () => controller.closeView(r),
    ));
  },
)
```

---

## Recipes: selection

### Chips

```dart
// Assist
ActionChip(
  avatar: const Icon(Icons.event),
  label: const Text('Add to calendar'),
  onPressed: () {},
)

// Filter
FilterChip(
  label: const Text('Available'),
  selected: available,
  onSelected: (v) => setState(() => available = v),
)

// Input
InputChip(
  label: Text(email),
  onDeleted: () => setState(() => emails.remove(email)),
)

// Choice (radio-like single selection within a group)
ChoiceChip(label: const Text('Small'), selected: size == Size.small, onSelected: (_) => setState(() => size = Size.small))

// Wrap many chips
Wrap(spacing: 8, runSpacing: 8, children: [/* chips */])
```

### Checkbox / Radio / Switch

```dart
Checkbox(value: checked, onChanged: (v) => setState(() => checked = v ?? false))
CheckboxListTile(value: checked, onChanged: (v) => setState(() => checked = v ?? false), title: const Text('Remember me'))

Radio<String>(value: 'a', groupValue: selected, onChanged: (v) => setState(() => selected = v!))
RadioListTile<String>(value: 'a', groupValue: selected, onChanged: (v) => setState(() => selected = v!), title: const Text('Option A'))

Switch(value: on, onChanged: (v) => setState(() => on = v))
SwitchListTile(value: on, onChanged: (v) => setState(() => on = v), title: const Text('Notifications'))
```

### Menus

Dropdown popup (anchored):

```dart
MenuAnchor(
  menuChildren: [
    MenuItemButton(leadingIcon: const Icon(Icons.edit),  onPressed: () {}, child: const Text('Edit')),
    MenuItemButton(leadingIcon: const Icon(Icons.share), onPressed: () {}, child: const Text('Share')),
    const Divider(),
    MenuItemButton(leadingIcon: const Icon(Icons.delete), onPressed: () {}, child: const Text('Delete')),
  ],
  builder: (context, controller, _) => IconButton(
    icon: const Icon(Icons.more_vert),
    onPressed: () => controller.isOpen ? controller.close() : controller.open(),
  ),
)
```

Dropdown menu (select from list, like exposed dropdown):

```dart
DropdownMenu<String>(
  label: const Text('Country'),
  initialSelection: country,
  onSelected: (v) => setState(() => country = v ?? country),
  dropdownMenuEntries: countries
      .map((c) => DropdownMenuEntry<String>(value: c, label: c))
      .toList(),
)
```

### Date / time picker

```dart
final date = await showDatePicker(
  context: context,
  initialDate: DateTime.now(),
  firstDate: DateTime(2000),
  lastDate: DateTime(2100),
);

final range = await showDateRangePicker(
  context: context,
  firstDate: DateTime(2000),
  lastDate: DateTime(2100),
);

final time = await showTimePicker(
  context: context,
  initialTime: TimeOfDay.now(),
  // initialEntryMode: TimePickerEntryMode.input, // input-first
);
```

All three use M3 styling under `useMaterial3: true`.

---

## Recipes: text input

```dart
TextField(
  decoration: InputDecoration(
    border: const OutlineInputBorder(),
    labelText: 'Email',
    prefixIcon: const Icon(Icons.email_outlined),
    helperText: "We'll never share it",
    errorText: emailError,
    suffixIcon: text.isNotEmpty
        ? IconButton(icon: const Icon(Icons.close), onPressed: () => controller.clear())
        : null,
  ),
  controller: controller,
  keyboardType: TextInputType.emailAddress,
  textInputAction: TextInputAction.next,
)

// Filled variant: just use the default InputDecoration without border.
TextField(
  decoration: const InputDecoration(labelText: 'Name', filled: true),
)

// Password
TextField(
  obscureText: !show,
  decoration: InputDecoration(
    border: const OutlineInputBorder(),
    labelText: 'Password',
    suffixIcon: IconButton(
      onPressed: () => setState(() => show = !show),
      icon: Icon(show ? Icons.visibility : Icons.visibility_off),
      tooltip: show ? 'Hide password' : 'Show password',
    ),
  ),
)
```

For a dedicated form, use `TextFormField` inside a `Form` with `validator:` callbacks.

---

## Recipes: feedback

### Snackbar

```dart
ScaffoldMessenger.of(context).showSnackBar(
  SnackBar(
    content: const Text('Message deleted'),
    action: SnackBarAction(label: 'Undo', onPressed: () => undo()),
    behavior: SnackBarBehavior.floating,
  ),
);
```

The `SnackBarThemeData` in your theme already applies M3 inverse-surface colors.

### Tooltips

```dart
Tooltip(
  message: 'Favorite',
  child: IconButton(icon: const Icon(Icons.favorite_border), onPressed: () {}),
)
```

Rich tooltip: implement with `OverlayPortal` or `MenuAnchor`-based popover; Flutter doesn't have a first-class rich tooltip widget yet, but an `ActionChip` inside a popover + title is idiomatic.

### Progress indicators

```dart
const LinearProgressIndicator()                 // indeterminate
LinearProgressIndicator(value: uploadFraction)  // determinate
const CircularProgressIndicator()
CircularProgressIndicator(value: uploadFraction)
```

### Badges

```dart
const Badge(
  label: Text('12'),
  child: Icon(Icons.mail_outline),
)

// Small dot
const Badge(
  smallSize: 8,
  child: Icon(Icons.notifications_outlined),
)
```

### Sliders

```dart
Slider(value: v, min: 0, max: 100, onChanged: (x) => setState(() => v = x))

// Discrete
Slider(value: v, min: 0, max: 4, divisions: 4, label: v.round().toString(),
       onChanged: (x) => setState(() => v = x))

// Range
RangeSlider(
  values: range,
  min: 0, max: 100,
  divisions: 100,
  labels: RangeLabels(range.start.round().toString(), range.end.round().toString()),
  onChanged: (r) => setState(() => range = r),
)
```

---

## Pull-to-refresh

Flutter's built-in `RefreshIndicator` is Material-styled and M3-aware under `useMaterial3: true`:

```dart
RefreshIndicator(
  onRefresh: () => viewModel.refresh(),
  // Picks up theme scheme colors automatically; override only if needed.
  // backgroundColor: theme.colorScheme.surfaceContainerHighest,
  // color: theme.colorScheme.primary,
  child: ListView.builder(
    physics: const AlwaysScrollableScrollPhysics(),   // required so pull works on short lists
    itemCount: items.length,
    itemBuilder: (ctx, i) => ItemTile(items[i]),
  ),
);
```

### Don'ts

- Don't omit `physics: AlwaysScrollableScrollPhysics()` — the default `BouncingScrollPhysics` on iOS won't bounce into refresh range on short lists.
- Don't hard-code `color:` / `backgroundColor:` — defaults already resolve from the scheme.

---

## Swipe-to-dismiss (`Dismissible`)

Wrap each list item in a `Dismissible` with a unique key:

```dart
Dismissible(
  key: ValueKey(item.id),
  direction: DismissDirection.endToStart,        // swipe from right to delete
  background: Container(
    color: Theme.of(context).colorScheme.errorContainer,
    alignment: Alignment.centerRight,
    padding: const EdgeInsets.symmetric(horizontal: 20),
    child: Icon(
      Icons.delete,
      color: Theme.of(context).colorScheme.onErrorContainer,
    ),
  ),
  onDismissed: (_) {
    viewModel.delete(item);
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(
        content: const Text('Deleted'),
        action: SnackBarAction(label: 'Undo', onPressed: () => viewModel.restore(item)),
        behavior: SnackBarBehavior.floating,
      ),
    );
  },
  child: ListTile(title: Text(item.title)),
)
```

### Do's

- Use `errorContainer` / `onErrorContainer` for destructive swipes, `secondaryContainer` / `onSecondaryContainer` for neutral actions (archive).
- Always offer Undo via a floating snackbar after dismissal.

### Don'ts

- Don't forget the `key:` — `Dismissible` requires a unique key per item or the list animation breaks.
- Don't use `DismissDirection.horizontal` for primary actions in both directions — pick one direction per action; confusing gestures are the #1 swipe-UX complaint.

---

## Edge-to-edge & safe areas (Android 15+)

Flutter handles edge-to-edge differently than native Android — it's opt-in via `SystemChrome` and `SafeArea`, but still matters because Flutter apps on Android 15 with `targetSdkVersion 35+` run edge-to-edge by default at the OS layer.

### Enable edge-to-edge

```dart
void main() {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setEnabledSystemUIMode(
    SystemUiMode.edgeToEdge,
  );
  runApp(const App());
}
```

### Respect safe areas in your layout

```dart
Scaffold(
  // Scaffold's default body extends behind system bars when appBar / bottomNavBar are set;
  // wrap inner content in SafeArea when you need to inset manually.
  body: SafeArea(
    child: ListView( /* ... */ ),
  ),
);

// For precise control (e.g., letting a hero image draw behind the status bar):
SafeArea(
  top: false,           // let content extend under status bar
  bottom: true,         // keep content clear of nav bar
  child: YourContent(),
)
```

For keyboard (IME) handling, `resizeToAvoidBottomInset: true` is the default on `Scaffold` — don't disable it unless you have a specific reason.

### System bar styling

```dart
// In ThemeData or at the top of your root widget:
SystemChrome.setSystemUIOverlayStyle(
  SystemUiOverlayStyle(
    statusBarColor: Colors.transparent,
    systemNavigationBarColor: Colors.transparent,
    statusBarIconBrightness: Brightness.dark,         // toggle per theme brightness
    systemNavigationBarIconBrightness: Brightness.dark,
  ),
);
```

Or declaratively in your `AppBar`:

```dart
AppBar(
  systemOverlayStyle: SystemUiOverlayStyle.dark,     // dark icons on light bg
  // ...
)
```

### Predictive back

Android 14+ predictive back is enabled automatically when `flutter >= 3.22` and `targetSdk >= 34`. No Flutter-side opt-in needed; the gesture invokes `Navigator.pop` with a peek animation on supported devices.

### Don'ts

- Don't nest `SafeArea` — it compounds the inset.
- Don't hard-code status bar height from `MediaQuery.padding.top` then ALSO use `SafeArea` — pick one.
- Don't leave `resizeToAvoidBottomInset: false` on screens with text inputs unless you've wired custom keyboard handling.

---

## Adaptive navigation

Full design guidance (window size classes, canonical layouts, posture handling, cross-platform matrix) is in `adaptive.md`. This section is the Flutter-specific implementation.

Flutter has no first-party equivalent to Compose's `ListDetailPaneScaffold` or `NavigationSuiteScaffold`. The `flutter_adaptive_scaffold` package (publisher `flutter.dev`) used to be the closest thing but is **now officially marked discontinued** on pub.dev. For new projects, hand-roll with `LayoutBuilder` + `MediaQuery`; for existing projects depending on it, it still works but plan a migration.

### `flutter_adaptive_scaffold` (legacy — discontinued)

If you maintain code that already uses it, the API below still works. **Don't adopt it for new projects** — the Flutter team has committed to no further updates.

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

  // Body per breakpoint — compact = one pane, medium+ = list + detail
  smallBody: (ctx) => const InboxList(),
  body: (ctx) => const InboxList(),
  smallSecondaryBody: AdaptiveScaffold.emptyBuilder,
  secondaryBody: (ctx) => const MessageDetail(),
);
```

Breakpoints live on `Breakpoints.small / medium / mediumLarge / large / extraLarge` and follow M3 window size classes.

### Manual approach (LayoutBuilder + MediaQuery)

```dart
class AdaptiveInbox extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final w = MediaQuery.sizeOf(context).width;
    if (w < 600) {
      // Compact — list or detail via Navigator
      return const InboxListScreen();
    } else if (w < 1200) {
      // Medium / Expanded — list + detail side by side
      return Scaffold(
        body: Row(children: const [
          SizedBox(width: 360, child: InboxList()),
          VerticalDivider(width: 1),
          Expanded(child: MessageDetail()),
        ]),
      );
    } else {
      // Large+ — persistent drawer + list + detail
      return Scaffold(
        body: Row(children: const [
          SizedBox(width: 280, child: PermanentDrawer()),
          VerticalDivider(width: 1),
          SizedBox(width: 360, child: InboxList()),
          VerticalDivider(width: 1),
          Expanded(child: MessageDetail()),
        ]),
      );
    }
  }
}
```

Use `LayoutBuilder` instead of `MediaQuery` when the widget lives inside a constrained region (dialog, pane) — `LayoutBuilder` gives you the available size, not the window size.

### Adaptive nav (bar → rail → drawer) manually

```dart
Widget buildNav(BuildContext context, Widget body) {
  final w = MediaQuery.sizeOf(context).width;
  if (w < 600) {
    return Scaffold(
      body: body,
      bottomNavigationBar: NavigationBar(/* ... */),
    );
  } else if (w < 840) {
    return Scaffold(
      body: Row(children: [NavigationRail(/* ... */), const VerticalDivider(width: 1), Expanded(child: body)]),
    );
  } else {
    return Scaffold(
      drawer: NavigationDrawer(/* ... */),
      body: body,
    );
  }
}
```

### Feed layout (adaptive grid)

```dart
GridView.builder(
  gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
    maxCrossAxisExtent: 300,
    mainAxisSpacing: 8,
    crossAxisSpacing: 8,
    childAspectRatio: 1.0,
  ),
  itemCount: items.length,
  itemBuilder: (ctx, i) => FeedCard(items[i]),
);
```

`SliverGridDelegateWithMaxCrossAxisExtent` is Flutter's `GridCells.Adaptive` — columns fit to min width. Don't use `SliverGridDelegateWithFixedCrossAxisCount` unless you're sure the count works at every target width.

### Foldable / hinge support

Flutter doesn't ship a first-party posture API, but hinges and folds surface through `MediaQuery.displayFeatures`:

```dart
final displayFeatures = MediaQuery.of(context).displayFeatures;
final hinges = displayFeatures.where((f) =>
    f.type == DisplayFeatureType.fold || f.type == DisplayFeatureType.hinge);

// Use hinge.bounds to avoid placing content across the fold:
if (hinges.isNotEmpty) {
  final hinge = hinges.first;
  // split Row so the hinge lands between panes, not through them
}
```

Physical display size (both screens of a foldable) is available via `View.of(context).display`; `MediaQuery` gives you the window region (what your app actually has).

### Honest status

Flutter can absolutely build list-detail, supporting pane, and feed patterns — you're just writing the adaptive scaffolding yourself every time. Budget extra time for the adaptive layer when scoping a project that needs to work well on tablets / foldables / desktop.

---

## Expressive (2025+) — Flutter status

Be honest with users asking for M3 Expressive in Flutter: **the Flutter framework does not ship Expressive components** as of this writing. The Flutter team's position (stated publicly in `flutter/flutter#168813`) is that Expressive is not actively being developed in the framework right now, and the Material and Cupertino libraries are being decoupled into standalone packages where Expressive work can land later.

See `expressive.md` for the full cross-platform availability matrix.

### What's not in the framework

| Expressive component | Flutter framework status |
|---|---|
| Button group | ❌ Not implemented |
| Split button | ❌ Not implemented |
| FAB menu | ❌ Not implemented |
| Floating toolbar / docked toolbar | ❌ Not implemented |
| Loading indicator (Expressive) | ❌ Not implemented (use `CircularProgressIndicator`) |
| MaterialShapes polygonal library | ❌ Not implemented |
| Wide navigation rail | ❌ Not implemented (use `NavigationRail` with wider leading/trailing) |
| App bar with search | ❌ Not implemented (use `SearchAnchor.bar` shown earlier in this file) |
| `MotionScheme` tokens | ❌ Not implemented (Flutter animations use `Curves.*` and `Duration` directly) |

### What Flutter does have

- **Carousel** — `CarouselView` (Flutter 3.24+) provides a multi-item carousel with snap-to-item behavior. Not identical to the M3 `HorizontalMultiBrowseCarousel` but the closest first-party equivalent.

```dart
CarouselView(
  itemExtent: 330,
  shrinkExtent: 200,
  onTap: (i) => openItem(items[i]),
  children: items.map((it) => ColoredBox(
    color: it.color,
    child: Center(child: Text(it.title)),
  )).toList(),
)
```

- Classic M3 components (covered earlier in this file) already benefit from Flutter's `CurvedAnimation` + `Curves.easeInOutCubicEmphasized` which approximates M3 standard easing. You can roll your own spring physics with `SpringSimulation` if you need Expressive-like motion for custom widgets.

### Community packages (third-party)

If you absolutely need an Expressive component in Flutter today, these community packages exist on pub.dev:

- `m3e_buttons` — Expressive button set with spring motion, toggle groups, split menus.
- `button_group_m3e` — grouped button layout with overflow management.

Evaluate maintenance, API stability, null-safety, and license before adopting. They're unofficial, so treat them the same way you would any community widget library — check recent commits, open issues, and test thoroughly. Prefer waiting for first-party support if the schedule allows.

### Recommended approach

For most Flutter apps today:

1. **Stay on classic M3** (the components in this file). They're stable, well-documented, and cover the vast majority of UI needs.
2. **Pick `Curves.easeInOutCubicEmphasized`** as your default curve for enter/exit animations — it's the closest Flutter equivalent to M3 `emphasized` easing.
3. **Flag the Expressive gap** to stakeholders if the design team hands you an Expressive-first Figma. Offer classic-M3 equivalents (filled button + dropdown menu instead of a split button, a row of filled icon buttons instead of a button group) and note what would need to wait for framework support.
4. **Revisit periodically** — track `flutter/flutter#168813` for when the decoupled Material package opens up Expressive contributions.

---

## M2 → M3 migration

If you inherited an `useMaterial3: false` codebase:

1. Set `useMaterial3: true` in both `theme` and `darkTheme` `ThemeData`. (On Flutter ≥ 3.16 it's already the default; just remove the `false` override.)
2. Replace `primarySwatch: Colors.blue` with `colorScheme: ColorScheme.fromSeed(seedColor: Colors.blue)`.
3. Remove deprecated `accentColor` — the scheme provides `secondary`.
4. Review components whose defaults changed:
   - Buttons (height, shape, text style).
   - `AppBar` (scrolled-under color, elevation behavior).
   - `FloatingActionButton` (default container color is now `primaryContainer`).
   - `Card` (default elevation changed from 1 to 0 with `surfaceContainerHighest` fill).
   - `BottomNavigationBar` → prefer `NavigationBar` (M3) unless you have a specific reason to stay on the legacy widget.
5. `BottomSheet` → `showModalBottomSheet` defaults now use M3 corners; add `showDragHandle: true` explicitly.
6. Review per-screen for color drift (dark mode especially).

If you need to keep an M2 look temporarily for consistency during a phased rollout, `useMaterial3: false` is still supported, but all new work should be M3.
