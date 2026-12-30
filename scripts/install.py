"""Preview, install or explicitly upgrade a project to a pinned workflow commit."""

import argparse
from dataclasses import dataclass
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args],
                                   env={**os.environ, "GIT_NO_LAZY_FETCH": "1"})


def digest(content):
    return hashlib.sha256(content).hexdigest()


@dataclass
class Release:
    commit: str
    manifest: dict
    files: dict[str, bytes]

    @property
    def config(self):
        return self.manifest["install"]

    @property
    def block(self):
        return self.files["templates/agent-entry-block.md"]

    @property
    def profile_template(self):
        return self.files["templates/project-workflow.md"]

    def payload(self, templates):
        payload = {}
        for name in self.manifest["skills"]:
            source = f"skills/{name}/"
            target = f"{self.config['skillsRoot']}/{name}/"
            if source + "SKILL.md" not in self.files:
                raise ValueError(f"Incomplete distribution: {source}")
            for path, content in self.files.items():
                if path.startswith(source):
                    payload[target + path.removeprefix(source)] = content
        if templates:
            for source, target in self.config["githubTemplates"].items():
                payload[target] = self.files[source]
        return payload

    def record(self, payload):
        return {
            "repository": self.manifest["repository"], "version": self.manifest["version"],
            "commit": self.commit,
            "files": {name: digest(data) for name, data in payload.items()},
            "entryBlock": {"path": self.config["agentEntry"], "sha256": digest(self.block)},
        }


def load(commit, *, legacy_roles=False):
    paths = ["distribution.json", "skills", "templates", "scripts/install.py"]
    if legacy_roles:
        paths.append("adapters")
    data = git("archive", "--format=tar", commit, "--", *paths)
    files = {}
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for item in archive:
            if item.isdir():
                continue
            if not item.isfile():
                raise ValueError(f"Unsupported source entry: {item.name}")
            files[item.name] = archive.extractfile(item).read()
    return Release(commit, json.loads(files["distribution.json"]), files)


def destination(root, name):
    path = root / name
    if Path(name).is_absolute() or not path.is_relative_to(root) or ".." in path.parts:
        raise ValueError(f"Invalid destination: {name}")
    current = root
    for part in path.relative_to(root).parts:
        current /= part
        if current.is_symlink() or (current != path and current.exists() and not current.is_dir()):
            raise ValueError(f"Unsafe destination: {current}")
    if path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
        raise ValueError(f"Expected an unshared regular file: {path}")
    return path


def previous_release(current, record):
    """Use the lock to locate an ancestor, never as a list of paths to write or delete."""
    commit = record.get("commit")
    if (not isinstance(commit, str) or len(commit) != len(current.commit)
            or not re.fullmatch("[0-9a-f]+", commit)):
        raise ValueError("Invalid installed commit in workflow lock")
    if commit == current.commit:
        return current
    try:
        git("merge-base", "--is-ancestor", commit, current.commit)
        old = load(commit, legacy_roles=bool(record.get("adapters")))
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"Installed commit {commit} must be a locally available ancestor of "
                         f"{current.commit}. Check history and upgrade direction") from exc
    repositories = {current.manifest["repository"],
                    *current.manifest.get("previousRepositories", [])}
    if (old.manifest["name"] != current.manifest["name"]
            or old.manifest["repository"] not in repositories
            or old.manifest["lock"]["path"] != current.manifest["lock"]["path"]
            or any(old.config[key] != current.config[key]
                   for key in ("skillsRoot", "projectWorkflow", "agentEntry"))):
        raise ValueError("Incompatible workflow source or installation layout")
    return old


def verify_record(release, payload, record, lock):
    expected = release.record(payload)
    # 0.3 recorded harness roles. Verify their provenance but leave the files project-owned.
    if "adapters" in release.manifest:
        roles = record.get("adapters")
        if not isinstance(roles, list) or not all(isinstance(role, str) for role in roles):
            raise ValueError(f"Invalid legacy adapter list: {lock}")
        expected["adapters"] = sorted(set(roles))
        for role in roles:
            if role not in release.manifest["adapters"]:
                raise ValueError(f"Unknown legacy adapter in {lock}")
            prefix = f"adapters/{role}/agents/"
            folder = release.manifest["adapters"][role]["roleDirectory"]
            for path, data in release.files.items():
                if path.startswith(prefix):
                    expected["files"][folder + "/" + path.removeprefix(prefix)] = digest(data)
    if record != expected:
        raise ValueError(f"Installation record does not match its source and options: {lock}")


