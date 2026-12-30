---
name: agent-workflow
description: Coordinate delegated implementation, technical advice, independent review and repairs when the workflow requires another agent.
disable-model-invocation: true
license: MIT
---

# Agent workflow

Use the [writer and review decisions](../workflow-bootstrap/SKILL.md#choose-the-execution-mode) already made. The main agent coordinates scope, authorization, long-term documents, user communication and acceptance. A local change needing independent review can still be implemented by the main agent.

## Runtime controls

Check the project profile for delegation authority, the approved launch method and verified restrictions before dependent work. Verify effective controls at launch and replacement. Use the harness's dynamic subagent API or a separately authorized non-interactive process when the environment permits it. Follow explicit runtime and model choices. Otherwise inherit the permitted defaults. No preregistered roles, copied credentials or configuration changes are needed.

- For independent review, start a separate reviewer with no inherited coordinator or writer conversation. A writer cannot review their own change independently. For review alone, launch only the reviewer.
- Require effective read-only access for reviewers and technical advisers. Verify that the runtime blocks writes across all tools. A filesystem sandbox must cover every writable path to the candidate. A tool allowlist must exclude edits, unrestricted shell or evaluation, writable integrations, publication and further delegation.
- A role label, instruction, approval prompt or separate worktree alone cannot prove these controls. An authorized discussion with broader permissions can inform decisions but cannot count as independent review.
- If a required control is missing, identify it and keep the affected work blocked. Never silently substitute a different method or self-review. Only an explicit waiver from an authorized owner under project policy can lift that requirement. Record the waiver and limits. Never count a waiver as a passed review.

## Implement and review

For review alone, start at step 3 with the [reviewer handoff](references/execution.md#reviewer).

1. Give each agent a [focused handoff](references/execution.md). For delegated work, use one implementer for related changes. Parallelize independent outcomes only with exclusive write boundaries, isolated workspaces and an integration owner. Separate mutable fixtures, ports and generated files or sequence conflicting checks.
2. Each writer returns passing focused checks for their work. The integration owner verifies combined behavior. Transfer write ownership before integration or main-agent edits. The main agent [synchronizes affected documents](../workflow-bootstrap/SKILL.md#before-handoff).
3. Freeze the candidate. Give the reviewer the original requirements and complete change against a fixed baseline. Include writer evidence as claims to verify. Omit arguments defending the implementation. Run final checks concurrently only when they leave the candidate stable and do not compete for resources.
4. The reviewer follows [code review](../code-review/SKILL.md). For a review-only request, return findings and stop. For delivery, resolve findings under the repair rules below.

## Repair and accept

Return each defect to the current write owner. The main agent owns PRD, Spec, Design and ADR changes. The assigned writer owns code, tests and any assigned README, example or configuration. A reviewer never repairs the candidate.

End active review before writing. Repair and verify the implementation first if needed, then synchronize affected documents. Send the affected changes, evidence and final document diffs back for focused independent review against the original baseline. A documentation-only correction goes straight to its owner. For a consequential contract gap, preserve evidence and return to [refinement](../issue-refinement/SKILL.md).

Continue while evidence supports a testable next step. Otherwise [report the blocker](references/execution.md#issues-and-recovery). The main agent checks [validation results](references/verification.md#validation-responsibilities), outstanding findings and final review coverage before [closeout](../workflow-bootstrap/SKILL.md#close-the-issue). Review alone cannot authorize acceptance or publication.

See [trial scenarios](references/scenarios.md) and [sources](references/sources.md).
