# Workflow: refactor (fix drift in existing M3 code)

Take existing **already-M3** code and remove drift by extracting magic values into theme tokens, hoisting hard-coded colors into the theme, replacing off-scale values with scale-token equivalents. Companion to the review workflow (finds drift read-only) — this one fixes it.

For design rationale, cross-reference `../../m3-design/references/theming.md` and `../../m3-design/references/foundations.md`.

## Workflow — dry-run first

Same shape as migrate: read, plan, approve, apply, verify. Never edit without the user seeing the plan.

### Phase 1 — Understand (READ ONLY)

1. Read the target file(s) the user named.
2. **Locate the theme** — `TeamHubTheme`, `AppTheme`, `MyAppTheme`, or whatever. Glob for `*Theme.kt` / `*Theme.dart` / `themes.xml` near the target. Read the matching `typography` / `shapes` / color scheme so you know which tokens exist.
3. **Read call sites** if the user mentioned backward compatibility or the target has a public API. `Grep` for the target function/class across the project.
4. **Pick the refactor recipe**:
   - Compose → `../refactors/compose.md`
   - Android Views/XML → `../refactors/xml.md`
   - Flutter → `../refactors/flutter.md`

### Phase 2 — Plan (READ ONLY)

Three sections:

**Mapping**: every magic value → its proposed token replacement. Include cases where no token exists yet — those become "needs new token" decisions, not mechanical swaps.

**Backward-compat analysis**: if the target has public signatures with default parameter values, confirm the refactored defaults produce the SAME runtime behavior. Example: `positionTextSize: TextUnit = 38.sp` with callers using the default must STAY at 38.sp after refactor.

**Decisions**: anything that isn't mechanical. E.g., "38.sp doesn't match any existing type-scale role — add a new custom entry to `TeamHubTheme.typography`?"

### Phase 3 — Apply (EDIT)

After user approval:
1. If the plan adds new theme entries (new typography, new color roles, extended tokens), **edit the theme file first**.
2. Refactor the target file(s) using `Edit` — targeted `old_string` → `new_string`, never whole-file rewrites.
3. If call sites need adjustment, flag but don't auto-edit — call-site ripple is a separate decision.

### Phase 4 — Verify

1. Confirm the target compiles (recommend the build command; don't run it).
2. Confirm backward compat: defaults still resolve to same runtime values.
3. Produce the report.

## Judgment-call rules (never auto-apply)

1. **Magic value exceeds the existing scale** — e.g., `fontSize = 75.sp` where `displayLarge` caps at 57.sp. Must add a custom token OR choose a scale token (visual size change). User's call.
2. **Multiple magic values with different numeric meanings** — two components use `fontSize = 20.sp` but semantically mean "title" and "caption". Don't merge numerically.
3. **Hard-coded color that looks brand-specific** — `Color(0xFFFF6A00)` could be accent (`tertiaryContainer`) or brand lock (extended color). Ask.
4. **Call-site ripple** — if the refactor changes a signature or default semantics affecting callers, flag and let the user decide.
5. **"It works, just leave it"** — ad-hoc `Modifier.padding(16.dp)`. If removing doesn't improve theme-swap and doesn't match a semantic token, don't refactor for its own sake.

## Output — follow `../../_shared/output-format.md`

### Plan phase

```
Plan: <N> magic values → <N> token mappings, <N> decisions | Scope: <file list> | Platform: <Compose|XML|Flutter>

## Mapping (mechanical — same runtime behavior)

  [OK] <file>:<line> — <magic value> → <token path>  (resolves to same value)
  ...

## Decisions (need your call)

  <file>:<line> — <magic value> has no matching token
    Options:
      (A) Add `<proposed new token>` to <theme file> with the current value
      (B) Round to existing `<nearest token>` (visual change: <old> → <new>)
      (C) Keep as magic; skip this one

## Backward-compat check

  [OK] Public signature of `<function>(...)` preserved; default-param values resolve to same runtime values.
  [!] <file>:<line> — <concern>

## Pre-flight
  [ ] Commit current state first
  [ ] Ready to proceed? (Y / select subset / N)
```

---

### Apply phase

```
Applying refactor…
  [MODIFIED] <theme file>  (added: <new entries>)
  [MODIFIED] <target file> (<N substitutions>)
  [SKIPPED]  <file>  (reason: <why>)
```

---

### Report phase

```
Refactored: <N files> | Mappings applied: <N> | New theme entries: <N> | Platform: <...>

## Changed files
  [MODIFIED] <theme file>  (<new token names added>)
  [MODIFIED] <target file>  (<N changes>)

## Backward compat — verified
  [OK] Default-parameter values resolve to identical runtime values.
  [OK] Public signatures preserved.

## Next steps
  [ ] Run `<build command>`
  [ ] Visually verify <affected screens>
  [ ] Commit
```

## Non-negotiables

- **Dry-run first.** No silent bulk rewrites.
- **Targeted Edit calls**, not whole-file rewrites. User formatting / comments survive.
- **Backward compat is load-bearing.** If the user mentions "keep backward compatibility" or the target has a public API, the refactor must preserve runtime behavior for existing callers — verify and report.
- **Never commit, push, or run CI.**
- **Theme file edits are themselves refactors.** Adding a new typography entry is a plan decision the user approved, not a side-effect.
- **Don't invent tokens.** If a magic value doesn't match any existing token AND the user didn't approve adding one, leave it as a decision.
