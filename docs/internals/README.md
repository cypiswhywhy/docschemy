# Internals

For anyone working on this repo rather than using it.

- [Architecture](architecture.md) — how skills reach Claude Code, and what `make install` guarantees
- [The documentation convention](documentation-convention.md) — the structure the skills produce, and why it's shaped that way
- [The telemetry pipeline](telemetry-pipeline.md) — how session telemetry reaches a dashboard, and why spend is read from events
- [How desktop app sessions get a project label](telemetry-desktop-sessions.md) — the one launcher the tagging shim cannot reach, and the route the app provides instead
- [The documentation site](documentation-site.md) — how these pages become a website, and what the build checks
- [Architecture decision records](adrs/README.md) — the decisions behind both, with their costs

To set up and submit a change, start at [CONTRIBUTING.md](../../CONTRIBUTING.md).
