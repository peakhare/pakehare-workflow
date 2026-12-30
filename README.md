# agent-coding-workflow

An AI coding workflow for existing projects. Start with what the user wants and how to verify it. The issue owns tracked decisions, the pull request (PR) or handoff records evidence, and the current Spec describes delivered guarantees.

Look for an existing issue before starting a feature or bug fix. A project may explicitly allow a [low-risk local fix](skills/workflow-bootstrap/SKILL.md#decide-in-the-issue) without a new issue. Incidental maintenance needs none.

The main agent normally writes the change. A one-line authorization fix still needs an independent reviewer. Delegate implementation for team delivery, substantial coordination or parallel writers. See [how to choose](docs/workflow.md#choose-who-writes-and-who-reviews).

## Quick start

To have an agent set up the workflow, give it this prompt in the target project. Replace the path and commit ID:

> Follow `/path/to/agent-coding-workflow/INSTALL.md` to install the workflow at commit `<full SHA>` in this project. Check the project's issue and PR rules, preserve existing templates, and fill in the project profile using the project's own files. Verify the installation and report the changes. Do not commit, push, or publish.

To install the files yourself, check out and verify a trusted commit in **this workflow repository**. From its root, run the following with Git and Python 3.10 or later. No third-party packages are required.

For a new GitHub project without issue or PR templates, add `--github-templates` to **both** commands. Otherwise, omit the flag to keep existing templates.

```bash
project=/absolute/path/to/project
pin=$(git rev-parse HEAD)
python3 scripts/install.py "$project" --commit "$pin"
# Review the preview and confirm permission to write to the target project.
python3 scripts/install.py "$project" --commit "$pin" --apply
```

No harness selection or predefined roles are needed. See [read-only review examples](docs/read-only-review.md) for Pi, Codex, OMP and agy.

Follow [INSTALL.md](INSTALL.md) to complete the project profile, confirm delegation permissions, and try a small task. Rerun the installer with the same commit and options to verify the installation.

## Upgrade an existing project

From the workflow checkout at the new trusted commit, preview the upgrade first. The checkout needs the project's previous pin in its local Git history.

```bash
project=/absolute/path/to/project
pin=$(git rev-parse HEAD)
python3 scripts/install.py "$project" --commit "$pin" --upgrade
# Review the listed changes before applying.
python3 scripts/install.py "$project" --commit "$pin" --upgrade --apply
python3 scripts/install.py "$project" --commit "$pin" --upgrade
```

The last command should report no changes. The installer preserves the project profile, local instructions outside the managed block and the original GitHub template choice. Local edits to managed files block the upgrade. See [supported versions and recovery](INSTALL.md#upgrade-an-existing-installation).

## Where to start after installation

The managed block in `AGENTS.md` points to the project profile (`.agents/project-workflow.md`) and [workflow-bootstrap](skills/workflow-bootstrap/SKILL.md). Keep project conventions, commands, and permissions in the profile.

- [workflow-bootstrap](skills/workflow-bootstrap/SKILL.md) selects the next action and owns delivery decisions. Use [issue refinement](skills/issue-refinement/SKILL.md) for unresolved outcomes.
- [TDD](skills/tdd/SKILL.md) and the [verification guide](skills/agent-workflow/references/verification.md) cover implementation and proof. [Specialist methods](skills/agent-workflow/references/task-methods.md) depend on the task and technology.
- [agent-workflow](skills/agent-workflow/SKILL.md) handles delegation and independent review. [code-review](skills/code-review/SKILL.md) checks contracts and standards. For existing [PR feedback](skills/code-review/references/feedback.md), verify claims against the current PR revision.
- For a product, behavior or technical decision, use [PRD](skills/prd-writing/SKILL.md), [Spec](skills/spec-writing/SKILL.md) or [Design](skills/design-writing/SKILL.md) as needed. [Test uncertain assumptions](skills/codebase-design/references/alternatives.md#test-a-design-assumption) before choosing a design.

See the [workflow guide](docs/workflow.md), [customization guide](docs/customization.md), and [worked example: request body limits](examples/issue-to-pr/README.md).

## Maintenance

The [distribution manifest](distribution.json) lists 17 skills and the optional GitHub templates. The installer records each installation in the target project's `.agents/workflow.lock.json`. See the [changelog](CHANGELOG.md) for upgrade notes and [NOTICE.md](NOTICE.md) for sources and licenses.

```bash
python3 -B -m unittest discover -s tests -v
```

The tests check distribution contents, skill reachability from the workflow entry, links, template ownership, upgrade conflicts and rollback. They cannot establish whether a harness loaded the skills or completed an independent review.
