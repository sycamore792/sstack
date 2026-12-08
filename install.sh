#!/usr/bin/env bash
# Link every skill under skills/ into the local agents' skill directories, so edits in
# this repository take effect at once and the commands carry no plugin prefix.
# Claude Code always gets the links; Codex only when ~/.codex exists. A real directory
# already at a skill's place is left alone: move it away and run this again.
set -euo pipefail

repo="$(cd "$(dirname "$0")" && pwd)"
targets=("$HOME/.claude/skills")
[ -d "$HOME/.codex" ] && targets+=("$HOME/.codex/skills")

for target in "${targets[@]}"; do
  mkdir -p "$target"
  for skill in "$repo"/skills/*/; do
    name="$(basename "$skill")"
    dest="$target/$name"
    if [ -e "$dest" ] && [ ! -L "$dest" ]; then
      echo "skip  $dest: a real directory is there, move it away first" >&2
      continue
    fi
    ln -sfn "${skill%/}" "$dest"
    echo "link  $dest -> ${skill%/}"
  done
done
