# Skill catalog

Each skill is a slash command of the same name. How to use them: [Document a project with these skills](../usage/documenting-a-project.md).

| Skill | Purpose | Run it when | Source it trusts | Writes to |
| --- | --- | --- | --- | --- |
| `docs-init` | Create or clean up all docs | There are none, or they are messy | The code | `README.md`, `CONTRIBUTING.md`, `docs/` |
| `docs-update` | Bring docs in line with a change | The code changed | The change | Affected pages, the map, ADRs |
| `docs-edit` | Apply a requested change | You want the docs different | You for style, the code for facts | The pages you mean, `## Docs preferences` in `CLAUDE.md` |
| `docs-html` | Make an HTML briefing, training or developer explainer | You have an audience | The docs, plus the code for an explainer | `docs/html/` |
| `docs-search` | Answer a question | You want to know something | The docs, checked against the code | Nothing |

## Supporting files

| File | Used by | What it is |
| --- | --- | --- |
| `docs-init/convention.md` | every skill that writes | The rules for pages, folders, length and style |
| `docs-init/check.py` | every skill that writes | Read-only checker; prints `ERROR` and `WARN` lines, exits 1 on errors |
| `docs-html/template.html` | `docs-html` | The page template, with a comment on each kind of screen |
