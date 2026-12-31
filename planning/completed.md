# Completed

Completed tasks are recorded here only after the user confirms completion.

## Standalone tasks

### Task: Add re-pitch in Simplified Technical English to Dig deeper

- **Classification:** feature
- **Completed:** 2026-12-31
- **Outcome:** Updated the `AGENTS.md` Interview method "Dig deeper (pros/cons)" bullet to require one shared context paragraph for the round (a short re-pitch of every presented question using the terms from `GLOSSARY.md`) written in ASD-STE100 Simplified Technical English, with an explicit only-re-pitch STE boundary, before the visible pros/cons and identical picker re-display. Updated `TESTING.md` smoke row 13 to verify the shared re-pitch, STE boundary, and glossary terms.
- **Verification:** `py -3 scripts/validate_skills.py` (11 skills passed); `PYTHONUTF8=1 py -3 -m unittest discover -s tests` (43 tests OK); `git diff --check` clean; docs-only integration/E2E exemption; Review Round 1 ready with no blocking findings; Testing stage skipped at user request; user confirmed completion. Manual smoke checklist remains unchecked. No configured lint/type/security/dependency tools.
- **Follow-ups:** Pre-existing Windows cp1252 failure in `test_install.py` (`test_dry_run_merge_preview_does_not_modify`) without `PYTHONUTF8=1` remains; manual smoke row 13 and task checklist items remain for the user.

### Task: Fresh-project onboarding guidance and top-level workflow diagram

- **Classification:** feature
- **Completed:** 2026-12-29
- **Outcome:** Documented fresh-project onboarding in `README.md` (Git prerequisite, dry-run/install, copying `templates/TESTING.md` and `templates/planning/*.md`, optional ADR template, restart/reload, skip/`--force` update caveat) and added missing-`TESTING.md`/planning fallbacks that require asking before template initialization to `AGENTS.md` and `skills/testing/SKILL.md`. Added a `Workflow at a glance` Mermaid overview near the top of `README.md` with Plan/Implement/Verify/Commit cards, Specs/Diff/Approval artifacts, early handoff, and failure loop, cross-referenced with the preserved detailed lifecycle diagram. Updated `TESTING.md` smoke rows 32–33 and cleanup row 34.
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (11 skills passed); `git diff --check` clean; installer dry-run → 20 creates, 0 writes; docs/instruction-only integration/E2E exemption recorded; Review Round 1 ready with no findings; user confirmed completion. No configured lint/type/security/dependency tools present; Mermaid rendering remains manual.
- **Follow-ups:** None queued.

### Task: Harden cross-session stage handoffs

- **Classification:** feature
- **Completed:** 2026-12-29
- **Outcome:** Hardened the single handoff for fresh-session stage resume and added task-specific Manual smoke checklists. Added cold-start resume, cross-session approval, worktree baseline/drift, reading order, Checkpoint in-flight fields, standalone Decisions record, self-contained stage handoffs, and fixed-base Review diff across `AGENTS.md`, `GLOSSARY.md`, `README.md`, handoff template, stage skills, and testing guidance. Added `## Manual smoke checklist` authored by Dev, verified by Testing, finalized/stored/printed by Review in chat, with smoke rows 23–33 and updated target guidance. Setup completed the previous Task and promoted this one before folding in the smoke-checklist Plan addendum; Review Round 1 and Round 2 recorded ready.
- **Verification:** `python3 scripts/validate_skills.py` (11 skills passed); `python3 -m unittest discover -s tests -v` (43 tests OK); `git diff --check` clean; required-field and stale-wording checks clean; installer dry-run → 20 creates, no writes; docs/template/instruction-only no-integration/E2E exemption recorded and Testing rerun passed; user confirmed all manual smoke checklist items passed and completion. No configured lint/type/security/dependency tools present.
- **Follow-ups:** None queued; two non-blocking Review consistency notes remain (`TESTING.md` row 29 template assertion wording; `AGENTS.md` missing-checklist blocking wording).

### Task: Staged handoffs and Plan/Build gates

