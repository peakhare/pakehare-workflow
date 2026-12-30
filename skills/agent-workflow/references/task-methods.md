# Task-specific methods

Confirm the affected technology and task from project sources. Use only the rows and cross-cutting methods that match your assignment. Project rules take precedence. These references add no roles, permissions or approval steps.

| Task | Design and implementation | Review |
| --- | --- | --- |
| Go implementation, interfaces, concurrency or resource handling | [Go patterns](../../golang-patterns/SKILL.md) | [Go review](../../code-review/references/go-review.md) for concurrency or resource changes |
| Go tests | [Go testing](../../golang-testing/SKILL.md) within [TDD](../../tdd/SKILL.md) | Check the affected behavior and test boundaries |
| Go build, vet or lint failure | [Build recovery](../../tdd/references/go-build-recovery.md) for the failing command | Inspect the result of rerunning that command |
| PostgreSQL queries, schema, transactions or pooling | [PostgreSQL patterns](../../postgres-patterns/SKILL.md) | [PostgreSQL review](../../code-review/references/postgres-review.md) |
| PostgreSQL migration | Use [PostgreSQL patterns](../../postgres-patterns/SKILL.md) and [database migrations](../../database-migrations/SKILL.md) under the project's deployment rules | Check compatibility and recovery with [PostgreSQL review](../../code-review/references/postgres-review.md) |

For another database engine, use its own locking and migration rules. A SQL file alone does not identify the engine.

## Across roles

- For failure or cancellation paths in Go or TypeScript/JavaScript, use [error handling](../../error-handling/SKILL.md) with the [Go](../../error-handling/references/go.md) or [TypeScript](../../error-handling/references/typescript.md) reference for the actual runtime. Check [silent failures](../../code-review/references/silent-failures.md) when a fallback may hide an error.
- For model spending or measured cache reuse, select [cost analysis](../../cost-aware-llm-pipeline/SKILL.md) or [prompt caching](../../prompt-caching-strategy/SKILL.md) as applicable. Preserve project budgets, provider choices and access rules.
- For an explicitly requested assessment of response quality, use [output evaluation](../../code-review/references/output-evaluation.md). Scores cannot establish domain correctness or delivery acceptance.

See [sources and licenses](ecc-sources.md).
