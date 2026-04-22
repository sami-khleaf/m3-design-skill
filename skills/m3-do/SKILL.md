---
name: m3-do
description: Action skill for M3 mobile work on Android (Compose/Views-XML) and Flutter — scaffolds themes, implements screens, reviews for drift, refactors drift, migrates M2→M3. Dry-run plan first; preserves backward compat.
when_to_use: |
  Platforms: Android (Compose/Views-XML), Flutter ONLY. NOT web (React, Vue, MUI, Angular), iOS, desktop. `WebView`/legacy-View theming in Android app = in scope.
  Five workflows:
  • SETUP — scaffold a theme from a seed; wire dynamic color / "colors from the wallpaper"; light/dark/night auto-switch.
  • REVIEW — audit / summarize / explain / walk through for drift; symptoms "looks dated / from 2015 / flat / cheap / ships-with-the-OS vs doesn't / buttons identical / ripple missing"; pre-migration assessments. Read-only.
  • IMPLEMENT — build a new screen/component/feature. Informal: "round button in the corner"=FAB, "pill-shaped filter tags"=chips, "bottom tab thingy"=NavigationBar, "slide-out drawer"=NavigationDrawer, "sliding-underline tabs"=TabRow, "solid/outlined/text/ghost button"=Button variants. Google-app mimicry ("like Gmail/Clock/YT Music/Photos/Pixel Launcher/system Settings")=IMPLEMENT matching M3 component.
  • REFACTOR — fix/extract magic sp/dp/hex/Colors.X/per-site overrides into theme tokens; "make this modern/Google-looking/Pixel-style/not-like-a-website"; preserves backward compat.
  • MIGRATE — M2 → M3 API (imports, theme parents, widget/style renames).
  Pure QUESTIONS → m3-design.
allowed-tools: Read, Write, Edit, Grep, Glob
license: MIT
---

# M3 do — action orchestrator

This skill handles every action-oriented M3 task on Android (Compose or Views/XML) and Flutter. It's the write-complement to `m3-design` (which is read-only knowledge). Internally it routes to one of five workflows based on what the user wants to do.

For the design rationale behind any recommendation (why a token, why a shape value, why a color role), cross-reference `../m3-design/references/`. This skill does the work; `m3-design` explains the why.

## Workflow routing — pick one based on the user's verb

| The user wants to… | Read | Kind |
|---|---|---|
| **set up / scaffold / bootstrap** a new theme from a seed color | `workflows/setup.md` | writes new files |
| **review / audit / summarize / explain / check** existing code for M3 drift | `workflows/review.md` | read-only |
| **implement / build / create** a new screen, component, or feature from a natural-language spec | `workflows/implement.md` | writes new files |
| **refactor / fix / extract / hoist** magic numbers, colors, or per-site overrides in existing M3 code | `workflows/refactor.md` | edits existing files |
| **migrate / upgrade / modernize** from Material 2 → Material 3 | `workflows/migrate.md` | edits existing files |

Read the matching workflow file **first** — it contains the step-by-step instructions, the safety rules, and the output template for that specific task. Then read whichever sub-reference the workflow points you at (`templates/<platform>/*` for setup, `checklists/<platform>.md` for review, `refactors/<platform>.md` for refactor, `scaffolds/<platform>.md` for implement, `migrations/<platform>.md` for migrate).

If the user's prompt is ambiguous between two workflows (e.g., "fix the M3 drift in my theme" could be review-or-refactor), ask once. Don't assume.

## Shared non-negotiables (apply to every workflow)

These rules apply regardless of which workflow fires. Each workflow's file repeats the ones that matter most for that workflow; this section is the global baseline.

1. **Dry-run first for every write.** The plan precedes every edit. A silent bulk rewrite is how skills lose user trust the first time they get something subtly wrong.
2. **Target `Edit` calls, not whole-file rewrites.** User formatting, comments, and unrelated code must survive untouched.
3. **Never silently edit `build.gradle*`, `pubspec.yaml`, `AndroidManifest.xml`, `nav_graph.xml`, or `Podfile`.** Flag needed changes with `[!]`; let the user apply. Build-file changes break CI in ways that are expensive to recover from.
4. **Never commit, push, or run CI.** Edits only. Shipping is the user's decision.
5. **Never overwrite existing files without asking.** If a file at the target path exists, stop, read it, and offer concrete options (rename-and-replace / surgical merge / sibling dir / abort).
6. **Never hard-code values in generated code.** Every color / font size / shape radius / spacing reads from a theme token (`MaterialTheme.colorScheme.X`, `?attr/colorX`, `Theme.of(context).colorScheme.X`). Never emit `Color(0xFF…)`, `Colors.<named>`, `fontSize = 20.sp`, or `RoundedCornerShape(14.dp)` in new code.
7. **Never invent version pins.** If you need to reference a library version (e.g., `com.kizitonwose.calendar:compose:<ver>`), either leave it as `<current>` and flag it for the user to pin, or read it from live docs — don't guess.
8. **Honest about gaps.** If the user asks for something that M3 doesn't ship (e.g., a browsable month/week/day calendar), say so and offer concrete options. Don't silently fake it.
9. **Review is policy-only read-only.** This skill's `allowed-tools` includes `Write, Edit` (needed by the other four workflows), but the `workflows/review.md` workflow **must not** call them. Reviews produce a report; they don't touch code. The trust boundary is the workflow file, not the tool grant — if you're running `review`, behave as if your tools were `Read, Grep, Glob` only.

## Output format

Every workflow uses the shared output-format spec at `../_shared/output-format.md` — status line first, `[SEVERITY]` / `[NEW]` / `[MODIFIED]` / `[SKIPPED]` / `[!]` / `[ ]` markers, finding blocks with indented `What:` / `Fix:` lines, `---` separators between phases.

Each workflow file in `workflows/` specifies its own response template (Plan / Apply / Report structure). Follow that template exactly; the shared spec covers the primitives, the workflow file covers the shape.

## Fallback when `m3-design` isn't installed

This skill cross-references `../m3-design/references/*` for design rationale. If `m3-design` isn't in the plugin install, the workflow files + sub-references in this skill are self-contained (each includes its own inline rationale). Drop the cross-links from output and note once that deeper reference is available in the full `m3-mobile-design` bundle.
