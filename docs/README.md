# docschemy docs

What is documented, where, and what is still missing.

## The skills

| Subject | Page | Covers | Missing |
| --- | --- | --- | --- |
| Installing | [usage/install.md](usage/install.md) | `make install`, updating, conflicts | uninstalling |
| Documenting a project | [usage/documenting-a-project.md](usage/documenting-a-project.md) | all five skills, choosing one, how they work | an example of a finished HTML page |
| Skill list | [reference/skill-catalog.md](reference/skill-catalog.md) | purpose, trigger and output of each skill | nothing known |
| `SKILL.md` format | [reference/skill-format.md](reference/skill-format.md) | frontmatter, directory contents | nothing known |
| How skills reach Claude Code | [internals/architecture.md](internals/architecture.md) | copies, installer safety | nothing known |

## Telemetry

| Subject | Page | Covers | Missing |
| --- | --- | --- | --- |
| Collecting telemetry | [usage/telemetry.md](usage/telemetry.md) | turning it on and off | not reviewed |
| Dashboards | [usage/telemetry-dashboards.md](usage/telemetry-dashboards.md) | every panel | not reviewed |
| Settings | [reference/telemetry-configuration.md](reference/telemetry-configuration.md) | keys, ports, containers | not reviewed |
| Pipeline | [internals/telemetry-pipeline.md](internals/telemetry-pipeline.md) | how data reaches a dashboard | not reviewed |
| Desktop app sessions | [internals/telemetry-desktop-sessions.md](internals/telemetry-desktop-sessions.md) | project labels | not reviewed |

## The repo

| Subject | Page | Covers | Missing |
| --- | --- | --- | --- |
| Layout | [reference/repo-layout.md](reference/repo-layout.md) | what lives where | nothing known |
| Make targets | [reference/make-targets.md](reference/make-targets.md) | every target and variable | nothing known |
| Documentation site | [internals/documentation-site.md](internals/documentation-site.md) | how pages are published | nothing known |

Decisions are listed in the [ADR log](internals/adrs/README.md). To change the skills, start at [CONTRIBUTING.md](../CONTRIBUTING.md).
