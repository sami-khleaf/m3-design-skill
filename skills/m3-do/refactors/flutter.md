# Flutter M3 refactor recipes

For each common drift pattern, a refactor recipe. Scope to `lib/**`; exclude `.dart_tool/`, `build/`, platform shells.

## Magic `fontSize:` → `textTheme` tokens

**Drift**: `TextStyle(fontSize: 20)` in widget code.

**Map** (same M3 type scale as Compose):

| fontSize | `textTheme` role |
|---|---|
| 57 | `displayLarge` |
| 45 | `displayMedium` |
| 36 | `displaySmall` |
| 32 | `headlineLarge` |
| 28 | `headlineMedium` |
| 24 | `headlineSmall` |
| 22 | `titleLarge` |
| 16 | `titleMedium` / `bodyLarge` |
| 14 | `titleSmall` / `labelLarge` / `bodyMedium` |
| 12 | `labelMedium` / `bodySmall` |
| 11 | `labelSmall` |

**Example**:

Before:
```dart
Text('Inbox', style: TextStyle(fontSize: 22, fontWeight: FontWeight.w500)),
```

After:
```dart
Text('Inbox', style: Theme.of(context).textTheme.titleLarge),
```

For off-scale sizes (38, 75, etc.) that don't match the M3 scale, add a project-specific style via `ThemeExtension` or a `textTheme` override in `ThemeData`.

## Hard-coded `Colors.<name>` / `Color(0x...)` → `colorScheme.<role>`

**Drift**: `Colors.blue` / `Colors.orange` / `Color(0xFF...)` in widget code.

**Map**:

| Hard-coded | Role |
|---|---|
| `Colors.white` on primary surface | `Theme.of(context).colorScheme.onPrimary` |
| `Colors.white` on general surface | `Theme.of(context).colorScheme.onSurface` |
| `Colors.black` / `Colors.grey` | `Theme.of(context).colorScheme.onSurface` / `onSurfaceVariant` |
| Brand color hex | `colorScheme.primary` (if matches seed) |
| Accent hex (e.g., `Colors.orange`) | `colorScheme.tertiary` / `tertiaryContainer` |

**Example**:

Before:
```dart
FloatingActionButton(
  backgroundColor: Colors.orange,
  onPressed: () {},
  child: const Icon(Icons.add),
),
```

After (option A — use M3 default):
```dart
FloatingActionButton(
  onPressed: () {},
  child: const Icon(Icons.add),
),
```

After (option B — use accent role):
```dart
FloatingActionButton(
  backgroundColor: Theme.of(context).colorScheme.tertiaryContainer,
  foregroundColor: Theme.of(context).colorScheme.onTertiaryContainer,
  onPressed: () {},
  child: const Icon(Icons.add),
),
```

Or hoist to `ThemeData(floatingActionButtonTheme: FloatingActionButtonThemeData(...))` so EVERY FAB in the app picks up the accent without per-site overrides.

## Per-site `backgroundColor:` / `foregroundColor:` → theme-level

**Drift**: `AppBar(backgroundColor: ...)` or `Card(color: ...)` repeated across screens.

**Refactor**:
1. Decide on a single app-wide color choice for the widget type.
2. Set it in `ThemeData.<widget>Theme` (e.g., `appBarTheme: AppBarTheme(backgroundColor: scheme.surface, ...)`).
3. Remove the per-site overrides. Every widget now inherits.

**Example**:

Before (repeated in 10 screens):
```dart
AppBar(
  backgroundColor: Theme.of(context).colorScheme.primaryContainer,
  title: const Text('Inbox'),
),
```

After — centralize in theme:
```dart
ThemeData(
  useMaterial3: true,
  colorScheme: scheme,
  appBarTheme: AppBarTheme(
    backgroundColor: scheme.surface,
    scrolledUnderElevation: 3,
    surfaceTintColor: scheme.surfaceTint,
  ),
)
```

And screens become:
```dart
AppBar(title: const Text('Inbox')),
```

## Custom brand colors → `ThemeExtension`

**Drift**: brand-specific colors (`success`, `warning`, named brand colors) hard-coded across widgets.

**Refactor**: define a `ThemeExtension`:

