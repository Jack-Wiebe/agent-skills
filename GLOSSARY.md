# Glossary

This glossary defines the shared workflow vocabulary used by agents and project work, plus project-specific domain terms. Read it before classifying or tracking work.

When installing this pack into a project that already has a `GLOSSARY.md`, do not overwrite it: merge the Workflow terms section into the existing glossary. Install it as-is only when the project has no glossary.

## Workflow terms

- **Backlog** — All known unfinished work recorded in `planning/backlog.md`: phases, tasks, slices, ideas, and follow-ups that are not active or completed. It stores long-term ideas and approved discovery directions as concise entries, not handoff files. Queued work stays here until promoted.
- **Phase** — A named collection of related tasks (and related items such as slices or ideas) working toward a milestone. A phase is a grouping, not an active unit: it appears as a heading in the backlog and completed record, and an active Task records `Phase:` when it belongs to one.
- **Task** — One unit of intended work with a single approved Plan and acceptance criteria. At most one Task is active at a time. The active Task has one handoff file; queued tasks and ideas are backlog entries; user-confirmed finished tasks are summarized in `planning/completed.md`.
- **Plan** — The approved scope, ordered Slices, acceptance criteria, test approach, likely files/seams, and risks recorded in the Dev area of the active handoff before implementation begins. A Plan is an artifact, not a stage or mode.
- **Handoff** — The single active Task record at `planning/handoff.md`, created from `templates/planning/handoff.md` when an idea is promoted or a concrete Task starts. It contains a control block and stage-owned Discover, Dev, Testing, and Review areas, including concise handoffs to the next stage. It is updated at stage boundaries, deleted after user-confirmed completion, and never archived.
- **Discover** — The stage served by `/discovery`. It assesses or explores in Plan mode without writing. After the user approves a direction, a deliberate Build-mode step records a concise idea and discovery summary in the backlog; it creates no handoff file until the idea is promoted.
- **Dev** — The stage served by `/feature`, `/bug`, `/chore`, and `/refactor`. It owns planning in Plan mode, unit red-green TDD, implementation, and early static analysis. Plan approval permits writing only the approved Plan and handoff; a fresh approval authorizes implementation.
- **Testing** — The stage served by `/testing`. It reads the Plan, acceptance criteria, and Dev handoff to Testing; maps each observable change to integration/E2E coverage or a documented exemption; edits tests only; and runs the full suite. Product failures return to Dev, and test-evidence failures stay in Testing.
- **Review** — The stage served by `/commit-review`, repeated for re-review, and optionally `/pr-review`. It verifies the complete handoff chain against the agreed spec and reruns configured static analysis as the authoritative check without editing source or Git. Findings return to Dev or Testing according to what failed. Its round is recorded in the Review area only after the user approves that write.
- **Slice** — The smallest independently verifiable piece of a Task. Slices are listed in the Dev area of the handoff with a done-when check, status, and any dependency line; they are never separate ticket files.
- **Dependency** — A slice, task, or decision that must be finished before another slice can proceed. Record it explicitly on the dependent slice as `Depends on: <slice or decision>`; if blocked, record what unblocks it.
- **Checkpoint** — A short resume record: what is done, current state, checks/tests run, next action, and open decisions. The active Task's latest Checkpoint lives in the handoff control block and is updated at stage boundaries and before parking or handoff.
- **Park** — Moving the active Task back to the backlog when the user asks to switch tasks. Preserve its concise state and latest Checkpoint in the backlog entry, remove the active handoff file, and clear the active entry; resuming creates a handoff from the parked summary.
- **Plan mode** — An opencode execution mode for inspection, interview, and planning without writing files. Other harnesses may call or implement the equivalent differently.
- **Build mode** — An opencode execution mode that permits the specifically approved write step. Switching to Build mode does not authorize implementation, a later stage, or anything beyond the current approved write. The user controls the switch.
- **Stage gate** — The stop-and-ask point after a stage writes its handoff and Checkpoint. The agent reports the state, recommends the next skill or return path, and waits for the user to load a skill or authorize the next write. No skill loads its successor.
- **Session todos** — The harness's temporary task list (for example, opencode's todo list). When available, mirror the active Task's remaining Slices there. Session todos are disposable; the handoff is authoritative and is updated at Checkpoints and stage boundaries.

## Project domain terms

Add project-specific terms here as `**Term** — definition`, using concrete scenarios to resolve ambiguity. After plan approval, update this section for resolved domain terms, and offer an ADR only for a hard-to-reverse, surprising tradeoff with genuine alternatives.
