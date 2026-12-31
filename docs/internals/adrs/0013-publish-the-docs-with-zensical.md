# 0013. Publish the docs as a website, built with Zensical

- **Status**: Accepted
- **Date**: 2026-12-31

## Context

The repo does not turn up in web searches. A `github.com` page offers little to work with: no sitemap, and no way to add the tag or file that proves ownership to Google Search Console. A GitHub Pages site offers both.

The generator has to render Mermaid, accept `README.md` as a section index, and check links. Three options were considered:

- **Jekyll**, built into GitHub Pages. Needs no workflow, but does not render Mermaid without added scripts, and does not fail on broken links.
- **Material for MkDocs**. Meets every requirement and supports hooks, but reaches end of life on 2027-05-05.
- **Zensical**, its successor from the same team. Meets every requirement and reads the same `mkdocs.yml`, but is still beta and does not support hooks.

## Decision

Publish `docs/`, `README.md` and `CONTRIBUTING.md` to GitHub Pages through a GitHub Actions workflow, built with a pinned version of Zensical.

Assemble the two root files into the source tree in the Makefile rather than in a generator hook, and keep the configuration in `mkdocs.yml` rather than Zensical's own format.

## Consequences

Pages get a sitemap, their own titles and a verifiable owner. Whether they get indexed remains the search engine's choice; the measure of success is that a search for "docschemy" returns the site.

The repo gains its first build step and its first CI run. A broken link in the docs now fails a pull request.

Beta releases can change behaviour, so upgrading means changing the pinned version and looking at the result. Should Zensical fall short, the configuration can still be built by MkDocs until its end of life.

Page addresses now follow file paths in public. Renaming a page breaks links from outside the repo.
