# 0015. Make HTML pages from the docs, with their own skill

- **Status**: Accepted
- **Date**: 2026-12-31

## Context

Stakeholders and training groups need something to look at together, and developers new to a part of the code need to follow it step by step. Markdown pages are written for one person looking something up, and GitHub shows them as text.

Options for the form:

- **A scrolling page of screen-sized sections.** Works on a projector and for someone reading alone.
- **A slide deck.** Better live, weak without the speaker.
- **Both, by purpose.** Best fit each time, but two sets of rules and templates.

An HTML page also repeats facts, which the convention otherwise forbids.

## Decision

A fifth skill, `docs-html`, makes one scrolling, self-contained HTML file per audience in `docs/html/`, from a template. There are three kinds: a briefing for a decision, a training for a skill, and an explainer for developers about to change the code. It is separate because its trigger is an audience, following [ADR 0005](0005-split-docs-skills-by-trigger.md).

The Markdown stays the source. Each file names its source pages in a `docs-sources` meta tag. A fact missing from the docs is added there first. An explainer goes deeper into the code than the docs should, so it also names the code files it shows.

## Consequences

- `docs-update` finds the HTML pages a change affects, and `check.py` warns when a source was committed later.
- The warning appears for any later commit to a source, even a harmless one, until the HTML page is committed again.
- Files work offline and as attachments. In return, Mermaid diagrams have to be redrawn.
- GitHub shows these files as source. Sharing means sending the file or publishing the docs site.
- Explainers quote code, so they go out of date fastest.
- `docs/` gains one optional directory.
