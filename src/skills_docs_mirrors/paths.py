from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MirrorPaths:
    """Filesystem targets for one skill documentation mirror."""

    skill_dir: Path
    references_dir: Path
    docs_dir: Path
    index_path: Path
    source_metadata_path: Path


def derive_paths(repo_root: Path, skill_id: str) -> MirrorPaths:
    """Derive mirror output paths from the repository root and skill id."""

    skill_dir = repo_root / "skills" / skill_id
    references_dir = skill_dir / "references"
    return MirrorPaths(
        skill_dir=skill_dir,
        references_dir=references_dir,
        docs_dir=references_dir / "docs",
        index_path=references_dir / "index.md",
        source_metadata_path=references_dir / "source.json",
    )


def ensure_safe_docs_dir(repo_root: Path, docs_dir: Path, skill_id: str) -> None:
    """Refuse to delete docs outside the expected mirror location."""

    expected = repo_root / "skills" / skill_id / "references" / "docs"
    if docs_dir.resolve() != expected.resolve():
        raise ValueError(f"refusing to replace unexpected docs directory: {docs_dir}")
