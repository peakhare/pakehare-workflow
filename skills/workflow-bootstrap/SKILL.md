---
name: workflow-bootstrap
description: Route a request, decide what needs an issue, choose who implements and reviews, and verify delivery or resume interrupted work.
license: MIT
---

# Project workflow

Read the project instructions and `.agents/project-workflow.md`. Follow project rules, permissions and document ownership. Check relevant project lessons by risk. Read only applicable sources. Report missing required sources and pause dependent work.

## Match the request

- **Explanation or second opinion.** Investigate read-only. Cite facts, uncertainty and any next check. Use a separate [adviser](../agent-workflow/references/execution.md#oracle) only with authorization and [verified controls](../agent-workflow/SKILL.md#runtime-controls).
- **Design comparison or prototype.** [Test the assumption](../codebase-design/references/alternatives.md#test-a-design-assumption) within scope and return the recommendation and limits.
- **Clarification.** [Refine the issue](../issue-refinement/SKILL.md) and return the authorized update or a draft.
- **Existing PR comments.** [Verify the claims](../code-review/references/feedback.md) against the PR head.
- **Review a candidate.** For an informal walkthrough, report observations and limits. For a review-only assignment, request [independent review](../agent-workflow/SKILL.md#runtime-controls) and return findings without repairs or tracker writes.

Stop at the requested result. Discussion, planning and review grant no implementation or publication authority. When resuming, [check prior progress](../agent-workflow/references/execution.md#issues-and-recovery) against the current tree and decisions.

## Decide in the issue

Incidental chores need no separate issue. For a feature or bug fix, search for a matching issue and reuse it. If none exists, create one under project rules when authorized. If you cannot search the tracker, read a matching issue or complete a required tracker write, report the blocker and offer a draft where useful. Stop before starting or resuming the affected implementation, even locally.

Skip creating a new issue only when project policy explicitly allows it, the search confirmed no match and the fix is authorized, local, low-risk, settled and easy to verify. This exception excludes features and changes requiring independent review. Record the trigger, expected result and proof in the handoff or PR. Missing access never qualifies.

For tracked work, read the live [issue](references/issue.md) and linked task on start or resumption. Keep scope, decisions, approval links and observable acceptance in the issue body. Update status when authorized. Synchronize only links and status with secondary trackers.

## Check issue readiness

For each outcome, answer two questions. Reuse the answers until scope, evidence or authorization changes.

1. **Is the result clear?** A trigger, observed failure and binding Spec clause may suffice. If important cases, boundaries or acceptance require guessing, the outcome needs [refinement](../issue-refinement/SKILL.md). Otherwise it is ready.
2. **Is implementation authorized?** Once authorized, proceed with ready outcomes after the required issue and runtime checks. Otherwise stop after the requested analysis or plan. Confirm additions before expanding scope.

Continue independent, authorized work while a decision is pending. Keep unresolved outcomes visible.

## Choose the execution mode

For versioned work, inspect the branch, working tree, intended base and existing edits. Preserve others' changes. Decide separately before writing and reassess if risk changes.

- **Who implements?** The main agent by default. Delegate implementation for requested team delivery, substantial cross-module coordination or parallel work needing isolated writers.
- **Who reviews?** Require independent review for delegated implementation, an explicit requirement, or material changes to authorization, external side effects, persistence or recovery, timeouts or required CI coverage. One line may qualify. Otherwise the writer checks the change.

For delegation or independent review, check [runtime controls](../agent-workflow/SKILL.md#runtime-controls) before editing. For mechanical work, inspect the patch and affected facts. For behavior changes or refactors, select [verification methods](../agent-workflow/references/verification.md#validation-responsibilities) before editing, then use [TDD](../tdd/SKILL.md) and applicable [specialist methods](../agent-workflow/references/task-methods.md).

## Before handoff

The main agent synchronizes affected [requirements](../prd-writing/SKILL.md), [Spec](../spec-writing/SKILL.md) and [Design](../design-writing/SKILL.md) before final review. Only verified guarantees enter the current Spec. Restoring one usually needs no edit. Record consequential, non-obvious choices in an [ADR](../domain-modeling/SKILL.md#adr-candidates). When a decision changes, link the new record to the original.

Prefer a structural fix or check that fails on the old mistake and passes on the fix. When judgment remains necessary, update the matching project lesson with the trigger, cause, next check and evidence if authorized. Use the configured location or an existing `LESSONS.md`. Otherwise leave the lesson in the handoff. Retire obsolete guidance within scope. Skip duplicates and routine reports. Lessons grant no new permissions or guarantees.

## Close the issue

Verify scope, required checks, independent review when required and document updates before acceptance. Record evidence and limits in the [PR](references/pull-request.md) or handoff. Commit, push, PR creation, deployment and destructive operations each follow project permissions.

Link tracked issues. Use a closing reference only if merging satisfies every criterion. Leave partial work, deployment or pending human acceptance open. Verify the actual issue and linked task states after closure and retry only unfinished actions.

See [sources](../agent-workflow/references/sources.md).
