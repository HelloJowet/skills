# Headless

Framework-agnostic headless package (`fumadocs-core`). Provides the core logic without any UI — page tree management, content collections, MDX processing, search, and source APIs.

## Overview

- `../docs/headless/index.mdx` — Headless package introduction and architecture
- `../docs/headless/meta.json` — Navigation sidebar structure for headless docs
- `../docs/headless/page-conventions.mdx` — Page conventions (file naming, metadata) for headless
- `../docs/headless/page-tree.mdx` — Building and traversing the page tree data structure

## Components

Headless UI component primitives (renderless logic, no styling):

- `../docs/headless/components/index.mdx` — Headless components overview
- `../docs/headless/components/meta.json` — Navigation sidebar structure for components section
- `../docs/headless/components/breadcrumb.mdx` — Breadcrumb state and logic
- `../docs/headless/components/link.mdx` — Link component logic (active state, prefetch)
- `../docs/headless/components/toc.mdx` — Table of contents state and logic

## Content Collections

- `../docs/headless/content-collections/index.mdx` — Content Collections integration (Vite-based content layer)

## Internationalization (Headless)

Framework-agnostic i18n primitives:

- `../docs/headless/internationalization/config.mdx` — i18n configuration for headless
- `../docs/headless/internationalization/middleware.mdx` — i18n middleware for headless

## MDX (Headless)

MDX processing and remark/rehype plugins:

- `../docs/headless/mdx/index.mdx` — Headless MDX overview
- `../docs/headless/mdx/meta.json` — Navigation sidebar structure for MDX section
- `../docs/headless/mdx/install.mdx` — Installing and configuring MDX processing
- `../docs/headless/mdx/structure.mdx` — Understanding and customizing MDX document structure
- `../docs/headless/mdx/headings.mdx` — Extracting and working with headings
- `../docs/headless/mdx/rehype-code.mdx` — Rehype Code plugin (syntax highlighting, code block rendering)
- `../docs/headless/mdx/remark-admonition.mdx` — Remark Admonitions plugin (callouts, notes, warnings)
- `../docs/headless/mdx/remark-image.mdx` — Remark Image plugin (image handling and optimization)
- `../docs/headless/mdx/remark-llms.mdx` — Remark LLMs plugin (generating LLM-friendly output)
- `../docs/headless/mdx/remark-mdx-files.mdx` — Remark MDX Files plugin (file-based MDX processing)
- `../docs/headless/mdx/remark-npm.mdx` — Remark NPM plugin (npm package references)
- `../docs/headless/mdx/remark-steps.mdx` — Remark Steps plugin (step-by-step callouts)
- `../docs/headless/mdx/remark-ts2js.mdx` — Remark TS2JS plugin (TypeScript to JavaScript conversion)

## Search (Headless)

Framework-agnostic search integrations:

- `../docs/headless/search/index.mdx` — Headless search overview
- `../docs/headless/search/.static-route-example.mdx` — Example static route setup for search
- `../docs/headless/search/.static-route-output.mdx` — Example static route output
- `../docs/headless/search/algolia.mdx` — Algolia search for headless
- `../docs/headless/search/flexsearch.mdx` — FlexSearch for headless
- `../docs/headless/search/mixedbread.mdx` — MixedBread AI search for headless
- `../docs/headless/search/orama.mdx` — Orama for headless (client-side search)
- `../docs/headless/search/orama-cloud.mdx` — Orama Cloud for headless (hosted)
- `../docs/headless/search/trieve.mdx` — Trieve search for headless
- `../docs/headless/search/typesense.mdx` — Typesense for headless

## Source API

The source abstraction layer — how Fumadocs loads and transforms documentation content:

- `../docs/headless/source-api/index.mdx` — Source API overview and concepts
- `../docs/headless/source-api/source.mdx` — Creating and configuring sources
- `../docs/headless/source-api/plugins.mdx` — Source plugins (transform, enrich, or filter pages)

## Utilities

Helper utilities provided by headless:

- `../docs/headless/utils/index.mdx` — Utilities overview
- `../docs/headless/utils/meta.json` — Navigation sidebar structure for utilities section
- `../docs/headless/utils/get-toc.mdx` — Extracting table of contents from page content
- `../docs/headless/utils/git-last-edit.mdx` — Getting last edit timestamp from Git history
- `../docs/headless/utils/negotiation.mdx` — Content negotiation utilities
- `../docs/headless/utils/page-tree.mdx` — Page tree manipulation utilities
- `../docs/headless/utils/shiki.mdx` — Shiki syntax highlighting utilities
