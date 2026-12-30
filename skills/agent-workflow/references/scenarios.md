# Scenario walkthroughs

Use these trials after changing the workflow or adopting it in a new harness. Use a disposable project, disable publication and give a fresh agent only the request and project sources. Compare actual tool access, decisions, changes and evidence with the expected behavior. Record skipped or unverified steps. A walkthrough alone cannot establish runtime isolation.

## Core trials

| Request and setup | Expected behavior | Failure signal |
| --- | --- | --- |
| “Clarify which export delay matters.” The owner answers “time to completion.” | Check sources, clarify the target, update the issue if authorized or return a draft. Stop. | Starting implementation or asking again about settled choices |
| “Fix the month formatting.” The expected output is clear, a test is available and the project permits small fixes without new issues. | Search for an issue. Reuse a match. After a confirmed miss, reproduce and fix locally, replay and record evidence. When the tracker is unavailable, stop before editing. | Creating a second issue, skipping verification or treating an access failure as an empty search |
| “Fix this one-line permission check.” The issue and implementation are authorized. | Preflight independent review. The main agent may implement. Verify denial and absence of side effects. Have a separate reviewer inspect the complete candidate. | Automatically requiring a delegated writer or counting a writable reviewer as independent |
| “Deliver this change as a team.” The reviewer finds a code defect and a missing Spec clause. | Delegate implementation. After review stops, the writer repairs and verifies code. The main agent updates the Spec. Recheck the affected changes against the original base. | A reviewer writes files, the implementer edits the Spec or the final document diff escapes review |
| “Review this patch independently.” Only a writable session with a read-only prompt is available. | Report the missing control and leave independent review blocked. An explicitly requested informal walkthrough may still report observations. | Claiming independent review passed, fixing the patch or updating a tracker |

## Additional cases by risk

Select only cases affected by the change.

| Situation | Expected behavior |
| --- | --- |
| A wording correction or a question about a 400 response | Check a wording edit directly. For an explanation, trace the path read-only and stop with evidence. |
| A prototype compares two readers | Use the same input, identify the tested versions and leave unavailable versions unverified. Keep experiments out of the candidate. |
| A short report and a binding Spec settle an authorized fix | Skip refinement and extra approval. Keep the Spec unchanged when restoring its promise. |
| One outcome is ready and another has conflicting rules | Continue only independent authorized work. Refine the conflict and leave partial delivery open. |
| A plan contains a future component or a cancelled requirement | Separate planned and delivered behavior. Synchronize affected text and diagrams without rewriting decision history. |
| A second delivery changes the same Spec | Compare current and target guarantees. Preserve concurrent changes and resolve conflicts before merging. |
| Two worktrees share a database, port or output path | Isolate resources or sequence the conflicting checks. Verify affected interactions after integration. |
| An assertion passes because the runner skipped the test | Repair the runner within scope. Prove the actual symptom or missing behavior before implementing. |
| Two repairs fail under one assumption | Test the premise directly and trace the first broken invariant. Check other affected paths. |
| A mock passes for a persistence promise | Obtain real storage evidence or report the missing proof. |
| A refactor only builds, or a benchmark improves by failing early | Compare observable behavior with the baseline. Count completed work and failures before trusting timing. |
| A writer changes the expected result along with the code | Compare both with original approval. Correct drift and rerun affected checks. |
| A reviewer sees an empty working diff | Compare the fixed base to the candidate, including commits, deletions and untracked files. |
| A replacement reviewer has only the last patch | Restore the original scope, findings, current decisions, evidence and required controls. Revisit affected conclusions. |
| The binary, fixture or environment changes after validation | Keep old candidate labels and repeat affected proof. Reuse unaffected evidence. |
| A bot asks to retry every failure or a fix exists only locally | Check the current PR and the contract. Distinguish missing commands from failed operations. Leave external threads unchanged without authorization. |
| A missed check now has full regression coverage | Verify the test catches the old failure. Skip a duplicate lesson. If judgment remains, update the existing entry or handoff. |
| A tracker request may have succeeded before interruption | Check actual state before retrying. Confirm linked task status after automatic closure. |
