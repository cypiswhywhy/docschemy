# Architecture decision records

One file per architectural decision: what forced it, what was chosen, and what it costs. An ADR is a decision; the current design it produced is described in the [internals pages](../README.md).

ADRs are append-only. Once accepted, a record is never edited and never deleted — a decision that gets reversed earns a new ADR that supersedes it, and the old one's Status line is updated to point at the replacement. The log's value is that it is a log.

## Records

| # | Title | Status | Date |
|---|---|---|---|
| [0001](0001-symlink-skills-instead-of-copying.md) | Symlink skills into `~/.claude/skills` instead of copying them | Superseded by [0016](0016-copy-skills-instead-of-symlinking.md) | 2026-07-07 |
| [0002](0002-split-init-and-update-into-two-skills.md) | Split documentation work into two skills rather than one | Accepted | 2026-07-07 |
| [0003](0003-diagrams-as-code-by-default.md) | Make diagrams-as-code the default, in every section | Accepted | 2026-07-23 |
| [0004](0004-wrap-diataxis-in-a-fixed-structure.md) | Wrap Diátaxis in a fixed structural strategy | Accepted, one-mode-per-page rule superseded by [0014](0014-one-short-page-per-subject.md) | 2026-08-10 |
| [0005](0005-split-docs-skills-by-trigger.md) | Split the documentation skills by what triggers them, not by cost alone | Accepted | 2026-08-13 |
| [0006](0006-record-docs-preferences-in-claude-md.md) | Record docs preferences in `CLAUDE.md`, and let them override style but not verification | Accepted | 2026-08-13 |
| [0007](0007-local-otel-stack-for-telemetry.md) | Collect Claude Code telemetry through a local OpenTelemetry stack | Accepted | 2026-08-19 |
| [0008](0008-read-spend-from-events-not-counters.md) | Read spend from events, not from Prometheus counters | Accepted | 2026-08-19 |
| [0009](0009-tag-projects-with-a-path-shim.md) | Derive the project label with a PATH shim, not a shell function | Accepted | 2026-09-08 |
| [0010](0010-shim-the-desktop-apps-bundled-cli.md) | Shim the desktop app's own CLI, and match both service names | Superseded by [0011](0011-leave-desktop-app-sessions-untagged.md) | 2026-09-08 |
| [0011](0011-leave-desktop-app-sessions-untagged.md) | Leave desktop app sessions untagged rather than replace a file the app manages | Superseded by [0012](0012-tag-desktop-sessions-through-the-apps-env-vars.md) | 2026-09-08 |
| [0012](0012-tag-desktop-sessions-through-the-apps-env-vars.md) | Tag desktop app sessions through the app's own environment variables | Accepted | 2026-09-09 |
| [0013](0013-publish-the-docs-with-zensical.md) | Publish the docs as a website, built with Zensical | Accepted | 2026-12-31 |
| [0014](0014-one-short-page-per-subject.md) | Give each subject one short page, and map what is covered | Accepted | 2026-12-31 |
| [0015](0015-html-pages-derived-from-the-docs.md) | Make HTML pages from the docs, with their own skill | Accepted | 2026-12-31 |
| [0016](0016-copy-skills-instead-of-symlinking.md) | Copy skills into `~/.claude/skills` instead of symlinking them | Accepted | 2027-01-02 |

The first four were reconstructed from the commits and rationale that already existed in the repo, so their dates are the dates of the decisions, not of the records.

## Adding one

Take the next unused number, zero-padded to four digits — numbers are never reused. Name the file `NNNN-<kebab-title>.md`, title it with the decision itself rather than the topic, and add a row above.

```markdown
# NNNN. Title stated as the decision

- **Status**: Proposed | Accepted | Superseded by [NNNN](NNNN-other.md)
- **Date**: YYYY-MM-DD

## Context
What forced a decision. Constraints, and what was true at the time.

## Decision
What was chosen, in the active voice.

## Consequences
What this makes easy, what it makes hard, and what it rules out.
```
