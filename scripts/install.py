#!/usr/bin/env python3
"""Install the workflow pack into a target project safely.

By default the installer never overwrites existing files: existing root docs
are merged by appending a delimited pack block, and existing templates and
skill files are skipped untouched. Pass --force to overwrite existing
destinations with the pack sources. The installer never copies this
repository's planning tracker and never modifies opencode.json.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

PACK_ROOT = Path(__file__).resolve().parent.parent
DOC_FILES = ("AGENTS.md", "AGENT_SKILLS.md", "GLOSSARY.md")
TEMPLATES_DIR = "templates"
SKILLS_DIR = "skills"
HARNESS_SKILL_DIRS = {
    "opencode": Path(".opencode") / "skills",
    "copilot": Path(".github") / "skills",
    "claude": Path(".claude") / "skills",
}
BEGIN_MARKER = "<!-- BEGIN agent-workflow-pack -->"
END_MARKER = "<!-- END agent-workflow-pack -->"


class InstallError(Exception):
    """Raised when the installer cannot safely plan or perform an install."""


@dataclass
class Action:
    kind: str
    path: Path
    source: Path | None = None
    content: str | None = None
    preview: str | None = None
    reason: str = ""


def _read_text(path: Path) -> str:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return handle.read()


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def _relative_to_root(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _validate_sources(
    pack_root: Path,
) -> tuple[list[Path], list[Path], list[Path]]:
    doc_paths: list[Path] = []
    for name in DOC_FILES:
        path = pack_root / name
        if not path.is_file():
            raise InstallError(
                f"pack source missing: {_relative_to_root(path, pack_root)}"
            )
        doc_paths.append(path)

    templates_root = pack_root / TEMPLATES_DIR
    if not templates_root.is_dir():
        raise InstallError(f"pack source missing: {TEMPLATES_DIR}/")
    template_files = sorted(
        path for path in templates_root.rglob("*") if path.is_file()
    )

    skills_root = pack_root / SKILLS_DIR
    if not skills_root.is_dir():
        raise InstallError(f"pack source missing: {SKILLS_DIR}/")
    skill_dirs = sorted(
        (path for path in skills_root.iterdir() if path.is_dir()),
        key=lambda path: path.name,
    )
    skill_files: list[Path] = []
    for skill_dir in skill_dirs:
        if not (skill_dir / "SKILL.md").is_file():
            raise InstallError(
                "pack source missing: "
                f"{_relative_to_root(skill_dir / 'SKILL.md', pack_root)}"
            )
        skill_files.extend(
            sorted(path for path in skill_dir.rglob("*") if path.is_file())
        )
    return doc_paths, template_files, skill_files


def _file_action(source: Path, dest: Path, force: bool = False) -> Action:
    if dest.exists():
        if force:
            return Action("overwrite", dest, source=source)
        return Action("skip", dest, source=source, reason="already exists")
    return Action("create", dest, source=source)


def _detect_newline(text: str) -> str:
    crlf = text.count("\r\n")
    lf = text.count("\n") - crlf
    return "\r\n" if crlf > lf else "\n"


def _normalize_newlines(text: str, newline: str) -> str:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    return normalized.replace("\n", newline)


def _extract_section(text: str, heading: str) -> str | None:
    lines = text.splitlines(keepends=True)
    start = None
    for index, line in enumerate(lines):
        if line.rstrip("\r\n") == heading:
            start = index
            break
    if start is None:
        return None
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## "):
            end = index
            break
    return "".join(lines[start:end]).rstrip("\r\n")


def _merge_existing_doc(source: Path, dest: Path) -> Action:
    existing = _read_text(dest)
    begin_count = existing.count(BEGIN_MARKER)
    end_count = existing.count(END_MARKER)
    if begin_count and end_count:
        if (
            begin_count == 1
            and end_count == 1
            and existing.index(BEGIN_MARKER) < existing.index(END_MARKER)
        ):
            return Action(
                "skip", dest, source=source, reason="already merged"
            )
        raise InstallError(
            f"{dest}: malformed agent-workflow-pack sentinel markers"
        )
    if begin_count or end_count:
        missing = END_MARKER if begin_count else BEGIN_MARKER
        raise InstallError(
            f"{dest}: dangling agent-workflow-pack sentinel marker "
            f"(missing {missing})"
        )

    newline = _detect_newline(existing)
    pack_text = _read_text(source)
    if existing == pack_text:
        return Action("skip", dest, source=source, reason="already installed")
    if source.name == "GLOSSARY.md":
        section = _extract_section(pack_text, "## Workflow terms")
        if section is None:
            raise InstallError(
                f"{source}: missing '## Workflow terms' section"
            )
        pack_text = section
    body = _normalize_newlines(pack_text.rstrip("\r\n"), newline)
    block = f"{BEGIN_MARKER}{newline}{body}{newline}{END_MARKER}{newline}"

    if not existing:
        merged = block
    else:
        prefix = existing
        if not prefix.endswith("\n"):
            prefix += newline
        if not prefix.endswith(newline + newline):
            prefix += newline
        merged = prefix + block
    return Action(
        "merge", dest, source=source, content=merged, preview=block
    )


def plan_install(
    pack_root: Path,
    target_root: Path,
    harness: str = "opencode",
    force: bool = False,
) -> list[Action]:
    if harness not in HARNESS_SKILL_DIRS:
        raise InstallError(f"unsupported harness: {harness}")
    pack_root = Path(pack_root)
    target_root = Path(target_root)

    doc_paths, template_files, skill_files = _validate_sources(pack_root)
    actions: list[Action] = []

    for source in doc_paths:
        dest = target_root / source.name
        if dest.exists():
            if force:
                actions.append(Action("overwrite", dest, source=source))
            else:
                actions.append(_merge_existing_doc(source, dest))
        else:
            actions.append(Action("create", dest, source=source))

    for source in template_files:
        relative = source.relative_to(pack_root / TEMPLATES_DIR)
        dest = target_root / TEMPLATES_DIR / relative
        actions.append(_file_action(source, dest, force=force))

    harness_dir = HARNESS_SKILL_DIRS[harness]
    for source in skill_files:
        relative = source.relative_to(pack_root / SKILLS_DIR)
        dest = target_root / harness_dir / relative
        actions.append(_file_action(source, dest, force=force))

    return actions


def apply_actions(actions: list[Action]) -> None:
    for action in actions:
        if action.kind in ("create", "overwrite"):
            assert action.source is not None
            action.path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(action.source, action.path)
        elif action.kind == "merge":
            _write_text(action.path, action.content or "")
        elif action.kind == "skip":
            continue
        else:
            raise InstallError(f"unknown action kind: {action.kind}")


def _validate_target(target_root: Path) -> Path:
    target_root = Path(target_root)
    if not target_root.exists():
        raise InstallError(f"target directory does not exist: {target_root}")
    if not target_root.is_dir():
        raise InstallError(f"target is not a directory: {target_root}")
    return target_root.resolve()


def install_pack(
    pack_root: Path,
    target_root: Path,
    harness: str = "opencode",
    dry_run: bool = False,
    force: bool = False,
) -> list[Action]:
    resolved_target = _validate_target(target_root)
    actions = plan_install(
        Path(pack_root), resolved_target, harness=harness, force=force
    )
    if not dry_run:
        apply_actions(actions)
    return actions


def _print_preview(preview: str) -> None:
    for line in preview.splitlines():
        print(f"    {line}")


def report(
    actions: list[Action], target_root: Path, dry_run: bool
) -> None:
    if dry_run:
        print("Dry run: no files will be modified.")
    for action in actions:
        relative = _relative_to_root(action.path, target_root)
        if action.kind == "create":
            print(f"create: {relative}")
        elif action.kind == "overwrite":
            print(f"overwrite: {relative}")
        elif action.kind == "merge":
            print(f"merge: {relative}")
            if action.preview:
                print("  preview:")
                _print_preview(action.preview)
        else:
            label = f" ({action.reason})" if action.reason else ""
            print(f"skip: {relative}{label}")

    created = sum(1 for action in actions if action.kind == "create")
    merged = sum(1 for action in actions if action.kind == "merge")
    overwritten = sum(1 for action in actions if action.kind == "overwrite")
    skipped = sum(1 for action in actions if action.kind == "skip")
    if dry_run:
        print(
            f"Dry run summary: would create {created}, merge {merged}, "
            f"overwrite {overwritten}, skip {skipped}"
        )
    else:
        print(
            f"Created: {created}, Merged: {merged}, "
            f"Overwritten: {overwritten}, Skipped: {skipped}"
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Safely install the workflow pack into a target project."
    )
    parser.add_argument(
        "--target",
        required=True,
        type=Path,
        help="Existing target project directory.",
    )
    parser.add_argument(
        "--harness",
        choices=tuple(HARNESS_SKILL_DIRS),
        default="opencode",
        help="Harness skills directory to install into (default: opencode).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show planned actions without modifying files.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing destination files with pack sources.",
    )
    args = parser.parse_args(argv)

    try:
        actions = install_pack(
            PACK_ROOT,
            args.target,
            harness=args.harness,
            dry_run=args.dry_run,
            force=args.force,
        )
    except InstallError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    report(actions, args.target.resolve(), args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
