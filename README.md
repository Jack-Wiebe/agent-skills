# Agent workflow starter pack

This folder contains portable Copilot CLI instructions and project skills:

- `AGENTS.md` — copy to the project root for the approval, planning, tracking, and Git rules.
- `AGENT_SKILLS.md` — copy beside `AGENTS.md` as the skill index.
- `skills/` — copy its contents to the project's `.github/skills/` directory.

## Install in a project

From the directory containing this `agents/` folder, run:

```bash
cp agents/AGENTS.md /path/to/project/AGENTS.md
cp agents/AGENT_SKILLS.md /path/to/project/AGENT_SKILLS.md
mkdir -p /path/to/project/.github/skills
cp -R agents/skills/. /path/to/project/.github/skills/
```

Copilot CLI discovers project-local skills under `.github/skills/`. Each skill folder contains a `SKILL.md`. Review the copied guidance and adapt it to the project before use.

The starter pack is self-contained and does not require Matt Pocock's plugin. If the plugin is installed in your personal Copilot environment, its skills remain available across projects as optional helpers; there is no need to copy them into each project.

## Using skills

In the interactive CLI, invoke a skill as `/<skill-name> [task context]`; use the project workflows directly or start with `/workflow`. Use `/skills list` to check discovered skills. In the shell, `copilot skill list` lists installed skills. Project skills can also be added with `copilot skill add --project <path-to-SKILL.md>`. Skill availability and plugin names vary across machines.

The workflow skills do not perform Git mutations. The user retains control of plan approval, manual smoke tests, and commits.
