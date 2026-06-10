# MDX

The `fumadocs-mdx` package — MDX processing engine with support for collections, async MDX, type generation, and framework integrations.

## Core

- `../docs/mdx/index.mdx` — MDX package overview and getting started
- `../docs/mdx/meta.json` — Navigation sidebar structure for MDX section
- `../docs/mdx/mdx.mdx` — MDX compilation and configuration reference
- `../docs/mdx/async.mdx` — Async MDX compilation and rendering
- `../docs/mdx/collections.mdx` — MDX collections system for organizing content
- `../docs/mdx/global.mdx` — Global MDX configuration and defaults
- `../docs/mdx/include.mdx` — Including and reusing MDX content across files
- `../docs/mdx/last-modified.mdx` — Tracking and displaying last-modified timestamps per page
- `../docs/mdx/performance.mdx` — Performance optimization for MDX processing
- `../docs/mdx/typegen.mdx` — TypeScript type generation for frontmatter and exports
- `../docs/mdx/workspace.mdx` — Configuring MDX across monorepo workspaces

## Framework Integrations

Setting up MDX with specific frameworks:

- `../docs/mdx/(integrations)/.shared.mdx` — Shared integration configuration (reusable across frameworks)
- `../docs/mdx/(integrations)/next.mdx` — MDX setup for Next.js (App Router and Pages Router)
- `../docs/mdx/(integrations)/vite.mdx` — MDX setup for Vite-based projects

## Loader

MDX loader configuration for different runtimes:

- `../docs/mdx/(integrations)/loader/index.mdx` — Loader overview
- `../docs/mdx/(integrations)/loader/node.mdx` — Node.js loader configuration
- `../docs/mdx/(integrations)/loader/bun.mdx` — Bun runtime loader configuration

## Entry

Configuring MDX entry points for different environments:

- `../docs/mdx/entry/index.mdx` — Entry configuration overview
- `../docs/mdx/entry/browser.mdx` — Browser entry configuration
- `../docs/mdx/entry/server.mdx` — Server-side entry configuration
- `../docs/mdx/entry/dynamic.mdx` — Dynamic entry point configuration
- `../docs/mdx/entry/import.mdx` — Import-based entry configuration
