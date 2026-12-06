#!/usr/bin/env bash
# Symlinks every skills/*/ dir and commands/*.md file into ~/.claude/,
# so a merge to main is live in every Claude Code session without a
# manual `ln -sf` pass. Idempotent: re-running only touches missing or
# stale links.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DST="${HOME}/.claude/skills"
COMMANDS_DST="${HOME}/.claude/commands"
mkdir -p "$SKILLS_DST" "$COMMANDS_DST"

link() {
  local src="$1" dst="$2"
  if [[ -L "$dst" && "$(readlink "$dst")" == "$src" ]]; then
    return
  fi
  ln -sfn "$src" "$dst"
  echo "[sync-skills] linked $dst -> $src"
}

for skill_dir in "$REPO_DIR"/skills/*/; do
  name="$(basename "$skill_dir")"
  link "${skill_dir%/}" "$SKILLS_DST/$name"
done

for command_file in "$REPO_DIR"/commands/*.md; do
  name="$(basename "$command_file")"
  link "$command_file" "$COMMANDS_DST/$name"
done
