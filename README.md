# Agent workflow starter pack

A portable, human-approved workflow pack for AI coding agents. This pack is **opencode-first** and also documents installation for **GitHub Copilot CLI** and **Claude Code**.

- [`AGENTS.md`](AGENTS.md) — always-loaded rules for approval, planning, tracking, testing, review, handoff, hard Git/database limits, and the interactive question default.
- [`AGENT_SKILLS.md`](AGENT_SKILLS.md) — skill index and optional installed-only helpers.
- [`GLOSSARY.md`](GLOSSARY.md) — workflow vocabulary (Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, session todos) plus a project-domain section.
- `skills/` — eight self-contained workflow skills: `/workflow`, `/discovery`, `/feature`, `/bug`, `/chore`, `/testing`, `/pre-commit-review`, `/pr-review`.
- `templates/` — optional starters for target projects: `planning/{backlog,in-progress,completed}.md`, `TESTING.md`, and `docs/adr/0000-template.md`.

This repository also keeps its own tracker in `planning/`, its validator/tests in `scripts/` and `tests/`, and its testing guide in [`TESTING.md`](TESTING.md). Those are maintenance tooling for this pack; target projects receive the starter files from `templates/`.

## How harnesses consume and choose skills

All three harnesses follow the Agent Skills pattern: a skill folder contains `SKILL.md` with YAML frontmatter (`name`, `description`) and a Markdown body. At session startup or before model steps, the harness advertises the skill IDs/names and **descriptions**; the body loads only when the skill is chosen (by the model based on the description or by explicit user invocation).

- Descriptions in this pack contain concrete trigger phrases (for example, "ideate", "grill an idea", "fix this bug", "pre-commit review"). That is what lets a harness infer a route such as "let's ideate" → `discovery`.
- **Loading a skill is not approval for its work.** Every skill body still requires the plan/interview/approval gates from `AGENTS.md`.
- Inference is model judgment, not deterministic routing. For a guaranteed route, mention the skill explicitly (`@skill-id` in opencode; `/skill-name` where the harness maps skills to slash commands).

| Harness | Project skill locations | User-level locations | Explicit invocation | Check availability |
|---|---|---|---|---|
| **opencode** (primary) | `.opencode/skills/` (native), `.claude/skills/`, `.agents/skills/`; or a `skills` array in `opencode.json` (e.g. `"skills": ["./skills"]`) | `~/.config/opencode/skills/`, `~/.claude/skills/`, `~/.agents/skills/` | `@skill-id` mention, or let the model load it via its skill tool from the description (no `/skill-name` command needed) | Ask the model to list/load a skill, or use `@skill-id`; IDs come from the file path (`.opencode/skills/<id>/SKILL.md` → ID `<id>`) |
| **GitHub Copilot CLI** | `.github/skills/`, `.claude/skills/`, `.agents/skills/` | `~/.copilot/skills/`, `~/.agents/skills/` | `/skill-name` in the prompt; Copilot also loads skills based on descriptions | `/skills list`, `/skills get <name>`, `/skills reload`; `copilot skill list` |
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` | `/skill-name`; Claude also auto-invokes based on descriptions | `/skills`, `/reload-skills` |

### Names and precedence notes

Skill names are intentionally kept short (`bug`, `feature`, `chore`, `testing`, `discovery`, `workflow`, `pre-commit-review`, `pr-review`). Generic names can collide with personal, plugin, or bundled skills:

- **opencode:** IDs are path-derived and case-sensitive. Later/higher-precedence sources win: project `.opencode/skills/` overrides `.claude/skills/`, `.agents/skills/`, and global sources; explicit `skills` entries in config are highest priority. Avoid duplicate IDs unless you intend to override.
- **Copilot CLI:** folder names must be lowercase with hyphens and match frontmatter `name`; check `/skills get <name>` to see which location supplied a skill.
- **Claude Code:** personal `~/.claude/skills/` overrides project `.claude/skills/` on the same name (enterprise above both); bundled skills can be replaced unless reserved. Check `/skills` if the wrong one loads.

### Supported scope

Paths and behavior were checked against **opencode 2.1.2** (primary), **GitHub Copilot CLI 1.0.125**, and **Claude Code 2.1.346**. Harness discovery rules and frontmatter fields change across versions; re-check your harness's skill list after installing and see [`TESTING.md`](TESTING.md) for the manual smoke checklist.

## Install in a project

Run from the directory containing this pack. The commands below are **safe by default**: they skip any existing destination and tell you to merge instead of overwriting. Set the paths for your machine:

```sh
PACK=/path/to/agent-skills
TARGET=/path/to/project

copy_if_absent() {
  src=$1
  dest=$2
  if [ -e "$dest" ]; then
    printf 'Exists, skipped (merge manually): %s\n' "$dest"
  else
    mkdir -p "$(dirname "$dest")"
    cp -R "$src" "$dest"
  fi
}

