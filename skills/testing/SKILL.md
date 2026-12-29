---
name: testing
description: Testing stage after Dev implementation. Read the Plan, criteria, and Dev handoff; add integration/E2E tests mapped to observable changes, run the full suite, report product failures back to Dev, and stop before Review; loading is not approval.
---

# Testing stage

Follow the hard limits, modes, stage gates, and handoff rules in root `AGENTS.md`, and read `GLOSSARY.md` when present. Loading this skill is not approval to edit tests or run checks. Testing runs in Build mode only after the user approves entering the stage.

Read the handoff control block, the approved Plan and acceptance criteria, and the Dev **Handoff to Testing**. Open other sections only if scope is unclear. For a grandfathered Task without a handoff, use its existing tracker Plan and Checkpoint instead; do not retrofit one.

1. Identify the changes Dev listed, their observable behavior, the acceptance criteria, and project testing guidance in `TESTING.md`. Use the `AGENTS.md` Interview method if scope is unclear.
2. Write or update integration and E2E tests that map each **observable behavior change** to its acceptance criterion and the tests covering it. Do not invent a test per file edit or internal refactor. Record a documented exemption where a change has no meaningful integration/E2E surface. Add missing unit tests only when needed; Dev owns unit TDD.
3. Edit tests and test documentation only. Never fix product code, change production files, or run Git/database mutations. If test infrastructure or dependencies are missing, propose the smallest setup and wait for approval before changing setup or installing anything.
4. Run the project's full automated test suite with documented commands and record exact commands and concise results. Do not run static-analysis checks; those belong to Dev and Review.
5. If a failure requires a product or spec change, record the failing test and evidence, update the Checkpoint, stop, and ask to return to Dev. If only the test evidence is wrong, fix it within Testing and rerun. Never claim green without running the checks.
6. On green, record the coverage map, any exemptions, full-suite results, and a concise **Handoff to Review** in the Testing area; update the Checkpoint, stop, and ask before loading `/commit-review`. Do not mark the Task complete or delete the handoff. Update root `TESTING.md` only when approved work changes testing guidance or setup.
