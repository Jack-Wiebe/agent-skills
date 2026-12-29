---
name: commit-review
description: Perform a read-only review of all current worktree changes against HEAD before commit and always suggest a Conventional Commits message. Use when the user requests a commit review or working-tree review, or asks whether changes are ready to commit; report only and never mutate files or Git.
---

# Commit review

Review the full worktree against `HEAD`, including staged, unstaged, and untracked files. Follow the hard limits in `AGENTS.md`: use only read-only Git commands and never edit files or perform Git mutations.

- Use `git diff HEAD` for tracked changes and `git status --short` to identify untracked files; read untracked files as part of the review.
- Inspect relevant surrounding code, then compare the changes with the approved plan and acceptance criteria, including required testing evidence and the manual smoke-test checklist.
- **Testing-stage evidence (required):** verify that the `/testing` stage passed for this task: integration and E2E tests were added or updated (or a documented exemption exists for docs/config-only or no-integration/E2E-surface changes), and the full test suite was run with recorded commands/results. Missing required testing evidence is a gap/blocker and blocks handoff; do not substitute assumptions for evidence.
- **Static analysis (discovery-first + core categories):** inspect repository configs, manifests, CI, and docs for configured formatting/lint, type-checking, static-analysis, security/secret-scanning, and dependency/vulnerability tools and commands. Also review the core categories: formatting/lint, type checking, security/secrets, and dependency/vulnerability. Do **not** execute static-analysis tools or modify files; inspect existing evidence only (CI output, handoff, test/static-analysis logs).
- **Statuses and blocking:** a failing configured check or confirmed static-analysis issue blocks handoff. A configured check with no evidence is `not run` or `unverified`: treat it as a gap that blocks readiness when the approved plan or `TESTING.md` requires it; otherwise note it as unverified. Report unconfigured core categories as recommendations, not blockers.
- **Compact static-analysis evidence summary:** include a short section with one compact line per relevant configured tool/core category (or a concise grouped line) showing status (`passed`, `failed`, `not configured`, `not run`, `unverified`) and command/config reference only—no raw tool logs. Put detailed findings in the normal findings list with severity and file/command references.
- Report only. When findings exist, prioritize actionable findings with severity, file and line, why the change is problematic, and the criterion or behavior at risk. Distinguish confirmed blockers from recommendations.
- Confirmed secrets, unmet acceptance criteria, and failing required checks block handoff. Do not report speculative concerns as confirmed facts. If there are no findings, state that and summarize the scope reviewed.
- **Always include a suggested commit message**, even when there are no findings. Use Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `test:`, or `refactor:` prefix, imperative summary, optional short body noting tests and smoke status). Present it in this format: an opening `---` horizontal rule, a blockquote banner with heading `> ## 📋 Suggested commit message` and a nested fenced `text` block inside the same blockquote (every commit-message line prefixed with `>`), then a closing `---` horizontal rule. The blockquote contains only the heading and nested fence, and the fence contains only the commit message; do not add a separate “Copy…” line. The entire commit message must contain no double quote (`"`) characters; use single quotes (`'...'`) when quoting, or backticks where appropriate. Suggest it only; never stage or commit.

Findings within the approved scope may be fixed and reviewed again; a scope change needs a new plan.
