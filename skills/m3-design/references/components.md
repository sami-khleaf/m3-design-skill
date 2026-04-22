# M3 Components

Every major M3 component: when to use, anatomy, variants, do's/don'ts, accessibility, and platform notes. Entries are grouped by purpose.

For the concrete code per platform, see `compose.md`, `xml.md`, or `flutter.md`.

## Table of contents

**Actions** — [Buttons](#buttons) · [Icon buttons](#icon-buttons) · [FAB](#fab-floating-action-button) · [Extended FAB](#extended-fab) · [Segmented buttons](#segmented-buttons)
**Containment** — [Cards](#cards) · [Dialogs](#dialogs) · [Bottom sheets](#bottom-sheets) · [Lists](#lists) · [Dividers](#dividers)
**Navigation** — [Top app bar](#top-app-bar) · [Bottom app bar](#bottom-app-bar) · [Navigation bar](#navigation-bar) · [Navigation rail](#navigation-rail) · [Navigation drawer](#navigation-drawer) · [Tabs](#tabs) · [Search bar / view](#search-bar--search-view)
**Selection** — [Chips](#chips) · [Checkboxes](#checkboxes) · [Radio buttons](#radio-buttons) · [Switches](#switches) · [Menus](#menus) · [Date picker](#date-picker) · [Time picker](#time-picker)
**Text input** — [Text fields](#text-fields)
**Feedback** — [Snackbars](#snackbars) · [Tooltips](#tooltips) · [Progress indicators](#progress-indicators) · [Badges](#badges) · [Sliders](#sliders)

---

## Buttons

Buttons trigger an action. M3 has five variants, ordered by emphasis:

| Variant | Emphasis | Container | Typical use |
|---|---|---|---|
| **Elevated** | Medium-low | `surface` (with shadow) | When you need visual separation from a busy background |
| **Filled** | High | `primary` | The single key action on a screen ("Save", "Continue") |
| **Filled tonal** | Medium-high | `secondaryContainer` | Important but not *the* key action ("Add to list", "Share") |
| **Outlined** | Medium | transparent + `outline` border | Secondary action alongside a filled primary ("Cancel") |
| **Text** | Low | transparent | Least emphasis ("Learn more", dialog dismissals) |

### Anatomy

Container + label + optional leading/trailing icon. Height ≥ 40 dp (M3), label uses `labelLarge`, corners use a pill or rounded shape depending on spec version (M3 Expressive moved toward pills).

### When to use which

- Exactly **one filled button** per screen (the primary CTA). More than one creates competing CTAs.
- Pair filled with outlined or text for confirm/cancel (filled = confirm, outlined/text = cancel).
- Use filled tonal when you want an emphasized action that isn't *the* primary — e.g., a quick "Share" on a content screen where "Open" is primary.
- Use text for low-emphasis actions like "Skip" on an onboarding screen.

### Layout & order (applies to every action row, not just dialogs)

- **Horizontal row, right-aligned in LTR** for confirm/dismiss clusters (checkout confirm screens, form footers, dialog actions, bottom sheet actions). The **primary action goes on the right**; cancel/dismiss goes to its left; any tertiary option (e.g., "Learn more") sits furthest left. Flip for RTL — the framework does this if you use `Arrangement.End` (Compose) or default gravity (Views).
- **Don't lay confirm/cancel vertically** unless the buttons are full-width (common on narrow phone sheets or onboarding). Vertical stacks of three mixed-emphasis buttons read as unrelated options, not as a confirm row.
- Keep **8 dp spacing** between buttons in a row; let buttons shrink to their intrinsic width rather than stretching.

### Do's

- Use an action verb ("Save", "Continue", "Send"), not "OK" / "Yes" / "Submit" for complex actions.
- Put destructive actions far from confirm ones; consider `error` color for the destructive label.
- Trust the defaults — wrap in `MaterialTheme` and let `Button` / `OutlinedButton` / `TextButton` resolve their colors. Per-site `colors = ButtonDefaults.buttonColors(...)` overrides are an antipattern when the defaults are correct, because they break dynamic color and make global re-theming harder.

### Don'ts

- Don't use filled button for destructive primary actions unless the screen's whole purpose is the destruction (e.g., "Delete account" confirmation screen). Default destructive UI uses outlined/text with `error` color so you don't draw users to pull the trigger.
- Don't stack more than 2–3 buttons vertically in a row; if you have more actions, use a menu or bottom sheet.
- Don't use a button as a link — use a text link or a text button that's unambiguous.
- Don't override the filled button's `containerColor` to `MaterialTheme.colorScheme.primary` "for clarity" — that's already the default, and writing it out is how stale overrides drift from future-you's theme.

### Accessibility

- Min touch target 48×48 dp. A 40-dp-tall button should have 4 dp vertical padding inside the touch area.
- Label should describe the action clearly; "Click here" is not accessible.

---

## Icon buttons

An icon-only button. Four variants: standard, filled, filled tonal, outlined.

### When to use

- Dense actions in app bars, cards, list items.
- Toggle actions (favorite, like, bookmark) — use the filled variant for the "on" state.

### Anatomy

Icon (24 dp) inside a 40-dp container (touch target expanded to 48 dp). Circular.

### Do's

- Always pair with an accessible label / `contentDescription`.
- Use filled state to indicate toggled-on (selected) state.

### Don'ts

- Don't use an icon alone unless the meaning is universal (play, close, back, search). If there's *any* ambiguity, add a label or use a text button.
- Don't use the same icon for different actions on the same screen.

---

## FAB (floating action button)

A circular or rounded-square button floating above content, for the single most common action on a screen.

### Sizes

- Small (40 dp)
- Default (56 dp)
- Large (96 dp) — for media/canvas apps where the FAB is hero

### Colors

Default: `primaryContainer` / `onPrimaryContainer`. You can alternatively use `surface` / `primary` or `tertiaryContainer` / `onTertiaryContainer` for a more subtle or more prominent look.

### When to use

- One FAB per screen, for one action — compose email, add to calendar, new message.
- The action should be **constructive** (create, add). Don't use FAB for "delete" or "cancel".

### Do's

- Place bottom-right on LTR, bottom-left on RTL.
- When a nav bar is present, the FAB sits above it; when a bottom app bar is present, the FAB docks into or sits above it.

### Don'ts

- Don't put two FABs on one screen. If you need two actions, use Extended FAB + a regular icon button, or promote both to a bottom app bar.
- Don't let the FAB obscure essential content — it moves or minimizes on scroll if necessary.
- Don't use FAB for a secondary action. The FAB claims visual dominance; use it for *the* one action.

---

## Extended FAB

A FAB with a label. Looks like a rounded pill containing an icon + label.

### When to use

- When the FAB's action benefits from a word (new screen where "Create" or "Compose" makes the intent clearer).
- Can collapse to a regular FAB on scroll to save space.

### Do's

- Use a short verb (1–2 words).
- Collapse to icon-only on scroll for long content lists.

### Don'ts

- Don't use Extended FAB for every screen — it's visually heavy.

---

## Segmented buttons

A horizontal row of 2–5 options that the user selects from. Single-select or multi-select.

### When to use

- Filtering a view (All / Active / Archived).
- Switching view mode (List / Grid).
- Time-range picker (Day / Week / Month).

### Do's

- Keep labels short (1–2 words). Use icons when space is tight.
- Pre-select a sensible default.

### Don'ts

- Don't exceed 5 segments — use tabs or chips instead.
- Don't use for navigation between sections (that's tabs).
- Don't use for yes/no (that's a switch).

---

## Cards

A container that groups related content for a single topic — recipe, contact, album, post.

### Variants

| Variant | Container | When to use |
|---|---|---|
| **Elevated** | `surfaceContainerLow` + shadow | When the card needs emphasis / is on a busy background |
| **Filled** | `surfaceContainerHighest` | Default; most contexts |
| **Outlined** | `surface` + `outlineVariant` border | When elevation isn't wanted (e.g., inside another card, or in a design that's intentionally flat) |

### Anatomy

Optional header (title, subtitle, avatar, menu), optional media (image, video thumbnail), body text, actions (buttons at the bottom), optional footer metadata.

### Do's

- Make the whole card tappable if it has a primary action; indicate affordance with a ripple.
- Put at most 2–3 actions in the card footer; overflow to a menu.

### Don'ts

- Don't nest cards inside cards. It creates visual confusion.
- Don't put a FAB inside a card — FABs are screen-level.

---

## Dialogs

A modal surface that interrupts the user for a focused decision.

### Variants

- **Basic dialog** — title + supporting text + 1–2 actions (e.g., confirm, cancel).
- **Full-screen dialog** — used on compact screens for tasks too complex for a modal (e.g., creating a calendar event). On larger screens, switch to a standard modal.

### Anatomy

Container (`surfaceContainerHigh`, 24 dp corners, at elevation 3), optional icon (centered, `secondary` color), title (`headlineSmall`), supporting text (`bodyMedium`), actions aligned right (confirm on the right in LTR, using filled or text buttons).

### Do's

- Title should be a clear question or statement ("Discard draft?").
- Confirmation button text should echo the action ("Discard", not "OK").
- Dismissing by tapping outside = cancel (no destructive action).

### Don'ts

- Don't use dialogs for non-critical info — use a snackbar or in-UI message.
- Don't stack dialogs. Dismiss the first before showing the second.
- Don't put more than 2 actions; if you need more, it's a bottom sheet.

### Accessibility

- Focus traps inside the dialog until dismissed.
- Escape / back gesture dismisses.
- Announce the title to screen readers on open.

---

## Bottom sheets

A surface that slides up from the bottom, showing additional content or actions.

### Variants

- **Modal bottom sheet** — blocks interaction with the screen behind it via a scrim. Use for focused tasks (share options, action sheet, picker) on compact screens.
- **Standard bottom sheet** — coexists with screen content; users can interact with both. Used on larger screens / persistent surfaces (now playing, map filters).

### Anatomy

Container (`surfaceContainerLow`, top corners = `large` 16 dp, no bottom corners), drag handle (top, indicates draggability for modal), content.

### Do's

- Show a drag handle on modal bottom sheets.
- Allow dismissal by drag-down and by scrim tap.
- Support multiple anchor heights (half, full) for content-heavy sheets.

### Don'ts

- Don't use a bottom sheet for simple confirm/cancel (that's a dialog).
- Don't use for a primary destination (that's a screen).
- Don't nest bottom sheets.

---

## Lists

Vertical arrangement of items sharing a structure (contacts, messages, settings, files).

### Line counts

- **One-line** — 56 dp height. Title only.
- **Two-line** — 72 dp. Title + supporting text.
- **Three-line** — 88 dp. Title + overline + supporting text (or title + 2-line body).

### Leading/trailing

- Leading: icon, avatar, checkbox, thumbnail (24–40 dp square, 56 dp for large media).
- Trailing: icon, metadata text, switch, checkbox, disclosure indicator.

### Do's

- Keep item heights consistent within a list.
- Use dividers between items only when the list is visually dense and items could be confused; usually whitespace + supporting text is enough.

### Don'ts

- Don't mix different densities (one-line and three-line) in the same list without a section break.
- Don't overload trailing space — at most one control (switch *or* icon, not both).

---

## Dividers

A thin horizontal line to separate content groups.

### Variants

- **Full-width divider** — edge-to-edge. Use between major sections.
- **Inset divider** — starts after leading icon/avatar. Use between list items that share leading alignment.
- **Middle divider** — inset from both sides. Use inside cards or sections.

Color: `outlineVariant`. Thickness: 1 dp.

### Do's

- Use sparingly — whitespace often separates content better.
- Use full-width to signal a major shift (e.g., settings sections), inset inside a list.

### Don'ts

- Don't put a divider after every list item in a short list. It creates visual noise.
- Don't use heavy (2+ dp) dividers — M3 dividers are 1 dp and quiet.

---

## Top app bar

The top of a screen: navigation, title, key actions.

### Variants (by size)

| Variant | Height | Title style | Use case |
|---|---|---|---|
| **Small** | 64 dp | `titleLarge` | Most screens |
| **Center-aligned** | 64 dp | `titleLarge` centered | Screens without a nav icon, or when centered title improves scanability |
| **Medium** | 112 dp (collapses to 64) | `headlineSmall` | Screens with more prominent titles; collapses on scroll |
| **Large** | 152 dp (collapses to 64) | `headlineMedium` | Hero screens — home, album detail |

### Anatomy

Container (`surface` or `surfaceContainer` depending on scroll state — the M3 behavior is that the app bar tints to `surfaceContainer` when content scrolls beneath it), navigation icon (leading, 24 dp), title, action icons (trailing, max 2–3), overflow menu (⋮ for 4+).

### Do's

- Use the back/close navigation icon contextually: back (arrow) when in a navigation stack, close (X) when the screen is a modal sub-task.
- Tint the app bar to `surfaceContainer` when content is scrolled under it.

### Don'ts

- Don't put a close icon *and* a back icon. Pick one.
- Don't put more than 3 action icons in the trailing area; overflow the rest.
- Don't use Large top app bar on dense/utility screens (settings, list search) — it wastes space.

---

## Bottom app bar

A bottom container with actions and optional FAB — a mobile alternative/companion to a bottom navigation bar for content-creation screens.

### When to use

- Authoring/edit screens where a FAB + action row make sense (email compose, document editor).
- Alternative to top-app-bar-actions when the screen has many actions within one task context.

### Anatomy

Container (`surfaceContainer`, 80 dp height), 3–5 icon buttons aligned left, FAB or extended FAB docked on the right.

### Do's

- Pair with a FAB for the primary action; the icon buttons are for secondary actions.

### Don'ts

- Don't use both a navigation bar and a bottom app bar — pick one.

---

## Navigation bar

The bottom bar with 3–5 destinations on compact screens.

### Anatomy

Container (`surfaceContainer`, 80 dp height), 3–5 destinations. Each destination: icon (outlined unselected, filled selected), label (always visible in M3; optional in some variants), and a pill-shaped selection indicator (`secondaryContainer`, `onSecondaryContainer` icon) behind the selected icon.

### Do's

- 3–5 destinations; hide infrequent destinations behind a "More" screen.
- Always show labels (M3 default).
- Swap to filled icon for the selected destination.

### Don'ts

- Don't exceed 5 destinations.
- Don't use nav bar as a toolbar (it's for destinations, not actions).
- Don't use on tablet/expanded — use a navigation rail or drawer instead.

