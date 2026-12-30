"""Upgrade disposable installations through two real Git commits."""

from argparse import Namespace
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
from unittest.mock import patch

from test_install import InstallerCase, MANIFEST, commit_source, snapshot


class UpgradeTests(InstallerCase):
    def setUp(self):
        super().setUp()
        self.source = Path(shutil.copytree(self.source, self.project.parent / "workflow"))
        (self.source / "skills/tdd/untracked").unlink()
        self.lock = self.project / MANIFEST["lock"]["path"]
        self.profile = self.project / MANIFEST["install"]["projectWorkflow"]
        self.skills = self.project / MANIFEST["install"]["skillsRoot"]
        self.template = self.project / ".github/ISSUE_TEMPLATE/delivery.md"

    def advance(self):
        self.previous = self.sha
        manifest = dict(MANIFEST, version="1.0.0", skills=[*MANIFEST["skills"], "new-skill"])
        (self.source / "distribution.json").write_text(json.dumps(manifest))
        added = self.source / "skills/new-skill/SKILL.md"
        added.parent.mkdir()
        added.write_text("A new skill\n")
        (self.source / "skills/tdd/tests.md").unlink()
        (self.source / "skills/tdd/SKILL.md").write_text("Updated instructions\n")
        (self.source / "skills/workflow-bootstrap/references/issue.md").write_text("New issue\n")
        (self.source / "templates/project-workflow.md").write_text("New project defaults\n")
        block = self.source / "templates/agent-entry-block.md"
        block.write_bytes(block.read_bytes().replace(b"## AI coding workflow", b"## Updated"))
        self.sha = commit_source(self.source)

    def assert_blocked(self, *args):
        before = snapshot(self.project)
        result = self.install("--apply", *args, ok=False)
        self.assertEqual(snapshot(self.project), before)
        return result.stderr

    def test_upgrade_and_repeat(self):
        prefix = b"# Local policy\r\nKeep this.\r\n"
        suffix = b"\r\n## Local comment without a newline"
        self.entry.write_bytes(prefix)
        self.install("--apply")
        self.entry.write_bytes(self.entry.read_bytes() + suffix)
        self.entry.chmod(0o640)
        self.advance()
        (self.source / "skills/tdd/SKILL.md").write_text("Uncommitted edit\n")
        local_paths = (self.profile, self.template, self.skills / "custom/SKILL.md",
                       self.skills / "tdd/personal.md")
        for path in local_paths:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(b"Local content\r\n")
        before = snapshot(self.project)
        self.assertIn("--upgrade", self.assert_blocked())
        preview = self.install("--upgrade").stdout
        self.assertEqual(snapshot(self.project), before)
        for item in (self.previous, self.sha, "new-skill/SKILL.md", "tdd/SKILL.md", "tdd/tests.md",
                     "AGENTS.md", "workflow.lock.json"):
            self.assertIn(item, preview)
        self.install("--upgrade", "--apply")
        block = (self.source / "templates/agent-entry-block.md").read_bytes()
        self.assertEqual(self.entry.read_bytes(), prefix + b"\n\n" + block + suffix)
        self.assertEqual(self.entry.stat().st_mode & 0o777, 0o640)
        for path in local_paths:
            self.assertEqual(path.read_bytes(), b"Local content\r\n")
        self.assertFalse((self.skills / "tdd/tests.md").exists())
        self.assertEqual((self.skills / "tdd/SKILL.md").read_text(), "Updated instructions\n")
        self.assertEqual((self.skills / "new-skill/SKILL.md").read_text(), "A new skill\n")
        lock = json.loads(self.lock.read_bytes())
        self.assertEqual((lock["commit"], lock["version"]), (self.sha, "1.0.0"))
        after = snapshot(self.project)
        self.install("--upgrade", "--apply")
        self.install("--apply")
        self.assertEqual(snapshot(self.project), after)

    def test_same_version_new_pin_only_updates_lock(self):
        self.install("--apply")
        before = snapshot(self.project)
        (self.source / "scripts/release-note.txt").write_text("Metadata change")
        self.sha = commit_source(self.source)
        result = self.install("--upgrade", "--apply")
        operations = [line for line in result.stdout.splitlines()
                      if line.startswith(("Update ", "Create ", "Remove "))]
        self.assertEqual(operations, [f"Update {MANIFEST['lock']['path']}"])
        lock = json.loads(self.lock.read_bytes())
        self.assertEqual(lock["commit"], self.sha)
        self.assertEqual(lock["version"], MANIFEST["version"])
        before[self.lock.relative_to(self.project)] = self.lock.read_bytes()
        self.assertEqual(snapshot(self.project), before)
        self.install("--upgrade")

    def test_preserves_template_selection(self):
        self.install("--github-templates", "--apply")
        self.advance()
        self.install("--upgrade", "--apply")
        self.assertEqual(self.template.read_text(), "New issue\n")
        self.install("--github-templates")
        self.install("--upgrade", "--github-templates", "--apply")

    def test_requires_installation_and_retains_opt_out(self):
        self.assert_blocked("--upgrade")
        self.install("--apply")
        self.advance()
        self.assert_blocked("--upgrade", "--github-templates")
        self.install("--upgrade", "--apply")
        self.assertFalse((self.project / ".github").exists())

    def test_conflicts_stop_before_any_write(self):
        self.install("--apply", "--github-templates")
        self.advance()
        for path in (self.skills / "tdd/SKILL.md", self.skills / "tdd/tests.md",
                     self.skills / "issue-refinement/SKILL.md", self.template, self.entry, self.profile):
            with self.subTest(path=path):
                content = path.read_bytes()
                if path != self.profile:
                    path.write_text("Edited locally")
                    self.assertIn(path.name, self.assert_blocked("--upgrade"))
                path.unlink()
                self.assertIn(path.name, self.assert_blocked("--upgrade"))
                path.write_bytes(content)
        self.entry.write_bytes(self.entry.read_bytes() * 2)
        self.assert_blocked("--upgrade")

    def test_previous_repository_and_legacy_roles(self):
        # Model the 0.3 lock, which also tracked generated harness role files.
        manifest = dict(MANIFEST, version="0.3.0", repository=MANIFEST["previousRepositories"][0],
                        adapters={"example": {"roleDirectory": ".example/agents"}})
        (self.source / "distribution.json").write_text(json.dumps(manifest))
        role = self.source / "adapters/example/agents/reviewer.md"
        role.parent.mkdir(parents=True)
        role.write_text("Original role")
        subprocess.run(["git", "-C", str(self.source), "add", "--", "adapters"], check=True)
        self.sha = commit_source(self.source)
        self.install("--apply")
        record = json.loads(self.lock.read_bytes())
        record["adapters"] = ["example"]
        relative = ".example/agents/reviewer.md"
        record["files"][relative] = hashlib.sha256(role.read_bytes()).hexdigest()
        self.lock.write_text(json.dumps(record))
        local = self.project / relative
        local.parent.mkdir(parents=True)
        local.write_text("Customized role")
        self.advance()
        self.install("--upgrade", "--apply")
        updated = json.loads(self.lock.read_bytes())
        self.assertEqual(updated["repository"], MANIFEST["repository"])
        self.assertNotIn("adapters", updated)
        self.assertNotIn(relative, updated["files"])
        self.assertEqual(local.read_text(), "Customized role")
        self.install("--upgrade")

    def test_new_skill_collision(self):
        self.install("--apply")
        self.advance()
        local = self.skills / "new-skill/local.md"
        local.parent.mkdir()
        local.write_text("Local skill")
        self.assertIn("new-skill", self.assert_blocked("--upgrade"))

    def test_refuses_forged_or_broken_record(self):
        self.install("--apply")
        self.advance()
        installed = json.loads(self.lock.read_bytes())
        injected = dict(installed["files"], **{"../outside": "0" * 64})
        for record in ([], {}, dict(installed, repository="other"), dict(installed, files=injected),
                       dict(installed, files=[]), dict(installed, entryBlock={}),
                       dict(installed, commit="HEAD"), dict(installed, commit="0" * 40)):
            with self.subTest(record=list(record)):
                self.lock.write_text(json.dumps(record))
                self.assert_blocked("--upgrade")

    def test_rejects_unsafe_paths(self):
        self.install("--apply")
        self.advance()
        outside = self.project.parent / "outside"
        outside.mkdir()
        link = self.skills / "new-skill"
        link.symlink_to(outside, target_is_directory=True)
        self.assert_blocked("--upgrade")
        self.assertEqual(list(outside.iterdir()), [])
        link.unlink()
        target = self.skills / "tdd/tests.md"
        (outside / "other").hardlink_to(target)
        self.assert_blocked("--upgrade")

    def test_rolls_back_if_the_last_write_fails(self):
        self.install("--apply", "--github-templates")
        self.advance()
        before = snapshot(self.project)
        original_replace = os.replace
        reached_lock = False

        def fail_lock(source, target):
            nonlocal reached_lock
            if target == self.lock:
                reached_lock = True
                self.assertTrue((self.skills / "new-skill/SKILL.md").is_file())
                self.assertFalse((self.skills / "tdd/tests.md").exists())
                self.assertIn("## Updated", self.entry.read_text())
                self.assertEqual(self.template.read_text(), "New issue\n")
                raise OSError("simulated write failure")
            original_replace(source, target)

        installer = runpy.run_path(str(self.source / "scripts/install.py"))
        args = Namespace(target=self.project, commit=self.sha, upgrade=True, github_templates=False)
        release = installer["load"](self.sha)
        with patch("builtins.print"):
            changes = installer["plan"](self.project, release, args)
        with patch("os.replace", side_effect=fail_lock):
            with self.assertRaisesRegex(OSError, "simulated"):
                installer["apply_changes"](self.project, changes)
        self.assertTrue(reached_lock)
        self.assertEqual(snapshot(self.project), before)
        self.assertFalse((self.skills / "new-skill").exists())
        self.assertFalse(list(self.project.glob(".workflow-*")))
        self.install("--upgrade", "--apply")

    def test_upgrade_retires_old_skill_and_keeps_project_lessons(self):
        # Recreate an earlier distribution in the fixture's history.
        manifest = self.source / "distribution.json"
        previous = dict(MANIFEST, version="0.8.0", skills=[*MANIFEST["skills"], "grilling"])
        manifest.write_text(json.dumps(previous))
        legacy = self.source / "skills/grilling/SKILL.md"
        legacy.parent.mkdir(exist_ok=True)
        legacy.write_text("Former skill\n")
        self.sha = commit_source(self.source)
        lessons = self.project / "LESSONS.md"
        lessons.write_bytes(b"# Project lessons\r\n")
        self.install("--apply")
        original = snapshot(self.project)
        manifest.write_text(json.dumps(MANIFEST))
        legacy.unlink()
        self.sha = commit_source(self.source)
        retired = self.skills / "grilling/SKILL.md"
        retired.write_text("Local changes")
        self.assertIn("grilling", self.assert_blocked("--upgrade"))
        retired.write_bytes(original[retired.relative_to(self.project)])
        self.assertIn("Remove .agents/skills/grilling/SKILL.md", self.install("--upgrade").stdout)
        self.assertEqual(snapshot(self.project), original)
        self.install("--upgrade", "--apply")
        self.assertFalse(retired.parent.exists())
        self.assertEqual(lessons.read_bytes(), b"# Project lessons\r\n")
        self.assertNotIn("LESSONS.md", json.loads(self.lock.read_bytes())["files"])
        self.install("--upgrade")

    def test_removed_skills_leave_only_local_files(self):
        self.install("--apply")
        note = self.skills / "issue-refinement/notes.md"
        note.write_text("Local content")
        removed = {"issue-refinement", "domain-modeling"}
        skills = [name for name in MANIFEST["skills"] if name not in removed]
        (self.source / "distribution.json").write_text(json.dumps(dict(MANIFEST, skills=skills)))
        self.sha = commit_source(self.source)
        self.install("--upgrade", "--apply")
        self.assertEqual(list(note.parent.iterdir()), [note])
        self.assertEqual(note.read_text(), "Local content")
        self.assertFalse((self.skills / "domain-modeling").exists())
        self.install("--upgrade")

    def test_new_file_collision_in_existing_skill(self):
        self.install("--apply")
        path = self.skills / "tdd/local.md"
        path.write_text("Local content")
        (self.source / "skills/tdd/local.md").write_text("Upstream content")
        self.sha = commit_source(self.source)
        self.assertIn(path.name, self.assert_blocked("--upgrade"))

    def test_refuses_downgrade(self):
        self.advance()
        self.install("--apply")
        subprocess.run(["git", "-C", str(self.source), "switch", "--detach", self.previous],
                       check=True, capture_output=True)
        self.sha = self.previous
        self.assert_blocked("--upgrade")
