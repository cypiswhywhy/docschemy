# Contributing

## Prerequisites

- `git` and `make` — the repo has no language runtime, no dependencies and no package manifest. `make install` is POSIX `sh` and GNU `make`.
- [Claude Code](https://claude.com/claude-code), to run the skills you're editing.
- Only to build the documentation site: [uv](https://docs.astral.sh/uv/).
- Only if you're changing `telemetry/`: Docker with the Compose plugin, plus `jq` and `curl`. Nothing under `skills/` needs them.

## Set up

Clone the repo and run `make install` once — the same procedure as [installing to use the skills](docs/usage/install.md). Working on them needs nothing further: the installer symlinks rather than copies, so the checkout you edit is the one Claude Code reads.

## Tests and linting

`make test` tests the docs checker, `skills/docs-init/check.py`; it needs Python 3, and CI runs it on every pull request. The skills' instructions have no tests: run the skill you changed on a real project and read its output.

For a change to the docs, run `make site`: CI does the same on every pull request. [The documentation site](docs/internals/documentation-site.md) covers what it checks.

For a change to `telemetry/`, verification is `make enable-telemetry && make telemetry-status`, then starting a Claude Code session and confirming the numbers arrive. Note that mounted config files are not part of Compose's config hash, so editing `telemetry/otelcol/config.yaml` or `telemetry/loki/loki.yaml` needs `docker compose restart <service>` — `up -d` will report the container as already current. [The telemetry pipeline](docs/internals/telemetry-pipeline.md#failure-modes-worth-knowing) covers the other traps.

## Project layout

`skills/<name>/SKILL.md` is the payload; `docs/` documents it, and `telemetry/` is a self-contained stack the skills never touch. Every directory directly under `skills/` is a skill, and nothing else in the repo is — see [Architecture](docs/internals/architecture.md) for why the boundary is positional, and [Repo layout](docs/reference/repo-layout.md) for what sits where.

## Making a change

**Adding a skill:**

1. Create `skills/<skill-name>/SKILL.md` with the frontmatter described in [`SKILL.md` format](docs/reference/skill-format.md).
2. Run `make install` to symlink it into `~/.claude/skills/`.
3. Restart or reload Claude Code so it picks up the new skill.

**Changing a skill:** edit the files under `skills/<skill-name>/` directly. Rules shared by the docs skills go in `skills/docs-init/convention.md`, not in a `SKILL.md`.

```mermaid
flowchart TD
    A{"what changed?"} -->|"new skill directory"| B["make install<br/>then reload Claude Code"]
    A -->|"SKILL.md frontmatter"| C["reload Claude Code<br/>(name/description are indexed at startup)"]
    A -->|"SKILL.md body"| D["nothing — live immediately<br/>via the symlink"]
```

Work on a branch off `main` and open a pull request; commit subjects in this repo are short and lowercase, describing the change rather than the files.

<!-- TODO: verify — no PR template, review requirement or merge convention is recorded anywhere in the repo, so nothing beyond the branch-and-PR flow is asserted here. -->

## Design decisions

A change that alters the skills' convention, how skills reach Claude Code, or the shape of the telemetry pipeline gets an ADR — see [the log and its template](docs/internals/adrs/README.md). Routine wording and rule refinements don't.

## Documentation

The docs describe the skills, so a change to a skill usually changes them. Run `/docs-update` after the change, or `/docs-init` if you've reshaped the convention itself. Start from [the docs router](docs/README.md).
