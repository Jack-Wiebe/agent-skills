---
name: workflow
description: Route app and developer-tool work through the approved discovery, feature, bug, chore, refactor, testing, and commit/PR review workflows. Use when the user asks to change, fix, clean up, improve, or evaluate a project, asks what to do next, or describes a concrete change without naming a workflow skill; loading is not approval.
---

# Workflow router

Follow root `AGENTS.md` and read `GLOSSARY.md` when present. Classify the request before choosing a path. Loading this skill is not approval for any work.

1. If the user asks an open-ended question about what the project should become, how it is structured, or what should improve, or uses ideation language such as "ideate", "brainstorm", or "grill an idea", recommend `/discovery`. Ask before loading it. `/discovery` is read-only and never creates implementation plans or backlog entries.
2. If the user asks for an incoming PR readiness review, recommend `/pr-review`. For a review of current worktree changes before commit, recommend `/commit-review`. Ask before loading either unless the user directly requested it.
3. For a concrete change, classify it:
   - Behavior added or changed: `/feature`.
   - Defect or incorrect behavior: `/bug`.
   - Behavior-preserving maintenance:
     - Small or local changes: `/chore`.
     - Large or cross-cutting changes (public interfaces, data shapes, build/dependency structure, many modules or files): `/refactor`.
4. Concrete change sequence: after implementation by `/feature`, `/bug`, `/chore`, or `/refactor`, the required next stage is `/testing` (write/update integration and E2E tests or record an exemption, run the full test suite; failures return to the originating skill for product fixes and loop back). Only after `/testing` passes does the flow proceed to `/commit-review` for the read-only worktree review and handoff.
5. If the distinction is unclear and changes classification (including chore vs refactor), ask a focused question using the question picker.
6. Recommend the matching skill and ask before loading or invoking it, using the question picker with the recommended option first and the required Dig deeper option. If the user approves, load that skill through the harness's skill mechanism; if they decline, continue the same workflow here without repeating the declined recommendation.
7. Once the path is clear, follow the approval, planning, tracker, implementation, testing, review, and handoff rules in `AGENTS.md`. A direct invocation of `/workflow` does not waive those gates, and loading the next skill does not waive plan approval.

Treat `/discovery` as a separate read-only lane. Do not turn an exploratory assessment into an implementation plan or backlog entry unless the user selects an opportunity and starts the concrete workflow.
