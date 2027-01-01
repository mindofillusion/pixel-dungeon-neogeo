#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Build the independent M207 exploration cartridge from the pinned M206 base.
set -euo pipefail
umask 077
root=$(cd "$(dirname "$0")" && pwd)
if [[ $# -gt 1 || ( $# -eq 1 && $1 != --diagnostics ) ]]; then
    echo "Usage: bash rebuild-atlas.sh [--diagnostics]" >&2
    exit 2
fi
stage=$(mktemp -d "${TMPDIR:-/tmp}/atlas207.XXXXXXXX")
stage=$(realpath "$stage")
echo "Atlas: $stage"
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
P="$root/tools/parity"
V="$stage/vasmm68k_mot"
python3 -B "$P/walk.py" "$V" "$stage/base.neo" "$stage/Pixel-Dungeon-M207-Atlas.neo"
(cd "$stage" && sha256sum -c "$root/Validation/M207/ROM-SHA256.txt")
if [[ ${1:-} == --diagnostics ]]; then
    if [[ -n ${M201_ROMS:-} ]]; then
        cp -- "$M201_ROMS/Pixel-Dungeon-M201.neo" "$stage/control.neo"
    else
        fetch "$base/M201/Pixel-Dungeon-M201.neo" "$stage/control.neo"
    fi
    python3 -B "$P/network.py" build "$V" "$stage/control.neo" "$stage/network.neo"
    python3 -B "$P/atlas.py" build "$V" "$stage/control.neo" "$stage/roles.neo"
    python3 -B "$P/atlas.py" build "$V" "$stage/control.neo" "$stage/sample.neo" --geometry --stop 2048
    python3 -B "$P/atlas.py" build "$V" "$stage/control.neo" "$stage/maps.neo" --geometry
    python3 -B "$P/atlas.py" build "$V" "$stage/control.neo" "$stage/policy.neo" --policy
    python3 -B "$P/atlas.py" build "$V" "$stage/control.neo" "$stage/gates.neo" --policy --stop 2048
    (cd "$stage" && sha256sum -c "$root/Validation/M207/diagnostics.sha256")
fi
echo "ROM: $stage/Pixel-Dungeon-M207-Atlas.neo"
