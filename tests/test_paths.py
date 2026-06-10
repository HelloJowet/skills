from __future__ import annotations

from pathlib import Path

from skills_docs_mirrors.paths import derive_paths


def test_paths_are_derived_from_skill_id(tmp_path: Path) -> None:
    paths = derive_paths(tmp_path, "my-docs")

    assert paths.docs_dir == tmp_path / "skills" / "my-docs" / "references" / "docs"
    assert paths.index_path == tmp_path / "skills" / "my-docs" / "references" / "index.md"
    assert paths.source_metadata_path == tmp_path / "skills" / "my-docs" / "references" / "source.json"