```dart
@immutable
class BrandColors extends ThemeExtension<BrandColors> {
  const BrandColors({
    required this.success,
    required this.onSuccess,
    required this.warning,
    required this.onWarning,
  });
  final Color success, onSuccess, warning, onWarning;

  @override
  BrandColors copyWith({Color? success, Color? onSuccess, Color? warning, Color? onWarning}) =>
      BrandColors(
        success: success ?? this.success,
        onSuccess: onSuccess ?? this.onSuccess,
        warning: warning ?? this.warning,
        onWarning: onWarning ?? this.onWarning,
      );

  @override
  BrandColors lerp(ThemeExtension<BrandColors>? other, double t) =>
      other is! BrandColors ? this : BrandColors(
        success: Color.lerp(success, other.success, t)!,
        onSuccess: Color.lerp(onSuccess, other.onSuccess, t)!,
        warning: Color.lerp(warning, other.warning, t)!,
        onWarning: Color.lerp(onWarning, other.onWarning, t)!,
      );
}
```

Register in `ThemeData(extensions: [BrandColors(...)])`. Widgets read via `Theme.of(context).extension<BrandColors>()!.success`.

## Hand-authored `elevation:` numbers → tonal defaults

**Drift**: `Card(elevation: 2)`, `AppBar(elevation: 4)` with arbitrary numbers.

**Refactor**:
- For `Card`: M3 default is `elevation: 0` with `surfaceContainerHighest` color fill. Remove the override; let the default apply.
- For `AppBar`: use `scrolledUnderElevation: 3` + `surfaceTintColor` instead of raw `elevation:`. The scroll tint is the M3 idiom.

**Example**:

Before:
```dart
AppBar(
  elevation: 4,
  backgroundColor: Theme.of(context).primaryColor,
  title: const Text('Inbox'),
),
```

After:
```dart
AppBar(
  scrolledUnderElevation: 3,
  title: const Text('Inbox'),
),
```

## `SnackBarBehavior.fixed` → `.floating`

**Drift**: default M2 snackbar behavior.

**Refactor**: set in `ThemeData.snackBarTheme`:
```dart
snackBarTheme: const SnackBarThemeData(
  behavior: SnackBarBehavior.floating,
),
```

All SnackBars in the app now float correctly. Remove per-site `behavior: SnackBarBehavior.floating` overrides.

## Extract duplicate magic numbers to a constants file

**Drift**: `EdgeInsets.all(16.0)` / `SizedBox(height: 24)` repeated across widgets.

**Refactor** (same pattern as Android XML):
1. Is it a semantic constant ("screen edge padding")? → extract to `AppSpacing.screenEdge = 16.0`.
2. Is it ad-hoc? → leave it.

Don't over-refactor spacing; not every `16.0` is semantically the same thing.

## Backward-compat patterns

Flutter refactor concerns mirror Compose's three patterns:

1. **Default parameter mapping** — use `BuildContext` to resolve theme values:
   ```dart
   // Before
   class ShiftCard extends StatelessWidget {
     const ShiftCard({this.positionTextSize = 38.0, ...});
     final double positionTextSize;
   }

   // After — default resolved at build()
   class ShiftCard extends StatelessWidget {
     const ShiftCard({this.positionTextSize, ...});
     final double? positionTextSize;  // nullable to use theme default

     @override
     Widget build(BuildContext context) {
       final size = positionTextSize ??
           Theme.of(context).extension<ShiftTextStyles>()!.positionSize;
       ...
     }
   }
   ```
   Callers that passed explicit values still work. Callers using defaults now pick up the theme value.

2. **Deprecation shim** — keep the old widget, forward to the new one:
   ```dart
   @Deprecated('Use ShiftPositionAndTimeColumnView with theme-based sizes')
   class ShiftPositionAndTimeColumnViewLegacy extends ShiftPositionAndTimeColumnView {
     const ShiftPositionAndTimeColumnViewLegacy({super.key})
         : super(positionTextSize: 38.0, timeTextSize: 75.0);
   }
   ```

3. **Explicit override site** — if default-param-mapping is awkward (can't use `BuildContext` where the default is declared), push the theme read up to the caller:
   ```dart
   // Caller
   Widget build(BuildContext context) {
     final theme = Theme.of(context).extension<ShiftTextStyles>()!;
     return ShiftPositionAndTimeColumnView(
       positionTextSize: theme.positionSize,
       timeTextSize: theme.timeSize,
     );
   }
   ```
