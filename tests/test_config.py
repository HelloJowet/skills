from __future__ import annotations

import pytest
from pydantic import ValidationError

from skills_docs_mirrors.config import MirrorFile, load_config


def test_valid_config() -> None:
    config = MirrorFile.model_validate(
        {
            "version": 1,
            "mirrors": [
                {
                    "skill_id": "fumadocs-full-documentation",
                    "repository": "https://github.com/fuma-nama/fumadocs.git",
                    "source_path": "apps/docs/content/docs",
                    "include": ["**/*.mdx", "**/meta.json"],
                }
            ],
        }
    )

    assert config.find("fumadocs-full-documentation").source_path == "apps/docs/content/docs"


def test_load_config_reads_yaml_file(tmp_path) -> None:
    config_path = tmp_path / "skills_docs_mirrors.yaml"
    config_path.write_text(
        """
version: 1
mirrors:
  - skill_id: fumadocs-full-documentation
    repository: https://github.com/fuma-nama/fumadocs.git
    source_path: apps/docs/content/docs
    include:
      - "**/*.mdx"
      - "**/meta.json"
""".lstrip(),
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.find("fumadocs-full-documentation").include == ["**/*.mdx", "**/meta.json"]


def test_missing_required_field_is_invalid() -> None:
    with pytest.raises(ValidationError):
        MirrorFile.model_validate({"version": 1, "mirrors": [{"skill_id": "docs"}]})


def test_bad_skill_id_is_invalid() -> None:
    with pytest.raises(ValidationError):
        MirrorFile.model_validate(
            {
                "version": 1,
                "mirrors": [
                    {
                        "skill_id": "Bad Skill!",
                        "repository": "repo",
                        "source_path": "docs",
                        "include": ["**/*.md"],
                    }
                ],
            }
        )


def test_empty_include_list_is_invalid() -> None:
    with pytest.raises(ValidationError):
        MirrorFile.model_validate(
            {
                "version": 1,
                "mirrors": [
                    {
                        "skill_id": "docs",
                        "repository": "repo",
                        "source_path": "docs",
                        "include": [],
                    }
                ],
            }
        )


def test_source_path_must_be_relative() -> None:
    with pytest.raises(ValidationError):
        MirrorFile.model_validate(
            {
                "version": 1,
                "mirrors": [
                    {
                        "skill_id": "docs",
                        "repository": "repo",
                        "source_path": "../docs",
                        "include": ["**/*.md"],
                    }
                ],
            }
        )
