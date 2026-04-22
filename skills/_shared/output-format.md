# Shared output format — m3-mobile-design skills

Both skills in this plugin (`m3-design` for knowledge, `m3-do` for actions with five workflows) share the same visual language so responses feel like one consistent toolkit. This file is the single source of truth — each SKILL.md's **Output expectations** section and each `m3-do/workflows/*.md` file reference it.

## Principles

1. **Scannable first**. The first line or two must tell the user the headline. Anyone reading only the first screen should know what happened.
2. **Predictable structure**. Same primitives in the same order everywhere. Less cognitive load, more trust.
3. **Text-only markers**. No emojis — bracketed labels carry severity and status. Keeps the output terminal-safe, diff-friendly, and accessible.
4. **Match size to scope**. A targeted question gets a targeted answer; a codebase audit earns a longer report. Neither padding nor truncation.

## Primitives

### Status line (first line of every response)

```
<Headline>: <value> | <Label>: <value> | [<SEVERITY>: <count>] [<SEVERITY>: <count>]
```

Always on the first line. Gives the user a 1-glance summary before any prose.

Examples:
```
Platform: Compose | Files: 3 | [CRITICAL: 2] [DRIFT: 4] [INFO: 1]
```
```
Scaffolded: 4 files | Platform: Compose | Seed: #0B57D0 | Dynamic color: on
```
```
Plan: 12 mechanical, 3 semantic, 1 decision | Scope: 8 files
```
```
Topic: FAB default color | Platform: Compose | Version: material3:1.4.0
```

### Finding block (for every review / migration / audit item)

```
  [SEVERITY] path/to/file.ext:line — Short title
    What: <one sentence, ≤120 chars>
    Fix:  <one sentence, with `inline code` or a 1-line code suggestion>
```

Two-space indent. `What:` / `Fix:` aligned. Title is short (≤60 chars) and action-ready.

Example:
```
  [CRITICAL] app/src/main/java/com/acme/ui/theme/Theme.kt:12 — M2 `lightColors()` builder
    What: Produces an M2 `Colors` object; M3 components won't read from it.
    Fix:  Swap to `lightColorScheme(...)` from `androidx.compose.material3`.
```

### File-operation block (for write skills)

```
  [NEW]      path/to/new-file.kt
  [MODIFIED] path/to/changed-file.kt
  [SKIPPED]  path/to/untouched-file.kt  (reason: already present)
```

Align the bracketed verb with padding so paths line up visually.

### Checklist

```
  [ ] Pending action item
  [x] Completed item
  [ ] Another pending item
```

For `Next steps`, `Pre-flight checklist`, multi-step user confirmations. Square brackets with space / `x`.

### Warning block

```
  [!] Short warning title
      One-sentence context — what could go wrong and what to do about it.
```

Four-space continuation indent on follow-up lines. Use sparingly; `[!]` loses power if overused.

### Severity vocabulary (standardized)

| Marker | Meaning |
|---|---|
| `[CRITICAL]` | Breaks M3 functionality. Ship-blocker. Fix before merge. |
| `[DRIFT]` | Works but not idiomatic. Tech debt — schedule but not urgent. |
| `[INFO]` | Opportunity or version gap. Not wrong — consider adopting. |
| `[OK]` | Passes the rule being checked. (Used in "What's solid" summaries.) |
| `[NEW]` | File created by this run. |
| `[MODIFIED]` | Existing file edited by this run. |
| `[SKIPPED]` | File NOT touched — reason required in parentheses. |
| `[TODO]` | In migrated code — item needing human review (e.g., `// TODO(m3-migration):`). |
| `[!]` | Warning needing user attention before they proceed. |

Pick the most specific marker; never stack multiple (not `[CRITICAL][!]`).

### Code blocks

Always fenced with a language tag. Never bare triple-backtick.

Good:
````
```kotlin
Button(onClick = onSave) { Text("Save") }
```
````

Bad:
````
```
Button(onClick = onSave) { Text("Save") }
```
````

Languages used in this plugin: `kotlin`, `xml`, `dart`, `diff`, `bash`, `text` (for pseudo-code / non-code terminal output).

### Section separator

Horizontal rule (`---` on its own line, blank lines above and below) **only** between major phases of multi-phase outputs — e.g., Plan → Apply → Report. Don't use between finding sections of the same report.

### Path format

- Backticks for inline file paths in prose: the bug is in `Color.kt`.
- No backticks in finding blocks or file-operation blocks — the fixed-width indent already sets them apart.
- Line numbers as `:N` suffix: `Color.kt:45`. Range as `:N-M`: `Color.kt:45-50`.

### Spec link (knowledge skill only)

For `m3-design`, end the response with a single line pointing at the official spec when it would help the user go deeper:

```
Spec: https://m3.material.io/components/floating-action-button/overview
```

No "Further reading" section; just the URL. Skip if the user's question was fully answered and doesn't need follow-up.

## Per-skill shape (quick reference)

The plugin has two skills. `m3-design` is single-shape (knowledge answer). `m3-do` has five workflow shapes — see the matching file in `m3-do/workflows/*.md` for the exact Plan / Apply / Report templates.

### m3-design (knowledge)

```
<Status line — topic + platform + version>

<1-2 sentence headline answer>

<Optional sections: reasoning, code, do's/don'ts, spec link>
```

Target ≤ 40 lines for typical questions. Short questions get short answers.

### m3-do (actions) — five workflow shapes

All follow the same Plan → Apply → Report structure, separated by `---`. Each workflow's full template lives in its `workflows/<name>.md` file; the primitives are shared.

**setup** (write)
```
<Status line — scaffolded count + platform + seed + dynamic color>

Files written:
  [NEW] <path>
  [SKIPPED] <path> (reason)

Next steps:
  [ ] <action>

Warnings (if any):
  [!] <title>
      <context>
```

**review** — read-only. Compact (1–3 files) or full (codebase).
```
Compact:
<Status line — platform + file count + severity counts>

How theming works here: <2-3 sentence summary>.

Findings:
  [SEVERITY] file:line — title
    What: …
    Fix:  …
```
Full adds `## Critical` / `## Drift` / `## Info` / `## What's solid` sections with the same finding-block shape.

**implement / refactor / migrate** — all three are dry-run + apply + report:
```
Plan phase:
<Status line>

## <Planned changes by category>
  [SEVERITY] <change description>

## Decisions (need your call)
  <situation> — options (A) / (B) / (C)

## Pre-flight
  [ ] <check>

---

Apply phase (progress log — one line per file):
  [MODIFIED] path  (N changes)
  [NEW]      path
  [SKIPPED]  path  (reason)

---

Report phase:
<Status line — counts>

## Changed files
  [MODIFIED] path (N changes)

## Next steps
  [ ] <action>

## Skipped (honest)
  [SKIPPED] path — reason
```

## What this format is NOT

- **Not a fill-in-the-blank template.** Skip sections that have nothing in them rather than emitting empty headers.
- **Not a license to pad.** If compact mode gives the user what they need in 8 lines, don't stretch to 15.
- **Not frozen.** If a skill legitimately needs a primitive not listed here (e.g., a diff block, a comparison table), use it — and add it here next iteration.