copy_if_absent "$PACK/AGENTS.md" "$TARGET/AGENTS.md"
copy_if_absent "$PACK/AGENT_SKILLS.md" "$TARGET/AGENT_SKILLS.md"
copy_if_absent "$PACK/GLOSSARY.md" "$TARGET/GLOSSARY.md"
copy_if_absent "$PACK/templates" "$TARGET/templates"
```

If `AGENTS.md`, `AGENT_SKILLS.md`, or `GLOSSARY.md` already exists in the target, do not replace it. Merge the workflow rules, skill index, and `Workflow terms` section into the existing files. For `GLOSSARY.md`, keep the target's project-domain terms and add the workflow definitions from this pack. Do not copy this repository's own `planning/` tracker into a target project; target projects initialize their own planning files only after approval, using `templates/planning/` as starters.

### opencode (primary)

```sh
SKILLS_DIR="$TARGET/.opencode/skills"
for skill in "$PACK"/skills/*/; do
  skill="${skill%/}"
  copy_if_absent "$skill" "$SKILLS_DIR/$(basename "$skill")"
done
```

- opencode also discovers `.claude/skills/` and `.agents/skills/`; install into one of those instead if the target already uses it. Do not duplicate the same skill ID across them.
- If you vendor this pack inside the target (for example at `$TARGET/skills/`), you can point opencode at it by adding or merging into the target's `opencode.json`:

  ```json
  {
    "$schema": "https://opencode.ai/config.json",
    "skills": ["./skills"]
  }
  ```

  Never replace an existing `opencode.json`; merge the `skills` array. (This repository's own root `opencode.json` does this for `./skills`.) A `skills` entry is resolved from the active opencode working directory.
- Restart opencode or start a new session after installing or changing `opencode.json`, then verify a skill ID appears/loads (for example `@workflow`).

### GitHub Copilot CLI

```sh
SKILLS_DIR="$TARGET/.github/skills"
for skill in "$PACK"/skills/*/; do
  skill="${skill%/}"
  copy_if_absent "$skill" "$SKILLS_DIR/$(basename "$skill")"
done
```

- `.github/skills/` is the Copilot-native project path; `.claude/skills/` and `.agents/skills/` are also read by Copilot CLI. Personal skills can go in `~/.copilot/skills/` or `~/.agents/skills/`.
- Verify with `copilot skill list` or `/skills list`, and inspect one with `/skills get workflow`. Run `/skills reload` in an active session after adding files.

### Claude Code

```sh
SKILLS_DIR="$TARGET/.claude/skills"
for skill in "$PACK"/skills/*/; do
  skill="${skill%/}"
  copy_if_absent "$skill" "$SKILLS_DIR/$(basename "$skill")"
done
```

- `.claude/skills/` is also read by opencode and Copilot CLI, so it is the one common path if you deliberately want a single install for all three.
- Claude Code also loads `.claude/skills/` from parent directories up to the repo root, nested working directories, and `~/.claude/skills/`. Check `/skills` after installing; run `/reload-skills` if a newly added skill does not appear.

### Alternative: `gh skill install` (preview)

If your GitHub CLI supports the preview `gh skill` commands, it can copy all `skills/*/SKILL.md` skills from this repository into a harness's project scope:

```sh
gh skill install Jack-Wiebe/agent-skills --agent opencode --scope project --all
gh skill install Jack-Wiebe/agent-skills --agent github-copilot --scope project --all
gh skill install Jack-Wiebe/agent-skills --agent claude-code --scope project --all
```

- This is a preview feature; destinations may differ by harness and `gh` version (agents may share a project directory such as `.agents/skills/`). Inspect where files land and check for collisions before relying on it. It will not overwrite existing skills unless you pass `--force`; use `--force` only intentionally.
- For a local checkout, `gh skill install "$PACK" --from-local --agent opencode --scope project --all` is supported by current preview versions, but verify it on your `gh` version.

## Using the workflow

Once installed in a target project, start with the harness skill mechanism (in opencode, `@workflow` after a new session, or simply ask for project work and let inference route; in Copilot CLI/Claude Code, `/workflow`). The normal flow is:

1. `workflow` routes to `discovery` for open-ended ideation/assessment, or to `feature`/`bug`/`chore` for concrete work.
2. The chosen skill applies the interview, plan approval, testing, tracking, and review rules from `AGENTS.md`.
3. Before handoff, run the automated checks, provide a manual smoke-test checklist, and include a suggested Conventional Commits message; `/pre-commit-review` does this read-only for worktree changes.

The workflow skills do not perform Git mutations or database migrations. The user retains control of plan approval, manual smoke tests, and commits.

## License

MIT © 2026 Jack Wiebe. See [`LICENSE`](LICENSE).
