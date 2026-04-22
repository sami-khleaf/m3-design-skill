# Workflow: review (M3 drift audit)

Scan an existing Android (Compose or Views/XML) or Flutter codebase for M3 drift — hard-coded colors, M2 leftovers, unpaired on-tokens, missing dynamic color, off-scale typography/shape, other anti-patterns. **Read-only.** Produces a severity-ranked report with file:line pointers and concrete fixes.

This workflow never edits code. If the user wants fixes APPLIED, hand off to the `refactor` workflow.

For design rationale behind each rule, cross-reference `../../m3-design/references/theming.md` and `../../m3-design/references/foundations.md`.

## Workflow

### 1. Detect the platform

- **Compose**: `build.gradle*` contains `androidx.compose.material3:material3`; `.kt` files with Compose imports.
- **Views/XML**: `res/values/themes.xml` exists + `com.google.android.material:material` dependency.
- **Flutter**: `pubspec.yaml` + `lib/main.dart` with `MaterialApp`.
- **Mixed**: an Android app may have both Compose and XML — run both checklists, label findings by module/file.

Ask if unclear. Running Flutter checks on an Android project generates false positives.

### 2. Run the matching checklist

Read the platform's checklist:

- Compose → `../checklists/compose.md`
- Android Views/XML → `../checklists/xml.md`
- Flutter → `../checklists/flutter.md`

Each entry is a `grep`-able pattern + severity + rationale + fix. Use `Grep` to find occurrences; record each hit with file, line, matched snippet, severity/fix.

Scope: user's source roots only. Exclude `build/`, `.gradle/`, `node_modules/`, `.dart_tool/`, generated code, third-party packages. Glob a source-file list first to keep things clean.

### 3. Pick the output mode

**Compact mode** when:
- Review scoped to 1–3 named files (e.g., "read Theme.kt and Color.kt and tell me…").
- User specified output size ("≤10 lines", "briefly", "quick summary").
- Scan produces fewer than ~5 findings total.

**Full mode** otherwise — codebase audits, multi-module reviews, explicit "full report".

### 4. Keep the noise low (both modes)

- Don't report the same issue in every file. If 40 files hard-code `Color.Blue`, one Critical entry with a count + top-5 file list.
- Rank by severity, not file order.
- Cite the rule, not the checklist file.
- Never invent issues — if a rule doesn't match, don't mention it.

## Output — follow the shared format spec at `../../_shared/output-format.md`

### Compact mode

```
Platform: <Compose|XML|Flutter> | Files: <N> | [CRITICAL: <n>] [DRIFT: <n>] [INFO: <n>]

How theming works here: <2-3 sentence summary — scheme source, dynamic color presence, notable extensions>.

Findings:

  [SEVERITY] <file>:<line> — <short title>
    What: <one sentence, ≤120 chars>
    Fix:  <one sentence, with `inline code` if short>

  <more findings>

<Closing note: "Nothing else notable." OR "Reply 'full report' for info-level items.">
```

Target ≤ 15 lines. Skip `Info` and `What's solid` sections in compact mode.

### Full mode

```
Platform: <...> | Scanned: <N files under <root>> | [CRITICAL: <n>] [DRIFT: <n>] [INFO: <n>]

## Critical

  [CRITICAL] <file>:<line> — <title>
    What: ...
    Fix:  ...
  ...

## Drift

  [DRIFT] <file>:<line> — <title>
    What: ...
    Fix:  ...
  ...

## Info / opportunities

  [INFO] <file>:<line> — <title>
    What: ...
    Fix:  ...
  ...

## What's solid

  [OK] <thing the project got right>
  ...
```

Start with status line (headline before detail). Critical first. If a section has >10 items, consolidate: show 5 representative findings + `… + 27 similar occurrences in: <top files>`.

## Severity definitions

| Severity | Meaning |
|---|---|
| `[CRITICAL]` | Breaks M3 functionality: dynamic color can't work, M2 and M3 collide, components render with wrong colors/shapes. Ship-blockers. |
| `[DRIFT]` | Renders correctly but not idiomatic. Overrides where defaults are correct, off-scale sizes, outdated API. Works today, creates drift debt. |
| `[INFO]` | Opportunities / version gaps: Expressive adoption, new API available, dynamic color not enabled on a supporting platform. Not wrong — room to grow. |

## Non-negotiables

- **Read-only.** This workflow never edits code. Fix suggestions are descriptive; the user decides whether to apply (often by invoking the refactor workflow next).
- **Platform-appropriate rules only.** Don't report "missing `useMaterial3: true`" on an XML project.
- **Actionable every time.** If you can't name the fix, the rule's too vague — skip it.
- **Honest about uncertainty.** If a pattern might be wrong depending on context, say "context-dependent" and let the user judge.
