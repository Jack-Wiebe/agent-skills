# Completed

Completed tasks are recorded here only after the user confirms completion.

## Standalone tasks

### Task: Portable multi-harness workflow pack

- **Classification:** feature
- **Completed:** 2026-12-25
- **Outcome:** Converted the Copilot-only starter pack into a portable, opencode-first workflow pack with documented support for opencode, GitHub Copilot CLI, and Claude Code. Added root `AGENTS.md` rules and hard limits, `GLOSSARY.md` vocabulary, `AGENT_SKILLS.md` index, eight skills under `skills/`, opencode-first `README.md`, root `opencode.json`, five `templates/**` files, MIT `LICENSE`, `scripts/validate_skills.py` with `tests/test_validate_skills.py`, `.github/workflows/validate.yml`, and `TESTING.md`.
- **Verification:** Automated checks passed — `python3 -m unittest discover -s tests -v` (14 tests OK) and `python3 scripts/validate_skills.py` (8 skills passed). User confirmed all 10 items of the manual smoke checklist in `TESTING.md` passed.
- **Follow-ups:** None queued.

### Task: Safe cross-platform pack installer

- **Classification:** feature
- **Completed:** 2026-12-26
- **Outcome:** Added `scripts/install.py` (Python 3 stdlib) with required existing `--target`, harness selection (`opencode`/`copilot`/`claude`), `--dry-run`, per-file skips, and sentinel doc merging (existing content first; `GLOSSARY.md` appends only `Workflow terms`) with preflight error handling. Added `tests/test_install.py` (21 tests), rewrote README install docs for Unix/Windows, updated `TESTING.md`, cleaned `templates/TESTING.md`, and added ubuntu/windows/macos CI matrix.
- **Verification:** `python3 -m unittest discover -s tests -v` (35 tests OK); `python3 scripts/validate_skills.py` (8 skills passed); `git diff --check` clean. User confirmed manual smoke tests successful; Windows manual smoke was not run locally (CI matrix configured to cover it).
- **Follow-ups:** Optional Windows manual smoke after CI runs.

### Task: Fix Windows CI test path normalization

- **Classification:** bug
- **Completed:** 2026-12-26
- **Outcome:** Resolved the temp root in `tests/test_install.py` `setUp` so relative-path assertions compare canonical paths on Windows (short `RUNNER~1` vs long `runneradmin` paths). Installer behavior unchanged.
- **Verification:** `python3 -m unittest discover -s tests -v` (35 tests OK); `python3 scripts/validate_skills.py` (8 skills passed); `git diff --check` clean. Pushed as `12e14b1`; CI run `52038982016` passed on ubuntu-latest, windows-latest, and macos-latest.
- **Follow-ups:** None queued.
