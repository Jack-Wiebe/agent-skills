import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import validate_skills  # noqa: E402


VALID_SKILL = """---
name: demo
description: Demo skill for validator tests. Use when testing the validator.
---

# Demo

Follow `AGENTS.md`.
"""


class ValidatorTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "skills" / "demo").mkdir(parents=True)
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            VALID_SKILL, encoding="utf-8"
        )
        (self.root / "AGENT_SKILLS.md").write_text(
            "# Skills\n\n| Skill | Use |\n|---|---|\n| `/demo` | Demo |\n",
            encoding="utf-8",
        )
        (self.root / "README.md").write_text(
            "# Pack\n\nUse `/demo` to test.\n", encoding="utf-8"
        )

    def tearDown(self):
        self._tmp.cleanup()

    def assert_invalid(self, expected_fragment):
        errors = validate_skills.validate_pack(self.root)
        self.assertTrue(
            any(expected_fragment in error for error in errors),
            f"Expected an error containing {expected_fragment!r}, got {errors!r}",
        )

    def test_valid_fixture_passes(self):
        self.assertEqual(validate_skills.validate_pack(self.root), [])

    def test_missing_skill_md_reports_error(self):
        (self.root / "skills" / "empty").mkdir()
        self.assert_invalid("missing SKILL.md")

    def test_missing_frontmatter_reports_error(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "# No frontmatter\n", encoding="utf-8"
        )
        self.assert_invalid("missing YAML frontmatter")

    def test_missing_name_reports_error(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\ndescription: Demo skill.\n---\n\n# Demo\n", encoding="utf-8"
        )
        self.assert_invalid("missing frontmatter field 'name'")

    def test_missing_description_reports_error(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\nname: demo\n---\n\n# Demo\n", encoding="utf-8"
        )
        self.assert_invalid("missing frontmatter field 'description'")

    def test_name_must_be_lowercase_kebab(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\nname: Demo_Skill\ndescription: Demo skill.\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        self.assert_invalid("lowercase kebab-case")

    def test_name_must_match_folder(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\nname: other\ndescription: Demo skill.\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        self.assert_invalid("does not match folder name")

    def test_description_longer_than_1024_characters(self):
        long_description = "x" * 1025
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            f"---\nname: demo\ndescription: {long_description}\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        self.assert_invalid("description exceeds 1024 characters")

    def test_duplicate_skill_names_reported(self):
        other = self.root / "skills" / "other"
        other.mkdir()
        (other / "SKILL.md").write_text(
            "---\nname: demo\ndescription: Another demo skill.\n---\n\n# Other\n",
            encoding="utf-8",
        )
        errors = validate_skills.validate_pack(self.root)
        self.assertTrue(
            any("duplicate skill name" in error.lower() for error in errors),
            f"Expected a duplicate skill name error, got {errors!r}",
        )

    def test_missing_internal_link_target_reports_error(self):
        with (self.root / "README.md").open("a", encoding="utf-8") as readme:
            readme.write("\nSee [missing](missing.md).\n")
        self.assert_invalid("unresolved internal link")

    def test_valid_internal_link_and_ignored_targets_pass(self):
        (self.root / "GUIDE.md").write_text("# Guide\n", encoding="utf-8")
        (self.root / "README.md").write_text(
            "# Pack\n\nUse `/demo`.\n\n"
            "[guide](GUIDE.md#section) [external](https://example.com) [anchor](#top)\n\n"
            "```markdown\n[broken-in-code](does-not-exist.md)\n```\n",
            encoding="utf-8",
        )
        self.assertEqual(validate_skills.validate_pack(self.root), [])

    def test_skill_must_be_listed_in_agent_skills(self):
        (self.root / "AGENT_SKILLS.md").write_text(
            "# Skills\n\nNo entries yet.\n", encoding="utf-8"
        )
        self.assert_invalid("not listed in AGENT_SKILLS.md")

    def test_skill_must_be_listed_in_readme(self):
        (self.root / "README.md").write_text(
            "# Pack\n\nNo entries yet.\n", encoding="utf-8"
        )
        self.assert_invalid("not listed in README.md")

    def test_disable_model_invocation_true_passes(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\nname: demo\ndescription: Demo skill.\n"
            "disable-model-invocation: true\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        self.assertEqual(validate_skills.validate_pack(self.root), [])

    def test_disable_model_invocation_false_passes(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\nname: demo\ndescription: Demo skill.\n"
            "disable-model-invocation: false\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        self.assertEqual(validate_skills.validate_pack(self.root), [])

    def test_invalid_disable_model_invocation_reports_error(self):
        (self.root / "skills" / "demo" / "SKILL.md").write_text(
            "---\nname: demo\ndescription: Demo skill.\n"
            "disable-model-invocation: sometimes\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        self.assert_invalid(
            "frontmatter field 'disable-model-invocation' must be true or false"
        )

    def test_real_repository_passes(self):
        self.assertEqual(validate_skills.validate_pack(REPO_ROOT), [])


if __name__ == "__main__":
    unittest.main()
