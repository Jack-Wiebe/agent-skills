# In progress

Exactly one active Task belongs here. Definitions for Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, and session todos live in `../GLOSSARY.md`.

## Task: Fix Windows CI test path normalization

- **Classification:** bug
- **Phase:** None (standalone task)
- **Status:** Implemented; awaiting user push/CI confirmation and confirmation
- **Approved plan:** On Windows, `install.install_pack()` resolves `--target`, producing `action.path` with the long `runneradmin` path while `tests/test_install.py` compares against the unresolved `RUNNER~1` short temp path, causing two `ValueError: ... is not in the subpath` errors. Resolve the test temp root once in `setUp` (`self.tmp = Path(self._tmp.name).resolve()`) so all derived pack/target/action paths share the same canonical prefix. No production installer or docs changes.
- **Acceptance criteria:** (1) test temp/target paths resolved consistently so `action.path.relative_to(self.target)` works on Windows; (2) `scripts/install.py` untouched; (3) all 35 existing tests pass locally and validator passes, `git diff --check` clean; (4) `windows-latest` CI job passes after push (user-verified).
- **Approved test approach:** Existing 35 tests are the regression coverage; run `python3 -m unittest discover -s tests -v` and `python3 scripts/validate_skills.py` locally; confirm Windows CI after user push. No `/diagnosing-bugs` helper needed.
- **Likely files/seams:** `tests/test_install.py` `setUp` temp-root resolution; tracker files.
- **Risks:** Minimal; `TemporaryDirectory.cleanup()` uses its own path; resolving temp paths is safe on Unix and Windows; macOS CI result should be checked after push.
- **Slices:**
  - [x] Slice 1: Normalize test temp root paths
    - **Done when:** `tests/test_install.py` resolves its temp root once, all 35 tests and validator pass locally, `git diff --check` clean, and no installer changes.
    - **Depends on:** nothing
    - **Status:** done
- **Latest checkpoint:**
  - Done: `tests/test_install.py` `setUp` now resolves the temp root (`Path(self._tmp.name).resolve()`), aligning `self.target` with the installer's resolved action paths.
  - Current state: implemented; local review complete; waiting for user commit/push and Windows CI confirmation.
  - Checks/tests run: `python3 -m unittest discover -s tests -v` (35 tests OK); `python3 scripts/validate_skills.py` (Validation passed: 8 skills); `git diff --check` clean. No Git mutations or database migrations were run.
  - Next action: user commits and pushes; confirm `windows-latest` (and `macos-latest`) CI jobs pass, then confirm completion.
  - Open decisions: none.
