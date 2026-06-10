from __future__ import annotations

import fnmatch
import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

from skills_docs_mirrors.config import MirrorConfig
from skills_docs_mirrors.paths import derive_paths, ensure_safe_docs_dir


class MirrorRefresher:
    """Refresh mirrored docs for configured skills."""

    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root

    def refresh(self, mirror: MirrorConfig) -> None:
        """Clone the source repo, copy matching docs, and update metadata."""

        paths = derive_paths(self.repo_root, mirror.skill_id)
        ensure_safe_docs_dir(self.repo_root, paths.docs_dir, mirror.skill_id)
        paths.references_dir.mkdir(parents=True, exist_ok=True)

        with tempfile.TemporaryDirectory(prefix="skills-docs-mirror-") as tmp_dir:
            clone_dir = Path(tmp_dir) / "repo"
            print(f"Cloning {mirror.repository}...")
            run(["git", "clone", "--depth", "1", mirror.repository, str(clone_dir)])

            source_dir = clone_dir / mirror.source_path
            if not source_dir.is_dir():
                raise FileNotFoundError(f"Expected source directory not found: {source_dir}")

            files = collect_files(source_dir, mirror.include)
            self._replace_docs(source_dir, paths.docs_dir, files)

            commit = run(["git", "-C", str(clone_dir), "rev-parse", "HEAD"]).stdout.strip()
            refreshed_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")

        metadata = {
            "repository": mirror.repository,
            "source_path": mirror.source_path,
            "commit": commit,
            "refreshed_at": refreshed_at,
            "include": mirror.include,
            "file_count": len(files),
        }
        write_source_metadata(paths.source_metadata_path, metadata)
        write_index(paths.index_path, paths.docs_dir, mirror, metadata)

        print(f"Copied {len(files)} files to {paths.docs_dir}")
        print(f"Index written to {paths.index_path}")
        print(f"Source metadata written to {paths.source_metadata_path}")

    def _replace_docs(self, source_dir: Path, docs_dir: Path, files: list[Path]) -> None:
        """Replace the mirrored docs directory with selected source files."""

        if docs_dir.exists():
            shutil.rmtree(docs_dir)
        docs_dir.mkdir(parents=True, exist_ok=True)

        for source_file in files:
            relative_path = source_file.relative_to(source_dir)
            destination_file = docs_dir / relative_path
            destination_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, destination_file)


def refresh_mirror(repo_root: Path, mirror: MirrorConfig) -> None:
    """Compatibility wrapper for refreshing a single mirror."""

    MirrorRefresher(repo_root).refresh(mirror)


def run(args: list[str]) -> subprocess.CompletedProcess[str]:
    """Run a subprocess and capture its output."""

    return subprocess.run(args, check=True, text=True, capture_output=True)


def collect_files(source_dir: Path, include_patterns: list[str]) -> list[Path]:
    """Collect matching source files in deterministic order."""

    files = [
        path
        for path in source_dir.rglob("*")
        if path.is_file() and matches_any(path.relative_to(source_dir), include_patterns)
    ]
    return sorted(files, key=lambda path: path.relative_to(source_dir).as_posix())


def matches_any(relative_path: Path, include_patterns: list[str]) -> bool:
    """Return whether a relative path matches any include pattern."""

    path = relative_path.as_posix()
    pure_path = PurePosixPath(path)
    for pattern in include_patterns:
        if pure_path.match(pattern) or fnmatch.fnmatchcase(path, pattern):
            return True
        if pattern.startswith("**/"):
            without_recursive_prefix = pattern[3:]
            if pure_path.match(without_recursive_prefix) or fnmatch.fnmatchcase(path, without_recursive_prefix):
                return True
    return False


def write_source_metadata(path: Path, metadata: dict) -> None:
    """Write source metadata JSON."""

    path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_index(index_path: Path, docs_dir: Path, mirror: MirrorConfig, metadata: dict) -> None:
    """Write a Markdown index for copied docs."""

    lines = [
        f"# {title_from_skill_id(mirror.skill_id)} Documentation Index",
        "",
        f"Generated from `{mirror.repository}` at commit `{metadata['commit']}`.",
        "",
        "Use this index to choose a specific copied doc, then load only that file and any nearby `meta.json` needed for navigation context.",
        "",
    ]

    for directory in sorted([docs_dir, *[path for path in docs_dir.rglob("*") if path.is_dir()]]):
        files = sorted(
            [path for path in directory.iterdir() if path.is_file()],
            key=lambda path: path.name,
        )
        if not files:
            continue

        relative_dir = directory.relative_to(docs_dir).as_posix()
        lines.append("")
        lines.append("## Root" if relative_dir == "." else f"## {relative_dir}")
        lines.append("")

        for file in files:
            relative_file = file.relative_to(docs_dir).as_posix()
            lines.append(f"- [{relative_file}](<docs/{relative_file}>)")

    index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def title_from_skill_id(skill_id: str) -> str:
    """Convert a skill id into a readable documentation title."""

    if skill_id.endswith("-full-documentation"):
        skill_id = skill_id.removesuffix("-full-documentation")
    return " ".join(part.capitalize() for part in skill_id.split("-"))
