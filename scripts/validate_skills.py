#!/usr/bin/env python3
"""Validate the workflow starter pack using only the Python standard library.

Checks:
- skill folders and SKILL.md presence
- YAML frontmatter name/description fields
- lowercase-kebab names matching folder names
- description length (<= 1024 characters)
- optional disable-model-invocation is true/false
- duplicate skill names (case-insensitive)
- internal relative Markdown links resolve
- every skills/* folder is listed in AGENT_SKILLS.md and README.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
INDEX_FILES = ("AGENT_SKILLS.md", "README.md")
MAX_DESCRIPTION_LENGTH = 1024
SKIP_DIRS = {".git", ".venv", "node_modules"}


def _rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse simple `key: value` YAML frontmatter; return None if absent/unclosed."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end_index = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end_index = index
            break
    if end_index is None:
        return None

    fields: dict[str, str] = {}
    for line in lines[1:end_index]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if (
            len(value) >= 2
            and value[0] == value[-1]
            and value[0] in {'"', "'"}
        ):
            value = value[1:-1]
        fields[key] = value
    return fields


def _strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code spans before link checking."""
    kept_lines: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        stripped = line.lstrip()
        if fence is not None:
            if stripped.startswith(fence):
                fence = None
            continue
        if stripped.startswith("```"):
            fence = "```"
            continue
        if stripped.startswith("~~~"):
            fence = "~~~"
            continue
        kept_lines.append(line)
    without_fences = "\n".join(kept_lines)
    return re.sub(r"`+[^`\n]*`+", "", without_fences)


def _markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def _check_internal_links(root: Path) -> list[str]:
    errors: list[str] = []
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
    resolved_root = root.resolve()
    for markdown_file in _markdown_files(root):
        text = _strip_code(markdown_file.read_text(encoding="utf-8"))
        for match in link_re.finditer(text):
            raw_target = match.group(1).strip().strip("<>")
            parsed = urlparse(raw_target)
            if parsed.scheme or raw_target.startswith("//"):
                continue
            if not parsed.path:
                continue
            target_path = unquote(parsed.path)
            candidate = (markdown_file.parent / target_path).resolve()
            if not candidate.exists():
                errors.append(
                    f"{_rel(markdown_file, resolved_root)}: "
                    f"unresolved internal link '{raw_target}'"
                )
    return errors


def validate_pack(root: Path) -> list[str]:
    root = Path(root).resolve()
    errors: list[str] = []

    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return [f"missing skills directory: {_rel(skills_dir, root)}"]

    skill_dirs = sorted(
        (path for path in skills_dir.iterdir() if path.is_dir()),
        key=lambda path: path.name,
    )
    if not skill_dirs:
        errors.append("no skill directories found under skills/")

    seen_names: dict[str, str] = {}
    for skill_dir in skill_dirs:
        if not NAME_RE.fullmatch(skill_dir.name):
            errors.append(
                f"{_rel(skill_dir, root)}: folder name must be lowercase kebab-case"
            )

        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{_rel(skill_dir, root)}: missing SKILL.md")
            continue

        skill_text = skill_md.read_text(encoding="utf-8")
        fields = parse_frontmatter(skill_text)
        if fields is None:
            errors.append(
                f"{_rel(skill_md, root)}: missing YAML frontmatter delimited by ---"
            )
            continue

        name = fields.get("name", "")
        description = fields.get("description", "")

        if not name:
            errors.append(
                f"{_rel(skill_md, root)}: missing frontmatter field 'name'"
            )
        else:
            if not NAME_RE.fullmatch(name):
                errors.append(
                    f"{_rel(skill_md, root)}: name '{name}' must be lowercase kebab-case"
                )
            if name != skill_dir.name:
                errors.append(
                    f"{_rel(skill_md, root)}: name '{name}' does not match "
                    f"folder name '{skill_dir.name}'"
                )
            normalized = name.casefold()
            if normalized in seen_names:
                errors.append(
                    f"{_rel(skill_md, root)}: duplicate skill name/ID '{name}' "
                    f"(also defined in {seen_names[normalized]})"
                )
            else:
                seen_names[normalized] = _rel(skill_md, root)

        if not description:
            errors.append(
                f"{_rel(skill_md, root)}: missing frontmatter field 'description'"
            )
        elif len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append(
                f"{_rel(skill_md, root)}: description exceeds "
                f"{MAX_DESCRIPTION_LENGTH} characters ({len(description)})"
            )

        manual_invocation = fields.get("disable-model-invocation")
        if manual_invocation is not None:
            normalized = manual_invocation.strip().lower()
            if normalized not in {"true", "false"}:
                errors.append(
                    f"{_rel(skill_md, root)}: frontmatter field "
                    f"'disable-model-invocation' must be true or false"
                )

    errors.extend(_check_internal_links(root))

    for index_name in INDEX_FILES:
        index_path = root / index_name
        if not index_path.is_file():
            errors.append(f"missing index file: {index_name}")
            continue
        index_text = index_path.read_text(encoding="utf-8")
        for skill_dir in skill_dirs:
            pattern = re.compile(
                r"(?<![A-Za-z0-9-])/" + re.escape(skill_dir.name) + r"(?![A-Za-z0-9-])"
            )
            if not pattern.search(index_text):
                errors.append(
                    f"skill '{skill_dir.name}' is not listed in {index_name} "
                    f"(expected '/{skill_dir.name}')"
                )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Pack root directory (default: repository root)",
    )
    args = parser.parse_args(argv)
    root = args.root.resolve()
    errors = validate_pack(root)
    if errors:
        print(f"Validation failed for {root}:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    skills_dir = root / "skills"
    skill_count = (
        sum(1 for path in skills_dir.iterdir() if path.is_dir())
        if skills_dir.is_dir()
        else 0
    )
    print(f"Validation passed: {skill_count} skills in {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
