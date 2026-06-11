---
name: geoalchemy2-full-documentation
description: |
  Upstream GeoAlchemy 2 documentation mirror. GeoAlchemy 2 provides spatial extensions (geometry, geography, raster) for SQLAlchemy — PostGIS, SpatiaLite, MySQL, MariaDB, MSSQL, GeoPackage.
  Load when the user asks about spatial databases with SQLAlchemy, needs API reference (types, functions, operators, elements), tutorial guidance (Core/ORM), dialect setup, Alembic migrations, or upgrading from v1.
---

# GeoAlchemy 2 Full Documentation

Mirrored copy of the upstream GeoAlchemy 2 documentation from `geoalchemy/geoalchemy2`. Use when curated guidance is insufficient and you need exact source docs.

## How to Use

1. Pick the relevant page below based on the user's question.
2. Load that `.rst` file from `references/docs/`.
3. Load `references/source.json` when you need upstream repo or commit metadata.

## Documentation Pages

### Getting Started — `references/docs/index.rst`

Main overview of GeoAlchemy 2: what it is, supported spatial databases (PostGIS, SpatiaLite, MySQL, MariaDB, MSSQL, GeoPackage), requirements, installation, and basic usage.

### Core Tutorial — `references/docs/core_tutorial.rst`

Using GeoAlchemy 2 with SQLAlchemy's Core (Expression Language). Covers connecting to PostGIS, defining tables with geometry columns, inserting/querying spatial data, coordinate transformations, and spatial operations without the ORM.

### ORM Tutorial — `references/docs/orm_tutorial.rst`

Using GeoAlchemy 2 with SQLAlchemy's ORM. Covers declarative models with spatial columns, ORM-based spatial queries, spatial relationships, and integrating Shapely objects with ORM sessions.

### Dialect-Specific Features — `references/docs/dialect_specific_features.rst`

Hub page explaining how different spatial dialects vary and linking to the dialect-specific tutorials below.

### MySQL / MariaDB Tutorial — `references/docs/mysql_mariadb_dialect.rst`

Connecting to MySQL and MariaDB with GeoAlchemy 2, including plugin setup and dialect-specific considerations.

### MSSQL Tutorial — `references/docs/mssql_dialect.rst`

Using GeoAlchemy 2 with SQL Server's `geometry` and `geography` types, coordinate order differences (lat/lng vs lng/lat), and MSSQL-specific API behavior.

### SpatiaLite Tutorial — `references/docs/spatialite_dialect.rst`

Using GeoAlchemy 2 with SpatiaLite (SQLite spatial extension), including engine setup, plugin configuration, and ORM usage.

### Alembic Migrations — `references/docs/alembic.rst`

Detailed guide for using Alembic database migrations with GeoAlchemy 2. Covers `--autogenerate` issues with spatial indexes, import handling, and filter tables customization.

### Migrate from v1 — `references/docs/migrate.rst`

Migration guide from the original GeoAlchemy (v1) to GeoAlchemy 2. Covers changes in geometry column definitions, spatial query patterns, and API differences.

## Other References

- `references/source.json` — Upstream repo URL, commit hash, and refresh metadata
