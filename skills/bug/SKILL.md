---
name: bug
description: Diagnose and fix a defect in an app or developer tool with a human-approved plan, regression test, and smoke checklist. Use when the user reports something broken, crashing, incorrect, or not working as expected, or asks to diagnose or fix a bug; loading is not approval.
---

# Bug workflow

Follow the concrete change workflow and hard limits in root `AGENTS.md`, and read `GLOSSARY.md` when present. Every defect is a bug. Loading this skill is not approval for a fix.

1. Inspect the failing behavior and relevant code. Use the `AGENTS.md` Interview method, including the question picker and its Dig deeper option, to clarify expected behavior and observable acceptance criteria before theorizing.
2. Establish a reproducible failing case and plan a regression test and fix. Recommend `/diagnosing-bugs` only if it is installed and the bug is intermittent, regressed, or resistant to a first-pass diagnosis; ask before using an optional helper and proceed with this workflow if unavailable or declined.
3. Present a plan with acceptance criteria, test approach, likely files/seams, and risks, and wait for explicit approval. Then record the task in the local tracker as described in `AGENTS.md`; ask before initializing missing planning files.
4. Implement the smallest scoped fix with its regression test using red-green TDD. Mirror remaining Slices into harness session todos when available, and update the tracker at checkpoints.
5. After implementation, proceed to the required `/testing` post-change stage: it writes or updates integration and E2E tests (or records the documented exemption for docs/config-only or no-integration/E2E-surface changes), runs the full test suite, and reports failures back here for product fixes before re-running `/testing`. Do not proceed to `/commit-review` until `/testing` passes.
6. Once `/testing` passes, complete the read-only `/commit-review` review and handoff required by `AGENTS.md`, always providing testing-stage results (integration/E2E tests or exemption, full-suite commands/results), static-analysis statuses/evidence for code changes, a manual smoke-test checklist, and a suggested Conventional Commits message in the required banner format. Never run Git-mutating or database migration commands.
7. Update the tracker completion entry only after the user confirms completion.

Do not silently expand a bug fix into unrelated cleanup. If diagnosis reveals a broader issue, explain it and get approval for a new plan.
