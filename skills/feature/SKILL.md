---
name: feature
description: Plan and implement a new capability or change to existing behavior through the project's human-approved feature workflow. Use when the user asks to add behavior, change existing behavior, build a new capability, or start a concrete feature; loading is not approval.
---

# Feature workflow

Follow the concrete change workflow and hard limits in root `AGENTS.md`, and read `GLOSSARY.md` when present. Loading this skill is not approval for implementation.

1. Inspect relevant code, tests, documentation, and domain language. Use the `AGENTS.md` Interview method, including the question picker and its Dig deeper option, to clarify users, behavior, edge cases, and acceptance criteria.
2. Write a proportionate plan before editing. Include acceptance criteria, test approach, likely files/seams, and relevant risks. Every feature includes testing: code changes need automated red-green tests during implementation; docs/config-only changes use deterministic checks where available plus the manual smoke checklist. The post-change `/testing` stage will add or update integration and E2E tests (or document an exemption) and run the full suite.
3. Wait for explicit approval of the plan before editing files or creating plan-dependent documentation. Then record the approved task in the local tracker as described in `AGENTS.md`; ask before initializing missing planning files.
4. Implement sequentially with small red-green TDD slices within the approved scope. Mirror remaining Slices into harness session todos when available, and update the tracker at checkpoints.
5. After implementation, proceed to the required `/testing` post-change stage: it writes or updates integration and E2E tests (or records the documented exemption for docs/config-only or no-integration/E2E-surface changes), runs the full test suite, and reports failures back here for product fixes before re-running `/testing`. Do not proceed to `/commit-review` until `/testing` passes.
6. Once `/testing` passes, update a useful root `TESTING.md` when the approved work changes testing guidance or setup. Run the required checks, complete the read-only `/commit-review` worktree review and handoff required by `AGENTS.md`, and always provide testing-stage results (integration/E2E tests or exemption, full-suite commands/results), static-analysis statuses/evidence for code changes, a manual smoke-test checklist, and a suggested Conventional Commits message in the required banner format. Never run Git-mutating or database migration commands.
7. Update the tracker completion entry only after the user confirms completion.

Treat prototypes as early feature work. Do not create a separate prototype branch or bypass the feature plan and approval gates.
