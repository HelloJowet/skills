from __future__ import annotations

import argparse
from pathlib import Path

from skills_docs_mirrors.config import load_config
from skills_docs_mirrors.refresh import refresh_mirror


def build_parser() -> argparse.ArgumentParser:
    """Build the skills-docs-mirror CLI parser."""

    parser = argparse.ArgumentParser(prog="skills-docs-mirror")
    parser.add_argument(
        "--config",
        default="skills_docs_mirrors.yaml",
        help="Path to the mirror YAML config. Defaults to skills_docs_mirrors.yaml.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)
    refresh = subparsers.add_parser("refresh", help="Refresh one configured mirror or all mirrors.")
    refresh.add_argument("skill_id", nargs="?", help="Skill id to refresh.")
    refresh.add_argument("--all", action="store_true", help="Refresh every mirror in the config.")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""

    parser = build_parser()
    args = parser.parse_args(argv)

    config_path = Path(args.config).resolve()
    config = load_config(config_path)
    repo_root = config_path.parent

    if args.command == "refresh":
        if args.all == bool(args.skill_id):
            parser.error("refresh requires exactly one of SKILL_ID or --all")

        if args.all:
            mirrors = config.mirrors
        else:
            try:
                mirrors = [config.find(args.skill_id)]
            except KeyError:
                parser.error(f"unknown skill id in config: {args.skill_id}")

        for mirror in mirrors:
            refresh_mirror(repo_root, mirror)
        return 0

    parser.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
