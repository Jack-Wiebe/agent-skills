import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
INSTALL_SCRIPT = REPO_ROOT / "scripts" / "install.py"

sys.path.insert(0, str(REPO_ROOT / "scripts"))

import install  # noqa: E402


SKILL_TEXT = """---
name: demo
description: Demo skill for installer tests.
---

# Demo
"""

GLOSSARY_TEXT = """# Glossary

## Workflow terms

- **Task** — pack term.

## Project domain terms

Add project terms here.
"""


def make_pack(root: Path) -> Path:
    (root / "skills" / "demo").mkdir(parents=True, exist_ok=True)
    (root / "skills" / "demo" / "SKILL.md").write_text(
        SKILL_TEXT, encoding="utf-8"
    )
    (root / "templates" / "planning").mkdir(parents=True, exist_ok=True)
    (root / "templates" / "TESTING.md").write_text("# Testing\n", encoding="utf-8")
    (root / "templates" / "planning" / "backlog.md").write_text(
        "# Backlog\n", encoding="utf-8"
    )
    (root / "AGENTS.md").write_text(
        "# Agent workflow\n\nPack rules.\n", encoding="utf-8"
    )
    (root / "AGENT_SKILLS.md").write_text(
        "# Project skill routing\n\nPack skills.\n", encoding="utf-8"
    )
    (root / "GLOSSARY.md").write_text(GLOSSARY_TEXT, encoding="utf-8")
    return root


class InstallerTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name).resolve()
        self.pack = make_pack(self.tmp / "pack")
        self.target = self.tmp / "target"
        self.target.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(INSTALL_SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_fresh_install_opencode_via_cli(self):
        result = self.run_cli("--target", str(self.target))
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in ("AGENTS.md", "AGENT_SKILLS.md", "GLOSSARY.md"):
            self.assertTrue((self.target / name).is_file(), name)
        self.assertTrue((self.target / "templates" / "TESTING.md").is_file())
        self.assertTrue(
            (self.target / "templates" / "planning" / "backlog.md").is_file()
        )
        self.assertTrue(
            (
                self.target
                / "templates"
                / "docs"
                / "adr"
                / "0000-template.md"
            ).is_file()
        )
        expected_skills = sorted(
            path.name
            for path in (REPO_ROOT / "skills").iterdir()
            if path.is_dir()
        )
        self.assertEqual(len(expected_skills), 10)
        for skill in expected_skills:
            self.assertTrue(
                (self.target / ".opencode" / "skills" / skill / "SKILL.md").is_file(),
                skill,
            )
        self.assertFalse((self.target / "planning").exists())
        self.assertFalse((self.target / "opencode.json").exists())
        self.assertIn("Created:", result.stdout)

    def test_fresh_install_harness_mappings(self):
        mappings = (
            ("opencode", ".opencode/skills"),
            ("copilot", ".github/skills"),
            ("claude", ".claude/skills"),
        )
        for harness, relative_dir in mappings:
            with self.subTest(harness=harness):
                target = self.tmp / f"target-{harness}"
                target.mkdir()
                install.install_pack(self.pack, target, harness=harness)
                self.assertTrue(
                    (target / relative_dir / "demo" / "SKILL.md").is_file()
                )
                other_dirs = {
                    ".opencode/skills",
                    ".github/skills",
                    ".claude/skills",
                } - {relative_dir}
                for other in other_dirs:
                    self.assertFalse((target / other).exists(), other)

    def test_harness_defaults_to_opencode(self):
        install.install_pack(self.pack, self.target)
        self.assertTrue(
            (self.target / ".opencode" / "skills" / "demo" / "SKILL.md").is_file()
        )

    def test_missing_target_argument_exits_nonzero(self):
        result = self.run_cli()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--target", result.stderr)

    def test_nonexistent_target_rejected(self):
        missing = self.tmp / "does-not-exist"
        result = self.run_cli("--target", str(missing))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("does not exist", result.stderr)
        self.assertFalse(missing.exists())

    def test_target_must_be_directory(self):
        target_file = self.tmp / "target-file"
        target_file.write_text("x", encoding="utf-8")
        result = self.run_cli("--target", str(target_file))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("directory", result.stderr)
        self.assertEqual(target_file.read_text(encoding="utf-8"), "x")

    def test_invalid_harness_rejected(self):
        result = self.run_cli("--target", str(self.target), "--harness", "nope")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_dry_run_writes_nothing_and_reports_creates(self):
        result = self.run_cli("--target", str(self.target), "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.target.iterdir()), [])
        self.assertIn("create: AGENTS.md", result.stdout)
        self.assertIn("create: .opencode/skills/bug/SKILL.md", result.stdout)

    def test_existing_template_and_skill_files_skipped_untouched(self):
        template = self.target / "templates" / "TESTING.md"
        template.parent.mkdir(parents=True)
        template.write_text("# Custom testing\n", encoding="utf-8")
        skill = self.target / ".opencode" / "skills" / "demo" / "SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("# Custom skill\n", encoding="utf-8")

        actions = install.install_pack(self.pack, self.target)

        self.assertEqual(
            template.read_text(encoding="utf-8"), "# Custom testing\n"
        )
        self.assertEqual(skill.read_text(encoding="utf-8"), "# Custom skill\n")
        skipped = {
            action.path.relative_to(self.target).as_posix()
            for action in actions
            if action.kind == "skip"
        }
        self.assertIn("templates/TESTING.md", skipped)
        self.assertIn(".opencode/skills/demo/SKILL.md", skipped)
        self.assertTrue((self.target / "AGENTS.md").is_file())

    def test_paths_with_spaces(self):
        pack = make_pack(self.tmp / "pack root")
        target = self.tmp / "target with spaces"
        target.mkdir()
        install.install_pack(pack, target)
        self.assertTrue((target / "AGENTS.md").is_file())
        self.assertTrue(
            (target / ".opencode" / "skills" / "demo" / "SKILL.md").is_file()
        )
        self.assertTrue((target / "templates" / "TESTING.md").is_file())

    def test_unrelated_files_planning_and_opencode_json_untouched(self):
        notes = self.target / "notes.txt"
        notes.write_text("keep me", encoding="utf-8")
        config = self.target / "opencode.json"
        config.write_text('{"custom": true}\n', encoding="utf-8")
        planning = self.target / "planning"
        planning.mkdir()
        backlog = planning / "backlog.md"
        backlog.write_text("# My backlog\n", encoding="utf-8")

        install.install_pack(self.pack, self.target)

        self.assertEqual(notes.read_text(encoding="utf-8"), "keep me")
        self.assertEqual(config.read_text(encoding="utf-8"), '{"custom": true}\n')
        self.assertEqual(backlog.read_text(encoding="utf-8"), "# My backlog\n")
        self.assertFalse((planning / "in-progress.md").exists())

    def test_missing_pack_source_fails_preflight_without_writes(self):
        (self.pack / "AGENTS.md").unlink()
        with self.assertRaises(install.InstallError) as context:
            install.install_pack(self.pack, self.target)
        self.assertIn("AGENTS.md", str(context.exception))
        self.assertEqual(list(self.target.iterdir()), [])

    def test_merges_existing_agents_with_existing_content_first(self):
        existing = "# My rules\n\nUse pytest.\n"
        (self.target / "AGENTS.md").write_text(existing, encoding="utf-8")

        actions = install.install_pack(self.pack, self.target)

        merged = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        self.assertTrue(merged.startswith(existing))
        self.assertLess(merged.index("Use pytest."), merged.index(install.BEGIN_MARKER))
        self.assertIn(install.BEGIN_MARKER + "\n# Agent workflow\n", merged)
        self.assertIn("Pack rules.\n" + install.END_MARKER + "\n", merged)
        by_name = {action.path.name: action for action in actions}
        self.assertEqual(by_name["AGENTS.md"].kind, "merge")
        self.assertEqual(by_name["AGENT_SKILLS.md"].kind, "create")
        self.assertEqual(by_name["GLOSSARY.md"].kind, "create")

    def test_merges_existing_agent_skills(self):
        existing = "# Our skills\n\n| Custom | Use |\n"
        (self.target / "AGENT_SKILLS.md").write_text(existing, encoding="utf-8")

        install.install_pack(self.pack, self.target)

        merged = (self.target / "AGENT_SKILLS.md").read_text(encoding="utf-8")
        self.assertTrue(merged.startswith(existing))
        self.assertIn(install.BEGIN_MARKER, merged)
        self.assertIn("# Project skill routing", merged)
        self.assertIn(install.END_MARKER, merged)

    def test_glossary_merges_only_workflow_terms(self):
        existing = (
            "# My glossary\n\n## Project domain terms\n\n"
            "- **Order** — a target domain term.\n"
        )
        (self.target / "GLOSSARY.md").write_text(existing, encoding="utf-8")

        install.install_pack(self.pack, self.target)

        merged = (self.target / "GLOSSARY.md").read_text(encoding="utf-8")
        self.assertTrue(merged.startswith(existing))
        self.assertIn("## Workflow terms", merged)
        self.assertIn("- **Task** — pack term.", merged)
        self.assertNotIn("Add project terms here.", merged)
        self.assertEqual(merged.count("## Project domain terms"), 1)
        self.assertIn("- **Order** — a target domain term.", merged)
        self.assertIn(install.BEGIN_MARKER, merged)
        self.assertIn(install.END_MARKER, merged)

    def test_crlf_existing_doc_preserved(self):
        original = b"# Rules\r\n\r\nUse tabs.\r\n"
        agents = self.target / "AGENTS.md"
        agents.write_bytes(original)

        install.install_pack(self.pack, self.target)

        merged_bytes = agents.read_bytes()
        self.assertTrue(merged_bytes.startswith(original + b"\r\n"))
        merged = merged_bytes.decode("utf-8")
        self.assertIn(install.BEGIN_MARKER + "\r\n# Agent workflow", merged)
        self.assertIn(install.END_MARKER + "\r\n", merged)
        self.assertNotIn("\n", merged.replace("\r\n", ""))

    def test_merge_handles_missing_trailing_newline(self):
        (self.target / "AGENTS.md").write_text("custom rules", encoding="utf-8")

        install.install_pack(self.pack, self.target)

        merged = (self.target / "AGENTS.md").read_text(encoding="utf-8")
        self.assertTrue(
            merged.startswith("custom rules\n\n" + install.BEGIN_MARKER)
        )

    def test_rerun_is_idempotent_and_skips_everything(self):
        (self.target / "AGENTS.md").write_text("# Mine\n", encoding="utf-8")
        install.install_pack(self.pack, self.target)
        snapshot = {
            path.relative_to(self.target): path.read_bytes()
            for path in self.target.rglob("*")
            if path.is_file()
        }

        actions = install.install_pack(self.pack, self.target)

        after = {
            path.relative_to(self.target): path.read_bytes()
            for path in self.target.rglob("*")
            if path.is_file()
        }
        self.assertEqual(snapshot, after)
        self.assertTrue(all(action.kind == "skip" for action in actions))
        by_name = {
            action.path.relative_to(self.target).as_posix(): action
            for action in actions
        }
        self.assertEqual(by_name["AGENTS.md"].reason, "already merged")
        self.assertEqual(by_name["templates/TESTING.md"].reason, "already exists")

    def test_dangling_marker_fails_preflight_without_writes(self):
        agents = self.target / "AGENTS.md"
        agents.write_text(
            "# Rules\n\n" + install.BEGIN_MARKER + "\norphan\n",
            encoding="utf-8",
        )
        before = agents.read_bytes()

        result = self.run_cli("--target", str(self.target))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("AGENTS.md", result.stderr)
        self.assertIn("marker", result.stderr)
        self.assertEqual(agents.read_bytes(), before)
        self.assertEqual(
            [path.name for path in self.target.iterdir()], ["AGENTS.md"]
        )

    def test_dangling_end_marker_raises_install_error(self):
        (self.target / "GLOSSARY.md").write_text(
            "# Glossary\n\n" + install.END_MARKER + "\n", encoding="utf-8"
        )
        with self.assertRaises(install.InstallError) as context:
            install.install_pack(self.pack, self.target)
        self.assertIn("GLOSSARY.md", str(context.exception))
        self.assertEqual(
            [path.name for path in self.target.iterdir()], ["GLOSSARY.md"]
        )

    def test_dry_run_merge_preview_does_not_modify(self):
        agents = self.target / "AGENTS.md"
        original = "# Mine\n"
        agents.write_text(original, encoding="utf-8")

        result = self.run_cli("--target", str(self.target), "--dry-run")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("merge: AGENTS.md", result.stdout)
        self.assertIn("preview:", result.stdout)
        self.assertIn(install.BEGIN_MARKER, result.stdout)
        self.assertEqual(agents.read_text(encoding="utf-8"), original)
        self.assertEqual(
            [path.name for path in self.target.iterdir()], ["AGENTS.md"]
        )

    def test_force_overwrites_docs_templates_and_skills(self):
        existing = {
            "AGENTS.md": (
                "# Custom\n\n"
                + install.BEGIN_MARKER
                + "\nold block\n"
                + install.END_MARKER
                + "\n"
            ),
            "AGENT_SKILLS.md": "# Old skills\n",
            "GLOSSARY.md": "# Old glossary\n\n## Project domain terms\n\n- Mine.\n",
            "templates/TESTING.md": "# Old template\n",
            ".opencode/skills/demo/SKILL.md": "# Old skill\n",
        }
        for relative, text in existing.items():
            path = self.target / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        notes = self.target / "notes.txt"
        notes.write_text("keep me", encoding="utf-8")

        actions = install.install_pack(self.pack, self.target, force=True)

        for name in ("AGENTS.md", "AGENT_SKILLS.md", "GLOSSARY.md"):
            self.assertEqual(
                (self.target / name).read_bytes(),
                (self.pack / name).read_bytes(),
                name,
            )
        self.assertEqual(
            (self.target / "templates" / "TESTING.md").read_bytes(),
            (self.pack / "templates" / "TESTING.md").read_bytes(),
        )
        self.assertEqual(
            (
                self.target / ".opencode" / "skills" / "demo" / "SKILL.md"
            ).read_bytes(),
            (self.pack / "skills" / "demo" / "SKILL.md").read_bytes(),
        )
        self.assertEqual(notes.read_text(encoding="utf-8"), "keep me")
        self.assertNotIn(
            install.BEGIN_MARKER,
            (self.target / "AGENTS.md").read_text(encoding="utf-8"),
        )
        by_path = {
            action.path.relative_to(self.target).as_posix(): action
            for action in actions
        }
        self.assertEqual(by_path["AGENTS.md"].kind, "overwrite")
        self.assertEqual(by_path["templates/TESTING.md"].kind, "overwrite")
        self.assertEqual(
            by_path[".opencode/skills/demo/SKILL.md"].kind, "overwrite"
        )
        self.assertEqual(by_path["templates/planning/backlog.md"].kind, "create")

    def test_force_ignores_dangling_marker_and_overwrites(self):
        agents = self.target / "AGENTS.md"
        agents.write_text(
            "# Rules\n\n" + install.BEGIN_MARKER + "\norphan\n",
            encoding="utf-8",
        )

        install.install_pack(self.pack, self.target, force=True)

        self.assertEqual(
            agents.read_bytes(), (self.pack / "AGENTS.md").read_bytes()
        )

    def test_force_dry_run_reports_overwrites_and_writes_nothing(self):
        agents = self.target / "AGENTS.md"
        agents.write_text("# Mine\n", encoding="utf-8")
        template = self.target / "templates" / "TESTING.md"
        template.parent.mkdir(parents=True)
        template.write_text("# Old template\n", encoding="utf-8")
        before = {
            path.relative_to(self.target): path.read_bytes()
            for path in self.target.rglob("*")
            if path.is_file()
        }

        result = self.run_cli(
            "--target", str(self.target), "--force", "--dry-run"
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("overwrite: AGENTS.md", result.stdout)
        self.assertIn("overwrite: templates/TESTING.md", result.stdout)
        self.assertIn("Dry run summary:", result.stdout)
        self.assertIn("overwrite", result.stdout)
        after = {
            path.relative_to(self.target): path.read_bytes()
            for path in self.target.rglob("*")
            if path.is_file()
        }
        self.assertEqual(before, after)
        self.assertEqual(
            sorted(path.name for path in self.target.iterdir()),
            ["AGENTS.md", "templates"],
        )

    def test_force_cli_overwrites_and_reports_summary(self):
        agents = self.target / "AGENTS.md"
        agents.write_text("# Mine\n", encoding="utf-8")

        result = self.run_cli("--target", str(self.target), "--force")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Overwritten: 1", result.stdout)
        self.assertEqual(
            agents.read_bytes(), (REPO_ROOT / "AGENTS.md").read_bytes()
        )

    def test_force_missing_pack_source_fails_preflight_without_writes(self):
        template = self.target / "templates" / "TESTING.md"
        template.parent.mkdir(parents=True)
        template.write_text("# Keep\n", encoding="utf-8")
        (self.pack / "AGENTS.md").unlink()

        with self.assertRaises(install.InstallError) as context:
            install.install_pack(self.pack, self.target, force=True)

        self.assertIn("AGENTS.md", str(context.exception))
        self.assertEqual(template.read_text(encoding="utf-8"), "# Keep\n")
        self.assertFalse((self.target / "AGENTS.md").exists())


if __name__ == "__main__":
    unittest.main()
