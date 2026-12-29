---
name: commit-review
description: Review all current worktree changes against the handoff and HEAD before commit, rerun configured static analysis, and always suggest a Conventional Commits message. Use for commit review, worktree review, or re-review; never edit source or Git, and record a review round only after approval.
---

# Commit review (Review stage)

Follow the hard limits, modes, stage gates, and handoff rules in root `AGENTS.md`, and read `GLOSSARY.md` when present. Loading this skill is not approval to write or execute checks. Run Review in an approved Build-mode step; even then, never edit source or Git files, never stage or commit, and never use autofix modes.

1. Read the complete `planning/handoff.md`, including the control block, approved Plan and criteria, every stage handoff, earlier review rounds, and the latest Checkpoint. If a grandfathered Task has no handoff, use its existing tracker Plan and Checkpoint instead and do not retrofit one. Read the full worktree against `HEAD`: use `git diff HEAD` for tracked changes and `git status --short` to identify untracked files, and inspect relevant surrounding code and configuration.
2. Verify the approved criteria, testing-stage evidence, and manual smoke-test checklist where available. Testing evidence is required: integration/E2E tests added or updated, or a documented exemption, plus full-suite commands/results. Missing required testing evidence is a finding that blocks handoff; do not substitute assumptions.
3. Rerun the configured static-analysis checks as the authoritative check, in check-only mode. Discover configured formatting/lint, type-checking, static-analysis, security/secret-scanning, and dependency/vulnerability tools from repository configs, manifests, CI, and docs. Also review the core categories: formatting/lint, type checking, security/secrets, and dependency/vulnerability. Record a compact line per configured tool or core category with status (`passed`, `failed`, `not configured`, `not run`, `unverified`) and command/config reference only — no raw logs. Unconfigured core categories are recommendations; failing configured checks or confirmed issues block handoff. Tool caches may be written; source changes are not allowed.
4. Report findings with severity, file and line, why the change is problematic, and the criterion or behavior at risk. Distinguish confirmed blockers from recommendations. Confirmed secrets, unmet acceptance criteria, and failing required checks block handoff. If there are no findings, say so and summarize the scope reviewed.
5. On failure, record the Review round and Checkpoint only in an approved Build-mode write, stop, and ask where to return:
   - implementation, spec, or static-analysis failure → Dev, then Testing, then re-review;
   - missing, flaky, or incorrect integration/E2E evidence → Testing, then re-review;
   - scope or acceptance-criteria change → Dev's planning gate with fresh approval;
   - missing setup or dependencies → user approval before changing setup.
6. Re-review reruns this skill against the same handoff, keeps prior findings and their disposition, and appends a new numbered round in the Review area. Do not overwrite earlier rounds.
7. Always include a suggested commit message, even with no findings. Use Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `test:`, or `refactor:`; imperative summary; optional short body noting tests and smoke status). Present it as an opening `---` horizontal rule, a blockquote banner with heading `> ## 📋 Suggested commit message` and a nested fenced `text` block inside the same blockquote (every commit-message line prefixed with `>`), then a closing `---` horizontal rule. The blockquote contains only the heading and nested fence, and the fence contains only the commit message; do not add a separate “Copy…” line. The message must contain no double quote (`"`) characters; use single quotes (`'...'`) or backticks where appropriate. Suggest it only; never stage or commit.
8. Report only: do not edit source, tests, tracker indexes, or Git. The only permitted write is appending a Review round to `planning/handoff.md`, after the user approves that write. Completion and deletion of the handoff remain with the user-confirmed completion step.

Findings within approved scope may be fixed and reviewed again; a scope change needs a new Plan.
