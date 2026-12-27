# Backlog

All known unfinished work lives here: phases, tasks, slices, ideas, and follow-ups that are not currently active or completed.

## Phases

_None queued yet._

## Standalone tasks and ideas

### Task: Manual-only setup-help skill (parked)

- **Classification:** feature
- **Phase:** None (standalone task)
- **Status:** Parked; implemented; awaiting user manual smoke tests and confirmation
- **Approved plan:** Add a standalone manual-only `setup-help` skill based on davidondrej's one-step-at-a-time format, plus manual-only frontmatter validation. `skills/setup-help/SKILL.md` has `name: setup-help`, trigger-rich description, and `disable-model-invocation: true` only (Codex dropped: no sidecar or `allow_implicit_invocation` key). Behavior: explicit user invocation only; guide with read-only inspection only and never execute state-changing commands/deployments/DB/Git/external changes itself; user performs every step; respect hard limits/secrets; build canonical checklist before first step; every response has one Current step (1–4 concise lines with needed values), `----`, numbered Still remaining (max 8 headline-only items, all items tracked internally, later items grouped if >8, audit before every reply, advance steps, completion message at end). Validator validates optional `disable-model-invocation` as `true`/`false` (case-insensitive), tests added; update skill counts/indexes/docs/smoke checklist; no `/workflow` routing changes.
- **Acceptance criteria:** (1) `skills/setup-help/SKILL.md` exists with valid frontmatter, `disable-model-invocation: true`, no Codex sidecar/allow_implicit_invocation; (2) skill body follows required format and guide-only/read-only safety rules; (3) validator validates optional `disable-model-invocation` true/false with clear error, tests cover valid true/false and invalid value; (4) `tests/test_install.py` expected skill count updated to 9 and covers setup-help; (5) `AGENT_SKILLS.md` lists `/setup-help` marked manual-only with convention noted; README lists nine skills and updates counts/install wording; TESTING updates counts and adds setup-help smoke rows (explicit invocation, format/progression, manual-only non-invocation, read-only/no side effects, validator check); (6) no changes to installer logic/templates/CI/other skills/AGENTS.md/opencode.json; (7) all tests and validator pass (9 skills), `git diff --check` clean, handoff includes results, smoke checklist, commit message in required format; no agent Git mutations.
- **Approved test approach:** Red-green TDD for validator tests (`tests/test_validate_skills.py`) and installer skill-count/SKILL.md expectations (`tests/test_install.py`). Deterministic checks: full unittest suite, validator, `git diff --check`. Manual smoke: opencode explicit `@setup-help` formatting/progression/max-8/checklist audit/completion; ordinary setup prompt does not auto-invoke; read-only/no executed mutations; Copilot CLI/Claude Code list/explicit behavior as available; repo unchanged.
- **Likely files/seams:** new `skills/setup-help/SKILL.md`; modified `scripts/validate_skills.py`, `tests/test_validate_skills.py`, `tests/test_install.py`, `AGENT_SKILLS.md`, `README.md`, `TESTING.md`, trackers.
- **Risks:** harness manual-only behavior varies by version (manual smoke required); prompt-format compliance is model judgment not automatable; guide-only boundary must be consistent; doc count drift; parser remains simple scalar YAML.
- **Slices:**
  - [x] Slice 1: Validate manual-only frontmatter
    - **Done when:** red-green validator tests for `disable-model-invocation` true/false/invalid pass; existing tests/validator pass.
    - **Depends on:** nothing
    - **Status:** done
  - [x] Slice 2: setup-help skill, wiring, and smoke docs
    - **Done when:** skill added with manual-only metadata/format/guide-only rules; installer test count updated to 9; AGENT_SKILLS/README/TESTING updated; validator/tests pass; `git diff --check` clean; smoke checklist supplied.
    - **Depends on:** Slice 1
    - **Status:** done
