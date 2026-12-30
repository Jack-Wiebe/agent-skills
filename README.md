# Agent workflow starter pack

A portable, human-approved workflow pack for AI coding agents. This pack is **opencode-first** and also documents installation for **GitHub Copilot CLI** and **Claude Code**.

- [`AGENTS.md`](AGENTS.md) — always-loaded rules for Plan/Build modes, Discover/Dev/Testing/Review stages, approval and stage gates, handoffs, hard Git/database limits, and the interactive question default.
- [`AGENT_SKILLS.md`](AGENT_SKILLS.md) — skill trigger index and optional installed-only helpers.
- [`GLOSSARY.md`](GLOSSARY.md) — workflow vocabulary (Backlog, Task, Plan, Handoff, Discover, Dev, Testing, Review, modes, stages, gates, Slices, Checkpoints) plus a project-domain section.
- `skills/` — eleven self-contained skills: `/workflow`, `/discovery`, `/feature`, `/bug`, `/chore`, `/refactor`, `/testing`, `/commit-review`, `/pr-review`, and manual-only `/setup-help` and `/audit-decisions`.
- `templates/` — optional starters for target projects: `planning/{handoff,backlog,in-progress,completed}.md`, `TESTING.md`, and `docs/adr/0000-template.md`.

This repository also keeps its own tracker in `planning/`, its installer/validator and tests in `scripts/` and `tests/`, and its testing guide in [`TESTING.md`](TESTING.md). Those are maintenance tooling for this pack; target projects receive the starter files from `templates/`.

## Workflow at a glance

