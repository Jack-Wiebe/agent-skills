# In progress

Exactly one active Task belongs here. Definitions for Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, and session todos live in `../GLOSSARY.md`.

## Task: Add --force overwrite flag to installer

- **Classification:** feature
- **Phase:** None (standalone task)
- **Status:** Implemented; awaiting user manual smoke tests and confirmation
- **Approved plan:** Add `--force` to `scripts/install.py`. Without `--force`, behavior is unchanged (docs merge via sentinel block, existing templates/skills skip, dangling markers/missing sources fail preflight). With `--force`, overwrite every existing destination in the install surface (`AGENTS.md`, `AGENT_SKILLS.md`, `GLOSSARY.md`, `templates/**`, skills for chosen harness) with exact pack source bytes, removing prior sentinel blocks/custom edits; create missing files normally; ignore existing/dangling/malformed markers in docs; unrelated files, `planning/`, and `opencode.json` stay untouched; missing pack sources/invalid targets still fail preflight. No backups. `--dry-run --force` prints `overwrite:` for existing files and `create:` for missing, writes nothing, exits 0. Summary reports overwritten counts (`Created: X, Merged: 0, Overwritten: Y, Skipped: Z`). Update README and TESTING docs.
- **Acceptance criteria:** (1) CLI accepts `--force` default off; (2) no-force behavior unchanged; (3) force overwrites all existing docs/templates/skills with pack bytes, removing sentinel/custom content, creates missing files, bypasses marker errors, leaves unrelated files/`planning/`/`opencode.json` untouched, still fails preflight on missing sources/invalid target; (4) dry-run force prints `overwrite:`/`create:`, no writes, exit 0; normal force summary includes overwritten count; (5) no `.bak` backups; (6) tests cover force docs/templates/skills, marker/dangling bypass, dry-run no writes, missing-source preflight, no-force regression; (7) README --force destructive warning and TESTING automated/manual force cases updated; (8) 35+ tests and validator pass, `git diff --check` clean, handoff includes test results, smoke checklist, Conventional Commits message; no agent Git mutations.
- **Approved test approach:** Red-green TDD additions to `tests/test_install.py` using fixture pack/temp target helpers: force overwrites docs/template/skill bytes; sentinel/custom content gone; dangling BEGIN overwritten; `--dry-run --force` reports overwrite/create and leaves target byte-identical; force with missing pack source errors preflight with no writes; no-force merge/skip tests unchanged; summary overwritten count. Full unittest suite + validator checks; manual smoke checklist; CI OS matrix revalidates.
- **Likely files/seams:** `scripts/install.py` (argparse, `plan_install`, `apply_actions`, `report`), `tests/test_install.py`, `README.md`, `TESTING.md`, trackers. Unchanged: `templates/**`, `AGENTS.md`, skills, `opencode.json`, CI workflow.
- **Risks:** destructive by design mitigated by explicit flag, README warning, dry-run previews; whole-doc overwrite removes target edits (documented); summary format change must keep `Created:` substring and update tests as needed.
- **Slices:**
  - [x] Slice 1: Installer --force support and tests
    - **Done when:** red-green tests for all force cases and no-force regression pass; full suite and validator pass.
    - **Depends on:** nothing
    - **Status:** done
  - [x] Slice 2: Docs and manual checklist
    - **Done when:** README documents `--force` destructive semantics; TESTING automated/manual checklist includes force cases; validator/tests pass; manual smoke checklist supplied.
    - **Depends on:** Slice 1
    - **Status:** done
- **Latest checkpoint:**
  - Done: `scripts/install.py` accepts `--force`; overwrites existing docs/templates/skills with pack bytes, bypasses doc marker errors under force, reports `overwrite:` in dry-run and `Overwritten:` in summary, still fails preflight on missing sources/invalid targets; 5 new force tests added (40 total); README and TESTING updated.
  - Current state: implemented; read-only worktree review done; awaiting user manual smoke tests and confirmation.
  - Checks/tests run: `python3 -m unittest discover -s tests -v` (40 tests OK); `python3 scripts/validate_skills.py` (8 skills passed); `git diff --check` clean; throwaway smoke in `/tmp/opencode` verified dry-run preview left files unchanged, `--force` overwrote docs/templates with pack bytes, removed prior markers, summary `Created: 14, Merged: 0, Overwritten: 2, Skipped: 0`, unrelated notes untouched; temp target removed. No Git mutations or database migrations were run.
  - Next action: user runs manual smoke checklist rows in `TESTING.md` (especially force rows 7–8) and confirms completion.
  - Open decisions: none.
