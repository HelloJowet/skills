from __future__ import annotations

from pathlib import PurePosixPath
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator
from pydantic_yaml import parse_yaml_file_as


class MirrorConfig(BaseModel):
    """Configuration for one mirrored documentation source."""

    model_config = ConfigDict(extra="forbid")

    skill_id: str = Field(pattern=r"^[a-z0-9][a-z0-9-]*[a-z0-9]$")
    repository: str = Field(min_length=1)
    source_path: str = Field(min_length=1)
    include: list[str] = Field(min_length=1)

    @field_validator("source_path")
    @classmethod
    def source_path_must_be_relative(cls, value: str) -> str:
        path = PurePosixPath(value)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError("source_path must be a relative path without '..'")
        return value.strip("/")

    @field_validator("include")
    @classmethod
    def include_patterns_must_not_be_empty(cls, value: list[str]) -> list[str]:
        cleaned = [pattern.strip() for pattern in value]
        if any(not pattern for pattern in cleaned):
            raise ValueError("include patterns must not be empty")
        return cleaned


class MirrorFile(BaseModel):
    """Top-level YAML config for all mirror jobs."""

    model_config = ConfigDict(extra="forbid")

    version: Literal[1]
    mirrors: list[MirrorConfig] = Field(min_length=1)

    @field_validator("mirrors")
    @classmethod
    def skill_ids_must_be_unique(cls, value: list[MirrorConfig]) -> list[MirrorConfig]:
        skill_ids = [mirror.skill_id for mirror in value]
        duplicates = sorted({skill_id for skill_id in skill_ids if skill_ids.count(skill_id) > 1})
        if duplicates:
            raise ValueError(f"duplicate skill_id values: {', '.join(duplicates)}")
        return value

    def find(self, skill_id: str) -> MirrorConfig:
        """Return the mirror config for a skill id."""

        for mirror in self.mirrors:
            if mirror.skill_id == skill_id:
                return mirror
        raise KeyError(skill_id)


def load_config(path) -> MirrorFile:
    """Load and validate a mirror YAML config file."""

    return parse_yaml_file_as(MirrorFile, path)
