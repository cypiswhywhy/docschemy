# 0014. Give each subject one short page, and map what is covered

- **Status**: Accepted
- **Date**: 2026-12-31

## Context

The docs these skills produced were too long, scattered, and gave no view of what was covered. In one project, a single feature had a page in `usage/` and another in `internals/`, and was mentioned on 21 pages in total.

The rules caused it. One Diátaxis mode per page, with audience choosing the folder, split every subject by design. Nothing limited length, while several rules said to preserve everything. Nothing recorded gaps.

Options for the scattering:

- **One main page per subject, same folders.** Pages mix how-to and explanation; folder paths survive.
- **A folder per subject**, dropping `usage/` and `internals/`. Clearest grouping, but every project moves and every link breaks.
- **Keep the split and add an index.** Least work, but a reader still opens several pages to understand one thing.

## Decision

Each subject has one main page: how to use it first, `How it works` last. Only lookup tables, decisions and HTML pages live elsewhere. The folders of [ADR 0004](0004-wrap-diataxis-in-a-fixed-structure.md) stay; its one-mode-per-page rule goes.

Pages have word limits, and a passage must earn its place. `docs/README.md` becomes a coverage map with a *Missing* column, built from the code's subjects.

The rules move to one file, `skills/docs-init/convention.md`, that every writing skill reads, replacing the numbered cross-references [ADR 0005](0005-split-docs-skills-by-trigger.md) warned about. `check.py` enforces what a script can.

## Consequences

- Success is measurable: `check.py` reports no split subjects and no pages missing from the map, and page and word counts fall after `/docs-init`.
- Every documented project needs one `/docs-init` run to merge its pages. Until then `/docs-update` merges only the subject it touches.
- Limits force cutting, and a cut can lose a fact. The skills compare claims before and after, and `/docs-init` asks before it deletes.
- The script finds a split subject only when file names match. Differently named duplicates still take reading.
- The skills now need Python 3 for checking.
