#!/usr/bin/env bash
# Link the bead rules into ~/.claude/rules, the overseer agent into ~/.claude/agents, and the board and the overseer
# command onto PATH, from wherever this repo is cloned. The overseer's hooks are a separate step: overseer install-hook.
# Run it again after moving the clone. A real file in a link's place is kept as <name>.bak.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
links=(
    "rules/beads.md:.claude/rules/beads.md"
    "bd-tui:.local/bin/bd-tui"
    "overseer:.local/bin/overseer"
    "agents/overseer.md:.claude/agents/overseer.md"
)

for item in "${links[@]}"; do
    source="$REPO/${item%%:*}"
    target="$HOME/${item#*:}"
    if [[ -L "$target" && "$(readlink "$target")" == "$source" ]]; then
        continue
    fi
    if [[ -e "$target" && ! -L "$target" ]]; then
        mv "$target" "$target.bak"
        echo "Backed up: $target"
    fi
    [[ -L "$target" ]] && rm "$target"
    mkdir -p "$(dirname "$target")"
    ln -s "$source" "$target"
    echo "Linked: $target -> $source"
done
