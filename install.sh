#!/bin/sh
# Builds bloodtools from this checkout and installs the binaries.
# usage: ./install.sh [TOOL...]   (INSTALL_DIR overrides ~/.local/bin)
set -eu

cd "$(dirname "$0")"
DIR="${INSTALL_DIR:-$HOME/.local/bin}"
command -v blood >/dev/null 2>&1 || PATH="$HOME/.blood/bin:$PATH"
command -v blood >/dev/null 2>&1 || {
    echo "blood not found: https://github.com/anomalyco/blood#get-started" >&2
    exit 1
}

[ $# -gt 0 ] || set -- bldu blfetch blfind blgrep bllog blnet blsock blsvc bltop
mkdir -p "$DIR"
for tool in "$@"; do
    blood build "$tool.main" -o "$DIR/$tool"
done
