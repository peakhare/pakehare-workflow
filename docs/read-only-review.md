# Running a read-only review

Use these examples to check what a harness can enforce before assigning an [independent review](../skills/agent-workflow/SKILL.md#runtime-controls). They are operator examples for a new local session. If your orchestrator creates the reviewer, inspect the controls on that child. Flags from a separate terminal session do not apply to it.

## Prepare the review

1. Use a fresh session with no inherited writer or coordinator conversation. Keep the candidate stable. Supply the fixed base, complete candidate, original requirements, project rules, absolute path to `code-review/SKILL.md` and evidence locations. For a reviewer without shell access, supply a readable diff and any untracked files as well as the candidate source.
2. Use only authorized tools and keep mandatory project controls in effect. Check for other write paths through plugins, hooks, MCP servers, nested agents or external services. A worktree isolates files from another checkout but still allows edits. Requiring approval also leaves an escalation path.
3. Verify the effective restrictions in a disposable workspace before relying on them. Confirm a known file is readable and that create, edit and delete operations on scratch files are unavailable or denied. Check tool inventory or denial records and compare the files afterward. An unchanged tree alone cannot establish that writes were impossible.

Choose the example for the active harness. Run it in the candidate directory only when authorized. Check the installed version and `--help` before reuse. Start a fresh review without resume, continue or fork flags. For example, prepare a brief with an absolute path to a complete, readable review packet.

```bash
brief="Read $PWD/.agents/skills/code-review/SKILL.md and /path/to/review-packet.md. Review the full candidate against the stated base and requirements. Return findings and evidence only."
```

## Pi 1.12.0

```bash
pi --no-session --no-extensions --no-mcp --tools read,grep,find,ls -p "$brief"
```

The plain tool list replaces the default selection. Pi keeps MCP tools separately, so use `--no-mcp` too. Check that no custom extensions or command tools remain. `--no-session` controls persistence. It does not enforce permissions.

## Codex CLI 0.180.0

```bash
codex --ask-for-approval never exec --sandbox read-only --ephemeral \
  --no-read-memories --no-subagents --web-search disabled "$brief"
```

The sandbox limits local command writes. MCP tools can run outside that sandbox. Verify that writable integrations are absent or disabled before relying on this session. [Codex subagents](https://developers.openai.com/codex/subagents) inherit the parent's sandbox and approval settings. A reviewer name cannot narrow a writable parent. A separate authorized read-only session can avoid that inheritance.

## OMP 19.8.15

```bash
omp --no-session --no-tools --tools read,grep,glob -p "$brief"
```

In this version `--no-tools` allows the specified built-ins and excludes extensions, custom tools, MCP, LSP and memory. Inspect the tool list without sending a model request. Expect only `read`, `grep` and `glob` in `dumpTools` and zero prior messages. The read tool also supports URLs. Apply project network restrictions separately.

```bash
printf '%s\n' '{"type":"get_state"}' | \
  omp --no-session --no-tools --tools read,grep,glob --mode rpc | \
  jq 'select(.command == "get_state") | .data | {messageCount, tools: [.dumpTools[].name]}'
```

## Antigravity CLI 1.6.6 (agy)

```bash
rules='{"permissions":{"deny":["write_file(*)","command(*)","mcp(*)","read_url(*)","execute_url(*)","download_url(*)"]}}'
agy --no-server --mode plan --sandbox --settings "$rules" -p '/permissions'
agy --no-server --mode plan --sandbox --settings "$rules" -p "$brief"
```

[Headless runs](https://antigravity.google/docs/cli/headless/) start without prior conversation by default. This does not guarantee that no history is stored. Check that all six denies appear and that required existing rules still apply. These [permission rules](https://antigravity.google/docs/permissions/) apply to this invocation. Plan mode alone is insufficient. The [terminal sandbox](https://antigravity.google/docs/cli/sandbox/) can mount the project read-write. Check any remaining tools, including delegation and hooks, before assigning a formal review. Never use a full-access discussion as evidence of read-only review.

If native [subagents](https://antigravity.google/docs/subagents/) are available, a transient `define_subagent` with only file-reading and search tools can avoid a second CLI process. Inspect the actual tool list and inherited permissions. The built-in `research` name alone does not establish a write restriction.

## Record the result

In the project profile, record the harness version, launch method, checks and limitations. Recheck after a configuration or version change. If the harness cannot verify fresh context and read-only access, report the missing control and keep required independent review open. A writer can run checks that require generated files and supply the results for inspection.
