# In progress

Exactly one active Task belongs here. Definitions for Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, and session todos live in `../GLOSSARY.md`.

## Task: Colored blockquote banner for suggested commit messages

- **Classification:** feature
- **Phase:** None (standalone task)
- **Status:** Implemented; awaiting user manual smoke tests and confirmation
- **Approved plan:** Strengthen suggested commit-message presentation to a rule-bounded blockquote banner: opening `---`, blockquote heading `> ## 📋 Suggested commit message`, nested fenced `text` block inside the same blockquote (every commit-message line prefixed with `>`), closing `---`. The blockquote contains only the heading and nested fence; the fence contains only the commit message; no separate Copy line. Commit message still has no double quote (`"`) characters (single quotes/backticks only). Update `AGENTS.md` handoff and `/pre-commit-review` bullets, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` smoke row 16. No scripts/templates/CI/other skills/README/GLOSSARY/AGENT_SKILLS/opencode.json changes; historical completed entries unchanged.
- **Acceptance criteria:** (1) `AGENTS.md` handoff bullet requires exact banner format with horizontal-rule boundaries, blockquote heading/emoji, nested blockquoted fenced `text` block only commit message, no separate Copy line, no double quotes; (2) `AGENTS.md` `/pre-commit-review` bullet references same format/quoting rule; (3) `skills/pre-commit-review/SKILL.md` spells out same format/rule including no-findings case; (4) `TESTING.md` row 16 verifies rendered banner/boundaries/nested fence/clean copy/no double quotes on dirty and clean worktrees; (5) no unrelated code/template/CI/skill/doc changes; (6) 43 tests and validator pass (10 skills), `git diff --check` clean, handoff includes test results, smoke checklist, and a suggested commit message demonstrating the new format; no agent Git mutations.
- **Approved test approach:** Docs/instruction-only: existing validator + 43-test suite + `git diff --check` (no contrived prose assertions). Manual smoke `/pre-commit-review` on dirty and clean worktrees verifying blockquote banner/emoji heading, `---` boundaries, nested fenced `text` block with blockquoted message only, clean copy from rendered view, no double quotes; normal workflow handoff uses same format; optional GitHub renderer check. Risk note: theme colors vary; raw Markdown copy includes `>` prefixes so smoke checks rendered copy; nested fence parsing verified manually.
- **Likely files/seams:** `AGENTS.md` handoff + `/pre-commit-review` bullets, `skills/pre-commit-review/SKILL.md`, `TESTING.md` row 16, trackers.
- **Risks:** renderer differences/theme colors; copy from raw vs rendered Markdown; nested fence parsing; no automated visual assertion.
- **Slices:**
  - [x] Slice 1: Update commit-message banner rules and smoke checks
    - **Done when:** `AGENTS.md`, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` match target format; validator/43 tests pass; `git diff --check` clean; smoke checklist supplied.
    - **Depends on:** nothing
    - **Status:** done
- **Latest checkpoint:**
  - Done: updated `AGENTS.md` handoff and `/pre-commit-review` bullets, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` row 16 to require the rule-bounded blockquote banner with `> ## 📋 Suggested commit message`, nested blockquoted fenced `text` block containing only the commit message, opening/closing `---`, no separate Copy line, and no double quotes.
  - Current state: implemented; read-only worktree review done; awaiting user manual smoke tests and confirmation.
  - Checks/tests run: `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (Validation passed: 10 skills); `git diff --check` clean; no code/validator/installer/templates/CI/other skills/README/GLOSSARY/AGENT_SKILLS/opencode.json changes. No Git mutations or database migrations were run.
  - Next action: user runs `/pre-commit-review` smoke checks on dirty and clean worktrees and confirms completion.
  - Open decisions: none.
