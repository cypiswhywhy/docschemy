# 0016. Copy skills into `~/.claude/skills` instead of symlinking them

- **Status**: Accepted
- **Date**: 2027-01-02

## Context

[ADR 0001](0001-symlink-skills-instead-of-copying.md) linked the skills, so edits were live at once, but deleting or moving the checkout broke every skill. The installed skills now have to keep working without the repo.

- **Keep the links.** No reinstall after an edit, but the repo must stay in place.
- **Copy, always overwriting.** Simple, but it can destroy a skill from elsewhere or an edit made in the copy.
- **Copy, with a receipt.** Slightly more code, and the installer can tell what is safe to replace.

## Decision

`make install` copies each skill and stores the checksums of its files beside it, in `.installed-by-docschemy`. It replaces a copy only if it still matches its receipt or the repo, and prints the outcome for each skill.

## Consequences

- The repo can be moved or deleted, and the skills keep working.
- An edit in the repo does nothing until the next `make install`. Until then the copy is out of date.
- An edit made in `~/.claude/skills/` is never overwritten, but it blocks updates of that skill until someone resolves it.
- A skill removed from the repo stays installed until it is deleted by hand.
