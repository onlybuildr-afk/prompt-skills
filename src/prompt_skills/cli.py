"""Install the bundled agent skills into a skills folder.

    prompt-skills list
    prompt-skills install                  # ~/.claude/skills
    prompt-skills install --dir <folder>   # any other skills folder
    prompt-skills install --force          # replace skills already installed
"""

from __future__ import annotations

import argparse
import shutil
import sys
from importlib import resources
from pathlib import Path

SKILLS = ("prompt-optimiser", "prompt-debate")


def default_dir() -> Path:
    """Claude Code reads personal skills from ~/.claude/skills."""
    return Path.home() / ".claude" / "skills"


def _bundled_skill(name: str):
    return resources.files("prompt_skills") / "skills" / name


def install(dest: Path, force: bool = False) -> list[Path]:
    """Copy each bundled skill to dest/<name>/SKILL.md and return the folders written."""
    dest.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name in SKILLS:
        out = dest / name
        if out.exists():
            if not force:
                raise FileExistsError(f"{out} already exists; run again with --force to replace it")
            shutil.rmtree(out)
        out.mkdir()
        (out / "SKILL.md").write_bytes((_bundled_skill(name) / "SKILL.md").read_bytes())
        written.append(out)
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="prompt-skills", description="Install the prompt-optimiser and prompt-debate agent skills.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="list the bundled skills")

    inst = sub.add_parser("install", help="copy the skills into a skills folder")
    inst.add_argument("--dir", type=Path, default=None, help="skills folder (default: ~/.claude/skills)")
    inst.add_argument("--force", action="store_true", help="replace skills that are already installed")

    args = parser.parse_args(argv)

    if args.command == "list":
        for name in SKILLS:
            print(name)
        return 0

    dest = (args.dir or default_dir()).expanduser()
    try:
        written = install(dest, force=args.force)
    except FileExistsError as err:
        print(err, file=sys.stderr)
        return 1
    for folder in written:
        print(f"installed {folder}")
    return 0
