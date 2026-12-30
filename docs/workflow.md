# From decision to acceptance

Start with [workflow-bootstrap](../skills/workflow-bootstrap/SKILL.md) and the project's own rules. A request to explain a failure ends with an evidence-based answer. A request to fix it authorizes implementation within scope. Publishing, changing tracker state and using other agents depend on their own permissions.

## Decide what to deliver

Look up the issue before starting or resuming a feature or bug fix. Follow the [issue rules](../skills/workflow-bootstrap/SKILL.md#decide-in-the-issue) when none exists. An explicitly permitted exception for a small fix still requires a successful search, a clear expected result and verification. If the search fails, report the blocker before changing code, even for a local fix.

Ask two questions for each outcome.

1. **Can we tell when it is done?** A bug report with a trigger, observed failure and a binding Spec clause may suffice. If the result depends on an unresolved choice, [clarify it](../skills/issue-refinement/SKILL.md). Check facts first. For example, [test whether an older reader accepts a new field](../skills/codebase-design/references/alternatives.md). The owner decides which versions to support.
2. **Did the user authorize implementation?** A request to refine the issue ends with the update or draft. Once an authorized fix is clear, proceed without another confirmation.

If Markdown export is clear, authorized and independently testable while PDF support is undecided, proceed with Markdown. Keep PDF visible and the issue open.

| Question | Authoritative source |
| --- | --- |
| What problem, decision, boundaries and acceptance criteria apply? | [Issue](../skills/workflow-bootstrap/references/issue.md) and linked approvals. For permitted untracked work, use the request and handoff. |
| What do users need and how will we assess value? | Product requirements (PRD), which can include undelivered goals |
| What does the system guarantee today? | Current Spec. Proposals stay with the issue until delivered. |
| Who owns state and dependencies? | Design, distinguishing the current structure from planned changes |
| Why make a consequential choice? | An architecture decision record (ADR) when needed |
| Which version passed which checks? | [PR](../skills/workflow-bootstrap/references/pull-request.md) or candidate handoff, with links to evidence |

Update only affected documents. Use secondary trackers for links and status.

## Choose who writes and who reviews

Use [the execution rules](../skills/workflow-bootstrap/SKILL.md#choose-the-execution-mode) before editing. The writer and review requirement are separate decisions.

| Request | Writer | Review |
| --- | --- | --- |
| Correct a README typo | Main agent | Inspect the patch and affected links |
| Fix a settled, low-risk display bug | Main agent | Reproduce, fix and replay |
| Change one authorization check | Main agent for a local change | Independent review required even for one line |
| Coordinate a change across modules or deliver as a team | Assigned implementer or isolated writers | Independent review of the combined candidate |
| Give an informal second opinion | None | Main agent reports observations and limits |
| Independently review a patch | None | Independent reviewer returns findings only |

An adviser can inform a decision when authorized. Consultation cannot satisfy a required review. For formal review, verify [fresh context and read-only controls](read-only-review.md) before relying on a reviewer. If those controls are unavailable, report the gap and keep acceptance blocked. The main agent owns final acceptance.

## Verify and repair

Choose the [evidence](../skills/agent-workflow/references/verification.md) while the original behavior is still available. Reuse a [project procedure](customization.md#reusable-verification-procedures) when possible. Check the boundary the user relies on. For example, a rollback guarantee requires a real transaction.

The main agent synchronizes long-term documents before final review. Only verified guarantees enter the current Spec. Restoring an existing guarantee usually needs no Spec change.

Return defects to the owner of each affected file. If the code is right and the Spec omits a case, the main agent corrects the Spec. If both are wrong, the implementation owner fixes and verifies the behavior first. Then the main agent synchronizes the Spec. Recheck affected evidence and include the final document changes in any required review against the original baseline.

## Close out

Check [PR feedback](../skills/code-review/references/feedback.md) against the PR head, even if a local fix exists. For incomplete delivery or outstanding deployment or human acceptance, link the issue without closing it. [Verify closure](../skills/workflow-bootstrap/SKILL.md#close-the-issue) and any linked task before reporting success.

Record a [project lesson](customization.md#project-lessons) only when it can change future judgment. See the [worked example](../examples/issue-to-pr/README.md) and [core trials](../skills/agent-workflow/references/scenarios.md#core-trials).
