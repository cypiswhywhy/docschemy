# Architecture

`docschemy` has no application source. The repo *is* a set of skill definitions plus the small installer that publishes them, so this page is entirely about where a skill file lives and how Claude Code comes to read it.

The repo also ships a local telemetry stack under `telemetry/`, which shares nothing with the skills beyond the Makefile — it has its own page, [The telemetry pipeline](telemetry-pipeline.md).

## Skills are copied, not linked

```mermaid
flowchart LR
    E([edit a skill]) --> S["skills/&lt;name&gt;/<br/>source, under version control"]
    S -->|make install| L["~/.claude/skills/&lt;name&gt;<br/>copy + receipt"]
    L -->|loaded by| C["Claude Code<br/>(any project)"]
```

The installed copies don't depend on this repo. In return, an edit here reaches Claude Code only after `make install`. A change to `name` or `description` also needs a reload, because those are indexed at startup.

See [ADR 0016](adrs/0016-copy-skills-instead-of-symlinking.md) for the reasons.

## `make install` never destroys

`bin/install-skills.sh` leaves a file named `.installed-by-docschemy` in each copy: the checksums of its files at install time. That receipt tells the installer two things:

- **No receipt**: the skill came from elsewhere, so it is skipped.
- **Checksums differ from the receipt**: someone edited the copy, so it is skipped unless the edit already matches the repo.

Links to this checkout, left by the earlier installer, are replaced with copies. The outcomes per skill are in [Install the skills](../usage/install.md#what-happens-per-skill).

## What counts as a skill

Every directory directly under `skills/` is a skill, and nothing else in the repo is. There is no manifest, no registry, and no list to keep in sync — the directory listing *is* the list, and adding a directory is the whole of adding a skill. `SKILL.md` is the only file a skill must contain, though the entire directory is copied, supporting files included.

The tradeoff is that the boundary is positional rather than declared: a stray directory under `skills/` becomes a skill on the next `make install`. For a repo whose payload is a handful of hand-written directories, that's cheaper than maintaining a manifest that can disagree with the filesystem.
