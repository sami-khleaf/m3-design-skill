# Compose M2 → M3 migration table

The exhaustive mapping. Classify each target file by which table applies:

- **Mechanical** (safe auto-apply): rename imports and same-shape API calls.
- **Semantic** (auto-apply with TODO comment): API exists in M3 but with different parameters / behavior.
- **Judgment** (pause and ask): no direct equivalent, or the choice depends on brand / UX intent.

Scope for all patterns: `src/main/kotlin/**`, `src/main/java/**`, `src/test/**`, `src/androidTest/**`. Exclude `build/`, generated code.

## Mechanical

| M2 | M3 | Notes |
|---|---|---|
| `import androidx.compose.material.MaterialTheme` | `import androidx.compose.material3.MaterialTheme` | — |
| `import androidx.compose.material.Text` | `import androidx.compose.material3.Text` | Same API surface. |
| `import androidx.compose.material.Button` | `import androidx.compose.material3.Button` | Same API surface; visual metrics change (corner radius, padding). |
| `import androidx.compose.material.TextButton` | `import androidx.compose.material3.TextButton` | — |
| `import androidx.compose.material.OutlinedButton` | `import androidx.compose.material3.OutlinedButton` | — |
| `import androidx.compose.material.IconButton` | `import androidx.compose.material3.IconButton` | M3 adds `FilledIconButton`, `FilledTonalIconButton`, `OutlinedIconButton` variants — not an auto-swap but opportunity flag. |
| `import androidx.compose.material.Icon` | `import androidx.compose.material3.Icon` | — |
| `import androidx.compose.material.Card` | `import androidx.compose.material3.Card` | Default elevation changes (0 in M3 with `surfaceContainerHighest` fill, was 1 in M2). |
| `import androidx.compose.material.Divider` | `import androidx.compose.material3.HorizontalDivider` | Rename + split: M3 has `HorizontalDivider` and `VerticalDivider`. |
| `import androidx.compose.material.Scaffold` | `import androidx.compose.material3.Scaffold` | Same name, different defaults; `backgroundColor` parameter → `containerColor`. |
| `import androidx.compose.material.CircularProgressIndicator` | `import androidx.compose.material3.CircularProgressIndicator` | — |
| `import androidx.compose.material.LinearProgressIndicator` | `import androidx.compose.material3.LinearProgressIndicator` | API takes `progress: () -> Float` lambda in M3 (was `Float`). Flag. |
| `import androidx.compose.material.Checkbox` | `import androidx.compose.material3.Checkbox` | — |
| `import androidx.compose.material.RadioButton` | `import androidx.compose.material3.RadioButton` | — |
| `import androidx.compose.material.Switch` | `import androidx.compose.material3.Switch` | Visual: M3 switch has an inline check-icon thumb when checked. |
| `import androidx.compose.material.Slider` | `import androidx.compose.material3.Slider` | `values` / `onValueChangeFinished` subtly differ; auto-apply is safe for simple uses. |
| `import androidx.compose.material.AlertDialog` | `import androidx.compose.material3.AlertDialog` | — |
| `import androidx.compose.material.DropdownMenu` | `import androidx.compose.material3.DropdownMenu` | — |
| `import androidx.compose.material.Snackbar` | `import androidx.compose.material3.Snackbar` | — |
| `import androidx.compose.material.icons.Icons` | *(keep)* | `material-icons-*` packages are shared — DO NOT rewrite `material.icons` imports. |

## Semantic (auto-apply, add `// TODO(m3-migration):` comment)

