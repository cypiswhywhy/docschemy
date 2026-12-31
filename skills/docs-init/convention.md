# The documentation convention

The rules for every page the `docs-*` skills write. The aim: **a reader finds the one page on their subject, reads it in five minutes, and can see what isn't documented.**

Before applying them, read the `## Docs preferences` block in the project's `CLAUDE.md` and in `~/.claude/CLAUDE.md`. A preference recorded there overrides any rule below except *Truth*; a page that deviates because the block says so is intent, not drift.

## Truth

- Write only what the code, config or user confirms. For a real gap, write `<!-- TODO: verify — what is missing -->`.
- Fix a stale claim when you touch the page and the repo shows the right answer.
- Where two copies disagree, the repo decides, not the longer or newer copy.
- A diagram asserts facts too: draw only what you traced in the code.

## What earns a place

A passage stays if a named reader (user, operator, contributor) would act differently without it **and** can't get it faster from the code, `--help` or the tool's own docs. Everything else goes:

| Found in the docs | Where it goes |
| --- | --- |
| Roadmaps, phases, status notes, to-do lists | The issue tracker, or a planning folder outside `docs/` |
| One-off procedures that have been run | Deleted |
| Point-in-time audits and reviews | Outside `docs/` |
| "Why we did it this way" | An ADR, if it was a real decision; otherwise deleted |
| A walk through what the code does line by line | Deleted; the code says it |
| How a third-party tool works | A link to that tool's docs |
| Docs for something that no longer exists | Deleted, with every link to it |

Git keeps the history, so delete rather than archive. Ask first when you merely couldn't find a page's subject in the repo.

## One subject, one page

A **subject** is something a reader would name: "install", "order import", "backups". Each subject has exactly one **main page**. Everything a reader needs about it is there, in this order, leaving out parts that have nothing to say:

1. **What it is**: two sentences at most, then the diagram if the subject has a shape.
2. **Use it**: the steps, with commands. Headings name the task.
3. **When it goes wrong**: symptom, cause, fix.
4. **`## How it works`**: what an engineer needs before changing it, with links to its ADRs.

The reader who only uses the project stops at `## How it works`, so everything above that heading works without a source checkout or internal names.

Before writing anything, grep `docs/`, `README.md` and `CONTRIBUTING.md` for the subject. If it has a page, edit that page. Any other page that needs a fact from it gives half a sentence and a link.

Three things live apart from the main page, and it links to them:

- **Lookup tables** (all flags, keys, endpoints, schema fields) → `docs/reference/`. The meaning of a flag is stated there only.
- **Decisions** → an ADR.
- **HTML pages** for a briefing, a training or a developer explainer → `docs/html/`, derived from the main page.

## Where things live

```
README.md               what it is, install, first command, links
CONTRIBUTING.md         set up, test, submit a change, release
docs/
  README.md             the coverage map
  usage/                main pages of every subject a user or operator meets
    tutorials/          only when a real learning path exists
  reference/            lookup tables: cli.md, configuration.md, http-api.md, …
  internals/            architecture.md, and subjects no user ever meets
    adrs/               decisions: NNNN-<slug>.md
    development/        contributor procedures too long for CONTRIBUTING.md
  assets/               every figure, flat
  html/                 HTML pages for an audience; only when one exists
```

This skeleton is the same in every project, so scripts and people can rely on it. Create all of it except `tutorials/`, `development/` and `html/`, which appear with their first page. Each section is a directory with a `README.md` landing: one sentence on who it is for, then its page links as a bare list. `docs/` holds nothing else, apart from files a site generator requires there. A single-file script with no options and no build may stop at `README.md`.

**Pick the folder by who meets the subject first.** A user or operator → `usage/`, including its `How it works` part. Only someone changing the code → `internals/`. A step in working on the repo → `CONTRIBUTING.md`.

A `README.md` beside code is a pointer: what this directory is, and a link into `docs/`.

## Length

Counted in words of prose; code blocks, tables and diagrams are free.

| Page | Limit |
| --- | --- |
| Main page, architecture, any other page in `usage/` or `internals/` | 1000 |
| `CONTRIBUTING.md` | 500 |
| ADR | 500 |
| `README.md`, a `reference/` page | 300 |
| A landing | 100 |

Over the limit, in this order: cut what fails *What earns a place*; turn enumerations into a table and sequences into a diagram; and only then split by **subject** ("order import" and "archive import"), giving each half its own map row. Splitting by reader, or into "basic" and "advanced", brings the fragmentation back.

A short page is a finished page.

## The coverage map

`docs/README.md` is one table with a row per subject. It answers "what is documented, and what isn't":

