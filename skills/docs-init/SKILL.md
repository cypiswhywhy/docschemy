---
name: docs-init
description: Create a project's documentation, or bring all of it back in order - one short page per subject, a coverage map showing what is and isn't documented, duplicates merged, everything else deleted. Uses a fixed layout - README.md, CONTRIBUTING.md, docs/usage, docs/reference, docs/internals. Use when a project has no docs, when its docs are too long, scattered, repetitive or stale, or to move it to the latest version of the convention. For one code change use docs-update; for one requested edit use docs-edit.
---

# docs-init

Works on a project's whole documentation tree. **Read [convention.md](convention.md) in full first**: it holds the rules, and this file is only the procedure. Names in *italics* below are its sections.

The best result is usually fewer pages and fewer words than you found.

## 1. Survey the project

Read enough to list what the project *has*, before looking at what is documented:

- **Surface**: manifests, entry points, commands and flags, endpoints, screens, scheduled jobs, config and environment variables, integrations, and the project's own `.claude/skills/` and `.claude/commands/`.
- **Contributor side**: Makefile or scripts, CI, version pins, linters, `.github/`.
- **Existing docs**: root files, `docs/`, and Markdown beside code (runbooks, nested `docs/` folders, long component READMEs). `--exclude-dir=docs` hides nested ones, so don't use it.
- **Decisions**: design docs, existing ADRs, commit messages and comments that give a reason.
- **Figures and site config**: every diagram and image, `mkdocs.yml` or similar.

Done when every command, service, screen and integration in the repo belongs to a subject on your list.

## 2. Pick the mode

| What is there | Mode |
| --- | --- |
| No docs, or scattered Markdown | **Init** |
| This convention, or an older version of it | **Reconcile** |
| A different, deliberate structure (published wiki, other audience split) | **Adopt**: first name the costs (broken public links, site config, the project's own style guide) and ask whether to switch or keep it |

Older versions map like this: `tutorials` → `usage/tutorials/`; `how-to-guides` → `usage/`; `explanation` → into the `How it works` part of each subject's page, or `internals/` for subjects no user meets. The previous version kept a `usage/` page and an `internals/` page per subject: merge each pair into the `usage/` page.

## 3. Plan the pages before writing any

Draft *The coverage map* for the finished tree: every subject, its one page, what it will cover, what stays missing. For existing docs, add what happens to each current page:

| Current page | Action | Into |
| --- | --- | --- |
| `internals/order-import.md` | merge | `usage/order-import.md` |
| `internals/design-review.md` | delete: one-off audit | |

Every existing page appears in this table. Look for one subject under several names, since those pages won't share a filename: read the pages as a set and group them by what they are about.

Show the user the map, the table, and the page and word counts before and after. In init mode, continue. When the plan merges, moves or deletes existing pages, **wait for a yes**; if nobody can answer, do the merges and leave the deletions listed in the summary.

## 4. Write

1. Create the skeleton (*Where things live*), leaving existing files intact.
2. Write or merge one subject at a time (*One subject, one page*). When merging, write the page fresh from the facts in the sources and the code; joining the old texts end to end keeps the bulk. Then delete the sources.
3. After each merge, compare claims: every command, number, default and condition in the sources is in the new page, in its reference table, or dropped on purpose under *What earns a place*.
4. Build `reference/` from the real surface, then `README.md` and `CONTRIBUTING.md` (*Root files*).
5. Write ADRs only where the survey found evidence.
6. Write `docs/README.md` last, from what the pages now say.

## 5. Check

1. Run `python3 check.py <project root>` from this skill's directory. Repeat until it reports no `ERROR`.
2. Go through the pages as a set, once per question: Is any subject on two pages? Does a paragraph do a diagram's job? Is each diagram still true, node by node? Does everything above `How it works` make sense to someone without the source?
3. Grep the repo for every path you moved or deleted; the only hits left are in frozen historical files.
4. Build the docs site and run the tests, where they exist.

## 6. Summarise

Keep it to one screen:

- Pages and words, before → after.
- The *Missing* column: the gaps worth filling next, most useful first.
- What was merged or deleted, one line each.
- `TODO: verify` markers that need the user, and any page left over the limit with the reason.
