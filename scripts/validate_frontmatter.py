#!/usr/bin/env python3
"""
Validate every SKILL.md in the plugin against Claude Code skill conventions.

Checks:
  1. Required frontmatter fields present (name, description).
  2. Recommended fields present (when_to_use, allowed-tools, license).
  3. Combined description + when_to_use under the 1,536-character skill-listing cap.
  4. Known reference files ("../something.md") cross-referenced from each SKILL.md
     actually exist on disk.

Exit code:
  0 — all skills pass
  1 — at least one failure

Usage:
  ./scripts/validate_frontmatter.py
  python3 scripts/validate_frontmatter.py

This is a pre-commit / CI helper; run it whenever you edit a SKILL.md, a workflow
file, or reorganize the skills/ tree.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

CAP = 1536  # combined description + when_to_use character limit
REQUIRED = {"name", "description"}
RECOMMENDED = {"when_to_use", "allowed-tools", "license"}


def plugin_root() -> Path:
    """Find the plugin root (directory containing .claude-plugin/)."""
    here = Path(__file__).resolve().parent
    for p in [here] + list(here.parents):
        if (p / ".claude-plugin" / "plugin.json").exists():
            return p
    raise SystemExit("Could not locate plugin root (expected .claude-plugin/plugin.json)")


def parse_frontmatter(content: str) -> dict[str, str] | None:
    """Extract YAML frontmatter as a flat str-keyed str-valued dict.

    Supports `description:` inline values and `when_to_use: |` block scalars.
    """
    m = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not m:
        return None
    fm_text = m.group(1)

    fields: dict[str, str] = {}
    # Split into top-level key blocks. A key line is at column 0, followed by a value
    # (inline or block).
    # Strategy: find each top-level key at start of a line, then capture everything
    # up to the next top-level key.
    key_re = re.compile(r"^([a-zA-Z_][a-zA-Z0-9_-]*):", re.MULTILINE)
    matches = list(key_re.finditer(fm_text))
    for i, m2 in enumerate(matches):
        key = m2.group(1)
        start = m2.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(fm_text)
        raw = fm_text[start:end].strip()
        # Strip the block-scalar indicator and surrounding whitespace.
        if raw.startswith("|"):
            raw = raw[1:].lstrip("\n").rstrip()
        fields[key] = raw.strip()
    return fields


def check_skill(skill_md: Path, plugin_root: Path) -> list[str]:
    errors: list[str] = []
    try:
        content = skill_md.read_text()
    except Exception as e:
        return [f"{skill_md}: could not read — {e}"]

    fm = parse_frontmatter(content)
    if fm is None:
        return [f"{skill_md}: no YAML frontmatter found (expected between --- ... ---)"]

    # Required fields
    missing_required = REQUIRED - set(fm.keys())
    if missing_required:
        errors.append(f"{skill_md}: missing REQUIRED fields {sorted(missing_required)}")

    # Recommended fields (warning, not error — but we report)
    missing_recommended = RECOMMENDED - set(fm.keys())
    if missing_recommended:
        errors.append(
            f"{skill_md}: missing recommended fields {sorted(missing_recommended)} "
            f"(not required, but the plugin standard uses them)"
        )

    # Cap check
    desc = fm.get("description", "")
    wtu = fm.get("when_to_use", "")
    total = len(desc) + len(wtu)
    if total > CAP:
        errors.append(
            f"{skill_md}: description+when_to_use = {total} chars, OVER cap of {CAP} "
            f"(will be truncated in the skill listing)"
        )
    elif total > CAP - 10:
        # Warning for tight margins — not an error.
        print(
            f"  NOTE: {skill_md.relative_to(plugin_root)} is {total}/{CAP} "
            f"(only {CAP - total} chars of headroom)",
            file=sys.stderr,
        )

    # Cross-reference check: every `../...md` mentioned in SKILL.md should resolve.
    skill_dir = skill_md.parent
    for m in re.finditer(r"`((?:\.\./)+[A-Za-z0-9_./\-]+\.md)`", content):
        rel = m.group(1)
        target = (skill_dir / rel).resolve()
        if not target.exists():
            errors.append(
                f"{skill_md}: cross-reference `{rel}` does not resolve "
                f"(expected at {target})"
            )

    return errors


def check_plugin_json(plugin_json_path: Path, plugin_root: Path) -> list[str]:
    """Lint the plugin manifest: required fields + duplicate keywords."""
    import json

    errors: list[str] = []
    rel = plugin_json_path.relative_to(plugin_root)
    try:
        data = json.loads(plugin_json_path.read_text())
    except Exception as e:
        return [f"{rel}: could not parse JSON — {e}"]

    if "name" not in data:
        errors.append(f"{rel}: missing required field `name`")

    keywords = data.get("keywords", [])
    if isinstance(keywords, list):
        from collections import Counter
        dupes = {k: c for k, c in Counter(keywords).items() if c > 1}
        if dupes:
            errors.append(
                f"{rel}: duplicate keyword(s) — {dupes}. Remove the duplicates."
            )
    return errors


def main() -> int:
    root = plugin_root()
    skills_dir = root / "skills"
    if not skills_dir.exists():
        print(f"No skills/ directory at {skills_dir}", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    skill_count = 0
    for skill_md in sorted(skills_dir.rglob("SKILL.md")):
        skill_count += 1
        rel = skill_md.relative_to(root)
        errors = check_skill(skill_md, root)
        if errors:
            for err in errors:
                short = err.replace(str(skill_md), str(rel))
                all_errors.append(short)
        else:
            print(f"OK  {rel}")

    # Plugin manifest check
    plugin_json = root / ".claude-plugin" / "plugin.json"
    if plugin_json.exists():
        manifest_errors = check_plugin_json(plugin_json, root)
        if manifest_errors:
            all_errors.extend(manifest_errors)
        else:
            print(f"OK  {plugin_json.relative_to(root)}")

    print()
    if all_errors:
        print(f"FAIL: {len(all_errors)} problem(s) across {skill_count} skill(s):\n", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"PASS: {skill_count} skill(s) + plugin manifest — all frontmatter + cross-references valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
