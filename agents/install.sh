#!/usr/bin/env bash
# Link the agent setup into place. Safe to run multiple times.
set -euo pipefail

src="$(cd "$(dirname "$0")" && pwd)/AGENTS.md"

link() {
    local target="$1"
    mkdir -p "$(dirname "$target")"
    if [ -L "$target" ] && [ "$(readlink "$target")" = "$src" ]; then
        echo "ok      $target"
        return
    fi
    if [ -e "$target" ] || [ -L "$target" ]; then
        local backup="$target.bak.$(date +%Y%m%d%H%M%S)"
        mv "$target" "$backup"
        echo "backup  $backup"
    fi
    ln -s "$src" "$target"
    echo "linked  $target -> $src"
}

link "$HOME/.claude/CLAUDE.md"
link "$HOME/.copilot/copilot-instructions.md"

# settings.json is also written by Claude Code and other tools, so it is
# merged instead of linked.
repo="$(dirname "$src")"
python3 -I "$repo/claude/merge_settings.py" "$repo/claude/settings.json" "$HOME/.claude/settings.json"
