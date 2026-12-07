#!/usr/bin/env python3
"""Link this checkout's sol-consulting skill into a development tool."""

import argparse
import os
from pathlib import Path
import platform


SKILL_NAME = "sol-consulting"
SOURCE = Path(__file__).resolve().parent


def skills_directory(tool):
    home = Path.home()
    if tool == "codex":
        return home / ".agents" / "skills"
    if tool == "claude":
        config = os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude"
        return Path(config).expanduser() / "skills"
    if tool == "gemini":
        return home / ".gemini" / "skills"
    config = os.environ.get("XDG_CONFIG_HOME") or home / ".config"
    return Path(config).expanduser() / "opencode" / "skills"


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Re-running the installer keeps an existing link to this checkout.",
    )
    parser.add_argument(
        "--tool", default="codex", choices=("codex", "claude", "gemini", "opencode", "custom"),
        help="Development tool to install into (default: codex)",
    )
    parser.add_argument("--skills-dir", type=Path, help="Override the tool's skills directory")
    parser.add_argument("--dry-run", action="store_true", help="Print the destination without writing")
    args = parser.parse_args()

    if args.tool == "custom" and args.skills_dir is None:
        parser.error("--tool custom requires --skills-dir")
    if not (SOURCE / "SKILL.md").is_file():
        parser.exit(1, f"Skill entry point is missing: {SOURCE / 'SKILL.md'}\n")

    directory = args.skills_dir or skills_directory(args.tool)
    destination = directory.expanduser().resolve() / SKILL_NAME
    print(f"{args.tool} on {platform.system()}: {destination} -> {SOURCE}")
    if args.dry_run:
        return

    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.symlink_to(SOURCE, target_is_directory=True)
    except FileExistsError:
        if destination.is_symlink() and destination.resolve() == SOURCE:
            print("Already installed from this checkout.")
            return
        parser.exit(1, f"Destination already exists and was preserved: {destination}\n")
    except OSError as error:
        message = f"Could not install the skill: {error}"
        if platform.system() == "Windows" and getattr(error, "winerror", None) == 1314:
            message += "\nEnable Windows Developer Mode or use an elevated terminal to create the link."
        parser.exit(1, message + "\n")
    print("Installed. Reload the tool's skill list or start a new session if needed.")


if __name__ == "__main__":
    main()