```markdown
| Subject | Page | Covers | Missing |
| --- | --- | --- | --- |
| Order import | [usage/order-import.md](usage/order-import.md) | daily run, retries, file format | how to add a supplier |
| Backups | none | | everything |
```

- Take the subjects from the repo (commands, services, screens, scheduled jobs, integrations), not from the pages that happen to exist. That is what makes gaps show.
- *Covers* and *Missing* are a few words each. Write `nothing known` in *Missing* only after comparing the page with the code.
- A subject has one row and a page has one row. Pages in `reference/`, `development/`, `tutorials/` and `html/` get rows as well; ADRs are listed in `adrs/README.md`.
- Every change to a page updates its row in the same run.
- Past about 25 rows, group rows under headings by area of the product.

## Writing

- Start with what the reader came for. The first two sentences say what the page is about and who needs it.
- Short sentences, everyday words. Define a project term once, where it first appears.
- One idea per paragraph, three sentences at most. Steps are a numbered list; comparisons are a table.
- Headings say what the section answers: "Re-run a failed import", not "Notes".
- Show one real, working example instead of describing the options in prose.
- State what is true now. Dates, phases and "previously" belong to Git and ADRs.
- Relative links only, so the docs can move to a portal.

Then read the page as someone new to the project. Rewrite any sentence you had to read twice.

## Visuals

A visual is the default for anything spatial, sequential or stateful, in every section. It **replaces** the prose that described the same thing.

| Content | Form |
| --- | --- |
| Parts and what flows between them | Mermaid `flowchart` |
| Messages over time | Mermaid `sequenceDiagram` |
| States and transitions | Mermaid `stateDiagram-v2` |
| Data model | Mermaid `erDiagram` |
| Real UI, dashboards, hardware | Image in `docs/assets/`, cropped |
| Terminal output, logs, code | Fenced block |

One idea and about a dozen nodes per diagram. Label the edges with what flows. An architecture page has a diagram. Every image has alt text that says what it shows. Name figures after their page, `install-network.png`, and commit an editable source beside an exported one.

## Names

- Lowercase kebab-case, subject first: `install-docker.md`. The folder already says the kind of page, so `reference/api.md`, not `api-reference.md`.
- List the section's files before naming a new one, and follow their pattern. If the new page shows the pattern was wrong, rename the old ones.
- Subjects of one area share a prefix (`install.md`, `install-docker.md`); from four pages on, a directory with a landing. One mechanism per area.

## Root files

**`README.md`**, in order: title; one paragraph on what it is and who it's for; the most common install command; the shortest command that shows it working; one-line links to `docs/README.md`, `docs/usage/`, `docs/reference/`, `docs/internals/` and `CONTRIBUTING.md`; licence. Everything else is a link.

**`CONTRIBUTING.md`**, in order, skipping what the repo doesn't have: prerequisites with pinned versions; set up; test, lint and format, saying what CI enforces; making a change; when an ADR is needed; release. Every command comes from a Makefile, script or CI file in the repo.

## Reference pages

Build them by enumerating the real surface, one page per surface: `cli.md`, `http-api.md`, `configuration.md`, `schemas.md`, `make-targets.md`. A project's own Claude Code skills and commands (`.claude/skills/`, `.claude/commands/`) are a surface too. Generate the page where a command can, and mark it `<!-- generated by: make docs-api -->`; refresh such a page by running that command.

## ADRs

One file per decision that is costly to reverse and had a real alternative. The evidence must exist: the change itself, a design doc, a commit message, or the user saying so. With no evidence, the log stays empty.

```markdown
# NNNN. Title stated as the decision

- **Status**: Accepted | Superseded by [NNNN](NNNN-other.md)
- **Date**: YYYY-MM-DD

## Context
What forced a decision, and the options with their trade-offs.

## Decision
What was chosen, and why.

## Consequences
What this makes easy, what it makes hard, what it rules out.
```

Number sequentially and never reuse a number. Date from the evidence. An accepted ADR is never rewritten or deleted: a new one supersedes it, and only the old Status line (and any broken link) changes. `adrs/README.md` holds the table of records and the template.

## Moving, merging and deleting

Paths leak into code, config, CI, tests, site navigation, `CLAUDE.md` and `.claude/`. After a move, merge or delete, grep the whole repo for the old path and heading anchors and fix every hit; leave no redirects or stubs. Carry figures along. In a merge, keep the correct version of each fact, not both.

## Check

```sh
python3 <this directory>/check.py <project root>
```

It reports missing skeleton paths, stray files, pages over the limit, subjects split between `usage/` and `internals/`, pages missing from the map, broken links and anchors, unused figures, ADR numbering, and problems in HTML pages. Fix every `ERROR`. A page over the limit that you decide to keep needs its reason in the run's summary. If the project builds a docs site or its tests mention doc paths, run those too.
