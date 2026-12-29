# Testing this pack

The pack requires testing for every feature, bug, chore, and refactor. Executable changes add or extend automated tests in red-green TDD slices; docs/config-only changes use deterministic checks (validator, link/frontmatter checks) plus the manual smoke checklist below. No third-party dependencies are needed.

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
- validates optional `disable-model-invocation` frontmatter as `true` or `false` (case-insensitive), reporting invalid values;
- verifies `planning/`, `opencode.json`, and unrelated target files stay untouched.

The validator (`scripts/validate_skills.py`, Python standard library only) checks:

- every `skills/*` folder has a `SKILL.md`;
- frontmatter has non-empty `name` and `description`;
- `name` is lowercase kebab-case, 1–64 characters, and matches its folder;
- `description` is at most 1024 characters;
- optional `disable-model-invocation` is `true` or `false` when present;
- no duplicate skill names/IDs (case-insensitive) exist across skills;
- internal relative Markdown links resolve (links in fenced/inline code are ignored);
- every `skills/*` folder is listed as `/<skill>` in both `AGENT_SKILLS.md` and `README.md`.

CI runs both commands on push and pull request via `.github/workflows/validate.yml` on Ubuntu, Windows, and macOS (Python 3 standard library only; no migrations or Git mutation).

The Plan/Build mode gates, Discover/Dev/Testing/Review handoff flow, Review static-analysis execution, kickback routes, and completion cleanup are instruction-only and are verified by the manual smoke rows below.

## Manual smoke checklist

Smoke tests are run by the user; agents must supply a checklist after every feature, bug, chore, or refactor and never commit or stage the results. For changes to this pack, cover installer fresh/existing targets and the affected harness smoke checks:

