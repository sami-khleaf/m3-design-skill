# Android Views / XML screen-implementation scaffolds

New-screen scaffolding for a Views/XML Android project using `com.google.android.material`.

## Screen shell (canonical)

A new screen in Views typically means: **Fragment** + **layout XML** + **destination in `nav_graph.xml`**. (Plain Activities are fine too, especially for top-level entry points, but Fragments + Navigation Component are the modern Android idiom.)

### `MyFeatureFragment.kt`

```kotlin
package com.app.<feature>

import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import androidx.fragment.app.Fragment
import com.app.<feature>.databinding.FragmentMyFeatureBinding

class MyFeatureFragment : Fragment() {
    private var _binding: FragmentMyFeatureBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?,
    ): View {
        _binding = FragmentMyFeatureBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        // ... wire listeners, populate adapters
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null
    }
}
```

### `res/layout/fragment_my_feature.xml`

Use `CoordinatorLayout` as the root so you get proper inset handling, app-bar scroll behavior, and FAB anchoring for free.

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.coordinatorlayout.widget.CoordinatorLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <com.google.android.material.appbar.AppBarLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        app:liftOnScroll="true">

        <com.google.android.material.appbar.MaterialToolbar
            android:id="@+id/toolbar"
            style="@style/Widget.Material3.Toolbar"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"
            app:title="@string/my_feature_title"
            app:navigationIcon="?attr/homeAsUpIndicator"/>
    </com.google.android.material.appbar.AppBarLayout>

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/items"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        app:layout_behavior="@string/appbar_scrolling_view_behavior"
        android:clipToPadding="false"/>

    <com.google.android.material.floatingactionbutton.FloatingActionButton
        android:id="@+id/fab"
        style="@style/Widget.Material3.FloatingActionButton.Primary"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_margin="16dp"
        android:layout_gravity="bottom|end"
        android:contentDescription="@string/fab_add"
        app:srcCompat="@drawable/ic_add"/>
</androidx.coordinatorlayout.widget.CoordinatorLayout>
```

### `res/navigation/nav_graph.xml` — add the destination

```xml
<fragment
    android:id="@+id/myFeatureFragment"
    android:name="com.app.<feature>.MyFeatureFragment"
    android:label="@string/my_feature_title"
    tools:layout="@layout/fragment_my_feature"/>
```

And an `<action>` from the current destination so navigation can reach it.

## Abstract-term → M3 component mapping (XML)

| User's term | M3 widget |
|---|---|
| "button" (primary) | `<com.google.android.material.button.MaterialButton style="@style/Widget.Material3.Button"/>` |
| "secondary button" | `style="@style/Widget.Material3.Button.OutlinedButton"` |
| "text button" | `style="@style/Widget.Material3.Button.TextButton"` |
| "tonal button" | `style="@style/Widget.Material3.Button.TonalButton"` |
| "icon button" | `style="@style/Widget.Material3.Button.IconButton"` (+ `.Filled` / `.FilledTonal` / `.Outlined`) |
| "FAB" | `<com.google.android.material.floatingactionbutton.FloatingActionButton style="@style/Widget.Material3.FloatingActionButton.Primary"/>` |
| "top app bar" | `<com.google.android.material.appbar.MaterialToolbar/>` inside an `AppBarLayout` |
| "bottom nav" | `<com.google.android.material.bottomnavigation.BottomNavigationView style="@style/Widget.Material3.BottomNavigationView"/>` |
| "nav drawer" | `<com.google.android.material.navigation.NavigationView style="@style/Widget.Material3.NavigationView"/>` inside `DrawerLayout` |
| "tabs" | `<com.google.android.material.tabs.TabLayout style="@style/Widget.Material3.TabLayout"/>` |
| "card" | `<com.google.android.material.card.MaterialCardView style="@style/Widget.Material3.CardView.Filled"/>` (+ `.Elevated` / `.Outlined`) |
| "list" | `RecyclerView` with item layouts using `?attr/textAppearanceBodyLarge` etc. |
| "chip" | `<com.google.android.material.chip.Chip style="@style/Widget.Material3.Chip.*"/>` (`.Assist` / `.Filter` / `.Input` / `.Suggestion`) |
| "text field" | `<com.google.android.material.textfield.TextInputLayout style="@style/Widget.Material3.TextInputLayout.OutlinedBox"/>` |
| "switch" | `<com.google.android.material.materialswitch.MaterialSwitch/>` |
| "checkbox" | `<com.google.android.material.checkbox.MaterialCheckBox/>` |
| "radio" | `<com.google.android.material.radiobutton.MaterialRadioButton/>` inside `RadioGroup` |
| "slider" | `<com.google.android.material.slider.Slider/>` / `RangeSlider` |
| "progress" | `<com.google.android.material.progressindicator.LinearProgressIndicator/>` / `CircularProgressIndicator` |
| "snackbar" | `Snackbar.make(view, ...).show()` in code |
| "dialog" | `MaterialAlertDialogBuilder(context)` in code |
| "bottom sheet" | `BottomSheetDialogFragment` (modal) or `BottomSheetBehavior` attached to a view (standard) |
| "date picker" | `MaterialDatePicker.Builder.datePicker().build()` |
| "calendar" (browsable) | **Not shipped** — use the same options as Compose: custom view, `kizitonwose/Calendar` (view system), or `MaterialDatePicker` if selection is all that's needed |

## Navigation wiring (entry-point integration)

### From an Activity → new Fragment

If `WelcomeActivity` is a single-Activity / Navigation Component setup:

```xml
<!-- In the existing nav_graph.xml, add an action from the welcome destination -->
<fragment android:id="@+id/welcomeFragment" ...>
    <action
        android:id="@+id/action_welcome_to_my_feature"
        app:destination="@id/myFeatureFragment"/>
</fragment>
```

Then in `WelcomeFragment.kt`:

```kotlin
binding.openMyFeatureButton.setOnClickListener {
    findNavController().navigate(R.id.action_welcome_to_my_feature)
}
```

### From an Activity → new Activity

If the app uses multiple Activities:

```kotlin
// In WelcomeActivity:
binding.openMyFeatureButton.setOnClickListener {
    startActivity(Intent(this, MyFeatureActivity::class.java))
}
```

**`AndroidManifest.xml` entry required — flag, don't edit silently**:

```xml
<activity android:name=".MyFeatureActivity" android:theme="@style/Theme.App"/>
```

## Theme-token hygiene (non-negotiable)

Every color/text-size/shape reference uses theme attributes, not raw resources:

```xml
<!-- Color -->
android:background="?attr/colorSurfaceContainer"
android:textColor="?attr/colorOnSurface"
app:tint="?attr/colorOnSurfaceVariant"

<!-- Typography -->
android:textAppearance="?attr/textAppearanceTitleLarge"

<!-- Shape -->
app:shapeAppearance="?attr/shapeAppearanceCornerMedium"
```

Avoid:
- `android:background="#FFFFFF"` / `android:textColor="@color/brand_blue"` in layouts — use `?attr/color*`.
- `android:textSize="20sp"` — use `?attr/textAppearance*`.
- `app:cornerRadius="12dp"` — use `?attr/shapeAppearanceCorner*`.

## Strings and dimensions

New user-visible text goes in `res/values/strings.xml`. Don't hard-code strings in layouts:

```xml
<!-- strings.xml -->
<string name="my_feature_title">Shift Calendar</string>
<string name="fab_add">Add shift</string>
```

If the spec implies mock text (e.g., "random 2-line cards"), use placeholder strings with a TODO comment in `strings.xml`.
