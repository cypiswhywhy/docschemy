#!/bin/sh
# Copies every skill in <source> into <destination> and reports what changed.
# Usage: install-skills.sh <source> <destination>
set -eu

source_dir=$1
dest_dir=$2
# Checksums of a copy as it was installed: proves the copy is ours, and unedited.
RECEIPT=.installed-by-docschemy

checksums() {
  (cd "$1" && find . -name __pycache__ -prune -o -type f ! -name "$RECEIPT" -exec cksum {} + | LC_ALL=C sort)
}

installed=0 updated=0 unchanged=0 skipped=0

skip() {
  echo "SKIPPED: $name - $1"
  skipped=$((skipped + 1))
}

mkdir -p "$dest_dir"
staging=$(mktemp -d "$dest_dir/.docschemy-XXXXXX")
trap 'rm -rf "$staging"' EXIT

for skill in "$source_dir"/*/; do
  skill=${skill%/}
  name=$(basename "$skill")
  target=$dest_dir/$name
  new=$(checksums "$skill")

  if [ -L "$target" ]; then
    if [ "$(readlink "$target")" != "$skill" ]; then
      skip "$target links somewhere else; delete it and re-run to install"
      continue
    fi
  elif [ -e "$target" ]; then
    if [ ! -f "$target/$RECEIPT" ]; then
      skip "$target was not installed from this repo; delete it and re-run to install"
      continue
    fi
    receipt=$(cat "$target/$RECEIPT")
    current=$(checksums "$target")
    if [ "$current" != "$receipt" ] && [ "$current" != "$new" ]; then
      skip "$target was edited after install; save your edits, delete it and re-run"
      continue
    fi
    if [ "$receipt" = "$new" ]; then
      echo "unchanged: $name"
      unchanged=$((unchanged + 1))
      continue
    fi
  fi

  cp -R "$skill" "$staging/$name"
  find "$staging/$name" -name __pycache__ -prune -exec rm -rf {} +
  printf '%s\n' "$new" > "$staging/$name/$RECEIPT"

  if [ -e "$target" ] || [ -L "$target" ]; then
    mv "$target" "$staging/$name.old"
    mv "$staging/$name" "$target"
    echo "updated: $name"
    updated=$((updated + 1))
  else
    mv "$staging/$name" "$target"
    echo "installed: $name"
    installed=$((installed + 1))
  fi
done

echo "$installed installed, $updated updated, $unchanged unchanged, $skipped skipped"
