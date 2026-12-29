# Agent workflow

This project uses a human-approved workflow for designing, building, and assessing apps and developer tools. Treat [`AGENT_SKILLS.md`](AGENT_SKILLS.md) as the index for the project-local skills and optional helpers. Read [`GLOSSARY.md`](GLOSSARY.md) before classifying or tracking work; its workflow terms (Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, session todos) apply throughout this file.

## Hard limits

- **Never run a Git mutation or a database migration.** Hard rule with no permission escape hatch: the user always performs both manually. A Git mutation is any command that writes to `.git/` or the working tree — `add`, `commit`, `restore`, `checkout`, `switch`, `reset`, `rebase`, `merge`, `stash`, `push`, `pull`, `fetch`, `tag`, `branch`, `clean`, `cherry-pick`, `revert`, `mv`, `rm`, `config`, `worktree`, `update-ref`, `apply`, or editing anything under `.git/`. If a command's effect on `.git/` is unclear, do not run it — ask. Read-only inspection is expected and encouraged: `status`, `log`, `diff`, `show`, `ls-files`, `check-ignore`, `cat-file`, `describe`, `ls-remote`, `remote -v`, and the list-only forms of `branch`, `tag`, and `worktree`. Hand over a suggested commit message instead of making the commit. Database migrations follow the same rule: migrations, rollbacks, resets, and seed commands are run by the user alone; creating or editing migration source files as code is allowed.
- **Do not silently create planning, glossary, ADR, research, or other project files.** Ask when the workflow calls for a new file.
- **Confirmed secrets block handoff.**
- Loading a skill or reading instructions never grants approval and never overrides these limits.

## Route the request

