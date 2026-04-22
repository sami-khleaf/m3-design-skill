# Android Views / XML M3 refactor recipes

For each common drift pattern, a refactor recipe. Scope to `res/**` and `src/main/java|kotlin/**`.

## Hard-coded color in layouts → `?attr/` role

**Drift**: `android:background="#FF6A00"`, `android:textColor="@color/some_specific_color"` on M3 widgets.

**Map** the same way as Compose:
- Brand/key color → `?attr/colorPrimary`
- Accent → `?attr/colorTertiary` or `?attr/colorSecondary`
- Foreground on primary → `?attr/colorOnPrimary`
- Foreground on surface → `?attr/colorOnSurface`
- Secondary text → `?attr/colorOnSurfaceVariant`
- Outlines/dividers → `?attr/colorOutline` / `?attr/colorOutlineVariant`

**Example**:

Before (`layout/profile_screen.xml`):
```xml
<TextView
    android:text="@string/username"
    android:textColor="#333333"
    android:background="#FFFFFF"/>
```

After:
```xml
<TextView
    android:text="@string/username"
    android:textColor="?attr/colorOnSurface"
    android:background="?attr/colorSurface"/>
```

Theme swaps + dynamic color now work.

## Off-scale corner radii → shape appearance tokens

**Drift**: `app:cornerSize="18dp"` or `android:radius="22dp"` on M3 widgets.

**Map** to the theme's shape scale:
- `?attr/shapeAppearanceCornerExtraSmall` (4 dp default)
- `?attr/shapeAppearanceCornerSmall` (8 dp)
- `?attr/shapeAppearanceCornerMedium` (12 dp)
- `?attr/shapeAppearanceCornerLarge` (16 dp)
- `?attr/shapeAppearanceCornerExtraLarge` (28 dp)

If the magic value isn't on the scale (e.g., 18dp, 22dp), propose adding a project-specific shape appearance OR rounding to the nearest scale value (with user approval — visual change).

## ALL-CAPS button labels → sentence case

**Drift**: `android:textAllCaps="true"` on `MaterialButton`.

**Before**:
```xml
<com.google.android.material.button.MaterialButton
    android:text="@string/save"
    android:textAllCaps="true"/>
```

**After**:
```xml
<com.google.android.material.button.MaterialButton
    android:text="@string/save"/>
```

Remove the attribute. Ensure the string resource is already sentence-cased (`@string/save` = "Save", not "SAVE"). If the resource is uppercase, that's a separate string refactor.

## Hard-coded text sizes in layouts → `textAppearance*` references

**Drift**: `android:textSize="20sp"` on an M3 widget.

**Map** (M3 text appearances):

| sp | `textAppearance*` |
|---|---|
| 57 | `textAppearanceDisplayLarge` |
| 45 | `textAppearanceDisplayMedium` |
| 36 | `textAppearanceDisplaySmall` |
| 32 | `textAppearanceHeadlineLarge` |
| 28 | `textAppearanceHeadlineMedium` |
| 24 | `textAppearanceHeadlineSmall` |
| 22 | `textAppearanceTitleLarge` |
| 16 | `textAppearanceTitleMedium` / `textAppearanceBodyLarge` (context) |
| 14 | `textAppearanceTitleSmall` / `textAppearanceLabelLarge` / `textAppearanceBodyMedium` |
| 12 | `textAppearanceLabelMedium` / `textAppearanceBodySmall` |
| 11 | `textAppearanceLabelSmall` |

**Example**:

Before:
```xml
<TextView
    android:text="@string/title"
    android:textSize="22sp"/>
```

After:
```xml
<TextView
    android:text="@string/title"
    android:textAppearance="?attr/textAppearanceTitleLarge"/>
```

For off-scale sizes, add a new `TextAppearance` style that extends the closest M3 scale entry.

## Extract brand colors from layouts into `colors.xml`

**Drift**: a brand color hex (`#0B57D0`) appears in 15 layout files.

**Refactor**:
1. Confirm the hex is a single brand value (not three slightly different blues).
2. Add to `res/values/colors.xml` under a semantic name (`@color/brand_primary` — if the project uses non-M3-role naming, or `@color/primary` if it already aliases the M3 role).
3. Replace all 15 hex occurrences with the `@color/…` ref.
4. Verify `values-night/colors.xml` has the dark variant of the same semantic color, so dark mode works.

## Extract magic dimensions into `dimens.xml`

**Drift**: `android:padding="16dp"` / `android:layout_margin="24dp"` repeated across layouts.

Same pattern:
1. Is it "screen edge padding" used consistently? → `@dimen/spacing_screen_edge` (= 16dp).
2. "Vertical section spacing"? → `@dimen/spacing_section_vertical` (= 24dp).
3. Ad-hoc single use? → leave as inline dp.

Don't refactor every `16dp` — only the ones that represent a semantic concept.

## `?attr/colorAccent` → `?attr/colorSecondary` or `?attr/colorPrimary`

**Drift**: M2 accent attribute still referenced in M3 themes.

**Refactor**: depending on the widget context:
- If used as an accent (chip, switch track, slider thumb) → `?attr/colorSecondary`
- If used as the primary action color → `?attr/colorPrimary`

## Merge duplicate M2-style styles into the M3 base

**Drift**: `<style name="Widget.App.Button.Primary" parent="Widget.MaterialComponents.Button">...</style>` with only minor overrides.

**Refactor**: if the child style's only purpose was carrying M2 attributes that M3 already defaults correctly, remove the child style and reference the M3 base directly:
```xml
<com.google.android.material.button.MaterialButton
    style="@style/Widget.Material3.Button"
    ... />
```

If the child had genuine customizations (different corners, different text appearance), keep it but rename to `Widget.App.*` and reparent to `Widget.Material3.Button`.

## Backward-compat patterns

XML is less about public-API preservation and more about resource-reference preservation:

1. **Don't rename color resources** that are widely referenced. Add new ones alongside and migrate call sites gradually.
2. **Keep existing style IDs** even if their parent changes. Layouts referencing `style="@style/Widget.App.Button.Primary"` should keep working after the style's parent swaps from M2 to M3.
3. **`values-night/`** must stay in lockstep with `values/` — if you add a color to `values/colors.xml`, add a matching entry in `values-night/colors.xml`.