---

## Navigation rail

A vertical navigation strip for medium and expanded screens.

### Anatomy

Container (`surface`, 80 dp wide), optional menu button, optional FAB at the top, 3–7 destinations below. Each destination has icon + label.

### When to use

- Medium window size class (tablets, foldables unfolded, large phones landscape).
- When you want navigation visible but not as wide as a drawer.

### Do's

- Pair the rail with content that benefits from extra width (e.g., a list-detail layout).
- Use a FAB at the top of the rail if one of the destinations has a creation action.

### Don'ts

- Don't use on compact (phone portrait) screens — use a nav bar.

---

## Navigation drawer

A side sheet listing destinations. Two variants:

- **Modal drawer** — slides over content with a scrim; closes on tap outside. Use when navigation is occasional (compact screens with >5 destinations).
- **Standard drawer** — persistent, part of the layout on expanded screens.

### Anatomy

Container (`surfaceContainerLow`, 360 dp wide max), optional header (logo, account info), sections with headers, destinations (icon + label), optional divider, FAB.

### Do's

- Group related destinations under section headers.
- Use for apps with many destinations (email, admin consoles).

### Don'ts

- Don't put the primary navigation in a drawer if the app has only a handful of destinations — use a nav bar/rail.

---

## Tabs

Horizontal grouping of peer sections at the top of a screen (or under an app bar).

