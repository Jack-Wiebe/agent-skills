---
name: chore
description: Plan and carry out small, local behavior-preserving maintenance in an app or developer tool with testing and a smoke checklist. Use for small refactors without behavior change, cleanup, docs or configuration updates, or routine maintenance; for large cross-cutting or high-blast-radius behavior-preserving restructuring use /refactor instead; loading is not approval.
---

# Chore workflow

Follow the concrete change workflow and hard limits in root `AGENTS.md`, and read `GLOSSARY.md` when present. Loading this skill is not approval for maintenance work.

1. Confirm that the requested work is intended to preserve behavior and has a small, local blast radius. If behavior should change, reclassify as a feature or bug; if the work is a large or cross-cutting behavior-preserving refactor, reclassify as `/refactor` and get approval for that path.
2. Inspect the relevant code, tests, project conventions, and any affected dependency or tooling configuration. Use the `AGENTS.md` Interview method, including the question picker and its Dig deeper option, to clarify boundaries and how behavior preservation will be verified.
3. Present a proportionate plan with acceptance criteria, verification checks, likely files/seams, and risks, and wait for explicit approval. Every chore includes testing: code changes add or extend automated tests with red-green TDD during implementation; docs/config-only changes use deterministic checks where available plus the manual smoke checklist. The post-change `/testing` stage will add or update integration and E2E tests (or document an exemption) and run the full suite. Ask before initializing missing planning files.
4. Implement sequentially within the approved scope. Mirror remaining Slices into harness session todos when available, and update the tracker at checkpoints. Avoid unrelated cleanup.
5. After implementation, proceed to the required `/testing` post-change stage: it writes or updates integration and E2E tests (or records the documented exemption for docs/config-only or no-integration/E2E-surface changes), runs the full test suite, and reports failures back here for product fixes before re-running `/testing`. Do not proceed to `/commit-review` until `/testing` passes.
6. Once `/testing` passes, run the relevant checks, complete the read-only `/commit-review` review and handoff required by `AGENTS.md`, and always provide testing-stage results (integration/E2E tests or exemption, full-suite commands/results), static-analysis statuses/evidence for code changes, a manual smoke-test checklist, and a suggested Conventional Commits message in the required banner format. Never run Git-mutating or database migration commands.
7. Update the tracker completion entry only after the user confirms completion.
