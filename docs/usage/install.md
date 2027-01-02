# Install the skills

Clone the repo, then copy the skills into Claude Code:

```sh
git clone <this-repo> ~/devel/docschemy
cd ~/devel/docschemy
make install
```

`make install` copies every directory under `skills/` into `~/.claude/skills/`. The copies don't need the repo, so you can move or delete it afterwards.

To update, run `git pull` and `make install` again. The output shows what changed:

```text
updated: docs-html
unchanged: docs-init
0 installed, 1 updated, 1 unchanged, 0 skipped
```

Restart or reload Claude Code afterwards so it indexes the new skills.

## What happens per skill

`make install` never overwrites a skill it didn't install, or a copy you edited:

```mermaid
flowchart TD
    A["make install"] --> B{"~/.claude/skills/&lt;name&gt;"}
    B -->|"doesn't exist"| C["copy it<br/>'installed'"]
    B -->|"older copy, or a link to this repo"| D["replace it<br/>'updated'"]
    B -->|"same as the repo"| E["leave it<br/>'unchanged'"]
    B -->|"edited by hand, or from elsewhere"| F["leave it<br/>'SKIPPED' and the reason"]
```

The target directory is created with `mkdir -p` if it doesn't exist yet.

## Troubleshooting

**`SKIPPED: … was not installed from this repo`** or **`… links somewhere else`** — another skill already owns that name. Delete or rename it, then re-run `make install`.

**`SKIPPED: … was edited after install`** — the copy has changes the repo doesn't. Move them into `skills/<name>/` if you want to keep them, delete the copy, then re-run `make install`.

**A skill doesn't show up in Claude Code** — reload the session. Claude Code indexes skills at startup, so a newly installed skill isn't visible to a session that was already running.

**Installing somewhere other than `~/.claude/skills`** — override the path on the command line; see [Makefile targets](../reference/make-targets.md) for the variables.