- **Latest checkpoint:**
  - Done: `scripts/validate_skills.py` validates optional `disable-model-invocation` as true/false (case-insensitive) with 3 new unit tests; added `skills/setup-help/SKILL.md` with `disable-model-invocation: true`, one-step-at-a-time format, canonical checklist/audit rules, max-8 remaining list, and guide-only/read-only boundary; updated `tests/test_install.py` expected skill count to 9; wired `AGENT_SKILLS.md` (manual-only row/note), `README.md` (nine skills/manual-only notes/counts), and `TESTING.md` (validator coverage, smoke rows for setup-help and manual-only behavior).
  - Current state: parked while user runs manual smoke tests in another session; implementation committed as `dea9b6e`.
  - Checks/tests run: `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (Validation passed: 9 skills); `git diff --check` clean at handoff.
  - Next action: resume when user reports setup-help/manual-only smoke results; then update this task and record completion after confirmation.
  - Open decisions: none.

### Task: Colored blockquote banner for suggested commit messages (parked)

- **Classification:** feature
- **Phase:** None (standalone task)
- **Status:** Parked; implemented; awaiting user manual smoke tests and confirmation
- **Approved plan:** Strengthen suggested commit-message presentation to a rule-bounded blockquote banner: opening `---`, blockquote heading `> ## 📋 Suggested commit message`, nested fenced `text` block inside the same blockquote (every commit-message line prefixed with `>`), closing `---`. The blockquote contains only the heading and nested fence; the fence contains only the commit message; no separate Copy line. Commit message still has no double quote (`"`) characters (single quotes/backticks only). Update `AGENTS.md` handoff and `/pre-commit-review` bullets, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` smoke row 16. No scripts/templates/CI/other skills/README/GLOSSARY/AGENT_SKILLS/opencode.json changes; historical completed entries unchanged.
- **Acceptance criteria:** (1) `AGENTS.md` handoff bullet requires exact banner format with horizontal-rule boundaries, blockquote heading/emoji, nested blockquoted fenced `text` block only commit message, no separate Copy line, no double quotes; (2) `AGENTS.md` `/pre-commit-review` bullet references same format/quoting rule; (3) `skills/pre-commit-review/SKILL.md` spells out same format/rule including no-findings case; (4) `TESTING.md` smoke row verifies rendered banner/boundaries/nested fence/clean copy/no double quotes on dirty and clean worktrees; (5) no unrelated code/template/CI/skill/doc changes; (6) 43 tests and validator pass (10 skills), `git diff --check` clean, handoff includes test results, smoke checklist, and a suggested commit message demonstrating the new format; no agent Git mutations.
- **Approved test approach:** Docs/instruction-only: existing validator + 43-test suite + `git diff --check` (no contrived prose assertions). Manual smoke `/pre-commit-review` on dirty and clean worktrees verifying blockquote banner/emoji heading, `---` boundaries, nested fenced `text` block with blockquoted message only, clean copy from rendered view, no double quotes; normal workflow handoff uses same format; optional GitHub renderer check. Risk note: theme colors vary; raw Markdown copy includes `>` prefixes so smoke checks rendered copy; nested fence parsing verified manually.
- **Likely files/seams:** `AGENTS.md` handoff + `/pre-commit-review` bullets, `skills/pre-commit-review/SKILL.md`, `TESTING.md` smoke row, trackers.
- **Risks:** renderer differences/theme colors; copy from raw vs rendered Markdown; nested fence parsing; no automated visual assertion.
- **Slices:**
  - [x] Slice 1: Update commit-message banner rules and smoke checks
    - **Done when:** `AGENTS.md`, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` match target format; validator/43 tests pass; `git diff --check` clean; smoke checklist supplied.
    - **Depends on:** nothing
    - **Status:** done
- **Latest checkpoint:**
  - Done: updated `AGENTS.md` handoff and `/pre-commit-review` bullets, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` to require the rule-bounded blockquote banner with `> ## 📋 Suggested commit message`, nested blockquoted fenced `text` block containing only the commit message, opening/closing `---`, no separate Copy line, and no double quotes.
  - Current state: parked while user runs manual smoke tests; implementation committed as `1abfc3d`.
  - Checks/tests run: `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (Validation passed: 10 skills); `git diff --check` clean at handoff.
  - Next action: resume when user reports banner smoke results; then update this task and record completion after confirmation.
  - Open decisions: none.
