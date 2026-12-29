# Task handoff: [Task title]

This is the single active Task record for the handoff workflow. Read the control block and only the stage areas needed for the current work; Review reads the full file. Keep each stage's **Handoff to next stage** concise and record commands with short results, not raw logs.

## Control

- **Classification:** [feature | bug | chore | refactor]
- **Phase:** [Phase name, or "None (standalone task)"]
- **Status:** [Plan pending | Plan approved | In Dev | In Testing | In Review | Awaiting user confirmation]
- **Current stage:** [Discover | Dev | Testing | Review]
- **Approval needed:** [The next write or stage transition awaiting user permission]
- **Latest checkpoint:**
  - Done: [completed work]
  - Current state: [what is in flight]
  - Checks/tests run: [commands and short results]
  - Next action: [next concrete step]
  - Open decisions: [none, or list]

## Discover

### Direction

- [Selected opportunity or problem, constraints, and why it matters]

### Handoff to Dev

- [Concise approved direction carried from the backlog idea, or "None; concrete Task started without discovery"]

## Dev

### Approved Plan

- **Scope:** [what changes and what does not]
- **Acceptance criteria:** [observable outcomes]
- **Test approach:** [unit TDD, integration/E2E scope, deterministic checks or exemption rationale, manual smoke]
- **Likely files/seams:** [paths or modules]
- **Risks:** [relevant risks and mitigations]

### Slices

- [ ] Slice 1 — [small verifiable step]
  - **Done when:** [observable check]
  - **Depends on:** [slice, task, or decision, or "nothing"]
  - **Status:** [todo | in progress | done | blocked]
- [ ] Slice 2 — [small verifiable step]
  - **Done when:** [observable check]
  - **Depends on:** [Slice 1]
  - **Status:** [todo]

### Changes

- [Observable change] → [acceptance criterion] ([key files])

### Verification

- **Unit TDD:** [red/green command and concise result]
- **Static analysis:** [checks run during Dev and results]

### Handoff to Testing

- [Changes to verify, criteria to exercise, commands, and any known limits]

## Testing

### Coverage map

| Observable change | Acceptance criterion | Integration/E2E test or exemption | Result |
|---|---|---|---|
| [change] | [criterion] | [test path/name or exemption reason] | [passed/failed/exempt] |

### Suite results

- [Full-suite command] → [short result]
- **Exemption:** [none, or why no integration/E2E surface exists]

### Handoff to Review

- [Testing evidence, known limits, and anything Review must check]

## Review

### Round 1

- **Scope reviewed:** [handoff rounds, worktree diff, checks]
- **Criteria:** [met / gap / unverified summary]
- **Testing evidence:** [passed / gap / unverified]
- **Static analysis:** [configured tool or core category → status, command/config reference]
- **Findings:** [none, or severity, location, and criterion at risk]
- **Verdict:** [ready / not ready and required return path]
- **Suggested commit message:** [Conventional Commits summary; final handoff uses the required banner format]

### Re-review rounds

- [Append numbered rounds here; keep prior findings and their disposition]

### PR review

- [Append PR-review rounds only after user approval; note optional PR review status]

### Completion

- [Outcome summary for completed.md after user confirmation; then clear the active index and delete this file]