### Variants

- **Primary tabs** — main sections of a screen, directly under the top app bar.
- **Secondary tabs** — subsections within a primary tab, below primary tabs.

### Anatomy

Row of tabs, active-tab indicator (a 3 dp bar in `primary` underneath the active tab), optional icons above labels, `labelLarge` text.

### Do's

- Keep 2–6 tabs; if more, use scrollable tabs.
- Make labels short (1–2 words).

### Don'ts

- Don't nest more than two levels of tabs.
- Don't use tabs for filtering (use chips) or for navigating to different screens (use nav bar/drawer).

---

## Search bar / search view

M3 provides a dedicated Search component with two states: collapsed bar and expanded view with results.

### Anatomy

- **Bar (collapsed)** — `surfaceContainerHigh`, full rounded (`large`+), leading icon (menu or search), hint text, optional trailing icon (avatar, filter).
- **View (expanded)** — fills the screen with the bar at the top, cursor active, results list below.

### Do's

- On tap, transition bar → view with a smooth motion.
- Show recent searches and suggestions in the view.

### Don'ts

- Don't use a text field for in-screen search — M3 has a dedicated Search component.
- Don't mix search and nav drawer triggers in the same leading icon.

---

## Chips

Small components that represent input, attribute, or action.

### Variants

| Variant | Use case |
|---|---|
| **Assist** | Guide the user to an action ("Add to calendar", "Track order") |
| **Filter** | Toggle a filter; selected state visible |
| **Input** | User-entered data (tags, email recipients) with a remove (×) icon |
| **Suggestion** | System-suggested values (quick replies, search suggestions) |

