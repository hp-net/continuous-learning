#!/usr/bin/env python3
"""Install generic skill folders in an explicit existing project; preview by default."""

import argparse
from pathlib import Path
import shutil
import sys

KIT = Path(__file__).resolve().parents[1]
SKILLS = ("continuous-learning", "skill-evolution", "knowledge-curator")
TARGETS = {
    "cezar": ".ai/skills",
    "agents": ".agents/skills",
    "opencode": ".opencode/skills",
    "claude": ".claude/skills",
}


class InstallError(Exception):
    pass


def guard_components(root: Path, relative: Path) -> Path:
    """Reject symlink traversal and non-directory components below root."""
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise InstallError(f"Refusing symlink: {current}")
        if current.exists() and not current.is_dir():
            raise InstallError(f"Not a directory: {current}")
    return current


def fingerprint(directory: Path) -> dict:
    """Exact relative file bytes; reject links and non-regular objects."""
    if directory.is_symlink() or not directory.is_dir():
        raise InstallError(f"Invalid skill directory: {directory}")
    files = {}
    for entry in directory.rglob("*"):
        if entry.is_symlink():
            raise InstallError(f"Refusing symlink in skill: {entry}")
        if entry.is_dir():
            continue
        if not entry.is_file():
            raise InstallError(f"Not a regular file: {entry}")
        files[entry.relative_to(directory).as_posix()] = entry.read_bytes()
    if "SKILL.md" not in files:
        raise InstallError(f"Missing SKILL.md: {directory}")
    return files


def plan_install(project: Path, target: str) -> list:
    if project.is_symlink():
        raise InstallError("Specify the real project directory, not a symlink.")
    if not project.is_dir():
        raise InstallError(f"Existing project directory required: {project}")
    project = project.resolve(strict=True)
    skill_root = guard_components(project, Path(TARGETS[target]))
    plan = []
    for name in SKILLS:
        source = KIT / "skills" / name
        expected = fingerprint(source)
        dest = guard_components(skill_root, Path(name))
        if dest.exists():
            if fingerprint(dest) != expected:
                raise InstallError(
                    f"Existing skill differs: {dest}. Review changes manually; nothing was overwritten."
                )
            plan.append((source, dest, "unchanged"))
        else:
            plan.append((source, dest, "create"))
    return plan


def install(project: Path, target: str, apply: bool = False) -> list:
    # Validate all destinations before performing any write.
    project = project.expanduser()
    plan = plan_install(project, target)
    if apply:
        for source, dest, action in plan:
            if action == "unchanged":
                continue
            # Recheck path components immediately before writes. This is not a
            # security sandbox against concurrent hostile filesystem changes.
            root = project.resolve(strict=True)
            guard_components(root, Path(TARGETS[target]) / source.name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            # copytree refuses existing destinations. No merge/overwrite.
            shutil.copytree(source, dest, symlinks=False, dirs_exist_ok=False)
            if fingerprint(dest) != fingerprint(source):
                raise InstallError(f"Copied skill did not verify: {dest}")
    return [(str(dest), action) for _, dest, action in plan]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path, help="Existing project directory")
    parser.add_argument("--target", choices=TARGETS, required=True)
    parser.add_argument("--apply", action="store_true", help="Actually copy; otherwise preview only")
    args = parser.parse_args()
    try:
        results = install(args.project, args.target, args.apply)
    except (InstallError, OSError) as exc:
        print(f"Installation stopped: {exc}", file=sys.stderr)
        if args.apply:
            print("Inspect the destination before retrying. No existing files are intentionally overwritten.", file=sys.stderr)
        return 1
    print("Applied" if args.apply else "Preview only; no files written")
    for path, action in results:
        print(f"{action:9} {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