def check_entry(release, path, content):
    markers = [m.encode() for m in release.config["entryBlock"].values()]
    if release.block not in content or any(content.count(m) != 1 for m in markers):
        raise ValueError(f"Missing, duplicate or modified managed block: {path}")


def check_file(path, expected):
    if expected is None:
        if path.exists():
            raise ValueError(f"Existing file: {path}")
    elif not path.exists() or path.read_bytes() != expected:
        raise ValueError(f"Missing or modified managed file: {path}")


@dataclass
class Change:
    path: Path
    before: bytes | None
    after: bytes | None

    @property
    def action(self):
        if self.before is None:
            return "Create"
        if self.after is None:
            return "Remove"
        return "Update"


def managed_changes(root, current, previous_skills, previous, payload):
    changes = []
    for skill in current.manifest["skills"]:
        if skill not in previous_skills:
            folder = root / current.config["skillsRoot"] / skill
            if folder.exists() or folder.is_symlink():
                raise ValueError(f"Existing skill: {folder}")
    conflicts = []
    for name in sorted(previous.keys() | payload.keys()):
        before, after = previous.get(name), payload.get(name)
        try:
            path = destination(root, name)
            check_file(path, before)
        except (ValueError, OSError) as exc:
            conflicts.append(str(exc))
            continue
        if before != after:
            changes.append(Change(path, before, after))
    if conflicts:
        raise ValueError("\n".join(conflicts))
    return changes


def plan(root, current, args):
    config = current.config
    lock = destination(root, current.manifest["lock"]["path"])
    profile = destination(root, config["projectWorkflow"])
    entry = destination(root, config["agentEntry"])
    original = entry.read_bytes() if entry.exists() else None
    text = original or b""
    text.decode("utf-8")
    previous = {}
    previous_skills = set()
    templates = args.github_templates
    changes = []
    lock_bytes = lock.read_bytes() if lock.exists() else None
    record = json.loads(lock_bytes) if lock_bytes is not None else None
    if lock_bytes is not None:
        if not isinstance(record, dict) or not isinstance(record.get("files"), dict):
            raise ValueError(f"Invalid installation record: {lock}")
        if not args.upgrade and record.get("commit") != current.commit:
            raise ValueError(f"Different installation: {lock}. Preview with --upgrade")
        old = previous_release(current, record)
        if args.upgrade:
            targets = old.config["githubTemplates"].values()
            templates = any(name in record["files"] for name in targets)
            if args.github_templates and not templates:
                raise ValueError("--upgrade preserves the original GitHub template choice")
        previous = old.payload(templates)
        verify_record(old, previous, record, lock)
        previous_skills = set(old.manifest["skills"])
        if not profile.exists():
            raise ValueError(f"Missing project profile: {profile}")
        check_entry(old, entry, text)
        updated = text.replace(old.block, current.block, 1)
        if old.commit != current.commit:
            print(f"Upgrade from {record['version']} @ {old.commit}")
            print(f"Preserve {config['projectWorkflow']} and local entry text")
            if old.profile_template != current.profile_template:
                print("Review changed profile defaults in templates/project-workflow.md.")
            if record.get("adapters"):
                print("Legacy role files stay in place under project ownership.")
    else:
        if args.upgrade:
            raise ValueError(f"Cannot upgrade without an existing installation record: {lock}")
        if any(m.encode() in text for m in config["entryBlock"].values()):
            raise ValueError(f"Unmanaged workflow block: {entry}")
        check_file(profile, None)
        changes.append(Change(profile, None, current.profile_template))
        updated = text + (b"\n\n" if text else b"") + current.block

    check_entry(current, entry, updated)
    payload = current.payload(templates)
    changes.extend(managed_changes(root, current, previous_skills, previous, payload))
    if original != updated:
        changes.append(Change(entry, original, updated))
    print(f"{len(current.manifest['skills'])} skills. GitHub templates: "
          + ("managed" if templates else "project-owned"))
    new_record = current.record(payload)
    if record != new_record:
        data = (json.dumps(new_record, indent=2, sort_keys=True) + "\n").encode()
        changes.append(Change(lock, lock_bytes, data))
    return changes