| M2 | M3 | Notes |
|---|---|---|
| `import androidx.compose.material.TopAppBar` | `import androidx.compose.material3.TopAppBar` | M3 has Small / CenterAligned / Medium / Large variants. Default scroll tint behavior differs; `TODO: verify scroll behavior with TopAppBarDefaults.*ScrollBehavior()`. |
| `import androidx.compose.material.BottomNavigation` | `import androidx.compose.material3.NavigationBar` | Rename widget AND children: `BottomNavigationItem` → `NavigationBarItem`. Selection indicator now a pill shape; active icon should be filled variant. `TODO: swap outlined/filled icons on selection`. |
| `BottomNavigationItem` | `NavigationBarItem` | See above. |
| `import androidx.compose.material.BottomDrawer` | `import androidx.compose.material3.ModalBottomSheet` | APIs differ substantially. `TODO: rewire state — BottomDrawerState → SheetState, rememberSheetState { }, pass sheetState param`. |
| `BottomDrawerState` | `SheetState` | See above. |
| `rememberBottomDrawerState` | `rememberModalBottomSheetState` | See above. |
| `import androidx.compose.material.Colors` | `import androidx.compose.material3.ColorScheme` | Type rename affects all scheme construction. |
| `lightColors(` | `lightColorScheme(` | — |
| `darkColors(` | `darkColorScheme(` | — |
| `Typography(h1 = …, h2 = …, button = …, caption = …)` | `Typography(displayLarge = …, headlineLarge = …, labelLarge = …, bodySmall = …)` | Key rename; `h1`→`displayLarge`, `h2`→`headlineLarge`, `h3`→`headlineMedium`, `h4`→`headlineSmall`, `h5`→`titleLarge`, `h6`→`titleMedium`, `subtitle1`→`titleSmall`, `subtitle2`→`titleSmall` (medium weight), `body1`→`bodyLarge`, `body2`→`bodyMedium`, `button`→`labelLarge`, `caption`→`bodySmall`, `overline`→`labelSmall`. `TODO: verify role mapping per usage`. |

## Judgment (pause and ask before applying)

| M2 | Ask | Typical answer |
|---|---|---|
| `colors.primaryVariant` / `Colors(primaryVariant = …)` | "`primaryVariant` has no direct M3 equivalent. Map to `primaryContainer` (most common), drop entirely, or keep as an extended token?" | Usually `primaryContainer`. |
| `colors.secondaryVariant` / `Colors(secondaryVariant = …)` | Same as above for secondary. | Usually `secondaryContainer`. |
| `colors.background` / `colorScheme.background` in component code | "`background` is deprecated in M3 guidance. Map to `surface` (most common) or `surfaceContainer` (if the component is elevated)?" | Usually `surface`. |
| `colors.onBackground` / `colorScheme.onBackground` | Same → `onSurface`. | |
| FAB container color hard-coded (e.g., `containerColor = Color(0xFFFF6A00)`) | "This FAB has a hard-coded color. M3 default is `primaryContainer`. Options: (1) delete the override (use M3 default), (2) map to `tertiaryContainer` for a 'creative accent' role, (3) keep the hex and add a TODO to extract to theme." | Depends on brand intent. |
| Multiple `FloatingActionButton` in one `Scaffold` | "M3 enforces one FAB per screen. You have N FABs. Options: promote the primary one, demote others to bottom app bar, or switch to `BottomAppBar` + docked FAB." | Case-by-case. |
| `Button(colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.primary))` | "This override writes the default value explicitly. Remove?" | Usually yes. |
| `textAllCaps = true` on a button or label | "M3 uses sentence case. Remove uppercase?" | Usually yes. |
| `Modifier.padding(16.dp)` ad hoc around a component | This isn't a migration concern — leave alone. Just flagging to NOT treat spacing as M2 drift. | — |

## Gradle updates to recommend (don't auto-edit)

If `build.gradle.kts` has:

```kotlin
implementation("androidx.compose.material:material:<version>")
```

**DO NOT** rewrite this to `material3` silently — it changes the compile surface. Instead, in the report:

> Your `build.gradle.kts` still depends on `androidx.compose.material:material`. Once source imports are migrated to `material3`, you can:
> 1. Add `implementation("androidx.compose.material3:material3:1.4.0")` (stable) or `1.5.0-alpha17` (alpha with Expressive).
> 2. Remove the `material` dep if nothing else uses it (keep `material-icons-extended` — icons are shared).
> Apply manually and re-run `./gradlew build` to verify.

## Verification after edits

Run `./gradlew :<module>:compileDebugKotlin` on each changed module. If imports are broken, the compiler will tell you exactly which symbols didn't resolve — most often, they're in the `material-icons-extended` package (shared, no migration needed) or a genuinely-renamed class you can look up in this table.
