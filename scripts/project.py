"""Create and inspect a Solution Consulting presentation project."""

import argparse
import json
import re
from pathlib import Path


STEPS = ("discovery", "research_and_comparison", "evidence", "storyboard", "render")
DIRECTORIES = (
    "inputs",
    "interviews/discovery",
    "interviews/comparison",
    "research",
    "evidence/exhibits",
    "storyboard",
    "render/briefs",
    "output/proposal",
    "output/supporting-research",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Resolved project parent folder")
    parser.add_argument("action", choices=("create", "status"))
    parser.add_argument("project")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.project):
        parser.error("Project ID must be a lowercase slug, such as reinsurance-cross-sale.")

    project = args.root.resolve() / args.project
    manifest_path = project / "project.json"
    try:
        if args.action == "create" and not manifest_path.exists():
            project.mkdir(parents=True, exist_ok=True)
            for directory in DIRECTORIES:
                (project / directory).mkdir(parents=True, exist_ok=True)
            manifest = {
                "id": args.project,
                "title": args.project.replace("-", " ").title(),
                "settings": {},
                "steps": {step: {"status": "pending", "artifacts": []} for step in STEPS},
            }
            try:
                with manifest_path.open("x", encoding="utf-8") as file:
                    file.write(json.dumps(manifest, indent=2) + "\n")
            except FileExistsError:
                pass
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not load project {project}: {error}\n")
    print(json.dumps({"path": str(project), **manifest}, indent=2))


if __name__ == "__main__":
    main()
