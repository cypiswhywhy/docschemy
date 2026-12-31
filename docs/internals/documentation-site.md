# The documentation site

These docs are also published as a website on GitHub Pages, so that search engines can index them. The Markdown in the repo stays the only source: `make site` turns it into HTML, and nothing generated is committed.

```mermaid
flowchart LR
    D["docs/"] --> B["build/docs/<br/>links adjusted"]
    R["README.md<br/>CONTRIBUTING.md"] --> B
    B -->|"zensical build --strict"| S["site/<br/>HTML + sitemap.xml"]
    S -->|"push to main"| P["GitHub Pages"]
```

## Why there is an assembly step

The generator only reads files inside one directory, and two of the governed pages live outside `docs/`. `make site` copies everything into `build/docs/` and removes one directory level from the links that cross the boundary.

The root `README.md` takes the place of `docs/README.md` as the home page. The router is a list of links; a visitor arriving from a search result needs the description.

## What the build checks

`--strict` fails the build on a link to a missing page or heading. The workflow in `.github/workflows/site.yml` runs the same command on every pull request, and deploys only from `main`.

Navigation is derived from the directory tree and each page's title, so a new page needs no entry in `mkdocs.yml`.

See [ADR 0013](adrs/0013-publish-the-docs-with-zensical.md) for why this generator.
