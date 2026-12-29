---
name: refactor
description: Plan and carry out a large, high-blast-radius, strictly behavior-preserving refactor with an impact map, baseline characterization tests, ordered verified slices, checkpoints, and rollback notes for high-risk slices. Use when the user asks for a large or cross-cutting refactor, restructuring across modules, or changing public interfaces, data shapes, build, or dependency structure without behavior change; loading is not approval.
---

# Refactor workflow

Follow the concrete change workflow and hard limits in root `AGENTS.md`, and read `GLOSSARY.md` when present. Loading this skill is not approval for refactoring work.

1. Confirm the work is strictly behavior-preserving and has a large/cross-cutting blast radius (cross-module changes, public interfaces, data shapes, build/dependency structure, or large multi-file restructuring). If behavior must change, stop and reclassify as `/feature` with a new plan. If the change is small and local, reclassify as `/chore`.
2. Inspect relevant code, tests, callers, configuration, and domain language. Build an impact/dependency map and state explicit unchanged-behavior invariants (what must not change). Use the `AGENTS.md` Interview method, including the question picker and its Dig deeper option, to clarify boundaries and how behavior preservation will be verified.
3. Establish a behavior baseline before editing: identify existing tests and add or plan characterization/golden tests for the highest-risk behavior. If coverage is missing, make adding that baseline the first approved slice before refactoring code.
4. Present a proportionate plan with the impact/dependency map, behavior invariants, baseline characterization plan, ordered slices with verification after each, checkpoints, rollback/recovery notes for high-risk or irreversible slices for the user (the user handles Git; never create branches/worktrees or run Git mutations yourself; ordinary slices rely on checkpoints and user-managed Git history), acceptance criteria, likely files/seams, static-analysis/test approach, and risks. Wait for explicit approval before editing. Every refactor includes testing and configured static-analysis checks per `AGENTS.md`; the post-change `/testing` stage will add or update integration and E2E tests and run the full suite. Ask before initializing missing planning files.
5. Implement sequentially in small verifiable slices within approved scope. After each slice, run the relevant tests and configured static-analysis checks, update the tracker checkpoint, and confirm behavior invariants still hold. Mirror remaining Slices into harness session todos when available. Avoid unrelated cleanup or behavior changes.
6. After implementation, proceed to the required `/testing` post-change stage: it writes or updates integration and E2E tests, runs the full test suite, and reports failures back here for product fixes before re-running `/testing`. Do not proceed to `/commit-review` until `/testing` passes.
7. Once `/testing` passes, complete the extra-careful read-only `/commit-review` worktree review and handoff required by `AGENTS.md` (including behavior preservation, callers, dead/old paths, testing-stage results, and static-analysis evidence), and always provide testing-stage results (integration/E2E tests, full-suite commands/results), static-analysis statuses, a manual smoke-test checklist, and a suggested Conventional Commits message in the required banner format. Never run Git-mutating or database migration commands.
8. Update the tracker completion entry only after the user confirms completion.

Do not silently expand the refactor. If behavior change or a larger scope emerges, stop and get approval for a new `/feature` or `/refactor` plan.