def stage_replacements(root, stage, changes):
    for change in changes:
        if change.before is None:
            continue
        name = change.path.relative_to(root)
        path = destination(root, name)
        backup = stage / "before" / name
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, backup)
        check_file(backup, change.before)
        if change.after is not None:
            staged = stage / "after" / name
            staged.parent.mkdir(parents=True, exist_ok=True)
            staged.write_bytes(change.after)
            shutil.copymode(path, staged)


def apply_changes(root, changes):
    """Stage replacements and backups before modifying the project. Publish the lock last."""
    stage = Path(tempfile.mkdtemp(prefix=".workflow-", dir=root))
    applied = []
    created_dirs = []
    try:
        stage_replacements(root, stage, changes)
        for change in changes:
            name = change.path.relative_to(root)
            path = destination(root, name)
            check_file(path, change.before)
            if change.before is None:
                for parent in reversed(name.parents):
                    folder = root / parent
                    if not folder.exists():
                        folder.mkdir()
                        created_dirs.append(folder)
                with path.open("xb") as output:
                    applied.append(change)
                    output.write(change.after)
                continue
            if change.after is None:
                path.unlink()
            else:
                os.replace(stage / "after" / name, path)
            applied.append(change)
    except (OSError, ValueError, KeyboardInterrupt):
        try:
            for change in reversed(applied):
                name = change.path.relative_to(root)
                if change.before is None:
                    change.path.unlink()
                else:
                    os.replace(stage / "before" / name, change.path)
            for folder in reversed(created_dirs):
                folder.rmdir()
        except OSError as exc:
            raise OSError(f"Rollback incomplete. Preserve {stage} for recovery: {exc}") from exc
        shutil.rmtree(stage)
        raise
    shutil.rmtree(stage)


def prune_empty_folders(skills_root, changes):
    # Only consider parents of retired files. An empty directory can block a later re-add.
    for change in changes:
        if change.after is not None or not change.path.is_relative_to(skills_root):
            continue
        folder = change.path.parent
        while folder != skills_root:
            try:
                folder.rmdir()
            except OSError:
                break  # Keep directories that still contain local files or cannot be removed.
            folder = folder.parent


def install(args):
    root = args.target.resolve(strict=True)
    if not root.is_dir() or root.is_relative_to(ROOT):
        raise ValueError("Choose a project directory outside the workflow checkout")
    if args.commit != git("rev-parse", "HEAD").decode().strip():
        raise ValueError("--commit must match the full commit ID of the workflow checkout")
    current = load(args.commit)
    if current.files.get("scripts/install.py") != Path(__file__).read_bytes():
        raise ValueError("The installer must match the pinned checkout")
    print(f"{root}: {current.manifest['name']} {current.manifest['version']} @ {args.commit}")
    changes = plan(root, current, args)
    if not changes:
        print("Already installed; no changes.")
        return
    for change in changes:
        print(f"{change.action} {change.path.relative_to(root)}")
    if not args.apply:
        print("Preview only. Repeat with --apply to write the changes.")
        return
    apply_changes(root, changes)
    if args.upgrade:
        prune_empty_folders(root / current.config["skillsRoot"], changes)
        print("Workflow upgraded. Review the project profile and reload skills per INSTALL.md.")
    else:
        print("Files installed. Complete the profile and verify runtime controls per INSTALL.md.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("target", type=Path, help="existing project root")
    parser.add_argument("--commit", required=True, help="trusted full workflow commit ID")
    parser.add_argument("--github-templates", action="store_true",
                        help="also create the GitHub issue and PR templates")
    parser.add_argument("--upgrade", action="store_true",
                        help="upgrade an existing installation, retaining its template choice")
    parser.add_argument("--apply", action="store_true", help="write files after preflight")
    try:
        install(parser.parse_args())
    except (ValueError, OSError, subprocess.CalledProcessError, tarfile.TarError) as exc:
        parser.error(f"{exc}. For manual installation or recovery see INSTALL.md")


if __name__ == "__main__":
    main()
