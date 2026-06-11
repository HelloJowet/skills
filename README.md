# Skills

- `fumadocs-full-documentation` - full mirrored Fumadocs documentation from `fuma-nama/fumadocs`
- `geoalchemy2-full-documentation` - full mirrored GeoAlchemy 2 documentation from `geoalchemy/geoalchemy2`

## Install

```sh
npx skills add https://github.com/HelloJowet/skills --skill fumadocs-full-documentation
```

## Documentation Mirrors

Mirrored documentation skills are refreshed with the shared `skills-docs-mirror` CLI. Mirror jobs are configured in `skills_docs_mirrors.yaml`; each entry declares the upstream repository, source directory, skill id, and file patterns to copy.

```sh
uv run skills-docs-mirror refresh fumadocs-full-documentation
uv run skills-docs-mirror refresh --all
```

The CLI derives output paths from the configured `skill_id`:

- copied docs: `skills/{skill_id}/references/docs`
- generated index: `skills/{skill_id}/references/index.md`
- source metadata: `skills/{skill_id}/references/source.json`