Use `/workflow` as the default entrypoint for project work. Use a skill's ID with your harness's mechanism (for example `@skill-id` in opencode, or `/skill-name` where the harness exposes skills as slash commands; check your harness's skill list). Users can also invoke any project skill directly.

- Route by intent:
  - Open-ended ideation or assessment — prompts such as "ideate", "brainstorm", "grill an idea", "assess this project", "what should this become", "what should improve" — routes to `/discovery`. Discovery is read-only and does not create plans or backlog entries.
  - A concrete change, or prompts such as "fix this", "add this", "clean this up", "what's next", enters `/workflow` for classification. Inside a concrete task, "grill" refers to the Interview method below, not a route change.
  - A requested commit or worktree review routes to `/commit-review`; an incoming PR readiness review routes to `/pr-review`.
- If the user has a concrete change in mind, classify it as a `feature`, `bug`, `chore`, or `refactor`, then recommend the matching skill: `/feature`, `/bug`, `/chore`, or `/refactor`. Ask before invoking or loading a recommended skill using the question picker. If the user declines, continue the same process in this conversation. A direct skill invocation is consent.
- Every defect is a bug. A chore and a refactor preserve behavior: a chore covers small, local maintenance, while a refactor covers large, cross-cutting, high-blast-radius restructuring with impact mapping, baseline characterization tests, verified slices, checkpoints, and rollback notes for high-risk or irreversible slices. A feature changes or adds behavior. Treat prototypes as early feature work, not as a separate path.
- A skill whose description matches the user's direct request may be loaded automatically. Loading a skill is not approval for its work. When `/workflow` classifies a request and recommends a different skill, it asks before loading that next skill. Plan approval and all gates below still apply.
- Users can invoke any project skill directly. A request to skip the workflow is permission to proceed without its gates for that task; still clarify material uncertainty and preserve the user's safety and Git/DB boundaries.

## Concrete change workflow

1. **Understand and grill.** Inspect the relevant project context and domain language, then use the Interview method below. Challenge ambiguous terms and use concrete scenarios. Do not write glossary or ADR changes before plan approval.
2. **Plan.** Always produce a plan before implementation, sized to the task. Include acceptance criteria, test approach, likely files/seams, and relevant risks. Harness Plan mode does not replace the explicit approval gate. Ask for approval before implementation or plan-dependent documentation changes.
3. **Track.** After approval, move the task into `planning/in-progress.md`; the first entry records the approved plan. Keep `planning/backlog.md`, `planning/in-progress.md`, and `planning/completed.md` as the local tracker; ask before initializing missing planning files (use `templates/` when available).
   - `backlog.md` holds all known unfinished work: phases as grouping headings, tasks, slices, ideas, and follow-ups that are queued. Queue new tasks here while one is active.
   - `in-progress.md` holds exactly one active Task: classification, `Phase:` if applicable, the approved Plan, inline Slices (done-when, `Depends on:` lines, status), and the latest Checkpoint.
   - `completed.md` records user-confirmed completed tasks, grouped by phase when a phase finishes.
   - Keep the single active parent task, with child slices and multi-session specs inline rather than creating many ticket files. Switch or park tasks only when the user explicitly asks, preserving the Checkpoint. Resume by moving the task back.
   - When the harness provides a session todo or task list, mirror the active Task's remaining Slices there. Session todos are disposable; update the Markdown tracker at every Checkpoint and before handoff/completion.
   - Write a Checkpoint at the end of a work session or before parking: what is done, current state, checks/tests run, next action, and open decisions. A new session starts by reading the active Task entry and its latest Checkpoint.
4. **Build.** Work sequentially by default. Parallel implementation is allowed only in worktrees or branches the user prepared. Every feature, bug, chore, and refactor includes testing: every plan states a test approach, and implementation follows it.
   - Code changes add or extend unit tests in small red-green TDD slices during implementation; integration and E2E tests are added or updated in the required Testing step.
   - Code changes run the repository's configured static-analysis checks (formatting/lint, type checking, security/secrets, dependency/vulnerability) and supply the results/statuses as handoff evidence; if tools are not configured, note that gap instead of claiming they passed. Reviews inspect existing evidence read-only and never execute static-analysis tools.
   - Docs/config-only changes use deterministic checks where available (validator, static checks, link checks) plus the manual smoke checklist; do not contrive assertions for prose.
   - If no executable or automated check is possible, state why and name the concrete check or verification that replaces it.
   - Update a useful root `TESTING.md` when the approved work changes testing guidance or setup.
   - For multi-session tasks, adapt Phases, Tasks, Slices, and Dependencies in the local Markdown tracker; do not assume an issue tracker or create separate issue files.
5. **Test.** After feature, bug, chore, or refactor implementation, run the required `/testing` post-change stage before review and handoff:
   - `/testing` writes or updates integration and E2E tests (plus missing unit tests if needed) for code/runtime changes. Docs/config-only changes or changes with no integration/E2E surface record an explicit exemption, use deterministic checks and the manual smoke checklist, and still run the full test suite where one exists.
   - `/testing` may edit only tests and test documentation; it never fixes product code or mutates Git or databases. If test infrastructure or dependencies are missing, it proposes the smallest setup and waits for approval before changing files or installing dependencies.
   - `/testing` runs the full test suite using documented commands and records exact commands/results; it does not run static-analysis checks, which belong to `/commit-review`.
   - On any failed test or check, `/testing` reports the failing commands/tests and returns to the originating skill for product fixes, then the flow returns to `/testing` and reruns until green. Only on green does `/testing` record evidence and pass the task to `/commit-review`. Keep the same active Task and checkpoint.
6. **Review and hand off.** Run the required checks and review all worktree changes against `HEAD`, including staged, unstaged, and untracked files. Reviewers report findings and do not edit. Confirmed secrets, unmet acceptance criteria, and failing required checks block handoff. Always provide:
   - testing-stage results (integration/E2E tests added or updated or documented exemption, full-suite commands/results) and, for code changes, configured static-analysis statuses/evidence;
   - a manual smoke-test checklist with concrete actions or commands and expected results for every feature, bug, or chore;
   - a suggested commit message in Conventional Commits style (`feat:`, `fix:`, `chore:`, `docs:`, `test:`, `refactor:`; imperative summary; optional short body noting tests and smoke status), presented in this format: an opening `---` horizontal rule, a blockquote banner with heading `> ## 📋 Suggested commit message` and a nested fenced `text` block inside the same blockquote (every commit-message line prefixed with `>`), then a closing `---` horizontal rule. The blockquote contains only the heading and the nested fence, and the fence contains only the commit message; do not add a separate “Copy…” line. The entire suggested commit message must contain no double quote (`"`) characters; use single quotes (`'...'`) when quoting, or backticks where appropriate.
   The user runs manual smoke tests and handles Git. `/commit-review` checks the required testing-stage evidence, static-analysis evidence, and commit-message format read-only; missing required testing evidence blocks handoff.
7. **Complete.** After the user confirms completion, summarize the task in `planning/completed.md` and clear it from the active entry. Do not move work to completed merely because implementation ended.

## Approval and scope

- Keep the user in control of design and scope. A material scope change needs a new plan and approval.
- Do not silently create planning, glossary, ADR, research, or other project files; get approval when the workflow calls for a new file.
- When a request is a multi-session build, keep the approved spec and child slices within the local Markdown tracker. Do not create hosted tickets.

## Interview method

Grill every concrete task before planning:

1. Map the unresolved decisions and their dependencies. Gather facts from the project, tools, and available sources instead of asking the user to look them up.
2. Ask all questions that can be answered now in one round. Keep dependent questions for a later round. Give a recommended answer for each question and phrase it so "yes" accepts the recommendation.
3. Wait for the user's answers, update the decision map, and ask the next round until the choices that affect scope and acceptance criteria are settled.
4. Summarize the shared understanding and get confirmation before presenting the implementation plan for approval.

**Question-tool default:** Whenever you need to ask the user a question in any workflow, use the harness's interactive question tool when available instead of plain-text questions — opencode `question`, Claude Code `AskUserQuestion`, or the equivalent ask tool in another harness. Fall back to plain-text questions only when no interactive question tool exists.

- Group independent questions into one picker round where the tool supports it; keep dependent questions for later.
- Put the recommended option first, label it Recommended, and phrase it so "yes" accepts it.
- Every question picker must include an option labeled **"Dig deeper (pros/cons)"** stating that it will give pros and cons for each presented option and then re-ask the question(s). Do not rely on an automatically added free-form option for this.
- If the user selects **"Dig deeper (pros/cons)"**, your visible reply must include a Markdown pros/cons section (for example `## Pros and cons`) giving pros and cons for every option that was presented. Put this explanation in visible chat output, not only in hidden reasoning or thoughts.
- Only after that visible pros/cons section may you re-display the same question(s) in the question picker, with the same questions, options, order, and labels, including the **"Dig deeper (pros/cons)"** option again. Never call the question tool again without first emitting the visible pros/cons text; if the harness requires separate turns, send the pros/cons message first and re-ask in a later message.

Read the project glossary when present. Challenge conflicting or overloaded terms and ask concrete scenarios to test boundaries. After plan approval, update the glossary for resolved domain terms and offer an ADR only for a hard-to-reverse, surprising tradeoff with genuine alternatives.

## Skill prompts

For a relevant optional helper, recommend one skill, explain the benefit briefly, and ask whether to use it or proceed without it. Do not repeat a declined recommendation for the same task. Explicitly invoking a skill is consent. The normal workflow itself and the `/discovery` route are not optional add-ons once selected.

- Use `/testing` as the required post-change stage after feature, bug, chore, or refactor implementation: it writes or updates integration and E2E tests (or documents an exemption for docs/config-only or no-integration/E2E-surface changes), runs the full test suite, returns failures to the originating skill for product fixes, and passes green evidence to `/commit-review`. Red-green TDD and baseline characterization tests stay in the implementation workflows. `/testing` may edit tests/test docs only, never product code, and proposes minimal test-harness setup for approval when infrastructure is missing.
- Use `/commit-review` for a read-only review of the complete worktree against `HEAD`. It reports only and always includes a suggested commit message in Conventional Commits style, even when there are no findings, presented in the same rule-bounded blockquote banner format from the handoff rules above (opening `---`, `> ## 📋 Suggested commit message`, nested blockquoted fenced `text` block with only the commit message, closing `---`, no double quote characters). It checks required testing-stage evidence (integration/E2E tests or exemption, full-suite results) and static-analysis evidence; missing required testing evidence blocks handoff. Findings within the approved scope may be fixed and reviewed again; scope changes require a new plan.
- Use `/pr-review` for incoming pull requests. It requires the task title and approved acceptance criteria (from the local tracker or approved plan); ask for missing criteria rather than inventing them. A PR is ready only when it meets all criteria and has the required CI, testing-stage (integration/E2E tests or documented exemption, full-suite results), static-analysis, and manual smoke-test evidence; missing evidence is not a pass. Keep PR review manual until its rubric has been validated. Report only: do not post comments, approve, or merge. Report a **Ready** or **Not ready** verdict, a per-criterion evidence table (`met`, `gap`, or `unverified`, with references), and optionally the factual line `Criteria coverage: X of Y` (criteria met with required evidence out of total criteria). Do not invent a numeric or weighted readiness score.
- Other optional routes include source-backed research when current external facts matter, decision mapping for huge or foggy efforts, architecture discovery for vague cleanup, and a retrospective after substantial or troubled work. Ask before invoking an optional helper, except that `/discovery` may research current external facts when materially useful; it must keep findings in the session and ask before creating a persistent artifact. Plugin skills can supplement these local workflows, but no plugin is required.
