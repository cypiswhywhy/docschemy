---
name: docs-update
description: Bring the docs in line with a code change - edit the one page on each affected subject, delete what the change removed, update the coverage map and flag HTML pages that are now wrong. Works from the current conversation, uncommitted changes, a commit range or a PR. Use right after changing code in a project that already has the docs-init structure. For wording or restructuring without a code change use docs-edit; for a full clean-up use docs-init.
---

# docs-update

Updates the docs after a change, touching only what the change affects. **Read [../docs-init/convention.md](../docs-init/convention.md) first**: it holds the rules. Names in *italics* below are its sections.

If there is no `docs/README.md`, or the tree has `docs/how-to-guides` or `docs/explanation`, stop and suggest `/docs-init`. If the project still has separate `usage/` and `internals/` pages for the subject you're updating, or no coverage map, merge that one subject and start the map with it, then recommend `/docs-init` for the rest.

## 1. Find what changed

Use the conversation if the change was made in it; otherwise the uncommitted diff, or the commit range or PR the user named. Ask only when none of these exists.

Write two lists: what a reader can now do or must know that they couldn't before, and every name that is **gone** (files, flags, config keys, commands, renamed symbols; `git diff --diff-filter=DR --name-status` helps). Include changes to the Makefile, CI, version pins and linters, which affect `CONTRIBUTING.md`.

Many changes need no docs. A refactor or bug fix that leaves both lists empty ends here: say so and stop.

## 2. Edit the page that already exists

For each item on the first list, find the subject in `docs/README.md`, then grep the docs and both root files for it.

- **It has a page** → edit that page in place. Rewrite the affected passage so it reads as if it had always been so; an added "now also…" paragraph is how pages bloat.
- **It's a flag, key, endpoint or field** → edit the reference table (or re-run its generator), and the main page only if the way to do a task changed.
- **It's a new subject** → a new page and a new map row, if it passes *What earns a place*.
- **It's a costly-to-reverse decision with a real alternative** → an ADR. The reasoning is available right now, so take it from the conversation or the change; if it isn't there, ask in the summary.

If the page goes over its *Length*, make room in the same run by cutting, before considering a split.

## 3. Remove what the change removed

For every name that is gone, grep `docs/`, `README.md` and `CONTRIBUTING.md`, then delete the passage, or the page with its map row, links and figures. Renamed things are renamed everywhere. Superseded ADRs stay, with their Status line updated.

A grep misses paraphrases, diagram labels and pictures. Re-read each page that mentioned the removed thing, and its diagrams node by node. If a page describes something you can't find, but this change didn't remove it, report it instead of deleting.

## 4. Update the map and the HTML pages

- Correct the *Covers* and *Missing* cells of every subject you touched. If the change added something you chose not to document, it goes in *Missing*.
- `grep -l '<page path>' docs/html/*.html` for every page you edited and every code file that changed. If a hit now states something false, fix that statement in the HTML. If the story of the page changed, leave it and tell the user to run `/docs-html`.

## 5. Check

Run `python3 ../docs-init/check.py <project root>` from this skill's directory, and fix every `ERROR` this change caused. Build the docs site and run the tests that mention doc paths, where they exist.

## 6. Summarise

A few lines: pages edited, added and deleted; net words added or removed; new entries in *Missing*; HTML pages to redo; anything outside this change that looked stale or duplicated, with `/docs-init` as the way to sweep it.
