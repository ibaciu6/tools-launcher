#!/bin/sh
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
chmod +x "$dir/tools"
mkdir -p "$HOME/.local/bin"
ln -sfn "$dir/tools" "$HOME/.local/bin/tools"
echo "installed: ~/.local/bin/tools -> $dir/tools"
case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) echo "note: ~/.local/bin is not on PATH";; esac
