#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Build the playable M207 campaign cartridge from the pinned M206 base.
set -euo pipefail
umask 077
root=$(cd "$(dirname "$0")" && pwd)
if [[ $# -gt 1 || ( $# -eq 1 && $1 != --matrix ) ]]; then
    echo "Usage: bash rebuild-campaign.sh [--matrix]" >&2
    exit 2
fi
stage=$(mktemp -d "${TMPDIR:-/tmp}/campaign207.XXXXXXXX")
stage=$(realpath "$stage")
echo "Campaign: $stage"
fetch() {
    curl -fsSL --proto '=https' --proto-redir '=https' --retry 3 "$1" -o "$2"
}
base=https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download
if [[ -n ${VASM_ARCHIVE:-} ]]; then
    cp -- "$VASM_ARCHIVE" "$stage/vasm.tar.gz"
else
    fetch https://sun.hasenbraten.de/vasm/bin/rel/vasmm68k_mot_linux.tar.gz "$stage/vasm.tar.gz"
fi
(
    cd "$stage"
    echo "d08bb418a5ac4607dc5135020b1cd246e2f5c5aee46a137a389511acb57555ae  vasm.tar.gz" | sha256sum -c -
    tar xzf vasm.tar.gz vasmm68k_mot LICENSE
    chmod u+x vasmm68k_mot
)
if [[ -n ${M206_ROMS:-} ]]; then
    cp -- "$M206_ROMS/Pixel-Dungeon-M206.neo" "$stage/base.neo"
else
    fetch "$base/M206/Pixel-Dungeon-M206.neo" "$stage/base.neo"
fi
build() {
    python3 -B "$root/tools/campaign207.py" "$stage/vasmm68k_mot" "$stage/base.neo" "$stage/$1" "${@:2}"
}
build Pixel-Dungeon-M207-Campaign.neo
checks="$root/Validation/M207-Campaign"
(cd "$stage" && sha256sum -c "$checks/ROM-SHA256.txt")
if [[ ${1:-} == --matrix ]]; then
    build matrix.neo --matrix
    (cd "$stage" && sha256sum -c "$checks/matrix.sha256")
fi
echo "ROM: $stage/Pixel-Dungeon-M207-Campaign.neo"
