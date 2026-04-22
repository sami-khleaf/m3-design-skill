# Compose M3 refactor recipes

For each common drift pattern (cross-referenced to `../m3-theme-review/references/checklist-compose.md` rules), a concrete refactor recipe. Each shows: the drift, the refactor plan, the mechanical substitution, and the backward-compat concern.

## Magic `sp` values → typography tokens

**Drift**: `fontSize = <N>.sp` in component code, where `<N>` isn't on the M3 type scale OR is on the scale but bypasses the theme.

**Map** (default M3 type scale — adjust to the project's actual `AppTheme.typography`):

| sp value | M3 role |
|---|---|
| 57 | `displayLarge` |
| 45 | `displayMedium` |
| 36 | `displaySmall` |
| 32 | `headlineLarge` |
| 28 | `headlineMedium` |
| 24 | `headlineSmall` |
| 22 | `titleLarge` |
| 16 | `titleMedium` / `bodyLarge` (context-dependent) |
| 14 | `titleSmall` / `labelLarge` / `bodyMedium` (context-dependent) |
| 12 | `labelMedium` / `bodySmall` |
| 11 | `labelSmall` |

**When the magic value isn't on the scale** (e.g., `38.sp`, `75.sp`): propose adding a **custom typography entry** to the project's theme, don't round to the nearest scale role unless the user approves the visual size change.

### Example refactor

**Before** (in a component file):
```kotlin
@Composable
fun ShiftPositionAndTimeColumnView(
    positionTextSize: TextUnit = 38.sp,
    timeTextSize: TextUnit = 75.sp,
    ...
)
```

**Plan**:
- 38.sp → no matching role. Options: add custom `TeamHubTheme.typography.shiftPosition` (TextStyle with 38.sp) OR round to `displayLarge` (57.sp — visual change).
- 75.sp → no matching role. Options: add custom `TeamHubTheme.typography.shiftTime` (TextStyle with 75.sp).
- Defaults use magic values — if callers rely on the defaults, the new defaults must resolve to the same 38.sp / 75.sp.

**After** (option A: add custom tokens):

In `TeamHubTheme.kt` / wherever typography is defined:
```kotlin
// Extension properties for brand-specific typography roles beyond the standard M3 scale
val Typography.shiftPosition: TextStyle
    get() = TextStyle(fontSize = 38.sp, fontWeight = FontWeight.Medium, lineHeight = 44.sp)

val Typography.shiftTime: TextStyle
    get() = TextStyle(fontSize = 75.sp, fontWeight = FontWeight.Normal, lineHeight = 84.sp)
```

In the component:
```kotlin
@Composable
fun ShiftPositionAndTimeColumnView(
    positionTextSize: TextUnit = MaterialTheme.typography.shiftPosition.fontSize,
    timeTextSize: TextUnit = MaterialTheme.typography.shiftTime.fontSize,
    ...
)
```

**Backward compat**: defaults resolve to 38.sp / 75.sp — identical runtime behavior for existing call sites. Explicit pass-throughs (`positionTextSize = 40.sp`) still work; the parameter type is unchanged.

## Hard-coded `Color(0x...)` / `Color.White` / `Color.Black` → color role tokens

**Drift**: `Color(0xFF...)` or `Color.White` in component code (bypasses scheme + dynamic color).

**Map**:

| Hard-coded | Role token | When |
|---|---|---|
| `Color.White` on a `primary` background | `MaterialTheme.colorScheme.onPrimary` | Text/icon on a primary-colored surface |
| `Color.White` on a `surface` background | `MaterialTheme.colorScheme.onSurface` | Text on normal surface |
| `Color.Black` | `MaterialTheme.colorScheme.onSurface` | Same |
| `Color.Gray` / `Color.LightGray` | `MaterialTheme.colorScheme.onSurfaceVariant` | Secondary text, captions |
| Brand hex (e.g., `Color(0xFF0B57D0)`) | `MaterialTheme.colorScheme.primary` | If it matches the seed |
| Brand accent hex | `MaterialTheme.colorScheme.tertiary` / `tertiaryContainer` | Creative accent |

**Example**:

Before:
```kotlin
Text("Hello", color = Color.White)
```

After:
```kotlin
Text("Hello", color = MaterialTheme.colorScheme.onPrimary)  // if on a primary surface
```

## Per-instance `colors =` override matching the default → remove

**Drift**: explicit overrides that write the M3 default.

Before:
```kotlin
Button(
    onClick = onSave,
    colors = ButtonDefaults.buttonColors(
        containerColor = MaterialTheme.colorScheme.primary,
        contentColor = MaterialTheme.colorScheme.onPrimary,
    ),
) { Text("Save") }
```

After:
```kotlin
Button(onClick = onSave) { Text("Save") }
```

The `colors =` line was the M3 default explicitly written out. Removing it lets dynamic color + theme changes propagate correctly.

## Hand-authored corner radii → shape scale

**Drift**: `RoundedCornerShape(<N>.dp)` with values not on the M3 shape scale.

**Map** (M3 scale, plus Expressive additions):

| dp | Token |
|---|---|
| 4 | `MaterialTheme.shapes.extraSmall` |
| 8 | `MaterialTheme.shapes.small` |
| 12 | `MaterialTheme.shapes.medium` |
| 16 | `MaterialTheme.shapes.large` |
| 20 | M3 Expressive `largeIncreased` — add to `Shape.kt` if not present |
| 28 | `MaterialTheme.shapes.extraLarge` |
| 32 | M3 Expressive `extraLargeIncreased` — add to `Shape.kt` if not present |
| 48 | M3 Expressive `extraExtraLarge` — add to `Shape.kt` if not present |

If the magic value isn't on the scale (e.g., `RoundedCornerShape(14.dp)`), either round to the nearest scale token (flag as visual change) or add a project-specific shape entry.

## Hand-authored spacing / padding → standard grid

M3 uses a **4 dp base grid** with common increments: 4, 8, 12, 16, 24, 32, 48, 64 dp.

Off-grid padding (`7.dp`, `13.dp`, `22.dp`) is usually accidental drift. If the user flags it, propose:
- round to the nearest grid step (visual change — ask)
- or leave it (some cases are intentional — e.g., optical alignment)

Don't mass-refactor padding without user approval; it's the easiest refactor to silently break something visual.

## Boolean `textAllCaps` → remove

**Drift**: `Text("SAVE")` with manual uppercasing, or a `.uppercase()` call on button text.

**Before**:
```kotlin
Button(onClick = onSave) { Text("SAVE") }
```

**After**:
```kotlin
Button(onClick = onSave) { Text("Save") }
```

Purely aesthetic. Flag as a decision; users sometimes want uppercase for brand consistency.

## Multiple magic values that mean the same thing → extract to constant/token

**Drift**: `16.dp` repeated 20 times, `24.sp` repeated in 15 places — each one "accidentally" matches because developers guessed the same spacing.

**Refactor**: if the usage is genuinely "the same thing" (e.g., standard screen edge padding), propose a theme-level token (`AppTheme.spacing.screenEdge`) or a shared `Dp` constant. If the usages are coincidental (two `24.sp` values mean different things), leave them.

## Backward-compat patterns

Three patterns that preserve API behavior when refactoring defaults:

1. **Default-param mapping**: `positionTextSize: TextUnit = 38.sp` → `positionTextSize: TextUnit = MaterialTheme.typography.shiftPosition.fontSize` — works if the token resolves to 38.sp.

2. **Deprecated-forwarder**: if the old signature must stay callable (e.g., a library), keep the old function, mark `@Deprecated`, and forward to the new one:
   ```kotlin
   @Deprecated("Use ShiftPositionAndTimeColumnView with theme-based defaults", ReplaceWith("ShiftPositionAndTimeColumnView(...)"))
   @Composable
   fun ShiftPositionAndTimeColumnViewLegacy(
       positionTextSize: TextUnit = 38.sp,
       ...
   ) = ShiftPositionAndTimeColumnView(positionTextSize, ...)
   ```

3. **Local alias**: if the refactor requires reading `MaterialTheme` inside a composable but the caller is outside a composable context, the default-param approach doesn't work. Pull the value into a local at the call site:
   ```kotlin
   @Composable
   fun Parent() {
       val shiftPositionSize = MaterialTheme.typography.shiftPosition.fontSize
       ShiftPositionAndTimeColumnView(positionTextSize = shiftPositionSize, ...)
   }
   ```

Pick the pattern based on whether the refactor target is a composable (pattern 1 works) or a regular function (pattern 3).
