# Document a project with these skills

Five skills create, maintain, search and present a project's docs. Open Claude Code in the project you want to document and type one of their names; nothing has to be added to that project first.

```mermaid
flowchart TD
    Q{"What do you want?"} -->|"an answer from the docs"| S["/docs-search<br/>never writes"]
    Q -->|"a page to show people"| P["/docs-html<br/>one HTML file"]
    Q -->|"different docs"| C{"Why?"}
    C -->|"the code changed"| U["/docs-update<br/>only the affected pages"]
    C -->|"they should read differently"| E["/docs-edit<br/>applies your request"]
    C -->|"no docs, or too messy"| I["/docs-init<br/>the whole tree"]
```

## Create docs, or clean up messy ones

```text
/docs-init
```

On a project that already has docs, it first shows a plan: every current page, and whether it stays, merges into another or goes. It waits for your yes before changing them. This is also how a project moves to a newer version of the convention.

## See what is and isn't documented

Open `docs/README.md` in the project. It has one row per subject, with the page that covers it and what is still missing. Subjects are taken from the code, so an undocumented feature shows up as a row without a page.

## Keep docs in line with the code

```text
/docs-update
/docs-update since v1.2.0
```

Without a scope it uses the change made in the conversation, then uncommitted changes. It removes docs for what the change removed, and reports problems elsewhere without fixing them.

## Change how the docs read

```text
/docs-edit the install page is too long, lead with the diagram
/docs-edit always use British spelling
```

Factual claims in your request are checked against the code first. Words like "always" make it record the preference under `## Docs preferences` in the project's `CLAUDE.md`, or in `~/.claude/CLAUDE.md` for all projects. Without that record, a later run would undo your choice.

## Ask a question

```text
/docs-search why are we on a queue instead of calling the service directly?
```

You get an answer with the page it came from, or a clear statement that the docs are silent or contradict the code. It works on any docs layout.

## Make an HTML page for an audience

```text
/docs-html content lifecycle
/docs-html order import, for the board, 10 minutes, skip the technical part
/docs-html how to import data, training for new users
```

The text after the command sets the focus. The first example gives a page only about how content moves through that project. You can add the audience, length, language, and what to stress or skip; the skill chooses the rest and tells you what it chose.

The result is one file in `docs/html/` that works offline. Open it in a browser and move with the arrow keys or the contents list, or send it to someone to read alone. On a projector, zoom the browser to about 150%. A briefing leads to a decision, a training has steps and exercises, and an explainer follows one real example through the code. When its sources change, `/docs-update` corrects it or tells you to redo it.

## When it goes wrong

| What you see | What to do |
| --- | --- |
| A `TODO: verify` comment in a page | The code didn't answer it. Tell `/docs-edit` the fact. |
| `/docs-update` stops and points to `/docs-init` | The project uses an older or different layout. Run `/docs-init` once. |
| The checker warns that a page is over the limit | Ask `/docs-edit` to shorten it, or keep it and accept the warning. |

## How it works

All rules are in one file, `skills/docs-init/convention.md`. Every skill that writes reads it first; each `SKILL.md` holds only its own procedure.

**One subject, one page.** How to use something comes first, and `How it works` closes the page. Separate pages per kind of reader scattered each subject over the tree ([ADR 0014](../internals/adrs/0014-one-short-page-per-subject.md)).

**The folders are the same in every project**, so people and scripts can rely on them ([ADR 0004](../internals/adrs/0004-wrap-diataxis-in-a-fixed-structure.md)).

**The skills are split by what triggers them**, because that decides which source wins: the code, the change, or the person asking ([ADR 0005](../internals/adrs/0005-split-docs-skills-by-trigger.md)).

**A script checks the result.** `skills/docs-init/check.py` finds overlong pages, split subjects, pages missing from the map, broken links and outdated HTML pages. It only reads, so you can run it on any project:

```sh
python3 ~/.claude/skills/docs-init/check.py path/to/project
```

**HTML pages are copies by design.** Each one names its sources in a `docs-sources` tag, which is how an outdated one is found ([ADR 0015](../internals/adrs/0015-html-pages-derived-from-the-docs.md)).