### Anatomy

Container (pill, `extraSmall` or `small` corners depending on spec version), label, optional leading icon (24 dp), optional trailing action (× for input, dropdown for menu).

Selected filter chip uses `secondaryContainer` / `onSecondaryContainer` with a check leading icon.

### Do's

- Use filter chips in groups (scroll horizontally if many).
- Use input chips for chip-style tag entry in text fields.

### Don'ts

- Don't use chips as navigation.
- Don't use more than one variant in the same row without a reason.
- Don't use chips for primary actions — that's a button.

---

## Checkboxes

Binary selection within a list or form, optionally with an indeterminate state.

### States

Unselected, selected, indeterminate, plus hover/focus/pressed/disabled.

### Anatomy

20 dp box in a 48 dp touch target. Selected: `primary` fill, `onPrimary` checkmark. Border in `onSurfaceVariant` when unselected.

### Do's

- Use for multi-select in lists ("select all" indeterminate when partial).
- Put the checkbox on the leading side of the list item.

### Don'ts

- Don't use checkboxes for settings that take effect immediately — that's a switch.
- Don't use a checkbox for single-choice within a group — that's a radio button.

---

## Radio buttons

Single-choice selection from a small group (2–5 options).

### Anatomy

20 dp circle, selected has inner `primary` dot.