**Hand off early and often.** Each session works from the handoff and passes concrete artifacts to the next; the [detailed workflow](#using-the-workflow) below shows Discover, stage gates, approvals, and return paths.

```mermaid
flowchart LR
    PROMPT["Prompt"] --> PLAN["1. Plan<br/>Plan mode"]
    PLAN --> SPECS["Specs<br/>approved Plan + criteria"]
    SPECS --> IMPL["2. Implement<br/>Dev"]
    SPECS -.->|"early handoff"| VERIFY["3. Verify<br/>Testing + Review"]
    IMPL --> DIFF["Diff"]
    DIFF --> VERIFY
    VERIFY --> APPROVAL["Approval"]
    APPROVAL --> COMMIT["4. Commit<br/>user"]
    VERIFY -->|"failing tests / review findings"| IMPL
```

## How harnesses consume and choose skills

All three harnesses follow the Agent Skills pattern: a skill folder contains `SKILL.md` with YAML frontmatter (`name`, `description`, plus optional fields such as `disable-model-invocation`) and a Markdown body. At session startup or before model steps, the harness advertises the skill IDs/names and **descriptions**; the body loads only when the skill is chosen (by the model based on the description or by explicit user invocation).

- Descriptions in this pack contain concrete trigger phrases (for example, "ideate", "grill an idea", "fix this bug", "commit review"). That is what lets a harness infer a route such as "let's ideate" → `discovery`.
- **Loading a skill is not approval for its work.** Every skill body still requires the plan/interview/approval gates from `AGENTS.md`.
- **Manual-only skills** such as `/setup-help` and `/audit-decisions` set `disable-model-invocation: true` in `SKILL.md`; the harnesses hide them from automatic model invocation and load them only when explicitly requested by name.
- Inference is model judgment, not deterministic routing. For a guaranteed route, mention the skill explicitly (`@skill-id` in opencode; `/skill-name` where the harness maps skills to slash commands).

| Harness | Project skill locations | User-level locations | Explicit invocation | Check availability |
|---|---|---|---|---|
| **opencode** (primary) | `.opencode/skills/` (native), `.claude/skills/`, `.agents/skills/`; or a `skills` array in `opencode.json` (e.g. `"skills": ["./skills"]`) | `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.agents/skills/` | `@skill-id` mention, or let the model load it via its skill tool from the description (no `/skill-name` command needed) | Ask the model to list/load a skill, or use `@skill-id`; IDs come from the file path (`.opencode/skills/<id>/SKILL.md` → ID `<id>`) |
| **GitHub Copilot CLI** | `.github/skills/`, `.claude/skills/`, `.agents/skills/` | `~/.copilot/skills/`, `~/.agents/skills/` | `/skill-name` in the prompt; Copilot also loads skills based on descriptions | `/skills list`, `/skills get <name>`, `/skills reload`; `copilot skill list` |
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` | `/skill-name`; Claude also auto-invokes based on descriptions | `/skills`, `/reload-skills` |

### Names and precedence notes

Skill names are intentionally kept short (`bug`, `feature`, `chore`, `refactor`, `testing`, `discovery`, `workflow`, `commit-review`, `pr-review`, `setup-help`, `audit-decisions`). Generic names can collide with personal, plugin, or bundled skills:

- **opencode:** IDs are path-derived and case-sensitive. Later/higher-precedence sources win: project `.opencode/skills/` overrides `.claude/skills/`, `.agents/skills/`, and global sources; explicit `skills` entries in config are highest priority. Avoid duplicate IDs unless you intend to override.
- **Copilot CLI:** folder names must be lowercase with hyphens and match frontmatter `name`; check `/skills get <name>` to see which location supplied a skill.
- **Claude Code:** personal `~/.claude/skills/` overrides project `.claude/skills/` on the same name (enterprise above both); bundled skills can be replaced unless reserved. Check `/skills` if the wrong one loads.

### Supported scope

Paths and behavior were checked against **opencode 2.1.2** (primary), **GitHub Copilot CLI 1.0.125**, and **Claude Code 2.1.346**. Harness discovery rules and frontmatter fields change across versions; re-check your harness's skill list after installing and see [`TESTING.md`](TESTING.md) for the manual smoke checklist.

## Install in a project

The installer is a Python 3 standard-library script with no third-party dependencies. Run it from a local checkout of this pack, pointing at an existing target project directory. The target should be a Git repository: the workflow records branch, base-commit, and worktree baselines for fresh-session resume and Review.

On Linux or macOS:

```sh
python3 scripts/install.py --target /path/to/project
```

On Windows (PowerShell or cmd):

```powershell
py -3 scripts\install.py --target C:\path\to\project
```

Options:

- `--target DIR` (required): an existing target project directory.
- `--harness opencode|copilot|claude`: skills directory to install into; defaults to `opencode`.
- `--dry-run`: print planned `create` / `merge` / `overwrite` / `skip` actions and merged-document previews without writing anything.
- `--force`: overwrite every existing destination file (root docs, templates, skill files) with the pack source. This is destructive: it replaces whole files, removes prior sentinel blocks and local edits, and creates no backups. Combine with `--dry-run` to preview.

| `--harness` | Installed skills directory |
|---|---|
| `opencode` (default) | `.opencode/skills/` |
| `copilot` | `.github/skills/` |
| `claude` | `.claude/skills/` |

The installer copies `AGENTS.md`, `AGENT_SKILLS.md`, `GLOSSARY.md`, all `templates/**` files, and the eleven skill folders into the chosen harness directory. It never copies this repository's `planning/` tracker and never creates or modifies `opencode.json`.

### First run in a target project

1. From the pack checkout, preview the install for your harness, then run it without `--dry-run`:

   ```sh
   python3 scripts/install.py --target /path/to/project --dry-run
   python3 scripts/install.py --target /path/to/project
   ```

2. Initialize project workflow files from the starter templates. The installer deliberately leaves your tracker and root testing guide untouched:
   - If the project has no `TESTING.md`, copy `templates/TESTING.md` to `TESTING.md` and fill in its commands and smoke checklist.
   - When starting tracker use, create `planning/` from `templates/planning/*.md` (or let the agent ask and initialize them with your approval).
   - Optionally copy `templates/docs/adr/0000-template.md` to your ADR location.
3. Restart or start a new session in opencode (or reload skills in your harness) and verify a skill ID loads. See [`TESTING.md`](TESTING.md) for the smoke checklist.

For updates later, re-running without `--force` skips existing template/skill files and docs that already contain pack markers; `--force` replaces whole root docs, templates, and skill files with pack sources and no backups. Preview with `--dry-run` first.

Safety rules:

- By default, existing `AGENTS.md`, `AGENT_SKILLS.md`, or `GLOSSARY.md` are not overwritten. The installer appends a delimited block (`<!-- BEGIN agent-workflow-pack -->` … `<!-- END agent-workflow-pack -->`) after the existing content, preserving the file's line endings. For `GLOSSARY.md`, only the pack's `Workflow terms` section is appended so the target's `Project domain terms` stay intact. Review merged docs after installing, since project-specific rules and pack rules may need reconciling.
- By default, existing template and skill files are skipped per-file and left untouched. With `--force`, every existing destination is replaced by the pack source (whole file, no backups); missing files are created normally.
- Re-running without `--force` skips docs that already contain the pack markers and docs identical to the pack source; hand edits inside the managed block are not auto-updated. With `--force`, docs with existing, dangling, or malformed markers are overwritten.
- Without `--force`, a dangling or malformed sentinel marker, or a missing pack source file, stops the installer before anything is written. Missing sources and invalid targets still fail preflight with `--force`.
- `--dry-run` previews every planned action (`create`, `merge`, `overwrite`, or `skip`).

### Harness notes

- opencode also discovers `.claude/skills/` and `.agents/skills/`; install into one of those instead if the target already uses it. Do not duplicate the same skill ID across them.
- If you vendor this pack inside the target (for example at `$TARGET/skills/`), you can point opencode at it by adding or merging into the target's `opencode.json`:

  ```json
  {
    "$schema": "https://opencode.ai/config.json",
    "skills": ["./skills"]
  }
  ```

  Never replace an existing `opencode.json`; merge the `skills` array. (This repository's own root `opencode.json` does this for `./skills`.) A `skills` entry is resolved from the active opencode working directory.
- `.claude/skills/` is also read by opencode and Copilot CLI, so it is the one common path if you deliberately want a single install for all three.
- Verify with `copilot skill list` or `/skills list`, inspect one with `/skills get workflow`, and run `/skills reload` in an active session after adding files (Copilot CLI). In Claude Code check `/skills` after installing; run `/reload-skills` if a newly added skill does not appear.

### Alternative: `gh skill install` (preview)

If your GitHub CLI supports the preview `gh skill` commands, it can copy all `skills/*/SKILL.md` skills from this repository into a harness's project scope (skills only; use the installer above for docs and templates):

```sh
gh skill install Jack-Wiebe/agent-skills --agent opencode --scope project --all
gh skill install Jack-Wiebe/agent-skills --agent github-copilot --scope project --all
gh skill install Jack-Wiebe/agent-skills --agent claude-code --scope project --all
```

- This is a preview feature; destinations may differ by harness and `gh` version (agents may share a project directory such as `.agents/skills/`). Inspect where files land and check for collisions before relying on it. It will not overwrite existing skills unless you pass `--force`; use `--force` only intentionally.
- For a local checkout, `gh skill install "$PACK" --from-local --agent opencode --scope project --all` is supported by current preview versions, but verify it on your `gh` version.

## Using the workflow

Once installed in a target project, start with the harness skill mechanism (in opencode, `@workflow` after a new session, or simply ask for project work and let inference route; in Copilot CLI/Claude Code, `/workflow`).

**Plan mode** and **Build mode** are opencode execution modes. **Discover**, **Dev**, **Testing**, and **Review** are workflow stages. A mode grants permission for a step; it does not choose the next stage. The user switches modes and approves each stage transition. Each stage can run in a fresh session: the handoff and the files it names are the sole authority, never prior chat. A new session reads the control block, active stage section, and named inputs in reading order, verifies the recorded branch, fixed Task base commit, and worktree baseline, and stops to ask on missing inputs or drift. Recorded approvals are historical; direct invocation of a stage skill is stage-entry consent, while every write needs fresh current-session approval. Stage handoffs are self-contained and a standalone Decisions record carries choices across sessions. Dev also records a task-specific Manual smoke checklist in the handoff, Testing verifies it, and Review finalizes it and prints it in chat after review with findings and the suggested commit message. The detailed gates, ownership, kickback routes, and handoff rules live in [`AGENTS.md`](AGENTS.md).

This detailed view expands the `Workflow at a glance` overview with Discover, stage gates, approvals, and kickback routes:

```mermaid
flowchart TD
    REQ["Request"] --> ROUTE["/workflow classifies the request"]
    ROUTE -->|"open-ended"| DISC["Discover: /discovery<br/>Plan mode; no writes"]
    ROUTE -->|"concrete change"| DEVP["Dev: /feature /bug /chore /refactor<br/>Plan mode"]
    ROUTE -->|"review request"| REQR["Direct review request"]

    DISC -->|"approved direction"| BL["Build mode: write backlog idea only<br/>no handoff file"]
    BL -.->|"user promotes idea"| DEVP

    DEVP -->|"Plan approved"| PW["Build mode: write Plan and handoff only"]
    PW --> G1["STOP: ask before implementation"]
    G1 -->|"fresh approval"| DEV["Dev implementation<br/>unit TDD + early static analysis"]
    DEV --> DH["Write Dev handoff + Checkpoint<br/>STOP: ask before Testing"]
    DH -->|"user approves /testing"| TEST["Testing: observable changes to criteria<br/>integration/E2E + full suite"]
    TEST -->|"product failure: ask to return to Dev"| DEV
    TEST -->|"pass"| TH["Write Testing handoff + Checkpoint<br/>STOP: ask before Review"]
    TH -->|"user approves /commit-review"| REV["Review: full handoff, criteria, static analysis"]
    REV -->|"implementation or static failure:<br/>ask to return to Dev"| DEV
    REV -->|"test evidence gap:<br/>ask to return to Testing"| TEST
    REV -->|"round recorded"| RH["Write Review round + Checkpoint<br/>STOP"]
    RH -.->|"optional PR review"| PROPT["/pr-review on active Task<br/>record round only after approval"]
    PROPT -->|"fix needed: ask to return to Dev"| DEV
    RH -->|"user confirms all review done"| DONE["Update completed.md<br/>clear index; delete handoff"]
    PROPT -->|"user confirms completion"| DONE

    REQR -->|"/commit-review"| REV
    REQR -->|"/pr-review"| PRIN["Incoming PR readiness<br/>report Ready or Not ready<br/>no PR or source edits"]
```

`planning/handoff.md` is the single active Task record. Backlog, in-progress, and completed files stay concise: the backlog keeps long-term ideas, in-progress points to the handoff, and completed records the user-confirmed outcome after the handoff is deleted. Target projects receive the template as `templates/planning/handoff.md`.

The workflow skills do not perform Git mutations or database migrations. The user retains control of mode switches, stage transitions, manual smoke tests, and commits.

## License

MIT © 2026 Jack Wiebe. See [`LICENSE`](LICENSE).
