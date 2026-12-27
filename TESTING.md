# Testing this pack

The pack requires testing for every feature, bug, and chore. Executable changes add or extend automated tests in red-green TDD slices; docs/config-only changes use deterministic checks (validator, link/frontmatter checks) plus the manual smoke checklist below. No third-party dependencies are needed.

## Automated checks

Run from the repository root:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_skills.py
```

The test suite covers the pack validator (`tests/test_validate_skills.py`) and installer (`tests/test_install.py`):

- installs into a fresh target for each harness mapping (opencode, Copilot CLI, Claude Code);
- validates required existing-directory `--target`, harness choices, invalid input, and paths with spaces;
- checks `--dry-run` writes nothing and previews create/merge/skip actions and merged blocks;
- checks sentinel doc merging (existing content first, LF/CRLF/newline handling, GLOSSARY `Workflow terms` only), idempotent re-runs, per-file skips, dangling-marker and missing-source preflight errors with zero target changes;
- checks `--force` overwrites existing docs/templates/skills with pack bytes, removes prior markers/custom content, bypasses dangling markers, previews `overwrite:` in dry-run without writing, reports overwritten counts, and still fails preflight on missing sources;
- verifies `planning/`, `opencode.json`, and unrelated target files stay untouched.

The validator (`scripts/validate_skills.py`, Python standard library only) checks:

- every `skills/*` folder has a `SKILL.md`;
- frontmatter has non-empty `name` and `description`;
- `name` is lowercase kebab-case, 1–64 characters, and matches its folder;
- `description` is at most 1024 characters;
- no duplicate skill names/IDs (case-insensitive) exist across skills;
- internal relative Markdown links resolve (links in fenced/inline code are ignored);
- every `skills/*` folder is listed as `/<skill>` in both `AGENT_SKILLS.md` and `README.md`.

CI runs both commands on push and pull request via `.github/workflows/validate.yml` on Ubuntu, Windows, and macOS (Python 3 standard library only; no migrations or Git mutation).

## Manual smoke checklist

Smoke tests are run by the user; agents must supply a checklist after every feature, bug, or chore and never commit or stage the results. For changes to this pack, cover installer fresh/existing targets and the affected harness smoke checks:

| # | Action or command | Expected result | Result |
|---|---|---|---|
| 1 | Create an empty temp target and run `python3 scripts/install.py --target <target> --dry-run` | Planned creates are printed with no merge/skip; target remains empty | [ ] |
| 2 | Run `python3 scripts/install.py --target <target>` on the fresh target | `AGENTS.md`, `AGENT_SKILLS.md`, `GLOSSARY.md`, templates, and 8 skills under `.opencode/skills/` are created; no `planning/`; `opencode.json` absent | [ ] |
| 3 | Re-run the same install command | Every action is skipped and files are unchanged (`Created: 0`) | [ ] |
| 4 | In a target with existing `AGENTS.md` and `GLOSSARY.md` (with project domain terms), run the installer | Existing content stays first; sentinel block appended after it; GLOSSARY `Workflow terms` appended once with existing domain terms intact | [ ] |
| 5 | In a target whose `AGENTS.md` has only `<!-- BEGIN agent-workflow-pack -->`, run the installer | Non-zero error naming the file/marker; target unchanged (no other files created) | [ ] |
| 6 | In a target with existing `templates/TESTING.md` and skill file, run the installer | Existing files are untouched and reported skipped; missing files are created | [ ] |
| 7 | In a target with existing docs (including a sentinel block/custom text), template, and skill file, run `python3 scripts/install.py --target <target> --force --dry-run` | Prints `overwrite:` for existing files and `create:` for missing; target files unchanged | [ ] |
| 8 | Run `python3 scripts/install.py --target <target> --force` | Existing docs/templates/skills are replaced byte-for-byte with pack sources (markers/custom edits removed); summary shows `Overwritten:` count; unrelated files untouched | [ ] |
| 9 | On Windows, run `py -3 scripts\install.py --target <target> --dry-run`, then a fresh install | Same planned actions and created files as Linux/macOS | [ ] |
| 10 | Start a new opencode session in this repo after root `opencode.json` loads | The 8 pack skills are advertised; mentioning `@workflow` or `@feature` loads the skill | [ ] |
| 11 | In opencode, send an ideation prompt such as "let's ideate on the next phase" and trigger "Dig deeper (pros/cons)" (repeat 2–3 times, including the model where this previously failed) | `discovery` is inferred/loaded read-only; visible chat Markdown pros/cons covering every presented option appears **before** the picker reappears; the re-displayed picker repeats the same questions/options/order/labels including the Dig deeper option | [ ] |
| 12 | In Copilot CLI, after installing skills per README, run `copilot skill list` or `/skills list` | The 8 pack skills appear; `/skills get workflow` points to the installed skill | [ ] |
| 13 | In Claude Code, after installing skills to `.claude/skills/`, run `/skills` (or `/reload-skills`) | The 8 pack skills appear; a collision warning is investigated if a personal skill has the same name | [ ] |
| 14 | Ask for `/pre-commit-review` on a worktree with changes and no changes; check `/pr-review` with missing criteria | Pre-commit review is read-only; suggested commit message appears under `### Suggested commit message` in a standalone `text` code block with no double quote characters (single quotes/backticks only); PR review asks for task title/criteria instead of inventing a planning ID or criteria | [ ] |
| 15 | Clean up the throwaway target directories | No repository files or Git history were mutated by install/smoke steps | [ ] |

Known limits: skill inference is model judgment rather than deterministic routing, harness discovery paths/versions can change, and `gh skill install` is a preview feature whose destinations should be verified on your `gh` version.
