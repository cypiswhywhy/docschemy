# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

`docschemy` is the single source of truth for the user's personal Claude Code skills, shared across many unrelated projects. Each skill lives once under `skills/<name>/SKILL.md` and is copied into `~/.claude/skills/<name>` by `make install`. The copies work without this repo; an edit here reaches other projects only after the next `make install`.

There is no application source code here; this repo *is* the skills + their docs, plus an optional local telemetry stack under `telemetry/` that the skills never touch.

## Commands

```sh
make install
```

Copies every directory under `skills/` into `~/.claude/skills/` and reports each skill as `installed`, `updated`, `unchanged` or `SKIPPED`. It never overwrites a skill it didn't install, or a copy edited by hand — the conflict must be resolved manually.

```sh
make enable-telemetry     # start the local telemetry stack, wire Claude Code to it
make telemetry-status     # is it actually collecting?
make disable-telemetry    # stop it, keep the data (purge-telemetry drops the data too)
```

The telemetry stack under `telemetry/` is optional and self-contained — nothing in `skills/` reads it. It runs five containers on loopback and keeps all data local. Docs: [usage](docs/usage/telemetry.md), [configuration](docs/reference/telemetry-configuration.md), [design](docs/internals/telemetry-pipeline.md), [how desktop sessions get a project label](docs/internals/telemetry-desktop-sessions.md).

```sh
make site                 # build the docs website into site/, failing on broken links
```

How the docs get published: [the documentation site](docs/internals/documentation-site.md). `make test` tests the installer, the docs checker and the HTML template; the skills' instructions themselves have no build, lint, or test step.

## Working on skills

- A skill is a directory `skills/<skill-name>/` containing `SKILL.md` with YAML frontmatter (`name`, `description`) followed by plain-Markdown instructions. `description` is what Claude Code uses to decide when the skill is relevant, so keep it specific.
- Adding a new skill: create the directory + `SKILL.md`, then `make install`, then restart/reload Claude Code to pick it up.
- Editing an existing skill: edit `skills/<skill-name>/SKILL.md` here, never the copy in `~/.claude/skills/`, then run `make install`.

## The docs-* skills

`docs-init`, `docs-update`, `docs-edit`, `docs-html` and `docs-search` apply one documentation convention across the user's *other* projects, and this repo's own docs follow it too.

- **The rules live only in `skills/docs-init/convention.md`.** Read it before changing a docs skill or a page under `docs/`. Each `SKILL.md` holds just its procedure and refers to the rules by section name, so renaming a section there means grepping the other skills.
- **What the user wants from it**: short, readable pages; one page per subject; a visible list of what isn't documented; diagrams over prose. A rule that makes the skills write more needs a strong reason.
- `skills/docs-init/check.py` enforces what a script can. When a limit or path in `convention.md` changes, change it there and in `tests/` too, then run `make test`.
- `docs-search` never writes. `docs-html` derives HTML from the Markdown, which stays the source.
- Why it is built this way: ADRs 0004, 0005, 0014 and 0015 in `docs/internals/adrs/`.
