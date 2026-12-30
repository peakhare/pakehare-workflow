# Resolve a design choice

Use the smallest check that can change the decision. Skip comparison when the contract or an established project constraint already settles it.

## Test a design assumption

1. Name the decision, the uncertain fact and the observation that would change the recommendation. For example, can the supported reader accept an extra field, or does the writer need a compatibility path?
2. Check existing sources and tests first. If uncertainty remains, run the smallest authorized experiment against the relevant version. Use the same representative input and success condition for competing options. Change only what distinguishes them.
3. Keep any prototype in disposable, isolated space outside the delivery. A read-only assignment permits only read-only checks. If the required experiment is unavailable, state the missing prerequisite and leave the fact open.
4. Report the observed result, what it rules out, the recommendation and any limits. A successful read on one version says nothing about untested versions. Stop when the decision is supported or the remaining choice belongs to the owner.

For a prototype request alone, return the result and stop. Keep experimental code out of the candidate. Verify the eventual implementation against the original acceptance criteria, including [downstream compatibility](../../agent-workflow/references/verification.md#check-downstream-impact) when relevant.

## Compare interfaces

For materially different interfaces or state owners, trace the same caller through each option, including a consequential failure. Include the current approach if viable. Compare caller knowledge, ownership of mutable state, testability and migration cost. Prefer the simplest option that meets the constraints. Explain which observation or tradeoff decided it.

The main agent compares options by default. For [authorized advice](../../agent-workflow/SKILL.md#runtime-controls), give advisers the same cases and constraints. Resolve disagreement against evidence. Advisers remain read-only and consequential choices stay with the decision owner.