| # | Action or command | Expected result | Result |
|---|---|---|---|
| 1 | Create an empty temp target and run `python3 scripts/install.py --target <target> --dry-run` | Planned creates are printed with no merge/skip; target remains empty | [ ] |
| 2 | Run `python3 scripts/install.py --target <target>` on the fresh target | `AGENTS.md`, `AGENT_SKILLS.md`, `GLOSSARY.md`, templates (including `templates/planning/handoff.md`), and 11 skills under `.opencode/skills/` are created (including `refactor/SKILL.md`, `setup-help/SKILL.md`, and `audit-decisions/SKILL.md`); no `planning/`; `opencode.json` absent | [ ] |
| 3 | Re-run the same install command | Every action is skipped and files are unchanged (`Created: 0`) | [ ] |
| 4 | In a target with existing `AGENTS.md` and `GLOSSARY.md` (with project domain terms), run the installer | Existing content stays first; sentinel block appended after it; GLOSSARY `Workflow terms` appended once with existing domain terms intact | [ ] |
| 5 | In a target whose `AGENTS.md` has only `<!-- BEGIN agent-workflow-pack -->`, run the installer | Non-zero error naming the file/marker; target unchanged (no other files created) | [ ] |
| 6 | In a target with existing `templates/TESTING.md` and skill file, run the installer | Existing files are untouched and reported skipped; missing files are created | [ ] |
| 7 | In a target with existing docs (including a sentinel block/custom text), template, and skill file, run `python3 scripts/install.py --target <target> --force --dry-run` | Prints `overwrite:` for existing files and `create:` for missing; target files unchanged | [ ] |
| 8 | Run `python3 scripts/install.py --target <target> --force` | Existing docs/templates/skills are replaced byte-for-byte with pack sources (markers/custom edits removed); summary shows `Overwritten:` count; unrelated files untouched | [ ] |
| 9 | On Windows, run `py -3 scripts\install.py --target <target> --dry-run`, then a fresh install | Same planned actions and created files as Linux/macOS | [ ] |
| 10 | Start a new opencode session in this repo after root `opencode.json` loads | The 9 model-invocable pack skills are advertised; mentioning `@workflow`, `@feature`, `@refactor`, `@testing`, or `@commit-review` loads the skill; manual-only `setup-help` and `audit-decisions` are hidden from the model list but explicit `@setup-help` and `@audit-decisions` load them | [ ] |
| 11 | In opencode, invoke `@setup-help` for a small setup, complete one step, then send a plain setup request such as "help me set up Vercel" without naming setup-help | `@setup-help` guides with one Current step, `----`, and numbered Still remaining (max 8 headline-only items); next reply advances/updates; setup-complete message at end; no state-changing/Git/DB/deploy commands executed by the model; the plain request does not auto-invoke setup-help | [ ] |
| 12 | After a feature or discovery session in opencode, invoke `@audit-decisions`; review the output and handoff; decline any handoff file offer, then test explicit approval with a chosen path; also send a plain prompt asking to audit decisions without naming audit-decisions | Report lists only uncertain important decisions with decision, 0-100% confidence, why unsure, alternatives, and revisit step, plus a clearly delimited `## Decision audit handoff` section; no files/Git/DB changes by default; declining save writes nothing; explicit approval with a path writes only that handoff file; the plain prompt does not auto-invoke audit-decisions | [ ] |
| 13 | In opencode, send an ideation prompt such as "let's ideate on the next phase" and trigger "Dig deeper (pros/cons)" (repeat 2–3 times, including the model where this previously failed) | `discovery` is inferred/loaded in Plan mode without writes; visible chat Markdown pros/cons covering every presented option appears **before** the picker reappears; the re-displayed picker repeats the same questions/options/order/labels including the Dig deeper option | [ ] |
| 14 | In opencode, send a large cross-cutting behavior-preserving refactor request, a small local cleanup request, a borderline change, and a refactor request that would change behavior | `/workflow` routes large/cross-cutting to `/refactor` and small/local to `/chore`; borderline asks a focused question with picker; `/refactor` plan requires impact/dependency map, behavior invariants, baseline characterization tests, ordered verified slices/checkpoints, rollback/recovery notes for high-risk or irreversible slices, static-analysis/test/smoke evidence; behavior-change request stops and reclassifies to `/feature` | [ ] |
| 15 | In Copilot CLI, after installing skills per README, run `copilot skill list` or `/skills list` | All 11 pack skills are discovered; `/skills get workflow` points to the installed skill; `setup-help` and `audit-decisions` are manual-only and not auto-invoked by description prompts | [ ] |
| 16 | In Claude Code, after installing skills to `.claude/skills/`, run `/skills` (or `/reload-skills`) | All 11 pack skills are available; `/setup-help` and `/audit-decisions` are manual-only/not auto-invoked; a collision warning is investigated if a personal skill has the same name | [ ] |
| 17 | In opencode, run `@discovery` on an open-ended question, approve a direction, then switch to Build mode and approve only the backlog write; then promote the idea into Dev | Discover makes no writes in Plan mode; the Build step adds one concise backlog idea/summary and no Plan or `planning/handoff.md`; promotion creates `planning/handoff.md` from the template with Discover filled and points `in-progress.md` at it; no successor skill loads automatically and the agent stops to ask | [ ] |
| 18 | In opencode, run `/feature` (or `/bug`/`/chore`/`/refactor`) through Plan approval, the Build-mode plan write, and a fresh approval to implement | Plan approval permits writing only the approved Plan, Slices, and handoff (no source or test edits); implementation starts only after fresh permission, uses unit red-green TDD and early configured static analysis, records observable changes and criteria, updates Dev/Checkpoint, and stops to ask before `/testing`; no automatic stage switch | [ ] |
| 19 | Enter `/testing` in approved Build mode for a code change, a deliberately failing product test, and a docs-only change | Testing reads the control block, Plan/criteria, and Dev Handoff to Testing rather than the full handoff; records a coverage map per observable change and criterion with integration/E2E tests or documented exemptions; edits tests only; runs the full suite without static analysis; product failures stop and ask to return to Dev; green records Testing handoff and stops before `/commit-review` | [ ] |
| 20 | Run `/commit-review` on a dirty worktree in this repo (no configured static-analysis tools) and, if available, a repo with configured lint/typecheck tools; re-review after a fix; run `/pr-review` with an active handoff and with missing criteria | Review reads the full handoff, verifies criteria/testing/smoke evidence, and reruns configured static analysis in check-only mode with no autofix, source, or Git edits; matches statuses to configured tools or `not configured` recommendations with command/config references and no raw logs; implementation/static failures route to Dev, test evidence gaps to Testing; writes its round only after approval and re-review appends a numbered round; PR review reports before writing, records only after approval, asks for missing criteria, and completion waits | [ ] |
| 21 | Ask for `/commit-review` on a worktree with changes and no changes, including a suggested commit message | Review reports findings and always suggests a Conventional Commits message between opening and closing `---` rules as a blockquote banner with `> ## 📋 Suggested commit message` and a nested blockquoted fenced `text` block containing only the commit message, with no double quote characters (single quotes/backticks only) and a clean rendered copy; missing required evidence blocks handoff | [ ] |
| 22 | In opencode, complete a Task after all chosen review and confirm completion; also try parking a Task | Before confirmation the handoff remains and the Task is not completed; after confirmation `completed.md` records a concise outcome/verification without an archive link, `in-progress.md` is cleared, and `planning/handoff.md` is deleted; parking records a concise backlog entry/Checkpoint and removes the handoff; no archive directory or per-stage files exist | [ ] |
| 23 | View the README workflow diagram on GitHub and in a local Markdown preview | The Mermaid main cycle renders with Discover/Dev/Testing/Review, explicit STOP gates, failure returns, and the side review lanes; no raw diagram source appears in a supported renderer | [ ] |
| 24 | Clean up the throwaway target directories | No repository files or Git history were mutated by install/smoke steps | [ ] |

Known limits: skill inference is model judgment rather than deterministic routing, harness discovery paths/versions can change, and `gh skill install` is a preview feature whose destinations should be verified on your `gh` version.
