# Testing

This project requires testing for every feature, bug, and chore. Every approved plan includes a test approach; every handoff includes test results and a manual smoke-test checklist.

## Automated checks

- Code changes add or extend unit tests in small red-green TDD slices during implementation.
- After implementation, the required testing stage adds or updates integration and E2E tests for code/runtime changes. Docs/config-only changes or changes with no integration/E2E surface record an explicit exemption and use deterministic checks plus the manual smoke checklist. Run the full automated test suite and record exact commands/results; failures return to the implementation workflow for fixes before review.
- Code changes run the project's configured formatting/lint, type-checking, static-analysis, security/secret-scanning, and dependency/vulnerability checks; include statuses/evidence in handoff. If a tool is not configured, note that gap instead of claiming it passed.
- Docs/config-only changes use deterministic checks where available (validator, static checks, link checks). Do not contrive assertions for prose.
- If no executable or automated check is possible, the plan and handoff state why and name the concrete check or verification that replaces it.

Commands for this project:

```sh
# Example project-specific commands — replace with this project's commands
# <test command>
# <format/lint command>
# <type-check or static-analysis command>
# <security/dependency scan command>
# <build command>
```

## Manual smoke-test checklist

Provide one after every feature, bug, or chore. Each item should name a concrete user action or command, the expected result, and whether it passed.

| # | Action or command | Expected result | Result |
|---|---|---|---|
| 1 | [e.g. install into a fresh target] | [files copied, no overwrite of existing files] | [ ] |
| 2 | [e.g. trigger the changed behavior] | [observable outcome] | [ ] |
| 3 | [e.g. check harness skill discovery] | [skill listed and loads] | [ ] |
