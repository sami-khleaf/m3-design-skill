# Material 3 in Android XML (com.google.android.material)

Setup, theming, and XML snippets for every M3 component using the Material Components for Android (MDC) library.

## Table of contents

- [Setup](#setup)
- [Base theme](#base-theme)
- [Dynamic color](#dynamic-color)
- [Recipes: actions](#recipes-actions)
- [Recipes: containment](#recipes-containment)
- [Recipes: navigation](#recipes-navigation)
- [Recipes: selection](#recipes-selection)
- [Recipes: text input](#recipes-text-input)
- [Recipes: feedback](#recipes-feedback)
- [Expressive components (MDC 1.13+)](#expressive-components-mdc-113)
- [Migrating from Theme.MaterialComponents](#migrating-from-themematerialcomponents)

---

## Setup

### Gradle

```kotlin
dependencies {
    // 1.13.0 (stable since March 11, 2026) is recommended — it ships the first stable set of
    // Material 3 Expressive components (MaterialButtonGroup, MaterialSplitButton,
    // FloatingToolbarLayout, DockedToolbarLayout, LoadingIndicator). 1.12.0 is fine as a
    // classic-M3-only baseline if you explicitly don't want Expressive APIs yet.
    implementation("com.google.android.material:material:1.13.0")
    // 1.14.0-alpha* is the current pre-release line with additional Expressive refinements.
}
```

In `AndroidManifest.xml`, set the app theme:

```xml
<application
    android:theme="@style/Theme.App"
    ...>
</application>
```

---

## Base theme

In `res/values/themes.xml`:

```xml
<resources>
    <style name="Theme.App" parent="Theme.Material3.DayNight.NoActionBar">
        <!-- Core color roles (map to Theme Builder export) -->
        <item name="colorPrimary">@color/primary</item>
        <item name="colorOnPrimary">@color/on_primary</item>
        <item name="colorPrimaryContainer">@color/primary_container</item>
        <item name="colorOnPrimaryContainer">@color/on_primary_container</item>
        <item name="colorSecondary">@color/secondary</item>
        <item name="colorOnSecondary">@color/on_secondary</item>
        <item name="colorSecondaryContainer">@color/secondary_container</item>
        <item name="colorOnSecondaryContainer">@color/on_secondary_container</item>
        <item name="colorTertiary">@color/tertiary</item>
        <item name="colorOnTertiary">@color/on_tertiary</item>
        <item name="colorTertiaryContainer">@color/tertiary_container</item>
        <item name="colorOnTertiaryContainer">@color/on_tertiary_container</item>
        <item name="colorError">@color/error</item>
        <item name="colorOnError">@color/on_error</item>
        <item name="colorErrorContainer">@color/error_container</item>
        <item name="colorOnErrorContainer">@color/on_error_container</item>
        <item name="colorSurface">@color/surface</item>
        <item name="colorOnSurface">@color/on_surface</item>
        <item name="colorSurfaceVariant">@color/surface_variant</item>
        <item name="colorOnSurfaceVariant">@color/on_surface_variant</item>
        <item name="colorSurfaceContainerLowest">@color/surface_container_lowest</item>
        <item name="colorSurfaceContainerLow">@color/surface_container_low</item>
        <item name="colorSurfaceContainer">@color/surface_container</item>
        <item name="colorSurfaceContainerHigh">@color/surface_container_high</item>
        <item name="colorSurfaceContainerHighest">@color/surface_container_highest</item>
        <item name="colorOutline">@color/outline</item>
        <item name="colorOutlineVariant">@color/outline_variant</item>
        <item name="android:colorBackground">@color/surface</item>

        <!-- Status/nav bar -->
        <item name="android:statusBarColor">?attr/colorSurface</item>
        <item name="android:windowLightStatusBar">true</item>
        <item name="android:navigationBarColor">?attr/colorSurfaceContainer</item>

        <!-- Shape scale -->
        <item name="shapeAppearanceCornerExtraSmall">@style/ShapeAppearance.App.Corner.ExtraSmall</item>
        <item name="shapeAppearanceCornerSmall">@style/ShapeAppearance.App.Corner.Small</item>
        <item name="shapeAppearanceCornerMedium">@style/ShapeAppearance.App.Corner.Medium</item>
        <item name="shapeAppearanceCornerLarge">@style/ShapeAppearance.App.Corner.Large</item>
        <item name="shapeAppearanceCornerExtraLarge">@style/ShapeAppearance.App.Corner.ExtraLarge</item>
    </style>

    <style name="ShapeAppearance.App.Corner.ExtraSmall" parent="ShapeAppearance.Material3.Corner.ExtraSmall">
        <item name="cornerSize">4dp</item>
    </style>
    <style name="ShapeAppearance.App.Corner.Small"      parent="ShapeAppearance.Material3.Corner.Small"><item name="cornerSize">8dp</item></style>
    <style name="ShapeAppearance.App.Corner.Medium"     parent="ShapeAppearance.Material3.Corner.Medium"><item name="cornerSize">12dp</item></style>
    <style name="ShapeAppearance.App.Corner.Large"      parent="ShapeAppearance.Material3.Corner.Large"><item name="cornerSize">16dp</item></style>
    <style name="ShapeAppearance.App.Corner.ExtraLarge" parent="ShapeAppearance.Material3.Corner.ExtraLarge"><item name="cornerSize">28dp</item></style>
</resources>
```

`res/values-night/themes.xml` mirrors the structure with dark color references.

### Typography

The M3 type scale ships as text-appearance styles you can reference:

```xml
<TextView
    android:text="@string/title"
    android:textAppearance="?attr/textAppearanceHeadlineSmall"/>

<TextView
    android:text="@string/body"
    android:textAppearance="?attr/textAppearanceBodyLarge"/>
```

Available: `textAppearanceDisplayLarge/Medium/Small`, `textAppearanceHeadline*`, `textAppearanceTitle*`, `textAppearanceBody*`, `textAppearanceLabel*`.

---

## Dynamic color

```kotlin
// in Application.onCreate()
DynamicColors.applyToActivitiesIfAvailable(this)
```

Your base theme should remain `Theme.Material3.DayNight.*`. Dynamic color applies only on Android 12+ and leaves older devices on your static scheme.

For opt-in per-activity:

```kotlin
DynamicColors.applyToActivityIfAvailable(this) // in Activity.onCreate before setContentView
```

---

## Recipes: actions

### Buttons

```xml
<!-- Filled (primary) -->
<com.google.android.material.button.MaterialButton
    android:id="@+id/save"
    style="@style/Widget.Material3.Button"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="@string/save"/>

<!-- Filled tonal -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.TonalButton"
    .../>

<!-- Elevated -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.ElevatedButton"
    .../>

<!-- Outlined -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.OutlinedButton"
    .../>

<!-- Text -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.TextButton"
    .../>

<!-- With icon -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button"
    app:icon="@drawable/ic_add"
    app:iconGravity="textStart"
    android:text="@string/add"/>
```

### Icon buttons

```xml
<!-- Standard -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.IconButton"
    android:contentDescription="@string/like"
    app:icon="@drawable/ic_favorite_border"/>

<!-- Filled / Filled Tonal / Outlined -->
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.IconButton.Filled"       .../>
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.IconButton.Filled.Tonal" .../>
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button.IconButton.Outlined"     .../>
```

### FAB

```xml
<com.google.android.material.floatingactionbutton.FloatingActionButton
    android:id="@+id/fab"
    style="@style/Widget.Material3.FloatingActionButton.Primary"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:contentDescription="@string/compose"
    app:srcCompat="@drawable/ic_add"/>

<!-- Variants: .Primary, .Secondary, .Tertiary, .Surface; .Small / .Large -->
```

### Extended FAB

```xml
<com.google.android.material.floatingactionbutton.ExtendedFloatingActionButton
    android:id="@+id/efab"
    style="@style/Widget.Material3.ExtendedFloatingActionButton.Primary"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="@string/compose"
    app:icon="@drawable/ic_add"/>
```

Call `.extend()` / `.shrink()` in code to toggle expanded/collapsed on scroll.

### Segmented buttons (MaterialButtonToggleGroup)

```xml
<com.google.android.material.button.MaterialButtonToggleGroup
    android:id="@+id/toggle"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    app:singleSelection="true"
    app:selectionRequired="true">
    <com.google.android.material.button.MaterialButton
        style="?attr/materialButtonOutlinedStyle"
        android:id="@+id/day"   android:text="@string/day"/>
    <com.google.android.material.button.MaterialButton
        style="?attr/materialButtonOutlinedStyle"
        android:id="@+id/week"  android:text="@string/week"/>
    <com.google.android.material.button.MaterialButton
        style="?attr/materialButtonOutlinedStyle"
        android:id="@+id/month" android:text="@string/month"/>
</com.google.android.material.button.MaterialButtonToggleGroup>
```

For multi-select (e.g., Bold / Italic / Underline where several can be active at once), set `app:singleSelection="false"` and `app:selectionRequired="false"`. Use `.checkedButtonIds` (plural) — `.checkedButtonId` returns `View.NO_ID` in multi-select mode.

#### Integration gotcha — listener re-entry

`MaterialButtonToggleGroup.addOnButtonCheckedListener` fires for *every* state change, including **programmatic** `check()` / `uncheck()` calls. When you drive the toolbar from external state (e.g., syncing Bold / Italic / Underline to the current text-selection formatting), naive wiring creates a feedback loop: cursor move → `syncToolbar()` flips a button → listener fires → applies the style back to the editor → cursor moves → repeat.

Guard with a flag so programmatic updates don't round-trip back to the model:

```kotlin
private var syncingFromModel = false

binding.formatting.addOnButtonCheckedListener { _, id, isChecked ->
    if (syncingFromModel) return@addOnButtonCheckedListener      // programmatic update, don't re-apply
    when (id) {
        R.id.bold      -> editor.setBold(isChecked)
        R.id.italic    -> editor.setItalic(isChecked)
        R.id.underline -> editor.setUnderline(isChecked)
    }
}

fun syncToolbar(styles: Set<StyleFlag>) {
    syncingFromModel = true
    try {
        binding.formatting.apply {
            if (StyleFlag.BOLD      in styles) check(R.id.bold)      else uncheck(R.id.bold)
            if (StyleFlag.ITALIC    in styles) check(R.id.italic)    else uncheck(R.id.italic)
            if (StyleFlag.UNDERLINE in styles) check(R.id.underline) else uncheck(R.id.underline)
        }
    } finally {
        syncingFromModel = false
    }
}
```

Same pattern applies to `MaterialButtonGroup` (MDC 1.13+) and to Compose's `SegmentedButton` / `FilterChip` when the selected state is driven by a ViewModel whose updates are triggered by UI callbacks. If you see a feedback loop, the re-entry guard is the first thing to reach for.

---

## Recipes: containment

### Cards

```xml
<!-- Filled -->
<com.google.android.material.card.MaterialCardView
    style="@style/Widget.Material3.CardView.Filled"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_margin="16dp">
    <LinearLayout
        android:orientation="vertical"
        android:padding="16dp"
        android:layout_width="match_parent"
        android:layout_height="wrap_content">
        <TextView android:textAppearance="?attr/textAppearanceTitleLarge" android:text="@string/title"/>
        <TextView android:textAppearance="?attr/textAppearanceBodyMedium" android:text="@string/body"/>
    </LinearLayout>
</com.google.android.material.card.MaterialCardView>

<!-- Elevated / Outlined -->
<com.google.android.material.card.MaterialCardView style="@style/Widget.Material3.CardView.Elevated" .../>
<com.google.android.material.card.MaterialCardView style="@style/Widget.Material3.CardView.Outlined" .../>
```

### Dialogs (MaterialAlertDialogBuilder)

```kotlin
MaterialAlertDialogBuilder(this)
    .setTitle(R.string.discard_title)
    .setMessage(R.string.discard_message)
    .setIcon(R.drawable.ic_delete_outline)
    .setPositiveButton(R.string.discard) { _, _ -> discard() }
    .setNegativeButton(R.string.keep_editing, null)
    .show()
```

The builder automatically uses M3 shape/color tokens.

### Bottom sheets

**Modal** — use `BottomSheetDialogFragment`:

```kotlin
class ShareSheet : BottomSheetDialogFragment() {
    override fun onCreateView(inflater: LayoutInflater, container: ViewGroup?, state: Bundle?) =
        inflater.inflate(R.layout.sheet_share, container, false)
}
```

```xml
<!-- sheet_share.xml -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:orientation="vertical"
    android:padding="16dp"
    android:layout_width="match_parent"
    android:layout_height="wrap_content">
    <View
        android:layout_width="32dp"
        android:layout_height="4dp"
        android:layout_gravity="center_horizontal"
        android:background="?attr/colorOnSurfaceVariant"
        android:layout_marginBottom="16dp"/>
    <TextView android:textAppearance="?attr/textAppearanceTitleLarge" android:text="@string/share"/>
    <!-- list items … -->
</LinearLayout>
```

**Standard / persistent** — attach a `BottomSheetBehavior` to a child of `CoordinatorLayout`:

```xml
<androidx.coordinatorlayout.widget.CoordinatorLayout ...>
    <!-- main content -->
    <FrameLayout android:id="@+id/sheet"
        android:background="?attr/colorSurfaceContainerLow"
        app:shapeAppearance="?attr/shapeAppearanceCornerLarge"
        app:behavior_peekHeight="80dp"
        app:layout_behavior="com.google.android.material.bottomsheet.BottomSheetBehavior"
        android:layout_width="match_parent"
        android:layout_height="match_parent"/>
</androidx.coordinatorlayout.widget.CoordinatorLayout>
```

### Lists (RecyclerView + ListItem layout)

There's no dedicated ListItem view; build the M3 list item structure inside a RecyclerView item layout:

```xml
<!-- item_contact.xml: 2-line list item -->
<LinearLayout
    android:minHeight="72dp"
    android:gravity="center_vertical"
    android:orientation="horizontal"
    android:paddingHorizontal="16dp"
    android:paddingVertical="8dp"
    android:background="?attr/selectableItemBackground"
    android:layout_width="match_parent"
    android:layout_height="wrap_content">
    <ImageView
        android:layout_width="40dp"
        android:layout_height="40dp"
        android:contentDescription="@null"
        .../>
    <LinearLayout
        android:orientation="vertical"
        android:paddingStart="16dp"
        android:layout_weight="1"
        android:layout_width="0dp"
        android:layout_height="wrap_content">
        <TextView android:textAppearance="?attr/textAppearanceBodyLarge" android:text="@string/name"/>
        <TextView android:textAppearance="?attr/textAppearanceBodyMedium"
                  android:textColor="?attr/colorOnSurfaceVariant" android:text="@string/email"/>
    </LinearLayout>
    <ImageView android:src="@drawable/ic_chevron_right"
        android:layout_width="24dp" android:layout_height="24dp"
        app:tint="?attr/colorOnSurfaceVariant" android:contentDescription="@null"/>
</LinearLayout>
```

### Dividers (MaterialDivider)

```xml
<com.google.android.material.divider.MaterialDivider
    android:layout_width="match_parent"
    android:layout_height="wrap_content"/>

<!-- Inset -->
<com.google.android.material.divider.MaterialDivider
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    app:dividerInsetStart="72dp"/>
```

For dividers between RecyclerView items: `MaterialDividerItemDecoration`.

---

## Recipes: navigation

### Top app bar (MaterialToolbar + AppBarLayout)

```xml
<com.google.android.material.appbar.AppBarLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    app:liftOnScroll="true">

    <com.google.android.material.appbar.MaterialToolbar
        android:id="@+id/toolbar"
        style="@style/Widget.Material3.Toolbar"
        android:layout_width="match_parent"
        android:layout_height="?attr/actionBarSize"
        app:navigationIcon="@drawable/ic_arrow_back"
        app:title="@string/inbox"
        app:menu="@menu/inbox"/>
</com.google.android.material.appbar.AppBarLayout>

<!-- Variants via style: -->
<!-- @style/Widget.Material3.Toolbar.OnSurface (default) -->
<!-- @style/Widget.Material3.Toolbar.CenterAligned -->
<!-- For Medium/Large: use CollapsingToolbarLayout.Medium / .Large styles -->
```

**Large / Medium** (collapsible):

```xml
<com.google.android.material.appbar.AppBarLayout ...>
    <com.google.android.material.appbar.CollapsingToolbarLayout
        style="@style/Widget.Material3.CollapsingToolbar.Large"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        app:title="@string/library"
        app:layout_scrollFlags="scroll|exitUntilCollapsed">
        <com.google.android.material.appbar.MaterialToolbar
            android:id="@+id/toolbar"
            style="@style/Widget.Material3.Toolbar"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"/>
    </com.google.android.material.appbar.CollapsingToolbarLayout>
</com.google.android.material.appbar.AppBarLayout>
```

### Bottom app bar

```xml
<com.google.android.material.bottomappbar.BottomAppBar
    android:id="@+id/bar"
    style="@style/Widget.Material3.BottomAppBar"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_gravity="bottom"
    app:fabAlignmentMode="end"
    app:menu="@menu/compose"/>

<com.google.android.material.floatingactionbutton.FloatingActionButton
    style="@style/Widget.Material3.FloatingActionButton.Primary"
    app:layout_anchor="@id/bar"
    app:srcCompat="@drawable/ic_send"
    .../>
```

### Navigation bar

```xml
<com.google.android.material.bottomnavigation.BottomNavigationView
    android:id="@+id/nav"
    style="@style/Widget.Material3.BottomNavigationView"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    app:menu="@menu/bottom_nav"/>
```

```xml
<!-- menu/bottom_nav.xml -->
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/home"    android:icon="@drawable/ic_home_selector"    android:title="@string/home"/>
    <item android:id="@+id/search"  android:icon="@drawable/ic_search_selector"  android:title="@string/search"/>
    <item android:id="@+id/library" android:icon="@drawable/ic_library_selector" android:title="@string/library"/>
</menu>
```

Icon selector swaps outlined (unchecked) and filled (checked):

```xml
<!-- drawable/ic_home_selector.xml -->
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:state_checked="true"  android:drawable="@drawable/ic_home_filled"/>
    <item                                android:drawable="@drawable/ic_home_outlined"/>
</selector>
```

### Navigation rail

```xml
<com.google.android.material.navigationrail.NavigationRailView
    android:id="@+id/rail"
    style="@style/Widget.Material3.NavigationRailView"
    android:layout_width="wrap_content"
    android:layout_height="match_parent"
    app:headerLayout="@layout/rail_header_fab"
    app:menu="@menu/rail"/>
```

### Navigation drawer

```xml
<androidx.drawerlayout.widget.DrawerLayout
    android:id="@+id/drawerLayout"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <!-- main content -->
    <FrameLayout android:id="@+id/container"
        android:layout_width="match_parent" android:layout_height="match_parent"/>

    <com.google.android.material.navigation.NavigationView
        android:id="@+id/drawer"
        style="@style/Widget.Material3.NavigationView"
        android:layout_width="wrap_content"
        android:layout_height="match_parent"
        android:layout_gravity="start"
        app:headerLayout="@layout/drawer_header"
        app:menu="@menu/drawer_menu"/>
</androidx.drawerlayout.widget.DrawerLayout>
```

### Tabs

```xml
<com.google.android.material.tabs.TabLayout
    android:id="@+id/tabs"
    style="@style/Widget.Material3.TabLayout"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"/>

<!-- Styles: .Primary (default under top app bar) and .Secondary for nested -->
```

Wire to a ViewPager2 via `TabLayoutMediator`.

### Search bar

```xml
<com.google.android.material.search.SearchBar
    android:id="@+id/searchBar"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:hint="@string/search_hint"/>

<com.google.android.material.search.SearchView
    android:id="@+id/searchView"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    app:layout_anchor="@id/searchBar"
    android:hint="@string/search_hint">
    <!-- results content (RecyclerView, etc.) -->
</com.google.android.material.search.SearchView>
```

---

## Recipes: selection

### Chips (ChipGroup + Chip)

```xml
<com.google.android.material.chip.ChipGroup
    android:id="@+id/filters"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    app:singleSelection="false"
    app:chipSpacingHorizontal="8dp">

    <com.google.android.material.chip.Chip
        style="@style/Widget.Material3.Chip.Assist"
        android:text="@string/add_to_calendar"
        app:chipIcon="@drawable/ic_calendar"/>

    <com.google.android.material.chip.Chip
        style="@style/Widget.Material3.Chip.Filter"
        android:text="@string/available"
        android:checkable="true"/>

    <com.google.android.material.chip.Chip
        style="@style/Widget.Material3.Chip.Input"
        android:text="@string/user_email"
        app:closeIconVisible="true"/>

    <com.google.android.material.chip.Chip
        style="@style/Widget.Material3.Chip.Suggestion"
        android:text="@string/quick_reply"/>
</com.google.android.material.chip.ChipGroup>
```

### Checkboxes / Radios / Switches

```xml
<com.google.android.material.checkbox.MaterialCheckBox
    style="@style/Widget.Material3.CompoundButton.CheckBox"
    android:text="@string/remember_me"
    android:layout_width="wrap_content" android:layout_height="wrap_content"/>

<RadioGroup android:layout_width="match_parent" android:layout_height="wrap_content">
    <com.google.android.material.radiobutton.MaterialRadioButton
        style="@style/Widget.Material3.CompoundButton.RadioButton"
        android:text="@string/option_a"
        android:layout_width="wrap_content" android:layout_height="wrap_content"/>
    <!-- more radio buttons -->
</RadioGroup>

<com.google.android.material.materialswitch.MaterialSwitch
    style="@style/Widget.Material3.CompoundButton.MaterialSwitch"
    android:text="@string/notifications"
    android:layout_width="wrap_content" android:layout_height="wrap_content"/>
```

### Menus

Overflow menu via Toolbar `app:menu` (standard Android). Popup dropdown:

```kotlin
val popup = PopupMenu(context, anchorView)
popup.menuInflater.inflate(R.menu.item_menu, popup.menu)
popup.setOnMenuItemClickListener { /* handle */ true }
popup.show()
```

Exposed dropdown (select-from-list text field):

```xml
<com.google.android.material.textfield.TextInputLayout
    style="@style/Widget.Material3.TextInputLayout.OutlinedBox.ExposedDropdownMenu"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:hint="@string/country">
    <AutoCompleteTextView
        android:id="@+id/country"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:inputType="none"
        android:editable="false"/>
</com.google.android.material.textfield.TextInputLayout>
```

```kotlin
(country as AutoCompleteTextView).setAdapter(ArrayAdapter(ctx, R.layout.list_item, countries))
```

### Date / time pickers

```kotlin
// Date
val picker = MaterialDatePicker.Builder.datePicker()
    .setTitleText(R.string.select_date)
    .setSelection(MaterialDatePicker.todayInUtcMilliseconds())
    .build()
picker.addOnPositiveButtonClickListener { ts -> /* use ts */ }
picker.show(supportFragmentManager, "date")

// Range
val range = MaterialDatePicker.Builder.dateRangePicker().build()
range.addOnPositiveButtonClickListener { pair -> /* pair.first, pair.second */ }

// Time
val time = MaterialTimePicker.Builder()
    .setTimeFormat(TimeFormat.CLOCK_24H)
    .setInputMode(MaterialTimePicker.INPUT_MODE_CLOCK) // or INPUT_MODE_KEYBOARD
    .setHour(9).setMinute(0)
    .build()
time.addOnPositiveButtonClickListener { /* time.hour, time.minute */ }
time.show(supportFragmentManager, "time")
```

---

## Recipes: text input

```xml
<!-- Outlined -->
<com.google.android.material.textfield.TextInputLayout
    style="@style/Widget.Material3.TextInputLayout.OutlinedBox"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:hint="@string/email"
    app:startIconDrawable="@drawable/ic_email"
    app:endIconMode="clear_text"
    app:helperText="@string/email_helper"
    app:helperTextEnabled="true">
    <com.google.android.material.textfield.TextInputEditText
        android:id="@+id/email"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:inputType="textEmailAddress"
        android:imeOptions="actionNext"/>
</com.google.android.material.textfield.TextInputLayout>

<!-- Filled -->
<com.google.android.material.textfield.TextInputLayout
    style="@style/Widget.Material3.TextInputLayout.FilledBox"
    ...>
    <com.google.android.material.textfield.TextInputEditText .../>
</com.google.android.material.textfield.TextInputLayout>

<!-- Password (toggle visibility) -->
<com.google.android.material.textfield.TextInputLayout
    style="@style/Widget.Material3.TextInputLayout.OutlinedBox"
    android:hint="@string/password"
    app:endIconMode="password_toggle">
    <com.google.android.material.textfield.TextInputEditText
        android:inputType="textPassword"/>
</com.google.android.material.textfield.TextInputLayout>
```

Set errors in code:

```kotlin
emailLayout.error = if (isValid(email.text.toString())) null else getString(R.string.email_invalid)
```

---

## Recipes: feedback

### Snackbar

```kotlin
Snackbar.make(rootView, R.string.message_deleted, Snackbar.LENGTH_SHORT)
    .setAction(R.string.undo) { undo() }
    .show()
```

Anchor to a FAB so the snackbar pushes the FAB up rather than covering it:

```kotlin
Snackbar.make(rootView, …, …).setAnchorView(fab).show()
```

### Tooltips

```xml
<!-- attribute on any view -->
<ImageButton
    android:id="@+id/like"
    android:src="@drawable/ic_favorite"
    android:contentDescription="@string/like"
    android:tooltipText="@string/like_tooltip"
    android:background="?attr/selectableItemBackgroundBorderless"
    android:layout_width="48dp"
    android:layout_height="48dp"/>
```

### Progress indicators

```xml
<com.google.android.material.progressindicator.LinearProgressIndicator
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:indeterminate="true"/>

<com.google.android.material.progressindicator.LinearProgressIndicator
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:progress="60"
    android:max="100"/>

<com.google.android.material.progressindicator.CircularProgressIndicator
    android:layout_width="48dp"
    android:layout_height="48dp"
    android:indeterminate="true"/>
```

### Badges

Attach to menu items / BottomNavigationView items via code:

```kotlin
val badge = nav.getOrCreateBadge(R.id.messages)
badge.isVisible = true
badge.number = 12
badge.backgroundColor = MaterialColors.getColor(this, R.attr.colorError, 0)
```

### Sliders

```xml
<com.google.android.material.slider.Slider
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:valueFrom="0"
    android:valueTo="100"
    android:value="50"
    android:stepSize="1"/>

<com.google.android.material.slider.RangeSlider
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:valueFrom="0"
    android:valueTo="100"
    app:values="@array/default_range"
    android:stepSize="1"/>
```

---

## Pull-to-refresh

AndroidX `SwipeRefreshLayout` is the canonical widget (not MDC-specific; works with M3 themes).

```xml
<androidx.swiperefreshlayout.widget.SwipeRefreshLayout
    android:id="@+id/swipe"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    app:layout_behavior="@string/appbar_scrolling_view_behavior">

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/items"
        android:layout_width="match_parent"
        android:layout_height="match_parent"/>
</androidx.swiperefreshlayout.widget.SwipeRefreshLayout>
```

Wire in Kotlin (tint to match your M3 theme):

```kotlin
binding.swipe.apply {
    setColorSchemeColors(
        MaterialColors.getColor(this, R.attr.colorPrimary, 0),
    )
    setProgressBackgroundColorSchemeColor(
        MaterialColors.getColor(this, R.attr.colorSurfaceContainerHigh, 0),
    )
    setOnRefreshListener { viewModel.refresh() }
}

viewModel.isRefreshing.observe(viewLifecycleOwner) { binding.swipe.isRefreshing = it }
```

### Don'ts

- Don't hard-code spinner colors — use `?attr/colorPrimary` and `?attr/colorSurfaceContainerHigh` via `MaterialColors.getColor(...)` so dynamic color / dark mode work.

---

## Swipe-to-dismiss (RecyclerView + `ItemTouchHelper`)

Attach an `ItemTouchHelper` with swipe directions and handle `onSwiped`:

```kotlin
val swipeCallback = object : ItemTouchHelper.SimpleCallback(
    0,                                              // no drag
    ItemTouchHelper.LEFT or ItemTouchHelper.RIGHT,  // swipe horizontally
) {
    override fun onMove(rv: RecyclerView, a: ViewHolder, b: ViewHolder) = false

    override fun onSwiped(viewHolder: ViewHolder, direction: Int) {
        val position = viewHolder.bindingAdapterPosition
        val item = adapter.currentList[position]
        viewModel.archive(item)

        // Offer Undo
        Snackbar.make(binding.root, R.string.archived, Snackbar.LENGTH_LONG)
            .setAction(R.string.undo) { viewModel.unarchive(item) }
            .show()
    }

    override fun onChildDraw(
        c: Canvas, rv: RecyclerView, vh: ViewHolder,
        dX: Float, dY: Float, actionState: Int, isCurrentlyActive: Boolean,
    ) {
        // Paint an error-container background + icon behind the swipe
        // ... (draw MaterialColors.getColor(ctx, R.attr.colorErrorContainer, 0) etc.)
        super.onChildDraw(c, rv, vh, dX, dY, actionState, isCurrentlyActive)
    }
}
ItemTouchHelper(swipeCallback).attachToRecyclerView(binding.list)
```

### Do's

- Draw a colored background behind the swiping row with an icon indicating the action; resolve the color via `MaterialColors.getColor(ctx, R.attr.colorErrorContainer, 0)` (destructive) or `R.attr.colorSecondaryContainer` (neutral).
- Always pair destructive swipe dismissals with an Undo snackbar — the gesture is easy to trigger by accident.

---

## Edge-to-edge & window insets (Android 15+)

Android 15 (API 35) enforces **edge-to-edge by default** when `targetSdk = 35+`. Your views draw under the system bars; you must inset them yourself or content/taps will be swallowed by the navigation bar / cutout.

### Enable edge-to-edge from the Activity

```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
    enableEdgeToEdge()                  // androidx.activity:activity
    super.onCreate(savedInstanceState)
    setContentView(R.layout.activity_main)
}
```

### Apply insets to views

Use `ViewCompat.setOnApplyWindowInsetsListener` and the `WindowInsetsCompat.Type.*` constants:

```kotlin
ViewCompat.setOnApplyWindowInsetsListener(binding.root) { v, insets ->
    val bars = insets.getInsets(
        WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.displayCutout()
    )
    v.updatePadding(left = bars.left, top = bars.top, right = bars.right, bottom = bars.bottom)
    WindowInsetsCompat.CONSUMED
}
```

For IME (keyboard):

```kotlin
ViewCompat.setOnApplyWindowInsetsListener(binding.scrollingContent) { v, insets ->
    val ime = insets.getInsets(WindowInsetsCompat.Type.ime())
    v.updatePadding(bottom = ime.bottom)
    insets
}
```

Or set `android:fitsSystemWindows="true"` on a single root `CoordinatorLayout` / `DrawerLayout` for simple screens.

### Status / navigation bar colors under edge-to-edge

In `themes.xml`, leave these transparent (or nearly so) so your content shows through:

```xml
<item name="android:statusBarColor">@android:color/transparent</item>
<item name="android:navigationBarColor">@android:color/transparent</item>
<item name="android:windowLightStatusBar">true</item>    <!-- toggle in values-night -->
```

### Don'ts

- Don't hard-code `24dp` / `36dp` status-bar height — the inset is dynamic (gesture vs 3-button nav, cutouts, foldable states).
- Don't apply `android:fitsSystemWindows="true"` on a child view — it's for top-level insets; nested use double-insets.
- Don't set an opaque `navigationBarColor` after opting into edge-to-edge — the system already draws a protective scrim when needed.

### Predictive back (Android 14+ / API 34+)

Opt in at the manifest level:

```xml
<application android:enableOnBackInvokedCallback="true" ...>
```

Register a callback using `OnBackPressedDispatcher.addCallback(...)` on the Activity or Fragment. Material Components for Android (1.11+) wires predictive back into `BottomSheetDialogFragment`, `NavigationView`, and `SideSheetDialog` automatically — you only need the manifest opt-in.

---

## Expressive components (MDC 1.13+)

Material 3 Expressive components landed in the Material Components for Android library starting with the `1.13.0` release. See `expressive.md` for design guidance, component rationale, and the cross-platform availability matrix.

### Library version

```kotlin
dependencies {
    implementation("com.google.android.material:material:1.13.0")   // stable since 2026-03-11
}
```

1.13.0 is the first stable MDC release with the Expressive components below. Earlier versions (≤1.12.x) don't have them. 1.14.0-alpha* continues to refine Expressive styling if you can track pre-releases.

### Button group

```xml
<com.google.android.material.button.MaterialButtonGroup
    android:id="@+id/formatting"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    app:innerCornerSize="4dp"
    app:overflowMode="menu">

    <com.google.android.material.button.MaterialButton
        style="@style/Widget.Material3.Button.IconButton.Filled"
        android:id="@+id/bold"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        app:icon="@drawable/ic_format_bold"
        android:contentDescription="@string/bold"/>

    <com.google.android.material.button.MaterialButton
        style="@style/Widget.Material3.Button.IconButton.Filled"
        android:id="@+id/italic"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        app:icon="@drawable/ic_format_italic"
        android:contentDescription="@string/italic"/>

    <com.google.android.material.button.MaterialButton
        style="@style/Widget.Material3.Button.IconButton.Filled"
        android:id="@+id/underline"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        app:icon="@drawable/ic_format_underline"
        android:contentDescription="@string/underline"/>
</com.google.android.material.button.MaterialButtonGroup>
```

`app:overflowMode="menu"` enables automatic overflow into a popup menu when the group can't fit horizontally.

### Split button

```xml
<com.google.android.material.button.MaterialSplitButton
    android:id="@+id/save"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content">

    <Button
        style="?attr/materialSplitButtonLeadingFilledStyle"
        android:id="@+id/save_action"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="@string/save"/>

    <Button
        style="?attr/materialSplitButtonTrailingFilledStyle"
        android:id="@+id/save_menu"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:contentDescription="@string/more_save_options"
        app:icon="@drawable/ic_arrow_drop_down"/>
</com.google.android.material.button.MaterialSplitButton>
```

Wire the trailing button to show a `PopupMenu` in code.

### Loading indicator

```xml
<com.google.android.material.loadingindicator.LoadingIndicator
    android:layout_width="48dp"
    android:layout_height="48dp"
    app:indicatorSize="48dp"/>
```

Indeterminate shape-morphing loader for brief (1–4 s) waits. Use `app:showDelay` / `app:minHideDelay` (available in some releases) to avoid flash-on-fast-loads.

### Floating toolbar

```xml
<com.google.android.material.floatingtoolbar.FloatingToolbarLayout
    android:id="@+id/toolbar"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="bottom|center_horizontal"
    android:layout_margin="16dp">

    <LinearLayout
        android:orientation="horizontal"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content">
        <com.google.android.material.button.MaterialButton
            style="@style/Widget.Material3.Button.IconButton"
            app:icon="@drawable/ic_format_bold"
            android:contentDescription="@string/bold"
            android:layout_width="wrap_content" android:layout_height="wrap_content"/>
        <com.google.android.material.button.MaterialButton
            style="@style/Widget.Material3.Button.IconButton"
            app:icon="@drawable/ic_format_italic"
            android:contentDescription="@string/italic"
            android:layout_width="wrap_content" android:layout_height="wrap_content"/>
    </LinearLayout>
</com.google.android.material.floatingtoolbar.FloatingToolbarLayout>
```

### Docked toolbar

```xml
<com.google.android.material.dockedtoolbar.DockedToolbarLayout
    android:id="@+id/docked"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_gravity="bottom">
    <!-- toolbar content -->
</com.google.android.material.dockedtoolbar.DockedToolbarLayout>
```

A toolbar that docks to an edge but still uses the Expressive floating-surface visual language.

### What's NOT in MDC

| M3 Expressive API | MDC status |
|---|---|
| FAB menu | Not available — use a `BottomSheetDialogFragment` or `PopupMenu` anchored to a FAB as a workaround |
| Carousels | Not available — use `RecyclerView` + `PagerSnapHelper` or a custom `LayoutManager` |
| Wide navigation rail | Not available — use `NavigationRailView` with expanded `app:itemMinHeight` and visible labels |
| AppBarWithSearch (unified) | Not available — use `SearchBar` + `SearchView` (available since 1.8.0), already covered in the search section |
| `MaterialShapes` polygonal shape library | No first-class MDC equivalent — use `ShapeAppearance` tokens with cut-corner/rounded-corner families for the classic scale; polygonal shapes are Compose-only today |
| `MotionScheme` | No MDC equivalent — components use their own spring-based interpolators where implemented |

If a screen you're building needs these Expressive APIs and you're locked to XML, it's reasonable to ship a single Compose view in a `ComposeView` for just that component and stay on XML for the rest.

---

## Migrating from Theme.MaterialComponents

Mechanical substitutions:

| Before (M2) | After (M3) |
|---|---|
| `Theme.MaterialComponents.DayNight.NoActionBar` | `Theme.Material3.DayNight.NoActionBar` |
| `Widget.MaterialComponents.Button` | `Widget.Material3.Button` |
| `Widget.MaterialComponents.CardView` | `Widget.Material3.CardView.Filled` (default) |
| `Widget.MaterialComponents.BottomNavigationView` | `Widget.Material3.BottomNavigationView` |
| `Widget.MaterialComponents.TextInputLayout.*` | `Widget.Material3.TextInputLayout.*` |
| `colorPrimaryVariant` | drop; use `colorPrimaryContainer` |
| `colorSecondaryVariant` | drop; use `colorSecondaryContainer` |

After switching themes/styles, **rerun the app on a real device and scan screen by screen**. Corner radii, button heights, and elevation tints all change visibly.
