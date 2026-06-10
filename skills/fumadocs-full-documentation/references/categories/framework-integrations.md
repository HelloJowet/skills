# Framework Integrations

All integrations available in the Fumadocs framework package — content sources (local MD, MDX remote, Sanity, custom), OpenAPI/AsyncAPI documentation generation, OG image generation, Story integration, docgen, feedback widgets, LLMs.txt, and link validation.

## Content Sources

How to source documentation content from different backends:

- `../docs/(framework)/integrations/content/index.mdx` — Content source integration overview
- `../docs/(framework)/integrations/content/local-md.mdx` — Local markdown files as content source (default)
- `../docs/(framework)/integrations/content/mdx-remote.mdx` — Remote MDX as content source
- `../docs/(framework)/integrations/content/sanity.mdx` — Sanity CMS as content source
- `../docs/(framework)/integrations/content/custom.mdx` — Building a custom content source adapter

## OpenAPI

Auto-generating API documentation from OpenAPI specs:

- `../docs/(framework)/integrations/openapi/index.mdx` — OpenAPI integration overview
- `../docs/(framework)/integrations/openapi/generate-files.mdx` — Generating API docs from OpenAPI schema files
- `../docs/(framework)/integrations/openapi/api-page.mdx` — Rendering API reference pages
- `../docs/(framework)/integrations/openapi/server.mdx` — Configuring API servers and base URLs

## AsyncAPI

Auto-generating event-driven API documentation from AsyncAPI specs:

- `../docs/(framework)/integrations/asyncapi/index.mdx` — AsyncAPI integration overview
- `../docs/(framework)/integrations/asyncapi/generate-files.mdx` — Generating docs from AsyncAPI schema files
- `../docs/(framework)/integrations/asyncapi/api-page.mdx` — Rendering AsyncAPI reference pages
- `../docs/(framework)/integrations/asyncapi/server.mdx` — Configuring event servers and transport

## OG Image Generation

Auto-generating Open Graph images for social sharing:

- `../docs/(framework)/integrations/og/index.mdx` — OG image generation overview
- `../docs/(framework)/integrations/og/next.mdx` — OG generation with Next.js image API
- `../docs/(framework)/integrations/og/takumi.mdx` — OG generation with Takumi (Satori-based)

## Story

Story component integration (for telling user stories, testimonials, etc.):

- `../docs/(framework)/integrations/story/index.mdx` — Story integration overview
- `../docs/(framework)/integrations/story/next.mdx` — Story with Next.js
- `../docs/(framework)/integrations/story/vite.mdx` — Story with Vite

## Docgen

Auto-generating documentation from source code (API docs from code):

- `../docs/(framework)/integrations/(docgen)/meta.json` — Navigation sidebar structure for docgen section
- `../docs/(framework)/integrations/(docgen)/typescript.mdx` — Generating docs from TypeScript source code
- `../docs/(framework)/integrations/(docgen)/python.mdx` — Generating docs from Python source code
- `../docs/(framework)/integrations/(docgen)/obsidian.mdx` — Generating docs from Obsidian vaults

## Other Integrations

- `../docs/(framework)/integrations/llms.mdx` — Generating LLMs.txt files for AI consumption of docs
- `../docs/(framework)/integrations/feedback.mdx` — Adding feedback widgets to documentation pages
- `../docs/(framework)/integrations/validate-links.mdx` — Validating internal and external links
