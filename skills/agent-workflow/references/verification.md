# Choose evidence by task

Use only the sections that match the claim. Combine them when needed. For example, a faster parser still has to return the same results. Keep the evidence in the existing [handoff](execution.md#validation-responsibilities) or PR.

## Reproduce a bug

1. Run the reported trigger at the affected interface. Record the input, starting state, expected result and actual failure. Narrow the case only while it still reproduces the symptom. If it disappears, isolate the missing condition before changing the product.
2. Locate the first point where the observed path diverges from the expected one. If several causes fit, choose a check whose result distinguishes them. For example, inspect what the reader returned before changing how a failure becomes an HTTP response.
3. Decide whether the triggering state is valid at that boundary. Handle legitimate failures there. If an earlier step violated an invariant, fix it within scope and check other affected paths for the same cause. Keep required boundary checks. Report related defects outside the authorized scope separately.
4. When two attempts based on the same assumption fail the same check, state the assumption and test it directly before another attempt. Remove only your own changes that depended on a disproved explanation. With no testable next step, [report the blocker](execution.md#issues-and-recovery).
5. After the focused regression test passes, replay the original trigger under equivalent conditions. Check the result and relevant side effects. One run can cover both checks if it exercises the original path.

## Preserve behavior during a refactor

Before moving code, run an existing check that detects a change in the affected outputs, errors or side effects. Where coverage is missing, add a focused characterization test or capture representative inputs and results for replay. Compare observations with the contract first. Flag any discrepancy separately so it cannot silently become a requirement.

Make one structural change at a time and rerun the relevant check. Compare the final candidate with the baseline using equivalent inputs. Explain any allowed variation. Investigate unexpected differences before continuing. A preservation check can stay green throughout.

## Check downstream impact

When a change affects a shared interface, persisted format or lifecycle, identify the assumption that keeps an existing consumer safe. Trace a concrete failure path beyond direct callers, including older data, configuration, generated clients or other languages where relevant.

Try to disprove the assumption at the consumer. For example, feed output from the changed writer to the oldest supported reader and check the decoded meaning. Report the observed result, a source-backed reason the path is unreachable, or the remaining uncertainty. A search with no matches cannot establish compatibility. Reassess the [execution mode](../../workflow-bootstrap/SKILL.md#choose-the-execution-mode) if the impact expands.

## Measure performance

1. Define the metric, unit, workload and start and end events. For acceptance, use the agreed criterion. Label exploratory results as observations and keep any open target explicit. Capture the baseline before optimizing and use a trace or other observation to locate the limiting work.
2. Check that the timed interval includes completion. Verify the amount of work, output correctness, errors and retries. For example, timing a queued export measures submission latency. To measure completion, wait for the file and check its contents.
3. Compare equivalent builds, data, load and cache conditions. Repeat comparable runs, alternating versions where practical. Record the sample count, a representative statistic and the spread for each, such as the median and range. Keep profiling overhead out of the comparison.
4. Report the before and after values, difference and evidence location. If incomplete work, unequal conditions or noise could explain the difference, call the comparison inconclusive. Limit a component result to that component. Only a measurement of the promised path can establish its performance.

## Exercise a running system

Use the project's instructions for the affected interface. Confirm the running build, isolated state and readiness before testing it. Perform the user action, observe the result and check required side effects, including writes that must be absent. Keep redacted evidence available after cleanup. Release only resources created for the run, including after failed attempts.

If the required path is unavailable, identify the missing prerequisite and what narrower checks established. Keep required proof open. A reusable project procedure is verified only after someone runs it through cleanup and confirms the evidence remains available.

See [sources and adaptations](sources.md#pstack).
