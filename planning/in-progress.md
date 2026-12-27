# In progress

Exactly one active Task belongs here. Definitions for Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, and session todos live in `../GLOSSARY.md`.

## Task: Static-analysis rules for reviews

- **Classification:** feature
- **Phase:** None (standalone task)
- **Status:** Implemented; awaiting user manual smoke tests and confirmation
- **Approved plan:** Add discovery-first + core-category static-analysis rules to `/pre-commit-review` and `/pr-review`: discover configured formatting/lint, type-checking, static-analysis, security/secret-scanning, and dependency/vulnerability tools/commands from configs/manifests/CI; review core categories (formatting/lint, type checking, security/secrets, dependency/vulnerability). Reviewer inspects configs and existing evidence only (CI, handoff, logs); never executes static-analysis tools or mutates files. Failing configured checks/confirmed issues block; configured checks lacking evidence are `not run`/`unverified` gaps (blocking when required by approved plan/TESTING, otherwise unverified note); unconfigured core categories are recommendations only. Require a compact static-analysis evidence summary: short section with compact line(s) showing status (`passed`/`failed`/`not configured`/`not run`/`unverified`) and command/config reference only, no raw logs; detailed issues in normal findings list. Align `AGENTS.md` build/handoff guidance, `templates/TESTING.md` generic guidance, and `TESTING.md` smoke/coverage rows (both review skills, configured/unconfigured/missing-evidence cases, no tool execution/read-only, compact output). No code/scripts/tests/CI/other skills/README/AGENT_SKILLS/GLOSSARY/opencode.json changes; historical completed entries unchanged.
- **Acceptance criteria:** (1) `skills/pre-commit-review/SKILL.md` defines discovery-first/core categories, read-only evidence-only execution model, statuses/blocking rules, and compact evidence summary requirement; (2) `skills/pr-review/SKILL.md` applies same static-analysis evidence expectations when assessing PR readiness; (3) `AGENTS.md` build/handoff guidance covers supply of configured static-analysis results/statuses, missing configured tools/gaps, and read-only review/no tool execution; (4) `templates/TESTING.md` adds generic static-analysis expectations/command placeholders; (5) `TESTING.md` adds/updates smoke rows covering static-analysis behaviors for both reviews; skill counts stay 10; (6) no unrelated changes; (7) 43 tests and validator pass, `git diff --check` clean, handoff includes results, smoke checklist, and suggested commit message in colored blockquote banner format; no agent Git mutations.
- **Approved test approach:** Docs/instruction-only: validator + 43-test suite + `git diff --check`; no contrived prose assertions. Manual opencode smoke: repo without configured static tools shows compact summary with core categories `not configured` + recommendations, no tools executed/files mutated; repo with configured lint/typecheck shows statuses (`passed`/`failed`/`not run`/`unverified`) and command/config refs only (no raw logs), failing configured check blocks, configured missing evidence is gap/unverified per plan; `/pr-review` applies same evidence expectations with existing missing-criteria behavior; output remains compact; templates/TESTING.md guidance checked.
- **Likely files/seams:** `skills/pre-commit-review/SKILL.md`, `skills/pr-review/SKILL.md`, `AGENTS.md`, `templates/TESTING.md`, `TESTING.md`, trackers.
- **Risks:** output/context length (compact summary bounded, no logs); no tool execution means evidence may be missing/stale and must be marked not run/unverified; tool discovery variability across repos; model compliance/format drift verified manually; doc consistency across five files.
- **Slices:**
  - [x] Slice 1: Update pre-commit-review and pr-review skill rules
    - **Done when:** both skills describe discovery-first/core categories, evidence-only read-only execution, blocking/gap rules, and compact evidence summary with no raw logs.
    - **Depends on:** nothing
    - **Status:** done
  - [x] Slice 2: Align handoff/template/testing docs and verify
    - **Done when:** `AGENTS.md`, `templates/TESTING.md`, and `TESTING.md` consistent; validator/tests pass; `git diff --check` clean; smoke checklist supplied.
    - **Depends on:** Slice 1
    - **Status:** done
- **Latest checkpoint:**
  - Done: updated `skills/pre-commit-review/SKILL.md` with discovery-first/core-category static-analysis rules, evidence-only read-only execution, blocking/gap statuses, and compact evidence summary (no raw logs); aligned `skills/pr-review/SKILL.md` evidence expectations; updated `AGENTS.md` build/handoff static-analysis guidance, `templates/TESTING.md` generic static-analysis bullets/command placeholders, and `TESTING.md` coverage note + static-analysis smoke row; parked colored-banner task in `planning/backlog.md` with checkpoint.
  - Current state: implemented; read-only worktree review done; awaiting user manual smoke tests and confirmation.
  - Checks/tests run: `python3 -m unittest discover -s tests -v` (43 tests OK); `python3 scripts/validate_skills.py` (Validation passed: 10 skills); `git diff --check` clean; no code/validator/installer/tests/CI/other skills/README/AGENT_SKILLS/GLOSSARY/opencode.json changes. No Git mutations or database migrations were run.
  - Next action: user runs static-analysis review smoke checks in `TESTING.md` (row 16, plus existing review rows) and confirms completion.
  - Open decisions: none.
