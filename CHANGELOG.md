# Changelog

## 0.9.0 — Simplified delivery

- Removed the standalone `grilling` skill. Use [issue refinement](skills/issue-refinement/SKILL.md#resolve-decisions-in-rounds) for questions that depend on earlier decisions. New installations include 17 skills.
- Readiness means the expected outcome is clear. Check implementation authority separately. The main agent can write a high-risk local change while independent review remains mandatory. Repairs follow write ownership.
- A new issue remains the default for untracked fixes. The narrow exception requires explicit project policy. No new profile setting or lesson file is required. Record verified review controls using the [operator guide](docs/read-only-review.md).
- [Upgrade from a previous pin](INSTALL.md#upgrade-an-existing-installation) to retire the unmodified managed copy. Local changes block removal. Review custom prompts that still call the old skill. Project profiles and project-owned files stay in place.

## 0.8.0 — Explicit upgrades

- Use the new installer's [`--upgrade` option](INSTALL.md#upgrade-an-existing-installation) to preview a change of pin. Add `--apply` to write it. The installer verifies the previous distribution against local Git history, checks conflicts before writing and attempts rollback on write failures.
- Standard installations from 0.3.0 onward keep their project profile, local entry text and GitHub template selection. Legacy role files remain project-owned. The 18 skill names, layout, current lock fields and delivery states are unchanged.
- New and upgraded locks use `https://github.com/peakhare/pakehare-workflow`. The previous repository identifier remains valid for verified historical pins. Installations stay pinned until explicitly upgraded.

## 0.7.0 — Design decisions and review feedback

- Added [focused experiments](skills/codebase-design/references/alternatives.md) for technical uncertainty and [PR feedback checks](skills/code-review/references/feedback.md) against the current revision. Advice and feedback alone grant no authority to implement, publish or resolve threads.
- Clarified how to trace invalid state, remove abandoned changes, isolate parallel checks and recover lost review context. The [specialist index](skills/agent-workflow/references/task-methods.md) now distinguishes PostgreSQL from other database engines.
- Adopt the updated skills and references together from the same pin. The 18 skill names, installation layout, project profile, templates and delivery states are unchanged. Existing installations stay pinned.

## 0.6.0 — Verification by task

- Added [verification methods](skills/agent-workflow/references/verification.md) for bug fixes, refactors, performance comparisons, downstream compatibility and running systems. Select relevant checks before editing and use the same evidence during review.
- Clarified read-only investigations and how to resume interrupted work. The project profile can link reusable verification procedures.
- The 18 skill names, installation layout, execution modes and delivery states remain unchanged. Adopt the updated skills and references from the same pin. Existing projects can keep their profiles and templates. The installer still verifies the original pin without upgrading in place.

## 0.5.0 — Issue refinement

- Added the [readiness check](skills/workflow-bootstrap/SKILL.md#check-issue-readiness) and the on-demand `issue-refinement` skill. Readiness applies to each outcome, including gaps discovered during implementation. It does not grant permission or require new tracker states.
- New installations include 18 skills. Adopt the new skill and its entry and recovery rules together from the same pin. The optional issue template allows open questions; existing projects need no template or tracker migration.

- All repository documentation, examples, and installation templates are now in English. New installations use English for the managed `AGENTS.md` block and the initial project profile. Adopting projects still choose their own documentation language.
- Existing installations remain pinned. Use the original commit and options to verify an installation. The installer does not replace an existing entry block or translate a customized profile in place.

## 0.4.0 — On-demand subagent creation

- The main agent supplies the task, responsibilities, skill paths, permissions, and handoff requirements when delegating. Implementer, reviewer, and technical adviser are responsibilities, not preregistered roles. If independent read-only review cannot be established, the agent reports a blocker.
- Removed runtime adapters, predefined role files, and installation-time environment selection. The installation record no longer lists environments. New installations require no harness selection and do not manage or remove existing project role configurations.

## 0.3.0 — Issue-driven delivery

This release replaces the previous workflow. It provides no legacy entry point or migration tool. Follow [INSTALL.md](INSTALL.md) for a separate installation rather than overwriting existing customizations.

- `workflow-bootstrap` is the sole entry point for delivery. Features and bug fixes start with an issue. The PR records verification evidence. The current Spec contains only delivered guarantees.
- Task risk determines whether to use direct, team, or review-only execution. Implementation, independent review, and final acceptance have distinct responsibilities.
- Agents load the 17 skills on demand. The distribution includes no executable tools for the target project. GitHub issue and PR templates are optional.
- The local installer uses a pinned commit and previews changes by default. It records the installation in `.agents/workflow.lock.json`. Repeat checks preserve project rules and customizations.
