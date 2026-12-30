# Install or upgrade the issue-driven workflow

For a project with `.agents/workflow.lock.json`, see [Upgrade an existing installation](#upgrade-an-existing-installation).

Before installing, confirm the target project root, the pinned workflow commit, and where you may write. Installation does not authorize creating tracker items, committing, pushing, deploying, installing plugins, or modifying application code or CI. Do not request application credentials for installation.

## 1. Check the project and the workflow source

- Read the project rules. Confirm the root, branch, working tree, agent instructions, existing skills, and delegation permissions. Identify the project's issue and PR platforms, any secondary tracker, existing templates, document owners, and verification commands.
- Check out a trusted commit of this workflow repository outside the target project and verify its full SHA. Do not follow a moving branch tip by default or treat uncommitted files as release content.
- Compare existing paths with the [distribution manifest](distribution.json). If names or entry instructions conflict, an installation is incomplete, or ownership is unclear, report the paths and differences. Do not overwrite or delete project files to resolve conflicts. Project security and approval rules take precedence.

## 2. Install the files

The installer requires Git and Python 3.10 or later. The commands below use `"$PWD"` as the destination, so run them from the **target project root**, outside the workflow checkout. Make sure no other process is writing to the target files.

The example below creates issue and PR templates for a GitHub project that has neither. **Omit `--github-templates` from both commands** if the project already has templates or does not use GitHub.

```bash
workflow=/absolute/path/to/agent-coding-workflow
pin='<verified full commit SHA>'
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --github-templates
# Review the preview and confirm permission to write.
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --github-templates --apply
```

The installer reads files from the pinned Git commit, not the working tree. It does not contact a remote. No harness selection or role files are required. Leave existing user and project harness configuration untouched.

On first installation, the script creates new files, appends the [managed block](templates/agent-entry-block.md) to `AGENTS.md`, and writes the installation record last. With `--github-templates`, it also installs:

- The [issue template](skills/workflow-bootstrap/references/issue.md) at `.github/ISSUE_TEMPLATE/delivery.md`.
- The [PR template](skills/workflow-bootstrap/references/pull-request.md) at `.github/pull_request_template.md`.

Without `--upgrade`, the installer verifies an existing installation only at the original commit with the same options. If a write fails, see [Recovery](#recovery).

### Manual installation

If you cannot run the script or the project uses a different agent entry file:

1. For each skill in the manifest, copy the entire `skills/<name>/` directory, including references and licenses, to `.agents/skills/<name>/`. Copy the GitHub templates only if requested.
2. Create `.agents/project-workflow.md` from the [project profile template](templates/project-workflow.md). Append exactly one managed block to the actual agent entry file, preserving the rest of its contents.
3. Follow steps 3 and 4 to complete the profile and record and verify the installation. Do not copy the workflow repository's top-level scripts, guides, or tests.

## 3. Complete the project profile

The installer leaves project-specific settings blank. Fill in `.agents/project-workflow.md` using project sources, preferably by linking to existing instructions. Mark missing information as unknown or pending confirmation. Never guess commands or treat a missing entry as authorization.

1. **Tracking.** Record issue and PR rules, permissions, linked tasks and closure criteria. Keep the default issue requirement unless the project explicitly permits the [limited bug-fix exception](skills/workflow-bootstrap/SKILL.md#decide-in-the-issue). Missing access never grants an exception.
2. **Documentation and checks.** Locate existing requirements, behavior, designs, decisions and lessons. Record real commands, prerequisites and required coverage. Leave project-owned lessons in place. Create no empty documents.
3. **Permissions and runtime.** Record delegation, branch, publication and acceptance rules. Consult the [read-only review guide](docs/read-only-review.md) in this checkout. Record an approved launch method, version and evidence in the project profile only after verifying the [runtime controls](skills/agent-workflow/SKILL.md#runtime-controls). Leave unknown capabilities marked `Unverified`. The guide stays upstream. Installation launches no agents.

## 4. Verify the installation and try a task

Check the installation record at `.agents/workflow.lock.json`. For a manual installation, create it with the same fields:

| Field | Contents |
| --- | --- |
| `repository`, `version`, `commit` | Source repository, workflow version, and full commit ID |
| `files` | Map of project-relative paths to hexadecimal SHA-256 digests of the raw bytes of managed skill files and selected GitHub templates |
| `entryBlock` | The actual entry file's `path` and the `sha256` digest of the template block, including its trailing newline |

The project owns the profile and everything outside the managed block in the entry file. For a scripted installation, repeat the command with the same arguments. Expect no file changes. For either installation method, check relative links, confirm there is exactly one managed block, and inspect project customizations and templates.

Reload skills as required. Once authorized, use the [core scenarios](skills/agent-workflow/references/scenarios.md#core-trials) to check behavior. Verify the reviewer's actual tool access and fresh context separately before counting an independent review.

Report the version and commit, skill count, selected templates, actual changes, check results, remaining unknowns, and actions not taken. Distinguish **files installed** from **runtime controls verified**.

## Upgrade an existing installation

Use the installer from the **new** trusted checkout (0.8.0 or later). The installed commit must be available locally as an ancestor of the new pin. The same pin runs verification. This works with the standard layout and lock from 0.3.0 onward, including installations that recorded the previous repository URL. A missing lock, older playbook layout or custom entry path requires manual reconciliation.

Run these commands from the target project. Keep a recoverable copy of the project and stop other writers while applying changes.

```bash
workflow=/absolute/path/to/agent-coding-workflow
pin='<verified new full commit SHA>'
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --upgrade
# Review the old and new pins, template ownership and every create, update and removal.
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --upgrade --apply
python3 "$workflow/scripts/install.py" "$PWD" --commit "$pin" --upgrade
```

The preview writes nothing. The installer reconstructs the old distribution from Git, compares the lock and installed bytes with that distribution, and checks new paths for conflicts. It reads both commits locally and never runs the old installer. The apply command repeats those checks.

| Project content | Upgrade behavior |
| --- | --- |
| Managed skills and references | Add new files, replace unchanged old copies and remove retired files only when they match the old pin. Preserve unrelated files and remove only empty folders left by retired skill files. |
| `AGENTS.md` | Replace the single intact managed block. Preserve all surrounding bytes. |
| `.agents/project-workflow.md` | Preserve as written. If the profile template changed, compare it with the [new defaults](templates/project-workflow.md) and adopt relevant settings separately. |
| GitHub templates | Omit `--github-templates`. The old record determines whether to upgrade managed templates or leave project templates alone. An upgrade cannot opt a project in. |
| Legacy 0.3.0 role files | Leave in place under project ownership. The new lock no longer tracks them. Check delegation capabilities separately. |
| `.agents/workflow.lock.json` | Write the new pin and digests last. Even two commits at the same version can have different pins. |

Expect `Already installed; no changes.` on the final run. Review the project diff and [reload the skills](#4-verify-the-installation-and-try-a-task). When moving to 0.9.0, check local instructions for calls to the retired `grilling` skill and use `issue-refinement` instead. Review the optional profile fields for issue policy, lessons and verified review methods. Upgrading grants no additional permissions.

### Recovery

- **Preflight failed.** No files changed. For missing history, use a checkout containing both commits and their ancestry. For a changed or missing managed file, save local work first. Compare it with the recorded commit, move intentional customizations into project-owned files where appropriate, then restore the verified old copy before retrying. Resolve new path collisions explicitly. Never edit lock hashes to bypass a conflict.
- **Write failed.** The installer backs up each file it replaces or removes and attempts to undo changes on write errors. After rollback, inspect the project and preview again.
- **Interrupted process or incomplete rollback.** A forced stop can leave a partial installation. Preserve any `.workflow-*` staging directory in the project root. Compare its `before/` files, the project backup and the recorded pin. Restore the affected paths and original lock together, preserving local work. Verify the original installation before retrying. Keep staging files out of commits.
