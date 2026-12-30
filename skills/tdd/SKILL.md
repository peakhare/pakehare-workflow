---
name: tdd
description: Verify one behavior at a time when adding features, fixing bugs, refactoring or optimizing an agreed outcome.
license: MIT
---

# TDD

Test one behavior at a time through public interfaces. Use existing Glossary names and respect approved behavior and design contracts. This skill does not start other agents.

## Test Boundaries

Use the agreed public interface and explain what failure the test detects. Escalate only changes to the contract or required interface. Do not request approval for each test.

When a module interface itself needs design, use [design-writing](../design-writing/SKILL.md) to select the necessary analysis and return consequential choices to the main agent. Reading design references does not authorize changes to approved boundaries. Handle contract gaps, conflicts, and local implementation choices under the [workflow entry](../workflow-bootstrap/SKILL.md).

Derive expectations from the agreed behavior independently of the implementation. Consult [test examples](tests.md) for unclear assertions and [mocking rules](mocking.md) when substituting dependencies. Keep runner and fixture repairs within scope. Escalate changed expectations.

For Go, database, error handling, model cost or caching work, select the relevant [task methods](../agent-workflow/references/task-methods.md) before implementation. Use that index for Go build, vet or lint failures.

Choose the [verification method](../agent-workflow/references/verification.md#validation-responsibilities) before editing. For preserved behavior, capture a baseline and compare it after the change. For new behavior and bug fixes, use the cycle below.

## Each Behavior Slice

1. **red**: For new behavior or bug fixes, first run a test that detects the missing behavior or actual symptom. Fix fixture, runner, permission, or environment errors first; they are not red. Reuse an existing valid failing test. If a bug cannot be reproduced, establish a repeatable check for the actual symptom before guessing a fix.
2. **green**: Implement only what the current behavior requires, then run the corresponding complete check until it passes. Do not write all tests in one batch and then implement them in another, or implement future capabilities early. Restructure only as needed for implementation or approved review fixes; do not expand scope for refactoring every cycle.
3. **record**: Record commands, key failure/pass output, chronology, proven behavior, and scope in runtime artifacts. A post-implementation failure cannot retroactively count as pre-implementation red. Record the task identifier or name so the main agent can verify progress.

One test focuses on one behavior and may contain multiple assertions jointly describing it. Prioritize approved important scenarios rather than splitting assertions to increase test count.

Important invariants are checked at each affected public writer, reader or decoder, including alternate-entry bypasses, not only the normal path. Use mechanical validation or a short mapping of key facts to authoritative sources for behavior-preserving documentation, configuration, and packaging tasks. Normative lists, versions, and identifiers need precise source locations; ordinary descriptions do not require sentence-by-sentence fact tables.

## Check the change before handoff

Read your diff against the agreed behavior. Remove your temporary diagnostics, abandoned approaches and speculative branches. Keep guards for reachable failures, existing compatibility promises and project constraints. When simplifying a wrapper, check whether it owns a rule that would otherwise spread to callers. Rerun affected checks after edits.

## Validation and Handoff

Run the assigned checks. Return results and unproven scope in the existing handoff. A delegated writer changes only assigned files. The main agent synchronizes long-term documents and [routes repairs to the content owner](../agent-workflow/SKILL.md#repair-and-accept).

See [sources](../agent-workflow/references/sources.md).
