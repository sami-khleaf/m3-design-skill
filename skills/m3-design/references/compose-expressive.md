# Material 3 Expressive in Jetpack Compose

Compose recipes for M3 Expressive (2025+). For the design guidance (when to use, do's/don'ts, platform-availability matrix), see the sibling `expressive.md`. For classic M3 Compose recipes, see `compose.md`. For adaptive-layout recipes, see `compose-adaptive.md`.

---

Material 3 Expressive adds new components, an expanded shape library, and a spring-based motion system on top of classic M3. This section contains the Compose recipes; for the design guidance (when to use which, do's / don'ts), platform availability matrix, and Flutter/XML gaps, see `expressive.md`.

### Library versions (Compose)

- `androidx.compose.material3:material3:1.4.0` — last stable; ships `SplitButton`, `FloatingActionButtonMenu`, `LoadingIndicator`, `HorizontalCenteredHeroCarousel`, `DragHandle`, `SecureTextField`, `Text.autoSize`, `MotionScheme` usage inside components.
- `androidx.compose.material3:material3:1.5.0-alpha*` — ships `ButtonGroup`, `HorizontalFloatingToolbar` / `VerticalFloatingToolbar`, `WideNavigationRail`, `AppBarWithSearch` (replaces `TopSearchBar`), new menu APIs (toggleable/selectable items, groups, popup), stable Carousel APIs (Multi-Browse / Uncontained), expressive list items.
- `MaterialShapes` is in the alpha line (`1.4.0-alpha10+`, still evolving).

Most Expressive APIs require an opt-in:

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun MyScreen() { /* use Expressive APIs here */ }
```

Missing the opt-in is a compile error, not a warning — add it on the outermost composable that uses Expressive APIs.

### Motion scheme

```kotlin
MaterialTheme(
    colorScheme  = AppColorScheme,
    typography   = AppTypography,
    shapes       = AppShapes,
    motionScheme = MotionScheme.expressive(),   // or MotionScheme.standard()
) { /* ... */ }

// Read tokens in your own animations:
val spec = MaterialTheme.motionScheme.defaultSpatialSpec<Dp>()
val offset by animateDpAsState(if (expanded) 120.dp else 0.dp, animationSpec = spec)

// In a Modifier.Node (currentValueOf is CompositionLocalConsumerModifierNode API):
// val motion = currentValueOf(MotionTheme.LocalMotionScheme)
```

Rule of thumb: **spatial** specs for size/position animations, **effects** specs for color/opacity. Use `fast*` for micro (<200 ms), `default*` for normal, `slow*` for deliberate.

### MaterialShapes (polygonal shapes)

```kotlin
import androidx.compose.material3.MaterialShapes

Box(
    modifier = Modifier
        .size(96.dp)
        .clip(MaterialShapes.Cookie9Sided.toShape())
        .background(MaterialTheme.colorScheme.primaryContainer),
)

// Morph between two shapes (e.g., selection state)
val morph = remember { Morph(start = MaterialShapes.Square, end = MaterialShapes.Clover) }
val progress by animateFloatAsState(
    targetValue  = if (selected) 1f else 0f,
    animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec(),
)
Box(Modifier.size(64.dp).clip(MorphedShape(morph, progress)))
```

Shape names available include `Circle`, `Square`, `Slanted`, `Arch`, `Fan`, `Arrow`, `SemiCircle`, `Oval`, `Pill`, `Triangle`, `Diamond`, `ClamShell`, `Pentagon`, `Gem`, `Sunny`, `VerySunny`, `Cookie4Sided` … `Cookie12Sided`, `Flower`, `Burst`, `Boom`, `SoftBurst`, `Puffy`, `PuffyDiamond`, `Pixel4`, `Pixel9`. Consult the current `MaterialShapes` reference for the full list (it grows across alphas).

### Button group

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
ButtonGroup(
    overflowIndicator = { state ->
        FilledIconButton(onClick = { state.show() }) {
            Icon(Icons.Default.MoreHoriz, contentDescription = "More actions")
        }
    },
) {
    customItem(
        buttonGroupContent = {
            FilledIconButton(onClick = { /* bold */ }) {
                Icon(Icons.Default.FormatBold, contentDescription = "Bold")
            }
        },
        menuContent = { DropdownMenuItem(text = { Text("Bold") }, onClick = { /* bold */ }) },
    )
    customItem(
        buttonGroupContent = {
            FilledIconButton(onClick = { /* italic */ }) {
                Icon(Icons.Default.FormatItalic, contentDescription = "Italic")
            }
        },
        menuContent = { DropdownMenuItem(text = { Text("Italic") }, onClick = { /* italic */ }) },
    )
    customItem(
        buttonGroupContent = {
            FilledIconButton(onClick = { /* underline */ }) {
                Icon(Icons.Default.FormatUnderlined, contentDescription = "Underline")
            }
        },
        menuContent = { DropdownMenuItem(text = { Text("Underline") }, onClick = { /* ... */ }) },
    )
}
```

