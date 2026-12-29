# Agent workflow starter pack

A portable, human-approved workflow pack for AI coding agents. This pack is **opencode-first** and also documents installation for **GitHub Copilot CLI** and **Claude Code**.

- [`AGENTS.md`](AGENTS.md) — always-loaded rules for approval, planning, tracking, testing, review, handoff, hard Git/database limits, and the interactive question default.
- [`AGENT_SKILLS.md`](AGENT_SKILLS.md) — skill index and optional installed-only helpers.
- [`GLOSSARY.md`](GLOSSARY.md) — workflow vocabulary (Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, session todos) plus a project-domain section.
- `skills/` — eleven self-contained skills: `/workflow`, `/discovery`, `/feature`, `/bug`, `/chore`, `/refactor`, `/testing`, `/commit-review`, `/pr-review`, and manual-only `/setup-help` and `/audit-decisions`.
- `templates/` — optional starters for target projects: `planning/{backlog,in-progress,completed}.md`, `TESTING.md`, and `docs/adr/0000-template.md`.

This repository also keeps its own tracker in `planning/`, its installer/validator and tests in `scripts/` and `tests/`, and its testing guide in [`TESTING.md`](TESTING.md). Those are maintenance tooling for this pack; target projects receive the starter files from `templates/`.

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

The installer is a Python 3 standard-library script with no third-party dependencies. Run it from a local checkout of this pack, pointing at an existing target project directory.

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

Safety rules:

- By default, existing `AGENTS.md`, `AGENT_SKILLS.md`, or `GLOSSARY.md` are not overwritten. The installer appends a delimited block (`<!-- BEGIN agent-workflow-pack -->` … `<!-- END agent-workflow-pack -->`) after the existing content, preserving the file's line endings. For `GLOSSARY.md`, only the pack's `Workflow terms` section is appended so the target's `Project domain terms` stay intact. Review merged docs after installing, since project-specific rules and pack rules may need reconciling.
- By default, existing template and skill files are skipped per-file and left untouched. With `--force`, every existing destination is replaced by the pack source (whole file, no backups); missing files are created normally.
- Re-running without `--force` skips docs that already contain the pack markers and docs identical to the pack source; hand edits inside the managed block are not auto-updated. With `--force`, docs with existing, dangling, or malformed markers are overwritten.
- Without `--force`, a dangling or malformed sentinel marker, or a missing pack source file, stops the installer before anything is written. Missing sources and invalid targets still fail preflight with `--force`.
- `--dry-run` previews every planned action (`create`, `merge`, `overwrite`, or `skip`).

After installing, restart or start a new session in opencode (or reload skills in your harness) and verify a skill ID loads. See [`TESTING.md`](TESTING.md) for the smoke checklist.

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

Once installed in a target project, start with the harness skill mechanism (in opencode, `@workflow` after a new session, or simply ask for project work and let inference route; in Copilot CLI/Claude Code, `/workflow`). The normal flow is:

1. `workflow` routes to `discovery` for open-ended ideation/assessment, or to `feature`/`bug`/`chore`/`refactor` for concrete work.
2. The chosen skill applies the interview, plan approval, red-green TDD, tracking, and handoff rules from `AGENTS.md`.
3. After implementation, the required `testing` stage writes/updates integration and E2E tests (or documents an exemption for docs/config-only or no-integration/E2E-surface changes), runs the full test suite, and loops failures back to the originating skill; green evidence passes to `commit-review`.
4. Before handoff, `/commit-review` performs the read-only worktree review (testing-stage and static-analysis evidence plus a suggested Conventional Commits message), and you run the manual smoke-test checklist; `/pr-review` handles incoming PR readiness reviews.

The workflow skills do not perform Git mutations or database migrations. The user retains control of plan approval, manual smoke tests, and commits.

## License

MIT © 2026 Jack Wiebe. See [`LICENSE`](LICENSE).
