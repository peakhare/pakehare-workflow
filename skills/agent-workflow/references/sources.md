# Sources and Local Tradeoffs

Upstream: [mattpocock/skills](https://github.com/mattpocock/skills/tree/f3fc5632f401156837ee3872f14fe33ccf1024ea), reference revision `f3fc5632f401156837ee3872f14fe33ccf1024ea`. See the retained upstream [MIT license](UPSTREAM-LICENSE).

| Local entry point or supporting skill | Upstream source | Retained methods | Local adaptations |
| --- | --- | --- | --- |
| workflow-bootstrap | [to-spec](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/to-spec/SKILL.md), [to-tickets](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/to-tickets/SKILL.md) | Discussion synthesis, behavior and test decisions, vertical slices, actual dependencies | Issue-owned scope, decisions and observable acceptance; PR evidence and risk-based execution |
| agent-workflow | [implement](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/implement/SKILL.md), [implement-spec](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/implement-spec/SKILL.md) | TDD, independent reviewer, task dependencies, focused handoffs and isolated integration | Team execution; one implementer and one reviewer by default, main-agent document merging and acceptance; parallel work and recovery only when needed |
| tdd | [tdd](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/tdd/SKILL.md) and tests/mocking references | Public behavior interfaces, valid red/green, independent expected values, avoidance of batched horizontal implementation | No per-test approval after interfaces are approved, layered evidence, separate non-behavior checks and final gates |
| code-review | [code-review](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/code-review/SKILL.md) | Separate Spec/Standards axes, original sources, quality heuristics | One independent read-only reviewer by default; uncommitted and new file coverage; validation evidence and disposition types |
| codebase-design | [codebase-design](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/codebase-design/SKILL.md) and supporting references | Deep modules, complete interfaces, change locality, dependencies, replacement seams | Project language takes precedence; delegation for alternatives requires authorization; verify coverage before removing old tests |
| domain-modeling | [domain-modeling](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/engineering/domain-modeling/SKILL.md) and ADR/Glossary formats | Terminology clarification, concrete scenarios, on-demand ADRs, one-paragraph rationale | Main-agent control of document writes; candidates do not masquerade as delivered capabilities |
| grilling | [grilling](https://github.com/mattpocock/skills/blob/f3fc5632f401156837ee3872f14fe33ccf1024ea/skills/productivity/grilling/SKILL.md) | Decision trees, rounds of questions with settled prerequisites, recommended answers | Only unresolved questions affecting current scope, direct fact investigation by default, authorized delegation only |

## pstack

The [verification methods](verification.md), [design comparisons](../../codebase-design/references/alternatives.md) and selected handoff rules draw on [pstack](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) by Lauren Tan at revision `af458a9b16b38f5777f6961c27cd628910380dfa`. See the [upstream MIT license](PSTACK-UPSTREAM-LICENSE).

| Upstream method | Local use |
| --- | --- |
| `poteto-mode` playbooks for investigation, bug fixes, refactoring, performance and session pickup | Separate explanation from delivery, collect the relevant baseline and check actual progress on resumption. |
| `prototype` playbook and `arena` | Test a consequential technical choice in isolation. Compare options against the same cases and weigh advice against evidence. |
| `principle-separate-before-serializing-shared-state` | Isolate test resources across concurrent writers and sequence conflicting operations. |
| `principle-minimize-reader-load` and `principle-subtract-before-you-add` | Remove abandoned changes before handoff and keep specialist routing in one index. |
| `principle-fix-root-causes`, `no-comments`, `principle-attack-the-premise` and `blast-radius` | Locate the broken invariant, examine suppressions, check similar paths and test assumptions behind failed repairs or downstream compatibility. |
| `poteto-mode` handoffs and `principle-guard-the-context-window` | Send concise evidence and accessible references. Retain useful context for follow-up and recover it when replacing an agent. |
| `babysit` playbook and `bugbot-triage` | Verify [PR feedback](../../code-review/references/feedback.md) against the current revision. Keep external actions separately authorized. |
| `correct` and `principle-encode-lessons-in-structure` | Prove that checks catch recurring mistakes before retiring duplicate guidance. |
| `benchmark-checklist` and `create-verification-skill` | Check completed work, comparable measurements and reproducible user actions. Projects own commands, environments and thresholds. |

These methods fit the existing execution modes. They introduce no model selection, required plugin, automatic publishing or new approval stage.

## User-Customized Rules

The issue/PR split, risk-based execution modes, writing skills, lessons and ADR triggers are local workflow decisions, not upstream conventions.

Document simplification means reducing duplication and default loading scope, not omitting consequential contracts. The [workflow entry](../../workflow-bootstrap/SKILL.md) defines decision and evidence ownership. Local supporting skills [prd-writing](../../prd-writing/SKILL.md), [spec-writing](../../spec-writing/SKILL.md) and [design-writing](../../design-writing/SKILL.md) own their document methods; prd-writing selects focused clarification when needed, and design-writing selects domain-modeling and codebase-design for specialist work. Planning, execution and review link to those owners. All selected skills live in this project's `.agents/skills/` collection; execution does not depend on a local path to the upstream repository.

The runtime harness creates subagents on demand using authorized settings. Shared skills govern authorization, responsibilities, handoffs, and acceptance without binding to a particular subagent plugin. Installing skills does not configure trackers or authorize external writes.

## ECC Specialist Methods

The seven adapted specialist skills and five Agent-derived review/recovery references have their pinned original links, retained MIT/Supabase attribution, loading boundaries, and maintenance instructions documented in [ECC sources](ecc-sources.md). They supplement the existing workflow without changing its roles, Spec/Standards axes, or authorization rules.