### Split button

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun SaveSplitButton(onSave: () -> Unit, onSaveAs: () -> Unit, onSaveCopy: () -> Unit) {
    var menuOpen by remember { mutableStateOf(false) }
    SplitButtonLayout(
        leadingButton = {
            SplitButtonDefaults.LeadingButton(onClick = onSave) { Text("Save") }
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
        DropdownMenuItem(text = { Text("Save as…") }, onClick = { onSaveAs(); menuOpen = false })
        DropdownMenuItem(text = { Text("Save a copy") }, onClick = { onSaveCopy(); menuOpen = false })
    }
}
```

### FAB menu

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ComposeFabMenu() {
    var expanded by rememberSaveable { mutableStateOf(false) }
    FloatingActionButtonMenu(
        expanded = expanded,
        button = {
            ToggleFloatingActionButton(
                checked = expanded,
                onCheckedChange = { expanded = it },
            ) {
                Icon(
                    imageVector = if (expanded) Icons.Default.Close else Icons.Default.Add,
                    contentDescription = if (expanded) "Close menu" else "Create",
                )
            }
        },
    ) {
        FloatingActionButtonMenuItem(
            onClick = { /* email */; expanded = false },
            icon = { Icon(Icons.Default.Email, contentDescription = null) },
            text = { Text("Email") },
        )
        FloatingActionButtonMenuItem(
            onClick = { /* chat */; expanded = false },
            icon = { Icon(Icons.Default.Chat, contentDescription = null) },
            text = { Text("Chat") },
        )
        FloatingActionButtonMenuItem(
            onClick = { /* call */; expanded = false },
            icon = { Icon(Icons.Default.Call, contentDescription = null) },
            text = { Text("Call") },
        )
    }
}
```

### Loading indicator (Expressive)

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
LoadingIndicator(modifier = Modifier.size(48.dp))                  // indeterminate, shape-morphing
LoadingIndicator(progress = { uploadFraction })                    // determinate
```

### Floating toolbar (horizontal / vertical)

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun EditorToolbar(expanded: Boolean) {
    HorizontalFloatingToolbar(
        expanded = expanded,
        leadingContent = {
            IconButton(onClick = { /* bold */ }) { Icon(Icons.Default.FormatBold, contentDescription = "Bold") }
        },
        trailingContent = {
            IconButton(onClick = { /* more */ }) { Icon(Icons.Default.MoreVert, contentDescription = "More") }
        },
        content = {
            IconButton(onClick = { /* italic */ }) { Icon(Icons.Default.FormatItalic, contentDescription = "Italic") }
            IconButton(onClick = { /* underline */ }) { Icon(Icons.Default.FormatUnderlined, contentDescription = "Underline") }
            IconButton(onClick = { /* strike */ }) { Icon(Icons.Default.StrikethroughS, contentDescription = "Strikethrough") }
        },
    )
}

// Vertical variant exists as VerticalFloatingToolbar with the same content slots.
```

### Carousels

```kotlin
@OptIn(ExperimentalMaterial3Api::class)
HorizontalMultiBrowseCarousel(
    state = rememberCarouselState { items.size },
    preferredItemWidth = 186.dp,
    itemSpacing = 8.dp,
    modifier = Modifier.fillMaxWidth().height(205.dp),
) { i ->
    Card(modifier = Modifier.size(186.dp, 200.dp)) {
        AsyncImage(
            model = items[i].url,
            contentDescription = items[i].title,
            modifier = Modifier.fillMaxSize(),
            contentScale = ContentScale.Crop,
        )
    }
}

// Other variants:
HorizontalUncontainedCarousel(state = /* ... */, itemWidth = 186.dp) { /* items */ }
HorizontalCenteredHeroCarousel(state = /* ... */) { /* items */ }
```

### Wide navigation rail

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun AppWideRail(selected: Int, onSelected: (Int) -> Unit) {
    WideNavigationRail(
        header = {
            ExtendedFloatingActionButton(
                onClick = { /* compose */ },
                icon    = { Icon(Icons.Default.Add, contentDescription = null) },
                text    = { Text("Compose") },
            )
        },
    ) {
        destinations.forEachIndexed { i, (label, outlined, filled) ->
            WideNavigationRailItem(
                selected = i == selected,
                onClick  = { onSelected(i) },
                icon     = { Icon(if (i == selected) filled else outlined, contentDescription = label) },
                label    = { Text(label) },
            )
        }
    }
}
```

Use when the window size class is medium/expanded and a standard `NavigationRail` feels too narrow for labels.

### App bar with search (replaces TopSearchBar)

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
AppBarWithSearch(
    title = { Text("Inbox") },
    navigationIcon = {
        IconButton(onClick = { /* open drawer */ }) { Icon(Icons.Default.Menu, contentDescription = "Menu") }
    },
    actions = {
        IconButton(onClick = { /* refresh */ }) { Icon(Icons.Default.Refresh, contentDescription = "Refresh") }
    },
    // Tap-to-expand search behavior is built in; pass state for a controlled variant.
)
```

On `material3:1.4.0` you still have `TopSearchBar` / `SearchBar` — migrate to `AppBarWithSearch` once you're on `1.5.0`.

### New menu APIs (toggleable, selectable, grouped)

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
DropdownMenu(expanded = open, onDismissRequest = { open = false }) {
    // Grouped header
    MenuGroupHeader(text = { Text("Display") })

    // Toggleable item (like a checkbox in a menu)
    DropdownMenuItem(
        text = { Text("Show dividers") },
        leadingIcon = { Icon(Icons.Default.HorizontalRule, contentDescription = null) },
        trailingIcon = { Checkbox(checked = showDividers, onCheckedChange = null) },
        onClick = { showDividers = !showDividers },
    )

    // Selectable item with supporting text
    DropdownMenuItem(
        text = { Text("Compact") },
        // supportingText = { Text("Fits more rows on screen") }, // available in newer alphas
        trailingIcon = if (density == Density.Compact) {
            { Icon(Icons.Default.Check, contentDescription = null) }
        } else null,
        onClick = { density = Density.Compact; open = false },
    )
}
```

The exact API surface for `MenuGroupHeader`, supporting text, and toggleable items is evolving across `1.5.0-alpha*` releases — check the current `MenuDefaults` / `DropdownMenuItem` signature against your target version.

### Secure text field

```kotlin
var password by remember { mutableStateOf(TextFieldValue("")) }

OutlinedSecureTextField(
    state = rememberTextFieldState(),
    label = { Text("Password") },
    textObfuscationMode = TextObfuscationMode.RevealLastTyped, // or .Hidden / .Visible
    keyboardOptions = KeyboardOptions(imeAction = ImeAction.Done),
    modifier = Modifier.fillMaxWidth(),
)
```

Prefer over manual `PasswordVisualTransformation` — this composable coordinates with IME and screen-reader semantics correctly, and avoids holding the plaintext in recompositions longer than needed.

### Text auto-size

```kotlin
Text(
    "Hero headline that should fit",
    autoSize = TextAutoSize.StepBased(minFontSize = 24.sp, maxFontSize = 48.sp, stepSize = 2.sp),
    maxLines = 2,
)
```

Good for responsive hero cards and marketing text.

---

