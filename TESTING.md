# Testing this pack

The pack requires testing for every feature, bug, and chore. Executable changes add or extend automated tests in red-green TDD slices; docs/config-only changes use deterministic checks (validator, link/frontmatter checks) plus the manual smoke checklist below. No third-party dependencies are needed.

## Automated checks

Run from the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_skills.py
```

The validator (`scripts/validate_skills.py`, Python standard library only) checks:

- every `skills/*` folder has a `SKILL.md`;
- frontmatter has non-empty `name` and `description`;
- `name` is lowercase kebab-case, 1–64 characters, and matches its folder;
- `description` is at most 1024 characters;
- no duplicate skill names/IDs (case-insensitive) exist across skills;
- internal relative Markdown links resolve (links in fenced/inline code are ignored);
- every `skills/*` folder is listed as `/<skill>` in both `AGENT_SKILLS.md` and `README.md`.

CI runs both commands on push and pull request via `.github/workflows/validate.yml` (Python 3 standard library only; no migrations or Git mutation).

## Manual smoke checklist

Smoke tests are run by the user; agents must supply a checklist after every feature, bug, or chore and never commit or stage the results. For changes to this pack, cover a fresh target directory and an existing-file target directory, then check the affected harness(es):

| # | Action or command | Expected result | Result |
|---|---|---|---|
| 1 | Copy the pack files into a fresh target following README, using opencode `.opencode/skills/` | `AGENTS.md`, `AGENT_SKILLS.md`, `GLOSSARY.md`, `templates/`, and all 8 skill folders are created | [ ] |
| 2 | Re-run the README copy commands against a target that already has an `AGENTS.md` and one installed skill | Existing files are left untouched; commands report "Exists, skipped (merge manually)" | [ ] |
| 3 | Start a new opencode session in this repo after root `opencode.json` loads | The 8 pack skills are advertised; mentioning `@workflow` or `@feature` loads the skill | [ ] |
| 4 | In opencode, send an ideation prompt such as "let's ideate on the next phase" | The harness infers/loads `discovery` (or `@discovery` can be used explicitly), and it stays read-only | [ ] |
| 5 | In opencode, trigger a workflow question and choose "Dig deeper (pros/cons)" | Pros/cons are shown for each option and the same question picker is redisplayed | [ ] |
| 6 | In Copilot CLI, after installing per README, run `copilot skill list` or `/skills list` | The 8 pack skills appear; `/skills get workflow` points to the installed skill | [ ] |
| 7 | In Claude Code, after installing to `.claude/skills/`, run `/skills` (or `/reload-skills`) | The 8 pack skills appear; a collision warning is investigated if a personal skill has the same name | [ ] |
| 8 | Ask for `/pre-commit-review` (or follow `skills/pre-commit-review/SKILL.md`) on a worktree with changes and no changes | Report is read-only and always includes a Conventional Commits suggestion; no Git mutation | [ ] |
| 9 | Check `/pr-review` with missing criteria | It asks for the task title and approved criteria instead of inventing a "planning ID" or criteria | [ ] |
| 10 | Clean up the throwaway target directory | No repository files or Git history were mutated by install/smoke steps | [ ] |

Known limits: skill inference is model judgment rather than deterministic routing, harness discovery paths/versions can change, and `gh skill install` is a preview feature whose destinations should be verified on your `gh` version.