### Do's

- Always group radio buttons; a single radio button is never useful (use a checkbox or switch).
- Pre-select a default option.

### Don'ts

- Don't use radio buttons for more than ~5 options (use a dropdown/menu).
- Don't allow none selected — radio buttons imply a choice is made.

---

## Switches

Binary on/off control where the change takes effect immediately.

### Anatomy

Track + thumb. On: `primary` track, `onPrimary` thumb (often with an inline check icon in the thumb as of M3 2023+). Off: `surfaceContainerHighest` track, `outline` thumb.

### Do's

- Use for settings that toggle on immediately (notifications, dark mode).
- Pair with a label; put switch on the trailing side of a list item.

### Don'ts

- Don't use a switch for an action that needs confirmation ("Delete account") — use a dialog.
- Don't use in a form that's submitted later — use a checkbox.

---

## Menus

Temporary sheet of options. Variants: **dropdown menu** (below an anchor) and **exposed dropdown menu** (text field that opens a menu — used for single-select from a list).

### Anatomy

Container (`surfaceContainer`, small corners, elevation 2), menu items (each a row with optional leading icon, label, trailing icon/shortcut), optional dividers, scroll if more than ~8 items.

### Do's

- Anchor to the trigger (below by default, flips above if near screen bottom).
- Close on item selection or tap outside.

### Don'ts

- Don't use a menu where a bottom sheet would be clearer (5+ items with descriptions).
- Don't nest menus more than one level deep.

---

## Date picker

Selecting a date (or range).

### Variants

- **Modal date picker** — full-screen-ish calendar in a dialog. Two input modes: calendar tap, or typed text. Users toggle between.
- **Docked date picker** — calendar shown inline next to the text field; for large screens.

### Do's

- Support both calendar selection and direct typing; users with precise dates find typing faster.
- Validate input against min/max and show inline errors.
- For ranges, show both dates and highlight the range band.

### Don'ts

- Don't force users through a calendar for dates far from today (birthdays) — allow typing.

---

## Time picker

Selecting a time.

### Variants

- **Dial picker** — clock-face dial, tap hour then minute.
- **Input picker** — two text fields for hour / minute. Toggleable from dial.

### Do's

- Respect 12/24-hour preference from locale.
- Offer both dial and input modes (dial for browsing, input for precision).

### Don'ts

- Don't require seconds unless the task truly needs it.

---

## Text fields

Input for a single field: name, email, password, numbers, multi-line notes.

### Variants

- **Filled** — container with `surfaceContainerHighest` fill, underline (`onSurfaceVariant`) + active `primary`. Use when the field should feel "part of" a surface.
- **Outlined** — transparent container, `outline` border + active `primary`. Use on surfaces where a filled box would clash.

### Anatomy

- Leading icon (optional), label (floats on focus/content), input text, trailing icon/clear/password-reveal, supporting text below (hints, errors, character counter).
- States: enabled, focused, activated (filled but unfocused), hover, error, disabled.