- **Classification:** feature
- **Completed:** 2026-12-29
- **Outcome:** Replaced automatic lifecycle progression with four user-gated stages (Discover, Dev, Testing, Review), Plan/Build mode gates, and one active handoff at `planning/handoff.md` with a control block and stage-owned areas. Updated `GLOSSARY.md`, `AGENTS.md`, affected skills, planning templates, `README.md` Mermaid overview, `AGENT_SKILLS.md`, and testing guidance; discovery persists only an approved direction in the backlog, and Review verifies the handoff chain and reruns static analysis without source/Git edits.
- **Verification:** `python3 scripts/validate_skills.py` (11 skills passed); `python3 -m unittest discover -s tests -v` (43 tests OK); `git diff --check` clean; stale-wording and installer dry-run checks passed; user confirmed manual smoke and completion. No configured lint/type/security/dependency tools present; Mermaid rendering remains manual.
- **Follow-ups:** None queued; cross-session handoff hardening is the next active Task.

### Task: Required testing stage and commit-review rename

- **Classification:** feature
- **Completed:** 2026-12-29
- **Outcome:** Refocused `/testing` as the post-change stage before review, renamed `/pre-commit-review` to `/commit-review`, and aligned AGENTS, indexes, templates, and affected skills around required testing evidence, static-analysis evidence, and commit-review handoff. This task was superseded in part by the later staged-handoff workflow, which changes the lifecycle while retaining the `/testing` and `/commit-review` names.
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (11 skills); `git diff --check` clean; user confirmed manual smoke and completion.
- **Follow-ups:** None queued.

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

### Task: Add --force overwrite flag to installer

- **Classification:** feature
- **Completed:** 2026-12-27
- **Outcome:** Added `--force` to `scripts/install.py` to overwrite existing docs, templates, and skill files with pack sources (whole-file replacement, no backups), bypassing doc marker errors under force while keeping default merge/skip behavior unchanged. Dry-run reports `overwrite:` actions and summaries include `Overwritten:` counts. Added 5 tests, updated README and TESTING docs.
- **Verification:** `python3 -m unittest discover -s tests -v` (40 tests OK); `python3 scripts/validate_skills.py` (8 skills passed); `git diff --check` clean; throwaway smoke verified dry-run no-writes, overwrite byte parity, marker removal, unrelated file untouched. Pushed as `bd67c19`; CI run `52040617975` passed.
- **Follow-ups:** None queued.

### Task: Fix Dig deeper analysis hidden in reasoning

- **Classification:** bug
- **Completed:** 2026-12-27
- **Outcome:** Strengthened the question-tool rules in `AGENTS.md` so selecting `"Dig deeper (pros/cons)"` requires visible Markdown pros/cons covering every presented option before re-displaying the identical question picker (same questions/options/order/labels including Dig deeper), never only hidden reasoning, with separate messages if the harness requires. Updated `TESTING.md` smoke row 11 to verify this and repeat 2–3 times.
- **Verification:** `python3 -m unittest discover -s tests -v` (40 tests OK); `python3 scripts/validate_skills.py` (8 skills passed); `git diff --check` clean. User confirmed the Dig deeper fix looked good. No code/skills/templates/installer changes.
- **Follow-ups:** None queued.

### Task: Commit-message presentation and single-quote rule

- **Classification:** feature
- **Completed:** 2026-12-27
- **Outcome:** Required suggested commit messages to appear under the `### Suggested commit message` heading in a standalone fenced `text` code block with no double quote characters (single quotes or backticks instead). Updated `AGENTS.md` handoff and `/pre-commit-review` rules, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` row 14 for dirty and clean worktrees.
- **Verification:** `python3 -m unittest discover -s tests -v` (40 tests OK); `python3 scripts/validate_skills.py` (8 skills passed); `git diff --check` clean; pre-commit review reported no findings; user confirmed manual smoke tests passed. No scripts/templates/installer/CI changes.
- **Follow-ups:** None queued.

### Task: Manual-only audit-decisions skill

- **Classification:** feature
- **Completed:** 2026-12-27
- **Outcome:** Added `skills/audit-decisions/SKILL.md` (`disable-model-invocation: true` only) for read-only post-feature/discovery decision audits: gathers conversation plus read-only tracker/ADR/glossary/diff context, audits important decisions, assigns 0–100% confidence with explicit unsure judgment, reports only uncertain decisions with decision/confidence/why unsure/alternatives/revisit step, and includes a copyable `## Decision audit handoff` section. Read-only by default; may offer an explicit-approval handoff file save. Updated `AGENT_SKILLS.md`, `README.md` (ten skills/manual-only notes/counts), `TESTING.md` (counts and smoke rows), and `tests/test_install.py` expected skill count to 10; parked `setup-help` in `planning/backlog.md` with checkpoint.
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (10 skills passed); `git diff --check` clean; user confirmed manual smoke test passed. No installer/validator logic, templates, CI, other skills, `AGENTS.md`, or `opencode.json` changes.
- **Follow-ups:** `setup-help` remains parked in backlog awaiting its manual smoke validation.

