# Workflow: implement (new screen / component / feature from spec)

Take a natural-language feature spec and produce M3-compliant UI code for Jetpack Compose, Android Views/XML, or Flutter. Reads the existing app theme for token-aware output, maps abstract component names to M3 components, writes new files, wires navigation from an entry point.

For component-by-component design guidance (when to use FAB vs extended FAB, what color role a card uses), cross-reference `../../m3-design/references/components.md`. This workflow decides *what* to build; `m3-design` holds the *why*.

## Workflow

### 1. Parse the spec (READ ONLY)

Translate the user's description into a concrete component list. Every abstract noun maps to an M3 component decision.

Ask once if anything load-bearing is missing:
- **Platform** — Compose / Views/XML / Flutter (infer from `build.gradle*` or `pubspec.yaml`; confirm if unclear).
- **Entry point** — "open from WelcomeActivity" tells you where navigation is triggered. If not stated, ask.
- **Component meaning** — abstract terms can have multiple M3 mappings; see the platform scaffold reference. If there's genuine ambiguity, surface options in the plan — don't decide silently.

### 2. Understand the existing project (READ ONLY)

Glob and read to establish:
- **Theme location** — `ui/theme/`, `designsystem/`, `core/theme/`. Read `Theme.kt` / `AppTheme.dart` / `themes.xml` so you know which tokens exist.
- **Navigation pattern** — `androidx.navigation.compose` NavHost? Fragment + `nav_graph.xml`? Flutter `Navigator` / `go_router`?
- **Package / module structure** — where do existing screens live? Match the convention.
- **Custom typography / extended tokens** — if the theme has brand-specific entries (e.g., `TeamHubTheme.typography.shiftTime`), use them instead of raw M3 defaults.

### 3. Pick the platform's scaffold recipe

- Compose → `../scaffolds/compose.md`
- Android Views/XML → `../scaffolds/xml.md`
- Flutter → `../scaffolds/flutter.md`

Each includes the canonical screen shell, the abstract-term → M3-component mapping table, navigation patterns, and mock-data discipline rules.

### 4. Plan (READ ONLY)

Produce a structured plan with:

- **Components chosen** — every abstract term → its M3 component (or custom composable/widget if no M3 equivalent).
- **File plan** — every `[NEW]` and `[MODIFIED]` file.
- **Decisions** — ambiguous mappings, community-library choices, M3-doesn't-ship cases (e.g., browsable calendars).
- **Integration** — how the screen plugs into navigation; any manifest / build-file changes (FLAGGED, never auto-edited).

### 5. Apply (WRITE)

Only after user approval:

1. Write new files with `Write`. Every code path uses theme tokens — never hex, never magic `sp`/`dp`.
2. Wire the entry point with `Edit` — minimal surgery on the host file.
3. Flag any `AndroidManifest.xml` / `build.gradle*` / `pubspec.yaml` additions; let the user apply.

### 6. Report

## Output — plan / apply / report — follow `../../_shared/output-format.md`

### Plan phase

```
Plan: <N> new files, <N> edits | Platform: <Compose|XML|Flutter> | Theme: <detected theme name>

## Components chosen

  <abstract term>  →  <M3 component>  (<one-line why>)
  ...

## File plan

  [NEW]      <path>  — <what it contains>
  [MODIFIED] <path>  — <one-line integration change>

## Decisions (need your call)

  <abstract term> — <situation>
    Options:
      (A) <option A>
      (B) <option B>
      (C) skip

## Integration

  - Entry point: <file>:<line> — adds <one-line wiring>
  - Theme: reads from <theme file>
  - Nav stack: <how the user returns>

## Build / manifest (FLAG — apply manually)

  [!] <title>
      <one-sentence: what to add where>

## Pre-flight

  [ ] Commit current state first
  [ ] Ready to proceed? (Y / select subset / N)
```

---

### Apply phase

```
Creating screen…

  [NEW]      <path>  (<N lines>)
  [MODIFIED] <path>  (added <one-line change>)
  [SKIPPED]  <path>  (reason: build-file change — apply manually)
```

---

### Report phase

```
Implemented: <N files created> | Edits: <N> | Platform: <Compose|XML|Flutter>

## Files created
  [NEW] <path> — <one-line description>
  ...

## Integration
  [MODIFIED] <entry-point file> — <what was added>

## Build / manifest notes (apply manually)
  [!] <title>
      <one-sentence: what to add where>

## Next steps
  [ ] Run `<build command>` to catch compile errors
  [ ] Visually verify: <screen-by-screen spot-check>
  [ ] Wire real data where mocks were used
  [ ] Commit
```

## Non-negotiables

- **Dry-run first.** Natural-language specs are ambiguous; the plan is how you catch misreads.
- **Theme tokens, not raw values.** Every color / typography / shape / elevation reference goes through the theme.
- **Never overwrite existing screens.** If a file at the target path exists, stop — same rule as setup.
- **Never silently edit** `build.gradle*`, `pubspec.yaml`, `AndroidManifest.xml`, `nav_graph.xml`. Flag.
- **Honest about gaps.** If the user asks for a component M3 doesn't ship (e.g., a browsable month/week/day calendar), say so and offer concrete options: custom composable, community library (named + flagged to verify current on pub.dev / Maven), or a different M3 component that covers 80% of the use case.
- **Token-aware where possible.** If the theme has a brand-specific entry (`shiftTime`), use it — don't default to generic M3 when a more semantic token exists.
- **Mock data inline, flag where real data goes.** For "random 2-line cards", emit placeholder strings with `// TODO(m3-implement): replace with real data source` and flag in the report.
