# `SKILL.md` format

A skill is a directory `skills/<skill-name>/` containing a `SKILL.md`. The file is YAML frontmatter followed by the skill's instructions in plain Markdown.

```markdown
---
name: docs-update
description: Update an existing docs/ structure (created by docs-init …
---

# docs-update

Incrementally updates `docs/` after a change — …
```

## Frontmatter fields

| Field | Required | Description |
|---|---|---|
| `name` | yes | Skill identifier. Matches the directory name, and is what the user types as `/<name>`. |
| `description` | yes | One-line summary. Claude Code uses this — not the body — to decide when the skill is relevant, so it should name the situations that should trigger it. |
| `argument-hint` | no | Shown while typing the command, as a reminder of what can follow it. `docs-html` uses it. |

## Directory contents

`make install` symlinks the whole `skills/<skill-name>/` directory, so any supporting files placed beside `SKILL.md` are visible to Claude Code at the same path. `SKILL.md` itself is the only file the skill must have.

`docs-init` and `docs-html` ship supporting files; see [Skill catalog](skill-catalog.md#supporting-files).
