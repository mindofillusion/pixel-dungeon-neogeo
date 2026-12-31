#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Build the two public Git trees in a new directory. No BIOS required.
set -eo pipefail
A=$(realpath "${IR68_KIT:-/srv/ir68/atelier}")
repo=$(realpath "${1:?Usage: bash rebuild-public.sh /path/to/ir68 [release|current|control]}")
game=$(cd "$(dirname "$0")" && pwd)
revision=647a4afe35f484bf7345142e41b7658201618830
old=73d962b97e67491394afe46ae8df6d2de7923fad
new=4eab496abd760865fb0e67a4e91391c100b44c4e
mode=${2:-release}
case "$mode" in
    release) ref=$old ;;
    current|control) ref=$new ;;
    *) echo "Choose release, current or control" >&2; exit 2 ;;
esac
IR68_BASE=$(mktemp -d)
export IR68_BASE
export IR68_BINUTILS=${IR68_BINUTILS:-$A/tmp/doom-mvs-r4/tools/usr}
B=$IR68_BASE
echo "Build directory: $B"
mkdir "$B/commun" "$B/game"
git -C "$repo" archive "$ref:neogeo" | tar xf - -C "$B/commun"
git -C "$game" archive "$revision:Sources" | tar xf - -C "$B/game"
if [[ $mode == control ]]; then
    git -C "$repo" show "$old:neogeo/port/ir68_audio/ym2610.asm" > "$B/commun/port/ir68_audio/ym2610.asm"
fi
cp "$A"/tmp/phare17-r31/{adapter,spill68,bool68}.py "$B/"
cd "$B/commun";export IR68_KIT=$PWD
for src in sysroot lab vasmm68k_mot console/pasmo_0.5.3-8_amd64.deb;do ln -s "$A/$src" "$src";done
source env.sh
bash tools/compile_scene.sh
ln -s "$PWD/build/scene" "$B/m68k"
h=$PWD/tmp/ajouts-amiga-28/strips/host;mkdir -p "$h"
for name in audio68 pad68 ir68_3d ir68_portal;do
 f=port/$name/lib.rs;test -f "$f" || f=port/$name/src/lib.rs
 rustc --edition 2021 --crate-name "$name" --crate-type rlib -O "$f" -L dependency="$h" -o "$h/lib$name.rlib"
done
cd "$B/game";export PD_ASSETS=$PWD/assets;unset DUEL FAST CODE CABINET
bash build.sh
cp demo.neo campagne.neo
DUEL=1 FAST=1 CODE=1 bash build.sh
cp demo.neo duel.neo
CABINET=1 FAST=1 CODE=1 bash build.sh
cp demo.neo arcade.neo
cp campagne.neo demo.neo
echo "ROMs: $B/game/{demo,duel,arcade}.neo"
