---
name: testing
description: Required post-change testing stage after feature, bug, chore, or refactor implementation. Write or update integration and E2E tests, run the full test suite, report failures back to the originating skill for product fixes, and pass green evidence to /commit-review; loading is not approval.
---

# Post-change testing

Follow the hard limits in root `AGENTS.md` and read `GLOSSARY.md` when present. This skill is the required post-change testing stage for feature, bug, chore, and refactor workflows. Loading it is not approval to edit files or run checks.

Red-green TDD and baseline characterization tests belong to the originating implementation workflow. This stage writes and updates tests and test documentation only: never fix product code, change production files, or run Git or database mutations.

1. Identify the active task's originating skill (`feature`, `bug`, `chore`, or `refactor`), approved plan and acceptance criteria, changed files, and testing guidance (`TESTING.md`). Use the `AGENTS.md` Interview method (question picker with the Dig deeper option) if scope is unclear.
2. For code or runtime changes, write or update integration tests and E2E tests covering the approved behavior, acceptance criteria, and refactor invariants, plus any missing unit tests needed. This is mandatory. If integration/E2E test infrastructure or dependencies are missing, propose the smallest setup and wait for approval before changing files or installing dependencies.
3. For docs/config-only changes or changes with no integration/E2E surface, record the explicit exemption reason instead of inventing tests; use deterministic checks and the manual smoke checklist, and still run the full test suite where one exists.
4. Run the project's full automated test suite using its documented commands (and relevant deterministic checks for docs/config changes), capturing exact commands and results. Do not run static-analysis or commit-review checks; those belong to `/commit-review`.
5. If any test or check fails, report the failing commands, tests, and concise relevant output, update the tracker checkpoint, and return to the originating `feature`, `bug`, `chore`, or `refactor` skill for product fixes. Do not fix product code here. After fixes, return to `/testing` and rerun until all checks pass.
6. If all checks pass, record the test results (integration/E2E tests added or updated or documented exemption, full-suite commands/results) in the tracker checkpoint and pass them to `/commit-review`; commit review requires this evidence. Never claim green without running the checks. Update a useful root `TESTING.md` only when approved work changes testing guidance or setup; ask before initializing missing planning files. Keep the same active Task and do not mark it complete here. Never run Git-mutating or database migration commands.

Loading this skill does not waive the project's plan approval, hard limits, read-only review, or Git rules. Update the tracker completion entry only after the user confirms completion.
