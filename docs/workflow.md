# From decision to acceptance

Start with [workflow-bootstrap](../skills/workflow-bootstrap/SKILL.md). Check the project rules and original sources before choosing methods. Permission to discuss a plan does not authorize file changes. Permission to implement does not authorize publication.

For an explanation alone, trace the code and report the supporting evidence and remaining uncertainty. For example, “Why does this request return 400?” calls for an explanation. “Fix the incorrect 400” starts the delivery workflow. “Check this patch against the issue” calls for independent review.

## Resolve technical uncertainty

If a technical fact would change the design, [test that assumption](../skills/codebase-design/references/alternatives.md#test-a-design-assumption) before asking the owner to choose. For example, send the same response with and without a new field to a supported older client. Check what it actually decodes. A successful read can rule out a workaround for that version. The owner still decides which versions to support.

A prototype request ends with the result, recommendation and limits. An authorized implementation still needs its own verification.

## Define what counts as done

For a feature or bug fix, find the matching issue first. Reuse it or, if none exists, create one under the project's rules and permissions. When starting or resuming work, check the latest issue body, acceptance criteria, and linked task status. If required issue access is missing, provide a draft and report the blocker. Do not start dependent work from a chat summary.

An issue can start as a question. Before implementing, [check readiness](../skills/workflow-bootstrap/SKILL.md#check-issue-readiness) for each outcome. A bug report with the trigger, actual result and relevant Spec clause can be enough. If you would have to guess what counts as success, [refine the issue](../skills/issue-refinement/SKILL.md) rather than filling in assumptions.

For example, if Markdown export is approved and independently testable but PDF support is undecided, an implementation request covering Markdown lets you proceed with it. Keep PDF open, not silently excluded. A request just to clarify the issue authorizes no implementation. Apply the same distinction if a gap surfaces during development or review.

| Question | Where to record the answer |
| --- | --- |
| What problem does this change solve, what is out of scope, and how will we know it is done? | Issue body, with links to actual approvals |
| What do users need, and how will we measure the value of meeting that need? | Product requirements document (PRD), which may include undelivered requirements |
| What does the system guarantee today under specific conditions? | Current Spec. Keep proposals in the issue or a linked proposal until delivery. |
| How does the system work, and who owns state and dependencies? | Design, distinguishing implemented structure from intended changes |
| Why did we make a decision that is costly to reverse? | An architecture decision record (ADR) when needed. Preserve the original rationale when superseding a decision. |
| Which version passed which checks, and what remains unverified? | PR, or the candidate handoff before a PR exists. Keep detailed logs in run artifacts. |

Maintain each fact in one place. If a secondary tracker is required, link both ways and synchronize status without copying decisions, logs, or evidence. Incidental maintenance needs no separate issue.

## Choose the execution mode

- **Direct:** The main agent implements and verifies a mechanical edit or a localized change with clear behavior and straightforward checks, provided no team trigger applies. For a bug, reproduce the failure before fixing it.
- **Team:** Use this mode when the user requests multi-agent delivery, the work requires substantial coordination across modules, or the change materially affects authorization, external side effects, persistence or recovery, timeouts, or required CI coverage. The main agent assigns write boundaries and owns final acceptance. The implementer provides development evidence. An independent, read-only reviewer compares the complete candidate against a fixed baseline and checks both the contract and project standards. Recheck affected behavior after repairs.
- **Review only:** Assign only an independent reviewer. Return findings without repairs or publication.

The main agent answers a request for a second opinion by default. If you authorize a separate adviser, the main agent checks that advice against original sources. Consultation alone does not start team delivery or count as independent review.

## Create subagents on demand

`implementer`, `reviewer`, and `oracle` describe responsibilities, not preregistered roles. The main agent uses the [current harness's subagent controls](../skills/agent-workflow/SKILL.md#runtime-controls) to create each subagent when needed. Supply the task scope, original sources, absolute skill paths, permission limits, and expected results. Direct implementation and ordinary discussion use no subagents.

For team work, start the implementer first. Once the candidate is stable, start a separate reviewer. Resume them for focused follow-up when possible. If one becomes unavailable or loses essential context, [hand off the work](../skills/agent-workflow/references/execution.md#context-boundaries) with the original scope, updated decisions and evidence. A replacement reviewer needs the same isolation and comparison baseline. For review-only work, start just the reviewer.

Separate worktrees can still share a test database or service port. Give independent runs their own resources where possible. If two tests reset the same database, run them in sequence. Check interactions again once the changes are combined.

The reviewer must start with no inherited conversation from the main agent or implementer and remain read-only. A role name or prompt cannot enforce those controls. If the harness lacks a required capability, report the blocker. Do not change the harness configuration or pass off self-review as independent review.

## Match evidence to the guarantee

Choose the [verification method](../skills/agent-workflow/references/verification.md) before editing so the original behavior is still available. The execution mode determines who does the work. The claim determines what they need to show.

| Claim | Evidence that matters |
| --- | --- |
| The bug is fixed | The original request produces the specified response and side effects. A passing helper test alone leaves the request path unverified. |
| A refactor preserves behavior | The same representative cases pass before and after the change. Include relevant failures and state changes. |
| Export finishes faster | Comparable runs produce complete, correct exports. Report the timing range and errors for each version. Timing the enqueue operation answers a different question. |
| Existing clients still work | A supported older client reads the new response correctly, even if the client lives outside the repository. |

For repeated checks, link a [project procedure](customization.md#reusable-verification-procedures) from the profile. Keep the result of each run with the candidate.

Identify the candidate version, environment, and inputs for each check. A test with simulated storage can verify application logic, but not the behavior of a real database. If the contract promises transaction rollback, verify it against a real transaction. When the implementation, test cases, runner, or dependencies change, reassess affected evidence instead of making every role rerun the entire suite.

The main agent merges only verified changes into the current Spec and preserves valid constraints added by concurrent work. Restoring an existing guarantee usually needs no Spec edit. In team mode, review the final documentation changes too.

## Handle PR feedback and closeout

When asked about [review comments](../skills/code-review/references/feedback.md), check each claim against the current PR. For example, a fix in the local worktree can leave the reported bug on the PR. Give the revision and evidence for each conclusion. A request to assess comments leaves the code and threads unchanged.

Use a closing reference such as `Closes #42` only when merging satisfies every acceptance criterion. If deployment or human acceptance is pending, use an ordinary link. Even after automatic closure, check the actual state of the issue and any linked task. Retry only unfinished actions.

Before handoff, [check for lessons](../skills/workflow-bootstrap/SKILL.md#before-handoff). If the same mistake recurs, first look for a way to remove the ambiguity or catch it with a check. Demonstrate the check on a failing example and on the fix. Keep written guidance for decisions that still require judgment.

See the [worked example](../examples/issue-to-pr/README.md) and [trial scenarios](../skills/agent-workflow/references/scenarios.md).
