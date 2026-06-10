from __future__ import annotations

import json
import subprocess
from pathlib import Path

from skills_docs_mirrors.config import MirrorConfig
from skills_docs_mirrors.refresh import MirrorRefresher, collect_files, matches_any, refresh_mirror


def test_matches_recursive_patterns_at_root_and_nested() -> None:
    patterns = ["**/*.md", "**/*.mdx", "**/meta.json"]

    assert matches_any(Path("index.md"), patterns)
    assert matches_any(Path("nested/index.mdx"), patterns)
    assert matches_any(Path("meta.json"), patterns)
    assert matches_any(Path("nested/meta.json"), patterns)
    assert not matches_any(Path("nested/data.json"), patterns)


def test_collect_files_preserves_sorted_relative_matches(tmp_path: Path) -> None:
    source = tmp_path / "source"
    (source / "nested").mkdir(parents=True)
    (source / "index.md").write_text("# Index\n", encoding="utf-8")
    (source / "nested" / "page.mdx").write_text("# Page\n", encoding="utf-8")
    (source / "nested" / "ignored.txt").write_text("Nope\n", encoding="utf-8")

    files = collect_files(source, ["**/*.md", "**/*.mdx"])

    assert [file.relative_to(source).as_posix() for file in files] == ["index.md", "nested/page.mdx"]


def test_mirror_refresher_with_local_git_repo(tmp_path: Path) -> None:
    upstream = tmp_path / "upstream"
    docs = upstream / "apps" / "docs" / "content" / "docs"
    docs.mkdir(parents=True)
    (docs / "index.mdx").write_text("# Hello\n", encoding="utf-8")
    (docs / "meta.json").write_text('{"title":"Root"}\n', encoding="utf-8")
    (docs / "ignore.txt").write_text("ignore\n", encoding="utf-8")
    (docs / "nested").mkdir()
    (docs / "nested" / "page.md").write_text("# Nested\n", encoding="utf-8")

    subprocess.run(["git", "init"], cwd=upstream, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=upstream, check=True)
    subprocess.run(["git", "config", "user.name", "Test User"], cwd=upstream, check=True)
    subprocess.run(["git", "add", "."], cwd=upstream, check=True)
    subprocess.run(["git", "commit", "-m", "Initial docs"], cwd=upstream, check=True, capture_output=True)

    repo_root = tmp_path / "workspace"
    repo_root.mkdir()
    stale_docs = repo_root / "skills" / "example-docs" / "references" / "docs"
    stale_docs.mkdir(parents=True)
    (stale_docs / "stale.md").write_text("stale\n", encoding="utf-8")

    MirrorRefresher(repo_root).refresh(
        MirrorConfig(
            skill_id="example-docs",
            repository=upstream.as_posix(),
            source_path="apps/docs/content/docs",
            include=["**/*.md", "**/*.mdx", "**/meta.json"],
        ),
    )

    references = repo_root / "skills" / "example-docs" / "references"
    assert not (references / "docs" / "stale.md").exists()
    assert (references / "docs" / "index.mdx").read_text(encoding="utf-8") == "# Hello\n"
    assert (references / "docs" / "nested" / "page.md").read_text(encoding="utf-8") == "# Nested\n"
    assert not (references / "docs" / "ignore.txt").exists()

    source = json.loads((references / "source.json").read_text(encoding="utf-8"))
    assert source["repository"] == upstream.as_posix()
    assert source["source_path"] == "apps/docs/content/docs"
    assert source["file_count"] == 3

    index = (references / "index.md").read_text(encoding="utf-8")
    assert "# Example Docs Documentation Index" in index
    assert "- [index.mdx](<docs/index.mdx>)" in index
    assert "- [nested/page.md](<docs/nested/page.md>)" in index


def test_refresh_mirror_delegates_to_refresher(tmp_path: Path, monkeypatch) -> None:
    mirror = MirrorConfig(skill_id="example-docs", repository="repo", source_path="docs", include=["**/*.md"])
    calls = []

    def fake_refresh(self, received_mirror):
        calls.append((self.repo_root, received_mirror))

    monkeypatch.setattr(MirrorRefresher, "refresh", fake_refresh)

    refresh_mirror(tmp_path, mirror)

    assert calls == [(tmp_path, mirror)]
