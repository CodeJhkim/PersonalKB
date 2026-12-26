"""Capture tips and project snapshots from a terminal."""

import argparse
import os
from pathlib import Path

from kb_core import save_draft
from kb_core.client import request


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=os.getenv("PKB_VAULT"))
    parser.add_argument("--api-url", default=os.getenv("PKB_API_URL"))
    parser.add_argument("--version", action="version", version="personalKB 0.2.0")
    commands = parser.add_subparsers(dest="kind", required=True)
    tip = commands.add_parser("tip", help="save a reusable tip draft")
    tip.add_argument("--key", required=True, help="stable tip ID within a project")
    tip.add_argument("--problem", required=True)
    tip.add_argument("--solution", required=True)
    tip.add_argument("--conditions")
    project = commands.add_parser("project", help="save a project snapshot draft")
    project.add_argument("--purpose", required=True)
    project.add_argument("--implemented", required=True)
    project.add_argument("--stack")
    for command in (tip, project):
        command.add_argument("--project-id", required=True)
        command.add_argument("--title", required=True)
        command.add_argument("--source", required=True, help="evidence or reference")

    args = parser.parse_args()
    if args.vault is None and args.api_url is None:
        parser.error("set --vault or PKB_VAULT to the existing KB directory")

    if args.kind == "tip":
        key = args.key
        sections = {"문제": args.problem, "해결 방법": args.solution}
        if args.conditions:
            sections["적용 조건"] = args.conditions
    else:
        key = args.project_id
        sections = {"목적": args.purpose, "구현 현황": args.implemented}
        if args.stack:
            sections["기술 스택"] = args.stack
    sections["근거"] = args.source

    try:
        if args.api_url:
            payload = {
                key: value for key, value in vars(args).items()
                if key not in {"vault", "api_url", "kind"} and value is not None
            }
            route = "/v1/tips" if args.kind == "tip" else "/v1/project-drafts"
            result = request(args.api_url, route, payload)
            print(f"{result['status']}\t{result['path']}")
            return 0
        note, created = save_draft(
            args.vault, args.kind, key, args.title, args.project_id, sections
        )
    except (OSError, ValueError) as error:
        parser.exit(1, f"pkb: {error}\n")
    print(f"{'created' if created else 'existing'}\t{note}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
