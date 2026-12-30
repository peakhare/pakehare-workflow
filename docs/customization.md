# Adopting and customizing the workflow

## Set up a project

1. Give the agent the workflow repository URL and a trusted commit ID. Ask it to follow [INSTALL.md](../INSTALL.md).
2. Have it check existing project rules, document locations, and verification commands. Confirm anything it cannot determine from the project.
3. The agent installs the skills, creates the project profile at `.agents/project-workflow.md`, and appends the managed block to the project's agent instructions.
4. Ask it to report what changed and what it could not verify.

You can also run the [quick start commands](../README.md#quick-start) yourself, then fill in the profile. Try a small task to check that the agent follows the entry instructions and selects the right execution mode.

## Where to make changes

| What needs to change? | Where to change it |
| --- | --- |
| A shared method, such as a step, completion criterion, or rule for selecting another skill | This upstream repository, rather than a project-specific fork |
| Project conventions, such as document locations, verification commands, or permissions | `.agents/project-workflow.md` |
| Additional project rules, such as an extra review or special release procedure | The project's `AGENTS.md` outside the managed block, or [Project-specific constraints](../templates/project-workflow.md#project-specific-constraints) in the project profile |

Keep project-specific instructions in the profile or outside the managed block. The [upgrade command](../INSTALL.md#upgrade-an-existing-installation) preserves both. Local edits to installed skills or managed templates stop verification and upgrades. If the profile template gains new settings, review them against project sources before adopting them.

## Work with existing trackers

Use the project's issue and PR platforms. Keep existing templates and map decisions, acceptance criteria and evidence to their sections. New GitHub projects without templates can opt in with `--github-templates`.

If the project allows the [local bug-fix exception](../skills/workflow-bootstrap/SKILL.md#decide-in-the-issue), cite the rule in the profile. A blank entry leaves the default in force. For example, a project could allow a local formatting bug with a reproducible input and expected output to proceed after confirming that no issue exists.

If the project also requires a linked task, record its parent task, assignment rules, two-way links, and status transitions. Synchronize only references and status. Keep decisions in the issue and verification evidence in the PR.

## Project lessons

Point the profile to the existing project location, such as `LESSONS.md`. Use [the handoff rule](../skills/workflow-bootstrap/SKILL.md#before-handoff) to decide whether to update it. Keep one entry per failure pattern. For example, a lesson about measuring export time could explain that the timer stopped when the job was queued. Check the completed file and link the actual incident. Once an automated check fully covers it, retire the duplicate guidance.

## Reusable verification procedures

If a check needs more than a command, link the project's existing test or runbook from the profile's Verification section. A short procedure can also live in the profile. Describe the prerequisites, how to identify a ready and isolated instance, the action to perform, the observations that establish success, where evidence survives and how to release test resources.

For example, to check a CLI export, run the built command against a known fixture in a temporary directory. Check the exit status and parse the file to confirm the expected rows. Keep the redacted comparison outside the directory before cleaning it up. A zero exit status alone would miss a truncated file.

Run a new procedure end to end before calling it verified. If it stops working, check whether the setup changed or the product regressed before revising the instructions. Keep project commands and fixtures in the adopting project.

## What the project decides

The workflow defines methods and responsibilities. The project chooses its models and providers, test frameworks and required checks, domain terminology, deployment and release procedures, and internal compliance or audit requirements.

### Documentation language

This repository uses English throughout. Adopting projects keep their own documentation language as specified in the project profile or established by project conventions. They do not need to translate existing documents or rewrite the shared skills.

### Runtime environments

All harnesses use the same `.agents/skills/` directory. The workflow does not install agent configurations. Before delegating, check the current harness against the [runtime controls](../skills/agent-workflow/SKILL.md#runtime-controls). The [read-only review guide](read-only-review.md) gives launch examples and verification steps for Pi, Codex, OMP and agy. Record the method that works in the project profile. Verifying one harness does not establish what another can do.

### Technology stack

Specialist skills provide methods without requiring particular tools. For example:

- Identify the database engine and migration tool in the profile. The shared migration methods cover PostgreSQL. A project using another engine should follow that engine's rules for locking, transactions and recovery.
- The project owns its LLM provider configuration and SDK integration. Shared skills explain how to measure token usage, set budgets, and compare caching strategies.
- A Python or frontend task with no Go component does not need `golang-patterns`. Load specialist skills only when the task calls for them.
