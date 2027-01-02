# Makefile targets

`install` publishes the skills; the `telemetry` targets manage the local
monitoring stack and are independent of it. `site` builds these docs as a
website, and `test` tests the installer, the docs checker and the HTML template.

| Target | Effect |
|---|---|
| `install` | Copies each `skills/<name>/` into `$HOME/.claude/skills/<name>` and reports what was installed, updated, unchanged or skipped — see [Install the skills](../usage/install.md#what-happens-per-skill). |
| `enable-telemetry` | Starts the local telemetry stack and merges its settings into `~/.claude/settings.json`. Idempotent; preflights tools, ports and disk before touching anything. |
| `disable-telemetry` | Stops the stack and removes the settings, the tagging shim and the `PATH` entries it added. Keeps collected data. |
| `purge-telemetry` | The same, and deletes the data volumes. |
| `telemetry-status` | Reports whether telemetry is being collected — endpoints, receipts, events stored and disk headroom — not just whether containers run. |
| `test` | Runs the tests of `bin/install-skills.sh`, of `skills/docs-init/check.py` and of the type sizes in `skills/docs-html/template.html`. Needs Python 3. |
| `site` | Builds the [documentation site](../internals/documentation-site.md) into `site/`, failing on any broken link. Needs [uv](https://docs.astral.sh/uv/). |

## Variables

| Variable | Default | Meaning |
|---|---|---|
| `CLAUDE_SKILLS_DIR` | `$(HOME)/.claude/skills` | Where skills are copied to. Created with `mkdir -p` if missing. |
| `REPO_SKILLS_DIR` | `$(CURDIR)/skills` | Where skills are copied from. |
| `TELEMETRY_BIN` | `$(CURDIR)/telemetry/bin` | Where the telemetry targets find their scripts. |
| `ZENSICAL_VERSION` | `0.1.8` | Version of the site generator `site` runs. |

All of them are plain `make` variables and can be overridden on the command line, e.g. `make install CLAUDE_SKILLS_DIR=/tmp/skills`.

The telemetry stack takes its own settings from `telemetry/.env` rather than from `make` — see [Telemetry configuration](telemetry-configuration.md).
