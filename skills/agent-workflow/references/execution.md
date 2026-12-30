# Execution handoff

Give each agent the goal, permitted actions, repository and workspace, original sources, expected return and accessible evidence. Supply readable absolute paths to the assigned skills and only the applicable [specialist references](task-methods.md). Report any missing required source. Keep large logs in redacted artifacts and identify machine-local files.

## Implementer

Supply the approved outcome, relevant contracts and issue when tracked, fixed baseline, write boundaries, dependencies, pre-change checks and the [TDD](../../tdd/SKILL.md) path. Return changed scope, results and remaining gaps. Leave local implementation choices with the writer.

## Reviewer

Supply original requirements, approvals, project standards, relevant lessons, applicable writing skills and [code review](../../code-review/SKILL.md). Identify the fixed base and stable candidate. Include committed, staged, unstaged, deleted and relevant untracked paths. For a separate checkout, verify it contains the complete candidate. If shell access is unavailable, provide a readable comparison and the actual source files.

Request separate contract and standards conclusions, evidence for each finding and pending closeout obligations. Route checks that generate files to the writer or an authorized isolated environment.

## Oracle

For a specific authorized technical question, request evidence, options, a recommendation and its limits. The main agent checks the advice against original sources and uses a [focused comparison](../../codebase-design/references/alternatives.md) to resolve disagreements. Advice cannot approve a decision or replace independent review.

## Context boundaries

Apply [runtime controls](../SKILL.md#runtime-controls) to every launch. For focused follow-up, resume the same agent where possible with changed decisions, affected diffs, evidence and unresolved findings. Retain the original baseline and full review obligation. Revisit conclusions that relied on changed assumptions.

If the agent is unavailable or cannot recover the task reliably, give a replacement the original brief and a checkpoint. Transfer ownership explicitly. Repeated failures call for [testing the shared assumption](verification.md#reproduce-a-bug) before replacing a writer.

## Issues and recovery

- While pausing, integrating or changing writers, record the current workspace, owner, candidate, completed and pending work, evidence, findings and next action in the handoff. Keep one writer per workspace and freeze it during review.
- On resumption, compare the checkpoint with the actual tree, active writers and latest decisions. Reconstruct missing context from original sources. Inspect uncertain actions before retrying and [reassess affected evidence](verification.md#validation-responsibilities).
- For a failed check, missing control or stalled repair, preserve work and report the actual result, owner and next viable step. A healthy long-running check can continue. Keep scope, permissions and runtime restrictions intact.