### Task: Refactor workflow skill

- **Classification:** feature
- **Completed:** 2026-12-28
- **Outcome:** Added model-routable `skills/refactor/SKILL.md` for large, high-blast-radius, strictly behavior-preserving refactors: reclassifies behavior changes to `/feature` and small/local work to `/chore`; requires impact/dependency map, unchanged-behavior invariants, baseline characterization tests, ordered verified slices/checkpoints, extra-careful review, and static-analysis/test/smoke handoff evidence, with rollback/recovery notes only for high-risk or irreversible slices. Updated chore/workflow boundaries and routing, AGENTS classifications, AGENT_SKILLS/README/TESTING counts and smoke rows (11 skills: 9 model-invocable + 2 manual-only), and installer expected skill count. Resolved audit-decisions refinements (boundary criteria, full safeguards, model-routable routing retained, conditional rollback notes).
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (11 skills passed); `git diff --check` clean; user confirmed refactor task/smoke complete. No scripts/templates/CI/GLOSSARY/opencode.json changes.
- **Follow-ups:** None queued.

### Task: Manual-only setup-help skill

- **Classification:** feature
- **Completed:** 2026-12-28
- **Outcome:** Added `skills/setup-help/SKILL.md` (`disable-model-invocation: true` only) with one-step-at-a-time Current step/`----`/Still remaining format (max 8 headline items), canonical checklist audit, and read-only guide-only boundary. Extended `scripts/validate_skills.py` to validate optional `disable-model-invocation` as `true`/`false`, added validator unit tests, and wired indexes/docs/counts/smoke rows and installer expected skill count.
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (11 skills passed); `git diff --check` clean at handoff; user confirmed manual smoke checks passed (explicit invocation, format/progression, manual-only non-invocation, read-only behavior).
- **Follow-ups:** None queued.

### Task: Colored blockquote banner for suggested commit messages

- **Classification:** feature
- **Completed:** 2026-12-28
- **Outcome:** Required suggested commit messages between opening/closing `---` rules as a `> ## 📋 Suggested commit message` blockquote banner with a nested blockquoted fenced `text` block containing only the commit message and no double quote characters. Updated `AGENTS.md` handoff and `/pre-commit-review` rules, `skills/pre-commit-review/SKILL.md`, and `TESTING.md` smoke rows.
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (11 skills passed); `git diff --check` clean at handoff; user confirmed manual smoke checks passed (banner/boundaries/nested fence/clean copy/no double quotes on dirty and clean worktrees).
- **Follow-ups:** None queued.

### Task: Static-analysis rules for reviews

- **Classification:** feature
- **Completed:** 2026-12-28
- **Outcome:** Added discovery-first + core-category static-analysis rules to `skills/pre-commit-review/SKILL.md` and `skills/pr-review/SKILL.md`: inspect configured formatting/lint, type-checking, static-analysis, security/secrets, and dependency/vulnerability tools plus core categories using existing evidence read-only; statuses (`passed`/`failed`/`not configured`/`not run`/`unverified`); configured failures block, configured missing evidence is a gap/unverified per plan, unconfigured categories are recommendations; require a compact evidence summary with no raw logs. Aligned `AGENTS.md` handoff guidance, `templates/TESTING.md`, and `TESTING.md` smoke rows.
- **Verification:** `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (11 skills passed); `git diff --check` clean at handoff; user confirmed manual smoke checks passed. CI run `52194457803`: ubuntu-latest and windows-latest passed; macos-latest job was cancelled due to runner availability and explicitly waived by the user.
- **Follow-ups:** macOS CI job hangs/cancellations are a known runner annoyance; user does not require macOS verification.