### Do's

- Always provide a label; don't rely on placeholder/hint alone.
- Use supporting text for hints ("At least 8 characters"); swap to error text on invalid input (same spot, `error` color, with error-colored border and trailing icon).
- Match keyboard type to input (email → email keyboard, phone → phone pad).

### Don'ts

- Don't use a label that becomes the placeholder only (floating label is the M3 default and is a11y-friendly; a placeholder alone disappears on focus and hurts users).
- Don't pile multiple helper text lines — if there are multiple hints, they belong in a separate line or help link.
- Don't use text fields for selecting from a fixed list — use an exposed dropdown menu.

### Accessibility

- Announce the label as the accessible name.
- Announce supporting text (especially errors) via `accessibilityLiveRegion` / `Semantics(liveRegion:)`.

---

## Snackbars

Brief, non-modal message at the bottom of the screen.

### Anatomy

Container (`inverseSurface`, small corners), message (`inverseOnSurface`), optional action (text button in `inversePrimary`), optional close button.

### When to use

- Confirm an action was completed ("Message sent") — especially when the action was reversible, with an Undo action.
- Notify of a non-blocking error that the user can ignore or act on.

### Do's

- Keep to one line whenever possible; max two.
- Include an action only if it's immediately useful (Undo, Retry, View).
- Auto-dismiss after ~4 seconds (without action) or ~10 seconds (with action).

### Don'ts

- Don't use for critical errors that block progress — use a dialog or in-line error.
- Don't stack snackbars. One at a time; replace the previous.
- Don't require interaction to dismiss (except when there's an action).

### Accessibility

- Live-region announcement; don't hide from screen readers.

---

## Tooltips

Short descriptive text that appears on hover/long-press for discoverable UI.

### Variants

- **Plain** — a single line; best for icon-button descriptions, dense UI hints.
- **Rich** — multi-line with title, body, and optional action link; for more complex help.

### Do's

- Use plain tooltips to label icon-only buttons for pointer/keyboard users (mobile accessibility still relies on contentDescription; tooltips are supplementary).
- On rich tooltips, keep body short (~2 lines).

### Don'ts

- Don't put critical info only in a tooltip — mobile users may never see it (no hover).
- Don't use tooltips for disambiguation of primary controls — rename the control instead.

---

## Progress indicators

Signal ongoing process. Linear or circular; determinate or indeterminate.

### Variants

- **Linear determinate** — horizontal bar with known progress (file upload with %).
- **Linear indeterminate** — horizontal bar animating across (request in flight, unknown time).
- **Circular determinate** — circular arc with known progress.
- **Circular indeterminate** — spinner.

Default color `primary`, track `surfaceContainerHighest` or `secondaryContainer` depending on context.

### Do's

- Use determinate when progress is measurable (upload, install).
- For fast operations (<1s), skip the indicator — flash = noise. For slow ones (>4s), consider a progress message too.

### Don'ts

- Don't use two indicators for the same task.
- Don't block the whole screen with a full-page spinner unless the app is genuinely unusable during the operation.

---

## Badges

A small numeric or dot indicator attached to another component (nav bar icon, avatar, menu).

### Variants

- **Small dot** — "something new" signal, no number.
- **Large** — with a number (1, 2, 99+).

Color `error` with `onError` text (badges inherit error color by default because they signal "needs attention"; can be customized to `tertiary` for neutral counts).

### Do's

- Use for actionable counts (unread messages, pending tasks).
- Cap at "99+" (or language-appropriate).

### Don'ts

- Don't badge everything. Reserve for items the user needs to notice.

---

## Sliders

Continuous or discrete value selection.

### Variants

- **Continuous slider** — any value in a range.
- **Discrete slider** — stops at tick marks.
- **Range slider** — two thumbs.

### Anatomy

Track (`surfaceContainerHighest` inactive, `primary` active), thumb (`primary`, circular, with a ripple state layer), optional label tooltip on press.

### Do's

- Show current value (either next to the slider or on the thumb tooltip during drag).
- Use discrete for small sets (5–10 steps); continuous otherwise.

### Don'ts

- Don't use a slider for binary choices (that's a switch).
- Don't use for very precise numeric input — pair with a text field or stepper.
- Don't use a slider for more than one logical control (volume + brightness on one track).
