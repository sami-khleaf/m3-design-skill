# Workflow: migrate (Material 2 → Material 3)

Rewrite existing Android (Compose or Views/XML) or Flutter code from Material 2 to Material 3. Mechanical substitutions where the mapping is unambiguous; human-judgment pauses for things that don't round-trip (brand color choices, destructive-button styling, FAB semantics).

This workflow is specifically **M2 API → M3 API**. If the code is already on M3 and the user wants to clean up drift (magic numbers → tokens, hard-coded colors → roles), hand off to the `refactor` workflow.

For design rationale, cross-reference `../../m3-design/references/theming.md` and the per-platform references in `compose.md`, `xml.md`, `flutter.md`.

## Workflow — dry-run first, three phases

### Phase 1 — Detect & plan (READ ONLY)

1. Detect the platform (Compose / Views/XML / Flutter / mixed).
2. Read the matching migration table:
   - Compose → `../migrations/compose.md`
   - Android Views/XML → `../migrations/xml.md`
   - Flutter → `../migrations/flutter.md`
3. Scope to user's source roots. Don't touch `build/`, generated code, third-party packages.
4. Build a migration plan:
   - **mechanical** substitutions (import renames, style renames) — auto-apply in Phase 2.
   - **semantic** substitutions (class renames with different APIs, e.g., `BottomNavigation` → `NavigationBar`) — auto-apply with a `TODO(m3-migration):` comment.
   - **judgment calls** (e.g., `primaryVariant` removed — user's call) — pause and ask.

### Phase 2 — Apply (EDIT)

Only after user approval:
1. Auto-apply mechanical substitutions file by file with `Edit`. Targeted, not whole-file.
2. Auto-apply semantic substitutions with `TODO(m3-migration):` comment adjacent to each one.
3. For judgment calls, apply one at a time per the user's answer.
4. Never commit / push / run CI.

### Phase 3 — Verify & report

1. Run a quick review pass (call the review workflow's checklists) to surface drift the migration introduced.
2. Report per the template below.

## Judgment-call rules (never auto-apply)

1. **`primaryVariant` / `secondaryVariant` removal** — no direct M3 equivalent. Usually map to `primaryContainer` / `secondaryContainer`, but user may prefer to drop. Ask.
2. **`background` / `onBackground` references** — deprecated-in-guidance in M3. Usually map to `surface` / `onSurface`; ask once; apply consistently.
3. **`BottomNavigation` → `NavigationBar`** — API similar but not identical (destination model, icon selection). Mechanical rename is fine; user must verify behavior (especially icon fill on selection).
4. **`BottomDrawer` → `ModalBottomSheet`** — different API. Rename is starting point, not finished migration. Flag with TODO.
5. **Hard-coded hex as "accent"** — e.g., `Colors.orange` as FAB background. Ask: `tertiaryContainer`, `primaryContainer`, or brand-lock.
6. **M2 `textAllCaps = true`** — M3 uses sentence case. Removing uppercase is aesthetic — ask if the user wants labels lowercased.
7. **FAB as "primary action"** — multiple FABs on one screen, or destructive FAB. M3 enforces one FAB per screen for a constructive action. Flag.

## Output — follow `../../_shared/output-format.md`

### Plan phase

```
Plan: <N> mechanical, <N> semantic, <N> decisions | Scope: <N files under <root>> | Platform: <Compose|XML|Flutter>

## Auto-apply (mechanical — safe)
  [CRITICAL] <pattern> → <replacement>  (<N> occurrences)
  [DRIFT]    <pattern> → <replacement>  (<N> occurrences)
  ...

## Auto-apply with review flag (semantic — adds TODO comment)
  [DRIFT] <pattern> → <replacement>  (<N> occurrences)
    TODO will be added: <what to verify post-migration>
  ...

## Needs human decision
  <file>:<line> — <situation>
    Options:
      (A) <option A>
      (B) <option B>
      (C) skip

## Pre-flight
  [ ] Commit current state first
  [ ] Tests exist / will exist to catch regressions
  [ ] Ready to proceed? (Y / N / select subset)
```

---

### Apply phase

```
Applying mechanical substitutions…
  [MODIFIED] <path> (<N> substitutions)
  [SKIPPED]  <path> (reason: <why>)
  ...
```

One line per file. No prose between lines — this is a progress log.

---

### Report phase

```
Migrated: <N files> | Mechanical: <N> | Semantic: <N> (TODOs added) | Skipped: <N> | Platform: <...>

## Changed files
  [MODIFIED] <path>  (<N> changes)
  ...

## Notable behavioral changes to expect
  [!] <title>
      <one-sentence: what'll look / behave differently>

## Next steps
  [ ] Run `<build command>`
  [ ] Visually verify: <spot-check list>
  [ ] Review each `TODO(m3-migration):` comment
  [ ] Commit

## Skipped (honest)
  [SKIPPED] <path> — <reason>
  ...
```

Target ≤ 40 lines. Link to `../../m3-design/references/theming.md` if the user asks the *why* behind a specific substitution. No M3 history, no tutorial.

## Non-negotiables

- **Dry-run is never optional.** Always show the plan before editing.
- **Every edit is a targeted `Edit` call.** Never rewrite whole files — user formatting, comments, unrelated code must survive.
- **Never commit, push, or run CI.** Migration touches files; shipping is the user's decision.
- **Test imports exist.** If the project has no tests, recommend adding at least a smoke test before migration rather than relying on visual inspection alone.
- **Keep the report honest.** If you skipped files, say so with reasons.
