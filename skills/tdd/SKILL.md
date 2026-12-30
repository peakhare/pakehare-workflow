---
name: tdd
description: Verify one behavior at a time when adding features, fixing bugs, refactoring or optimizing an agreed outcome.
license: MIT
---

# TDD

Test one behavior at a time through public interfaces. Use existing Glossary names and respect approved behavior and design contracts. This skill does not start other agents.

## Test Boundaries

Use the approved plan's test interfaces, explaining detectable errors and limits of proof. Existing approval does not require repeated questions for each test. Refer missing test-boundary decisions affecting the contract or required interface changes to the main agent first.

When a module interface itself needs design, use [design-writing](../design-writing/SKILL.md) to select the necessary analysis and return consequential choices to the main agent. Reading design references does not authorize changes to approved boundaries. Handle contract gaps, conflicts, and local implementation choices under the [workflow entry](../workflow-bootstrap/SKILL.md).

Tests detect broken behavior and survive internal refactors. Use contract-derived expectations from the issue and the current Spec, not implementation-derived values. Read [test examples](tests.md) before tests and [mocking rules](mocking.md) for substitution. Keep runner/fixture repairs within scope and explain them; return changed expected semantics to the main agent.

For Go, database, error handling, model cost or caching work, select the relevant [task methods](../agent-workflow/references/task-methods.md) before implementation. Use that index for Go build, vet or lint failures.

Before editing, use the matching [verification methods](../agent-workflow/references/verification.md) for bug diagnosis and replay, refactor baselines, performance comparisons, downstream impact or running-system checks. For preserved behavior, record the before and after comparison and explain what regression the check detects. For new behavior and bug fixes, use the cycle below.

## Each Behavior Slice

1. **red**: For new behavior or bug fixes, first run a test that detects the missing behavior or actual symptom. Fix fixture, runner, permission, or environment errors first; they are not red. Reuse an existing valid failing test. If a bug cannot be reproduced, establish a repeatable check for the actual symptom before guessing a fix.
2. **green**: Implement only what the current behavior requires, then run the corresponding complete check until it passes. Do not write all tests in one batch and then implement them in another, or implement future capabilities early. Restructure only as needed for implementation or approved review fixes; do not expand scope for refactoring every cycle.
3. **record**: Record commands, key failure/pass output, chronology, proven behavior, and scope in runtime artifacts. A post-implementation failure cannot retroactively count as pre-implementation red. Record the task identifier or name so the main agent can verify progress.

One test focuses on one behavior and may contain multiple assertions jointly describing it. Prioritize approved important scenarios rather than splitting assertions to increase test count.

Important invariants are checked at each affected public writer, reader or decoder, including alternate-entry bypasses, not only the normal path. Use mechanical validation or a short mapping of key facts to authoritative sources for behavior-preserving documentation, configuration, and packaging tasks. Normative lists, versions, and identifiers need precise source locations; ordinary descriptions do not require sentence-by-sentence fact tables.

## Check the change before handoff

Read your diff against the agreed behavior. Remove your temporary diagnostics, abandoned approaches and speculative branches. Keep guards for reachable failures, existing compatibility promises and project constraints. When simplifying a wrapper, check whether it owns a rule that would otherwise spread to callers. Rerun affected checks after edits.

## Validation and Handoff

Run focused tests/static checks and all checks assigned to the implementer. Follow [validation responsibilities](../agent-workflow/references/execution.md#validation-responsibilities) for check ownership, candidate identity and reruns. Return task evidence and unproven scope concisely in the existing handoff; keep detailed logs in runtime artifacts. Neither reducing execution count nor filling a report justifies changing validation scope.

Distinguish implementation, behavior-test coverage, and verification at promised boundaries. Fakes prove only the logic they cover, not real process, network, or storage guarantees. Report a blocker if a required boundary cannot be verified; do not claim completion. A required failure remains blocking unless an actual authorized scope or exception decision resolves it.

Modify only assigned implementation, tests, and non-contract deliverables. Assigned README, example, or configuration tasks may follow their corresponding evidence rules. The main agent owns decision escalation and long-term Spec/Design/ADR. Do not edit other lanes' files. Return evidence for the main agent to update authoritative task status. Redact detailed output and preserve it through review and handoff.

See [sources](../agent-workflow/references/sources.md).
