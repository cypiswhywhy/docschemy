---
name: docs-edit
description: Change existing docs because a person wants them different - shorter, clearer, merged, split, renamed, with a diagram, or in a house style - and record lasting preferences so later runs keep them. Checks every factual claim in the request against the code before writing it. Use for "rewrite this page", "this is too long", "always write it this way", "merge these pages". Not for syncing docs to a code change (docs-update), cleaning up the whole tree (docs-init), making an HTML page (docs-html) or answering a question (docs-search).
---

# docs-edit

Applies a person's request to existing docs. One rule governs it:

> **The user decides how the docs read. The repo decides what they say.**

**Read [../docs-init/convention.md](../docs-init/convention.md) first**: it holds the rules. Names in *italics* below are its sections.

## 1. Settle the scope

- Read the pages concerned from start to end. If the user described a symptom ("the install docs are confusing"), find the pages and name them before editing.
- One page, one subject, or one rule across the whole tree: if the request could mean more than one of these, ask.
- "Always", "from now on" and "I prefer" mean the answer outlives this run: record it (step 4).

Change only what the request reaches. List other problems in the summary.

## 2. Sort each part of the request

**Style** (tone, length, terms, spelling, table or prose): apply it.

**Structure** (merge, split, rename, move, delete): apply it within the convention. If it breaks a rule, say in a sentence or two what that costs later, then do what the user decides and record it as an override.

**Fact** (what the software does, defaults, names, versions, order of steps): check it against the code, even when it arrives as a wording change ("just mention that it retries three times").

- Confirmed → write it.
- Contradicted → leave it out and show the file and line. If the user still wants it, write it and flag it in the summary.
- Not something the repo could show (hosts, procedures, intent) → write it, and list it as coming from the user.

## 3. Edit without losing facts

"Make it shorter" must not turn *retries up to 3 times with backoff* into *retries a few times*. After rewriting, compare the claims: every command, number, name, default, condition and order in the old text is in the new one, or was dropped on purpose.

To shorten a page, cut whole passages that fail *What earns a place* before tightening sentences.

Accepted ADRs aren't restyled. If the user wants one changed, offer a new ADR that supersedes it.

## 4. Record lasting preferences

Without a record, the next `/docs-update` reads a deliberate deviation as drift and reverts it. Append short imperative bullets to `## Docs preferences` in the project's `CLAUDE.md`, or in `~/.claude/CLAUDE.md` for all projects; ask which if it's unclear.

```markdown
## Docs preferences

- Use British spelling.
- Deployment lives at docs/deployment.md, not under usage/ (the ops team links to it).
```

A structural override carries its reason. A preference can't switch off fact-checking. If a request contradicts a recorded preference, ask whether this is an exception or a new preference.

## 5. One rule across every page

Record the rule, say how many pages it touches, then apply only that rule. Compare claims on the last page as carefully as on the first. If the sweep keeps turning up other problems, suggest `/docs-init`.

## 6. Finish

1. Update the *Covers* and *Missing* cells in `docs/README.md` for the subjects you touched, and check `docs/html/` for pages made from them.
2. Run `python3 ../docs-init/check.py <project root>` from this skill's directory and fix every `ERROR` this edit caused.
3. Summarise in a few lines: what changed, with words before → after; claims the code contradicted; claims written on the user's word; preferences recorded, quoted; problems seen and left alone.
