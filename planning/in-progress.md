# In progress

Exactly one active Task belongs here. Definitions for Backlog, Phase, Task, Plan, Slice, Dependency, Checkpoint, and session todos live in `../GLOSSARY.md`.

## Task: Staged handoffs and Plan/Build gates

- **Classification:** feature
- **Phase:** None (standalone task)
- **Status:** Awaiting user confirmation
- **Approved plan:** Replace automatic lifecycle progression with four user-gated stages: Discover, Dev, Testing, Review. Use Plan mode and Build mode as the harness modes. One active handoff file at `planning/handoff.md`, created from `templates/planning/handoff.md`, is the active Task record with a control block and Discover/Dev/Testing/Review areas. Backlog stores long-term ideas, including approved discovery outcomes; promotion starts the handoff. In-progress becomes a short index and completed stores the post-confirmation summary; delete the handoff after confirmation, with no archive. Plan approval permits writing only the approved Plan and handoff; fresh approval authorizes execution. No skill loads its successor; every stage stops and asks. Dev owns planning, unit TDD, implementation, and early static analysis. Testing owns integration/E2E coverage mapped per observable change and acceptance criterion, with documented exemptions. Review reruns configured static analysis as the authoritative check, verifies the handoff chain, and reports failures back to Dev or Testing; re-review reruns `/commit-review` and appends a round. `/pr-review` records its round only after approval. Stage reading is selective; only Review reads the full handoff. Update the whole pack consistently, leave current and historical tracker records untouched, and add the README Mermaid diagram. Full approved plan is recorded in the session and summarized here.
- **Acceptance criteria:** (1) GLOSSARY defines Discover, Dev, Testing, Review, Handoff, and the stage/mode distinction while keeping Plan as an artifact; (2) one active handoff at `planning/handoff.md` with control block, fixed stage areas, concise next-stage handoffs, and latest Checkpoint; (3) planner/tracker model matches indexes/summaries with no archive or per-stage files; (4) skills stop and ask between stages and split plan-write approval from execution approval; (5) Dev/Testing/Review responsibilities and kickback routes agree across AGENTS, skills, and templates; (6) Dev runs early static analysis and Review reruns it authoritatively without source/Git edits; (7) discovery persists no handoff file before promotion; (8) review and PR-review rounds are recorded only after approval, and completion deletes the handoff only after user confirmation; (9) README has a Mermaid main-cycle-plus-side-lanes diagram and no duplicated lifecycle prose; (10) AGENT_SKILLS remains a trigger index; (11) no stale auto-progression or four-file/archive language remains in live docs; (12) existing validator and test suite pass.
- **Approved test approach:** Docs/template-only change with explicit no-integration/E2E exemption. Run validator, full unittest suite, `git diff --check`, stale-wording searches, installer dry-run for the new template, Mermaid render check, and a manual smoke checklist covering stage gates, selective reading, kickbacks, re-review, PR-review approval, and cleanup. No code or validator changes expected.
- **Likely files/seams:** `GLOSSARY.md`, `AGENTS.md`, `AGENT_SKILLS.md`, `README.md`, `TESTING.md`, affected `skills/*/SKILL.md`, `templates/planning/{handoff,backlog,in-progress,completed}.md`, and possibly `templates/TESTING.md`.
- **Risks:** Single handoff can become a whole-file read unless the reading matrix is explicit; static-analysis tools may create caches; instruction-only gates have no automated prose tests; Mermaid rendering varies by viewer; the repository itself uses the old tracker until this feature completes.
- **Slices:**
  - [x] Slice 1: Vocabulary, canonical rules, and handoff template
    - **Done when:** GLOSSARY and AGENTS define the four stages, Plan/Build modes, gates, handoff lifecycle, kickback routes, context-reading rules, and completion cleanup; `templates/planning/handoff.md` exists and carries the fixed areas.
    - **Depends on:** nothing
    - **Status:** done
  - [x] Slice 2: Stage skills
    - **Done when:** workflow, discovery, feature, bug, chore, refactor, testing, commit-review, and pr-review skills match the gates, inputs/outputs, ownership, and failure returns; helper skills have no stale references.
    - **Depends on:** Slice 1
    - **Status:** done
  - [x] Slice 3: Tracker templates and overview
    - **Done when:** planning templates and guidance use the index/handoff model; AGENT_SKILLS holds triggers only; README contains the Mermaid diagram and concise orientation; TESTING includes smoke coverage; duplicated procedural text is removed.
    - **Depends on:** Slice 2
    - **Status:** done
  - [x] Slice 4: Verification evidence
    - **Done when:** validator, full tests, diff check, stale-wording searches, installer dry-run, and Mermaid check are recorded; manual smoke checklist and any testing exemption are supplied without changing product code.
    - **Depends on:** Slice 3
    - **Status:** done
- **Latest checkpoint:**
  - Done: Updated GLOSSARY, AGENTS, all stage skills, manual-only helper context, planning templates, README Mermaid overview, AGENT_SKILLS, TESTING, and templates/TESTING; added `templates/planning/handoff.md`. Testing exemption recorded; Review completed with no remaining findings after clarifying legacy tracker fallback; manual smoke checklist supplied.
  - Current state: Implemented and reviewed; awaiting user manual smoke tests and completion confirmation. The active record remains grandfathered in the old tracker format; the new handoff model starts with the next Task.
  - Checks/tests run: `python3 scripts/validate_skills.py` (11 skills passed); `python3 -m unittest discover -s tests -v` (43 tests OK); `git diff --check` clean; stale-flow/old-name searches clean; installer dry-run lists `templates/planning/handoff.md`. No configured lint/type/security/dependency static-analysis tools are present; core categories not configured. No local Mermaid renderer is installed, so rendering remains a manual check.
  - Next action: User runs the manual smoke checklist and confirms completion; only then record the outcome in `completed.md`, clear this entry, and delete nothing else (no live handoff exists for this grandfathered Task).
  - Open decisions: None; mode vocabulary is Plan mode and Build mode.
