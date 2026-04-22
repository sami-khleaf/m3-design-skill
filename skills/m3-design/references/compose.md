# Material 3 in Jetpack Compose

Setup, theming plumbing, and canonical recipes for every M3 component in Jetpack Compose. All snippets assume you wrap your UI in `MaterialTheme { ... }` from `androidx.compose.material3`.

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
- [Scaffold glue](#scaffold-glue)
- [Edge-to-edge & window insets (Android 15+)](#edge-to-edge--window-insets-android-15)
- Adaptive layouts → sibling file `compose-adaptive.md`
- Expressive components (2025+) → sibling file `compose-expressive.md`
- [M2 → M3 quick map](#m2--m3-quick-map-compose)

---

## Setup

### Gradle (Kotlin DSL)

```kotlin
dependencies {
    // Option A — versioned directly (recommended if you want pinpoint control over material3):
    implementation("androidx.compose.material3:material3:1.4.0")                       // stable (Sep 2025)
    // Option B — alpha line with Expressive APIs (ButtonGroup, FloatingToolbar, etc.):
    // implementation("androidx.compose.material3:material3:1.5.0-alpha17")            // as of Apr 2026
    implementation("androidx.compose.material3:material3-window-size-class:1.4.0")

    // Adaptive library (canonical layouts + window info + adaptive navigation suite):
    implementation("androidx.compose.material3.adaptive:adaptive:1.2.0")            // stable (Oct 2025)
    implementation("androidx.compose.material3.adaptive:adaptive-layout:1.2.0")
    implementation("androidx.compose.material3.adaptive:adaptive-navigation:1.2.0")
    implementation("androidx.compose.material3:material3-adaptive-navigation-suite:1.5.0-alpha17")
    // Cutting-edge alpha line (drag-to-resize, reflow/levitate strategies, Large/XL support):
    // implementation("androidx.compose.material3.adaptive:adaptive:1.3.0-alpha10")
    // implementation("androidx.compose.material3.adaptive:adaptive-layout:1.3.0-alpha10")
    // implementation("androidx.compose.material3.adaptive:adaptive-navigation:1.3.0-alpha10")

    // Icons (Material Symbols via extended icons)
    implementation("androidx.compose.material:material-icons-extended")
}
```

Always verify versions against the current Compose Material 3 release notes (https://developer.android.com/jetpack/androidx/releases/compose-material3) — this library moves fast and pinning to a stale version blocks access to newer components (especially anything Expressive).

**Do not** also import `androidx.compose.material` (M2) in the same UI — it leads to accidental M2 Button/Card/etc. usage. If you see `import androidx.compose.material.Button`, fix it to `material3`.

---

## Theme definition

```kotlin
// ui/theme/Color.kt — generated via Material Theme Builder or hand-defined
private val LightScheme = lightColorScheme(
    primary = Color(0xFF6750A4),
    onPrimary = Color(0xFFFFFFFF),
    primaryContainer = Color(0xFFEADDFF),
    onPrimaryContainer = Color(0xFF21005D),
    secondary = Color(0xFF625B71),
    onSecondary = Color(0xFFFFFFFF),
    secondaryContainer = Color(0xFFE8DEF8),
    onSecondaryContainer = Color(0xFF1D192B),
    tertiary = Color(0xFF7D5260),
    onTertiary = Color(0xFFFFFFFF),
    tertiaryContainer = Color(0xFFFFD8E4),
    onTertiaryContainer = Color(0xFF31111D),
    error = Color(0xFFB3261E),
    onError = Color(0xFFFFFFFF),
    errorContainer = Color(0xFFF9DEDC),
    onErrorContainer = Color(0xFF410E0B),
    surface = Color(0xFFFEF7FF),
    onSurface = Color(0xFF1D1B20),
    surfaceVariant = Color(0xFFE7E0EC),
    onSurfaceVariant = Color(0xFF49454F),
    surfaceContainerLowest = Color(0xFFFFFFFF),
    surfaceContainerLow = Color(0xFFF7F2FA),
    surfaceContainer = Color(0xFFF3EDF7),
    surfaceContainerHigh = Color(0xFFECE6F0),
    surfaceContainerHighest = Color(0xFFE6E0E9),
    outline = Color(0xFF79747E),
    outlineVariant = Color(0xFFCAC4D0),
    scrim = Color(0xFF000000),
    inverseSurface = Color(0xFF322F35),
    inverseOnSurface = Color(0xFFF5EFF7),
    inversePrimary = Color(0xFFD0BCFF),
)

private val DarkScheme = darkColorScheme(
    // … paired dark values from Theme Builder
)

// ui/theme/Type.kt
val AppTypography = Typography(
    displayLarge  = TextStyle(fontSize = 57.sp, lineHeight = 64.sp, letterSpacing = (-0.25).sp),
    displayMedium = TextStyle(fontSize = 45.sp, lineHeight = 52.sp),
    displaySmall  = TextStyle(fontSize = 36.sp, lineHeight = 44.sp),
    headlineLarge  = TextStyle(fontSize = 32.sp, lineHeight = 40.sp),
    headlineMedium = TextStyle(fontSize = 28.sp, lineHeight = 36.sp),
    headlineSmall  = TextStyle(fontSize = 24.sp, lineHeight = 32.sp),
    titleLarge  = TextStyle(fontSize = 22.sp, lineHeight = 28.sp),
    titleMedium = TextStyle(fontSize = 16.sp, lineHeight = 24.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.15.sp),
    titleSmall  = TextStyle(fontSize = 14.sp, lineHeight = 20.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.1.sp),
    bodyLarge  = TextStyle(fontSize = 16.sp, lineHeight = 24.sp, letterSpacing = 0.5.sp),
    bodyMedium = TextStyle(fontSize = 14.sp, lineHeight = 20.sp, letterSpacing = 0.25.sp),
    bodySmall  = TextStyle(fontSize = 12.sp, lineHeight = 16.sp, letterSpacing = 0.4.sp),
    labelLarge  = TextStyle(fontSize = 14.sp, lineHeight = 20.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.1.sp),
    labelMedium = TextStyle(fontSize = 12.sp, lineHeight = 16.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.5.sp),
    labelSmall  = TextStyle(fontSize = 11.sp, lineHeight = 16.sp, fontWeight = FontWeight.Medium, letterSpacing = 0.5.sp),
)

// ui/theme/Shape.kt
val AppShapes = Shapes(
    extraSmall = RoundedCornerShape(4.dp),
    small      = RoundedCornerShape(8.dp),
    medium     = RoundedCornerShape(12.dp),
    large      = RoundedCornerShape(16.dp),
    extraLarge = RoundedCornerShape(28.dp),
)

// ui/theme/Theme.kt
@Composable
fun AppTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    useDynamicColor: Boolean = true,
    content: @Composable () -> Unit,
) {
    val colorScheme = when {
        useDynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> {
            val ctx = LocalContext.current
            if (darkTheme) dynamicDarkColorScheme(ctx) else dynamicLightColorScheme(ctx)
        }
        darkTheme -> DarkScheme
        else      -> LightScheme
    }
    MaterialTheme(
        colorScheme = colorScheme,
        typography  = AppTypography,
        shapes      = AppShapes,
        content     = content,
    )
}
```

---

## Dynamic color integration

Beyond the theme plumbing above, you often want to tint the system status/navigation bars to match the top/bottom app bar:

```kotlin
@Composable
fun SystemBarColors(scheme: ColorScheme, darkTheme: Boolean) {
    val view = LocalView.current
    if (!view.isInEditMode) {
        SideEffect {
            val window = (view.context as Activity).window
            window.statusBarColor = scheme.surface.toArgb()
            WindowCompat.getInsetsController(window, view).isAppearanceLightStatusBars = !darkTheme
        }
    }
}
```

---

## Recipes: actions

### Buttons (all five variants)

When laying out a confirm/dismiss cluster, use a **horizontal `Row` with `Arrangement.End`** — primary (`Button`) on the right in LTR, cancel (`OutlinedButton` or `TextButton`) to its left. Vertical stacks are only right for full-width button sets (onboarding, narrow sheets). Don't override `colors =` if the defaults are what you want — let `MaterialTheme` resolve them so dynamic color and theme changes propagate.

```kotlin
Row(
    modifier = Modifier.fillMaxWidth().padding(horizontal = 24.dp, vertical = 16.dp),
    horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.End),
) {
    TextButton(onClick = onCancel)  { Text("Cancel") }
    OutlinedButton(onClick = onBack) { Text("Review") }
    Button(onClick = onConfirm)      { Text("Confirm") }   // single filled = single primary CTA
}

// Individual variants:
Button(onClick = { /* primary action */ }) {
    Text("Save")
}

FilledTonalButton(onClick = { /* important, not primary */ }) {
    Text("Share")
}

ElevatedButton(onClick = { /* emphasized on busy bg */ }) {
    Text("Details")
}

OutlinedButton(onClick = { /* secondary */ }) {
    Text("Cancel")
}

TextButton(onClick = { /* low emphasis */ }) {
    Text("Learn more")
}

// With leading icon
Button(onClick = { /* ... */ }) {
    Icon(Icons.Default.Add, contentDescription = null, modifier = Modifier.size(ButtonDefaults.IconSize))
    Spacer(Modifier.size(ButtonDefaults.IconSpacing))
    Text("Add item")
}
```

### Icon buttons

```kotlin
IconButton(onClick = { /* ... */ }) {
    Icon(Icons.Default.Favorite, contentDescription = "Like")
}

FilledIconButton(onClick = { /* ... */ }) {
    Icon(Icons.Default.Edit, contentDescription = "Edit")
}

FilledTonalIconButton(onClick = { /* ... */ }) { /* ... */ }
OutlinedIconButton(onClick = { /* ... */ }) { /* ... */ }

// Toggleable (for favorite/bookmark semantics)
var liked by remember { mutableStateOf(false) }
IconToggleButton(checked = liked, onCheckedChange = { liked = it }) {
    Icon(
        imageVector = if (liked) Icons.Filled.Favorite else Icons.Outlined.FavoriteBorder,
        contentDescription = if (liked) "Unlike" else "Like"
    )
}
```

### FAB

```kotlin
FloatingActionButton(
    onClick = { /* create */ },
    containerColor = MaterialTheme.colorScheme.primaryContainer,
    contentColor   = MaterialTheme.colorScheme.onPrimaryContainer,
) {
    Icon(Icons.Default.Add, contentDescription = "Compose")
}

SmallFloatingActionButton(onClick = { /* ... */ }) { /* ... */ }
LargeFloatingActionButton(onClick = { /* ... */ }) { /* ... */ }

// Extended FAB
ExtendedFloatingActionButton(
    onClick = { /* ... */ },
    icon    = { Icon(Icons.Default.Add, contentDescription = null) },
    text    = { Text("Compose") },
    expanded = isExpanded, // collapse to icon-only on scroll
)
```

### Segmented buttons

```kotlin
val options = listOf("Day", "Week", "Month")
var selectedIndex by remember { mutableIntStateOf(0) }

SingleChoiceSegmentedButtonRow {
    options.forEachIndexed { i, label ->
        SegmentedButton(
            selected = i == selectedIndex,
            onClick  = { selectedIndex = i },
            shape    = SegmentedButtonDefaults.itemShape(index = i, count = options.size),
        ) { Text(label) }
    }
}
```

---

## Recipes: containment

### Cards

```kotlin
// Filled (default)
Card(modifier = Modifier.fillMaxWidth().padding(16.dp)) {
    Column(Modifier.padding(16.dp)) {
        Text("Title", style = MaterialTheme.typography.titleLarge)
        Text("Supporting text", style = MaterialTheme.typography.bodyMedium)
    }
}

// Elevated
ElevatedCard(onClick = { /* open */ }, modifier = Modifier.fillMaxWidth()) { /* ... */ }

// Outlined
OutlinedCard(modifier = Modifier.fillMaxWidth()) { /* ... */ }
```

### Dialogs

```kotlin
var showDialog by remember { mutableStateOf(false) }

if (showDialog) {
    AlertDialog(
        onDismissRequest = { showDialog = false },
        icon  = { Icon(Icons.Default.DeleteOutline, contentDescription = null) },
        title = { Text("Discard draft?") },
        text  = { Text("Your changes will be lost.") },
        confirmButton = {
            TextButton(onClick = { /* discard */; showDialog = false }) { Text("Discard") }
        },
        dismissButton = {
            TextButton(onClick = { showDialog = false }) { Text("Keep editing") }
        },
    )
}
```

### Bottom sheets (modal)

```kotlin
val sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = false)
var show by remember { mutableStateOf(false) }
val scope = rememberCoroutineScope()

if (show) {
    ModalBottomSheet(
        onDismissRequest = { show = false },
        sheetState = sheetState,
    ) {
        Column(Modifier.padding(16.dp).navigationBarsPadding()) {
            Text("Share", style = MaterialTheme.typography.titleLarge)
            ListItem(
                headlineContent = { Text("Copy link") },
                leadingContent  = { Icon(Icons.Default.Link, contentDescription = null) },
                modifier = Modifier.clickable {
                    scope.launch { sheetState.hide() }.invokeOnCompletion { show = false }
                }
            )
        }
    }
}
```

### Lists

```kotlin
LazyColumn {
    items(contacts, key = { it.id }) { contact ->
        ListItem(
            headlineContent   = { Text(contact.name) },
            supportingContent = { Text(contact.email) },
            leadingContent    = { Avatar(contact) },
            trailingContent   = { Icon(Icons.Default.ChevronRight, contentDescription = null) },
            modifier = Modifier.clickable { /* open */ },
        )
        HorizontalDivider()
    }
}
```

### Dividers

```kotlin
HorizontalDivider()                                   // full-width
HorizontalDivider(modifier = Modifier.padding(start = 72.dp)) // inset (after leading avatar)
VerticalDivider()                                     // for rows of dense content
```

---

## Recipes: navigation

### Top app bar (all four sizes)

```kotlin
val scrollBehavior = TopAppBarDefaults.enterAlwaysScrollBehavior()

Scaffold(
    topBar = {
        TopAppBar(
            title = { Text("Inbox") },
            navigationIcon = {
                IconButton(onClick = { /* nav */ }) {
                    Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Back")
                }
            },
            actions = {
                IconButton(onClick = { /* search */ }) {
                    Icon(Icons.Default.Search, contentDescription = "Search")
                }
            },
            scrollBehavior = scrollBehavior,
        )
    },
    modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection),
) { padding ->
    // content
}

// Variants:
CenterAlignedTopAppBar(title = { Text("Settings") })
MediumTopAppBar(title = { Text("Inbox") }, scrollBehavior = TopAppBarDefaults.exitUntilCollapsedScrollBehavior())
LargeTopAppBar(title = { Text("Library") },  scrollBehavior = TopAppBarDefaults.exitUntilCollapsedScrollBehavior())
```

### Bottom app bar

```kotlin
BottomAppBar(
    actions = {
        IconButton(onClick = { /* ... */ }) { Icon(Icons.Default.FormatBold, contentDescription = "Bold") }
        IconButton(onClick = { /* ... */ }) { Icon(Icons.Default.FormatItalic, contentDescription = "Italic") }
    },
    floatingActionButton = {
        FloatingActionButton(onClick = { /* send */ }, elevation = FloatingActionButtonDefaults.bottomAppBarFabElevation()) {
            Icon(Icons.AutoMirrored.Default.Send, contentDescription = "Send")
        }
    }
)
```

### Navigation bar

```kotlin
val destinations = listOf(
    Triple("Home",    Icons.Outlined.Home,     Icons.Filled.Home),
    Triple("Search",  Icons.Outlined.Search,   Icons.Filled.Search),
    Triple("Library", Icons.Outlined.LibraryBooks, Icons.Filled.LibraryBooks),
)
var selected by remember { mutableIntStateOf(0) }

NavigationBar {
    destinations.forEachIndexed { i, (label, outlined, filled) ->
        NavigationBarItem(
            selected = i == selected,
            onClick  = { selected = i },
            icon = { Icon(if (i == selected) filled else outlined, contentDescription = label) },
            label = { Text(label) },
        )
    }
}
```

### Navigation rail

```kotlin
NavigationRail(header = {
    FloatingActionButton(onClick = { /* compose */ }) {
        Icon(Icons.Default.Add, contentDescription = "Compose")
    }
}) {
    destinations.forEachIndexed { i, (label, outlined, filled) ->
        NavigationRailItem(
            selected = i == selected,
            onClick  = { selected = i },
            icon = { Icon(if (i == selected) filled else outlined, contentDescription = label) },
            label = { Text(label) },
        )
    }
}
```

### Navigation drawer (modal)

```kotlin
val drawerState = rememberDrawerState(DrawerValue.Closed)
val scope = rememberCoroutineScope()

ModalNavigationDrawer(
    drawerState = drawerState,
    drawerContent = {
        ModalDrawerSheet {
            Spacer(Modifier.height(12.dp))
            Text("Mail", modifier = Modifier.padding(16.dp), style = MaterialTheme.typography.titleSmall)
            NavigationDrawerItem(
                label = { Text("Inbox") },
                selected = selected == 0,
                onClick = { selected = 0; scope.launch { drawerState.close() } },
                icon = { Icon(Icons.Default.Inbox, contentDescription = null) },
                badge = { Text("12") },
            )
            // more items…
        }
    },
) {
    // main content
}
```

For expanded screens, use `PermanentNavigationDrawer` instead.

### Tabs

```kotlin
var tab by remember { mutableIntStateOf(0) }
val titles = listOf("Overview", "Reviews", "Specs")

PrimaryTabRow(selectedTabIndex = tab) {
    titles.forEachIndexed { i, title ->
        Tab(selected = i == tab, onClick = { tab = i }, text = { Text(title) })
    }
}
// SecondaryTabRow is available for nested sections.
```

### Search bar

```kotlin
var query by remember { mutableStateOf("") }
var active by remember { mutableStateOf(false) }

SearchBar(
    query = query,
    onQueryChange = { query = it },
    onSearch = { /* submit */; active = false },
    active = active,
    onActiveChange = { active = it },
    placeholder = { Text("Search") },
    leadingIcon = { Icon(Icons.Default.Search, contentDescription = null) },
    trailingIcon = {
        if (active) IconButton(onClick = { query = "" }) {
            Icon(Icons.Default.Close, contentDescription = "Clear")
        }
    },
) {
    // suggestions / recent searches while active
    repeat(4) { i ->
        ListItem(
            headlineContent = { Text("Suggestion $i") },
            leadingContent = { Icon(Icons.Default.History, contentDescription = null) },
            modifier = Modifier.clickable { query = "Suggestion $i"; active = false },
        )
    }
}
```

---

## Recipes: selection

### Chips

```kotlin
// Assist
AssistChip(onClick = { /* ... */ }, label = { Text("Add to calendar") }, leadingIcon = {
    Icon(Icons.Default.CalendarToday, contentDescription = null, modifier = Modifier.size(AssistChipDefaults.IconSize))
})

// Filter (selectable)
var selected by remember { mutableStateOf(false) }
FilterChip(
    selected = selected,
    onClick = { selected = !selected },
    label = { Text("Available") },
    leadingIcon = if (selected) {
        { Icon(Icons.Default.Check, contentDescription = null, modifier = Modifier.size(FilterChipDefaults.IconSize)) }
    } else null,
)

// Input
InputChip(
    selected = false,
    onClick = { /* ... */ },
    label = { Text("user@example.com") },
    trailingIcon = { Icon(Icons.Default.Close, contentDescription = "Remove", modifier = Modifier.size(InputChipDefaults.IconSize)) },
)

// Suggestion
SuggestionChip(onClick = { /* apply suggestion */ }, label = { Text("Quick reply") })
```

### Checkboxes, radios, switches

```kotlin
var checked by remember { mutableStateOf(false) }
Checkbox(checked = checked, onCheckedChange = { checked = it })

var selectedOption by remember { mutableStateOf("a") }
Column(Modifier.selectableGroup()) {
    listOf("a", "b", "c").forEach { o ->
        Row(Modifier
            .fillMaxWidth()
            .selectable(
                selected = o == selectedOption,
                onClick = { selectedOption = o },
                role = Role.RadioButton,
            )
            .padding(horizontal = 16.dp, vertical = 12.dp),
            verticalAlignment = Alignment.CenterVertically) {
            RadioButton(selected = o == selectedOption, onClick = null)
            Spacer(Modifier.width(12.dp))
            Text(o.uppercase(), style = MaterialTheme.typography.bodyLarge)
        }
    }
}

var on by remember { mutableStateOf(false) }
Switch(checked = on, onCheckedChange = { on = it }, thumbContent = {
    if (on) Icon(Icons.Default.Check, contentDescription = null, modifier = Modifier.size(SwitchDefaults.IconSize))
})
```

### Menus

```kotlin
var expanded by remember { mutableStateOf(false) }

Box {
    IconButton(onClick = { expanded = true }) { Icon(Icons.Default.MoreVert, contentDescription = "More") }
    DropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
        DropdownMenuItem(text = { Text("Edit") }, onClick = { /* ... */; expanded = false },
            leadingIcon = { Icon(Icons.Default.Edit, contentDescription = null) })
        DropdownMenuItem(text = { Text("Share") }, onClick = { /* ... */; expanded = false })
        HorizontalDivider()
        DropdownMenuItem(text = { Text("Delete") }, onClick = { /* ... */; expanded = false })
    }
}

// Exposed dropdown (select from list via text field)
var expanded2 by remember { mutableStateOf(false) }
var chosen by remember { mutableStateOf(options.first()) }
ExposedDropdownMenuBox(expanded = expanded2, onExpandedChange = { expanded2 = it }) {
    OutlinedTextField(
        value = chosen, onValueChange = {}, readOnly = true,
        label = { Text("Country") },
        trailingIcon = { ExposedDropdownMenuDefaults.TrailingIcon(expanded = expanded2) },
        modifier = Modifier.menuAnchor().fillMaxWidth(),
    )
    ExposedDropdownMenu(expanded = expanded2, onDismissRequest = { expanded2 = false }) {
        options.forEach { o ->
            DropdownMenuItem(text = { Text(o) }, onClick = { chosen = o; expanded2 = false })
        }
    }
}
```

### Date picker

```kotlin
var showPicker by remember { mutableStateOf(false) }
val state = rememberDatePickerState()

if (showPicker) {
    DatePickerDialog(
        onDismissRequest = { showPicker = false },
        confirmButton = {
            TextButton(onClick = {
                /* use state.selectedDateMillis */
                showPicker = false
            }) { Text("OK") }
        },
        dismissButton = { TextButton(onClick = { showPicker = false }) { Text("Cancel") } },
    ) {
        DatePicker(state = state)
    }
}

// Range:
val rangeState = rememberDateRangePickerState()
DateRangePicker(state = rangeState)
```

### Time picker

```kotlin
val timeState = rememberTimePickerState(is24Hour = true)
TimePicker(state = timeState)        // dial
TimeInput(state = timeState)         // input-only
```

Wrap in an `AlertDialog` (no default dialog wrapper yet).

---

## Recipes: text input

```kotlin
var value by remember { mutableStateOf("") }
var error by remember { mutableStateOf(false) }

OutlinedTextField(
    value = value,
    onValueChange = { value = it; error = !isValidEmail(it) },
    label = { Text("Email") },
    leadingIcon = { Icon(Icons.Default.Email, contentDescription = null) },
    trailingIcon = if (value.isNotEmpty()) {
        { IconButton(onClick = { value = "" }) { Icon(Icons.Default.Clear, contentDescription = "Clear") } }
    } else null,
    supportingText = { Text(if (error) "Enter a valid email" else "We'll never share it") },
    isError = error,
    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Email, imeAction = ImeAction.Next),
    singleLine = true,
    modifier = Modifier.fillMaxWidth(),
)

// Filled variant
TextField(value = value, onValueChange = { value = it }, label = { Text("Name") })

// Password
var show by remember { mutableStateOf(false) }
OutlinedTextField(
    value = pwd, onValueChange = { pwd = it },
    label = { Text("Password") },
    visualTransformation = if (show) VisualTransformation.None else PasswordVisualTransformation(),
    trailingIcon = {
        IconButton(onClick = { show = !show }) {
            Icon(if (show) Icons.Default.Visibility else Icons.Default.VisibilityOff,
                 contentDescription = if (show) "Hide password" else "Show password")
        }
    },
    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Password),
)
```

---

## Recipes: feedback

### Snackbar

```kotlin
val snackbarHostState = remember { SnackbarHostState() }
val scope = rememberCoroutineScope()

Scaffold(snackbarHost = { SnackbarHost(snackbarHostState) }) { padding ->
    Button(onClick = {
        scope.launch {
            val r = snackbarHostState.showSnackbar(
                message = "Message deleted",
                actionLabel = "Undo",
                duration = SnackbarDuration.Short,
                withDismissAction = true,
            )
            if (r == SnackbarResult.ActionPerformed) { /* undo */ }
        }
    }, modifier = Modifier.padding(padding)) { Text("Delete") }
}
```

### Tooltips

```kotlin
val tooltipState = rememberTooltipState()
TooltipBox(
    positionProvider = TooltipDefaults.rememberPlainTooltipPositionProvider(),
    tooltip = { PlainTooltip { Text("Favorite") } },
    state = tooltipState,
) {
    IconButton(onClick = { /* ... */ }) { Icon(Icons.Default.Favorite, contentDescription = "Favorite") }
}

// Rich
TooltipBox(
    positionProvider = TooltipDefaults.rememberRichTooltipPositionProvider(),
    tooltip = {
        RichTooltip(
            title = { Text("New feature") },
            action = { TextButton(onClick = { tooltipState.dismiss() }) { Text("Got it") } },
        ) { Text("You can now pin favorites to the top.") }
    },
    state = tooltipState,
) { /* anchor */ }
```

### Progress indicators

```kotlin
CircularProgressIndicator()                                    // indeterminate
CircularProgressIndicator(progress = { 0.6f })                 // determinate
LinearProgressIndicator()                                      // indeterminate
LinearProgressIndicator(progress = { uploadFraction })         // determinate
```

### Badges

```kotlin
BadgedBox(badge = { Badge { Text("12") } }) {
    Icon(Icons.Default.Mail, contentDescription = "Inbox")
}

BadgedBox(badge = { Badge() }) { // small dot
    Icon(Icons.Default.Notifications, contentDescription = "Alerts")
}
```

### Sliders

```kotlin
var v by remember { mutableFloatStateOf(0f) }
Slider(value = v, onValueChange = { v = it }, valueRange = 0f..100f)

// Discrete
Slider(value = v, onValueChange = { v = it }, valueRange = 0f..4f, steps = 3)

// Range
var range by remember { mutableStateOf(20f..80f) }
RangeSlider(value = range, onValueChange = { range = it }, valueRange = 0f..100f)
```

---

## Scaffold glue

`Scaffold` wires together top app bar, bottom bar, FAB, snackbar, and content padding.

```kotlin
Scaffold(
    topBar = { TopAppBar(title = { Text("Inbox") }) },
    bottomBar = { NavigationBar { /* items */ } },
    floatingActionButton = {
        FloatingActionButton(onClick = { /* compose */ }) {
            Icon(Icons.Default.Add, contentDescription = "Compose")
        }
    },
    floatingActionButtonPosition = FabPosition.End,
    snackbarHost = { SnackbarHost(snackbarHostState) },
) { inner ->
    LazyColumn(Modifier.padding(inner)) { /* messages */ }
}
```

Adaptive navigation (switches between bar/rail/drawer by window size):

```kotlin
NavigationSuiteScaffold(
    navigationSuiteItems = {
        destinations.forEachIndexed { i, (label, outlined, filled) ->
            item(
                selected = i == selected,
                onClick = { selected = i },
                icon = { Icon(if (i == selected) filled else outlined, contentDescription = label) },
                label = { Text(label) },
            )
        }
    },
) {
    // content
}
```

---

## Pull-to-refresh

Compose Material 3 ships `PullToRefreshBox` (stable in `material3:1.3.0+`).

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun Inbox(viewModel: InboxViewModel) {
    val isRefreshing by viewModel.isRefreshing.collectAsStateWithLifecycle()

    PullToRefreshBox(
        isRefreshing = isRefreshing,
        onRefresh = { viewModel.refresh() },
    ) {
        LazyColumn {
            items(viewModel.messages) { msg -> MessageRow(msg) }
        }
    }
}
```

The indicator is a Material 3 spinner anchored at the top of the content. For custom positioning or styling, pass an `indicator = { … }` lambda.

### Don'ts

- Don't combine with `SwipeRefreshLayout` from the old Accompanist library — it's deprecated in favor of this M3 widget.
- Don't call `onRefresh` from the composable body — wire it through your state holder (ViewModel / reducer) so the refresh state is persistent across recomposition.

---

## Swipe-to-dismiss

Use `SwipeToDismissBox` (stable in `material3:1.3.0+`) for row-level swipe actions (archive a message, delete an item).

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun DismissibleRow(
    item: Item,
    onDismiss: (SwipeToDismissBoxValue) -> Unit,
) {
    val state = rememberSwipeToDismissBoxState(
        confirmValueChange = { target ->
            if (target != SwipeToDismissBoxValue.Settled) {
                onDismiss(target)
                true
            } else false
        },
    )
    SwipeToDismissBox(
        state = state,
        backgroundContent = {
            val alignment = when (state.dismissDirection) {
                SwipeToDismissBoxValue.StartToEnd -> Alignment.CenterStart
                SwipeToDismissBoxValue.EndToStart -> Alignment.CenterEnd
                SwipeToDismissBoxValue.Settled    -> Alignment.Center
            }
            Box(
                Modifier
                    .fillMaxSize()
                    .background(MaterialTheme.colorScheme.errorContainer)
                    .padding(horizontal = 20.dp),
                contentAlignment = alignment,
            ) {
                Icon(Icons.Default.Delete, contentDescription = "Delete",
                     tint = MaterialTheme.colorScheme.onErrorContainer)
            }
        },
    ) {
        ItemRow(item)
    }
}
```

### Do's

- Use `errorContainer` / `onErrorContainer` as the swipe background for destructive actions; `secondaryContainer` / `onSecondaryContainer` for neutral actions (archive, mark read).
- Show an icon behind the row so the user knows what the swipe does; add a matching **Undo** snackbar after dismissal.

### Don'ts

- Don't use swipe-to-dismiss for primary actions that have no undo — the gesture's too easy to trigger accidentally.
- Don't stack multiple swipe actions (one direction per action is fine; gesturing in both directions for two different destructive actions is confusing).

---

## Edge-to-edge & window insets (Android 15+)

Android 15 (API 35) makes **edge-to-edge enforced by default** when `targetSdk = 35+`. Content draws under the status bar and navigation bar, and the app is responsible for insetting its own content so it isn't hidden or tapped-through by the system bars. Getting this wrong is the single most common regression when bumping targetSdk.

### Enable edge-to-edge

```kotlin
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()            // androidx.activity:activity-compose
        super.onCreate(savedInstanceState)
        setContent { AppTheme { /* … */ } }
    }
}
```

`enableEdgeToEdge()` is one call; it handles translucent bars + light/dark icon contrast automatically based on the scheme.

### Respect insets in your layout

Use the provided inset modifiers from `androidx.compose.foundation.layout` rather than hard-coded padding:

```kotlin
Scaffold(
    topBar = { TopAppBar(title = { Text("Inbox") }) },
    // Scaffold applies windowInsetsPadding to its content automatically
) { inner ->
    LazyColumn(
        contentPadding = inner,      // inner includes both top app bar height AND system insets
    ) { /* items */ }
}

// For a surface that should draw under the status bar (e.g., a hero image):
Box(
    modifier = Modifier
        .fillMaxSize()
        .windowInsetsPadding(WindowInsets.navigationBars)  // inset only the bottom nav
) { /* full-bleed content */ }

// IME (keyboard) handling:
Column(Modifier.imePadding()) { /* content that scrolls above the keyboard */ }
```

Key modifiers:
- `Modifier.safeDrawingPadding()` — insets for system bars + display cutout + IME. Default for most content.
- `Modifier.windowInsetsPadding(WindowInsets.systemBars)` — only system bars (no IME).
- `Modifier.windowInsetsPadding(WindowInsets.navigationBars)` — only the navigation bar.
- `Modifier.imePadding()` — only the soft keyboard.
- `Modifier.statusBarsPadding()` / `navigationBarsPadding()` — individual system bars.

### Don'ts

- **Don't** hard-code status-bar height (`24.dp`, `36.dp`, etc.) — the inset is dynamic (gesture nav vs 3-button, display cutouts, foldable states).
- **Don't** apply `safeDrawingPadding()` AND rely on `Scaffold`'s automatic padding — you'll double-inset.
- **Don't** forget `imePadding()` on screens with text fields — edge-to-edge means the keyboard can overlap content.
- **Don't** leave `android:windowSoftInputMode="adjustResize"` on the Activity and expect it to work the same way as before edge-to-edge — with edge-to-edge you should handle IME via `imePadding()` / `Modifier.imeNestedScroll()` instead.

### Predictive back (Android 14+ / API 34+)

Opt in at the manifest level:

```xml
<application android:enableOnBackInvokedCallback="true" ...>
```

Compose handles this automatically for `ModalBottomSheet`, `AlertDialog`, and the Navigable adaptive scaffolds (`NavigableListDetailPaneScaffold`, `NavigableSupportingPaneScaffold`) as of `material3:1.4.0+` and `material3-adaptive:1.1.0+`. For custom destinations, use `PredictiveBackHandler` from `androidx.activity:activity-compose` to draw a peek animation while the user drags the back gesture.

---

---

## Expressive components (2025+)

Moved to sibling file `compose-expressive.md` — M3 Expressive recipes (MotionScheme, MaterialShapes, ButtonGroup, SplitButton, FloatingActionButtonMenu, HorizontalFloatingToolbar, LoadingIndicator, Carousels, WideNavigationRail, AppBarWithSearch, SecureTextField, Text.autoSize).

## Adaptive layouts

Moved to sibling file `compose-adaptive.md` — window info primitives, `NavigationSuiteScaffold`, `NavigableListDetailPaneScaffold`, `NavigableSupportingPaneScaffold`, drag-to-resize, `LazyVerticalGrid` feed layout.

## M2 → M3 quick map (Compose)

| M2 import | M3 import |
|---|---|
| `androidx.compose.material.MaterialTheme` | `androidx.compose.material3.MaterialTheme` |
| `androidx.compose.material.Button` | `androidx.compose.material3.Button` |
| `androidx.compose.material.TopAppBar` | `androidx.compose.material3.TopAppBar` |
| `androidx.compose.material.BottomNavigation` | `androidx.compose.material3.NavigationBar` |
| `androidx.compose.material.BottomDrawer` | `androidx.compose.material3.ModalBottomSheet` |
| `androidx.compose.material.ExperimentalMaterialApi` | mostly stable in material3; remove opt-ins that moved |

If in doubt, `import androidx.compose.material3.*` and fix any unresolved symbols against the current catalog.
