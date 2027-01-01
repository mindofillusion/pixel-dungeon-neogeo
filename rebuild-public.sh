#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Build M200, M201 or M206 from Git objects and public Debian 13 packages.
set -euo pipefail
export LC_ALL=C
export PATH=/usr/bin:/bin
unset LD_LIBRARY_PATH PYTHONPATH PYTHONHOME PYTHONOPTIMIZE IR68_BASE IR68_BINUTILS IR68_SRET_LIBS IR68_COMPACT IR68_LEKKTOR RUSTC_BOOTSTRAP RUSTFLAGS DUEL FAST CODE CABINET
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
game=$(cd "$(dirname "$0")" && pwd)
repo=$(realpath "${1:-$game/../ir68}")
mode=${2:-m206}
version=M200
revision=647a4afe35f484bf7345142e41b7658201618830
old=73d962b97e67491394afe46ae8df6d2de7923fad
new=4eab496abd760865fb0e67a4e91391c100b44c4e
bootstrap=3e0e78d5a3563fae05b59db1b59747dff1e58b01
case "$mode" in
    m206) ref=$old; revision=$(git -C "$game" rev-parse HEAD); version=M206 ;;
    m201) ref=$old; revision=bc7ad3b3946232b692fdf4abc28d50e61b0f5286; version=M201 ;;
    release) ref=$old ;;
    current|control) ref=$new ;;
    *) echo "Usage: bash rebuild-public.sh /path/to/ir68 [m206|m201|release|current|control]" >&2; exit 2 ;;
esac
for cmd in git pasmo ffmpeg; do
    command -v "$cmd" >/dev/null || { echo "Missing: $cmd (see BUILD.md)" >&2; exit 1; }
done
for id in "$ref" "$old" "$bootstrap"; do
    git -C "$repo" cat-file -e "$id:neogeo" || { echo "Missing IR68 history. Use a full clone." >&2; exit 1; }
done
git -C "$game" cat-file -e "$revision:Sources" || { echo "Use a full Pixel Dungeon clone." >&2; exit 1; }
B=$(mktemp -d /tmp/pd-${version,,}.XXXXXXXX)
echo "Build directory: $B"
export IR68_KIT=$B/sdk IR68_AS=m68k-linux-gnu-as IR68_VASM=$B/sdk/vasmm68k_mot
mkdir -p "$B/neo" "$B/game" "$B/host"
git -C "$repo" archive "$ref:neogeo" | tar xf - -C "$B/neo"
git -C "$game" archive "$revision:Sources" | tar xf - -C "$B/game"
if [[ $mode == control ]]; then
    git -C "$repo" show "$old:neogeo/port/ir68_audio/ym2610.asm" > "$B/neo/port/ir68_audio/ym2610.asm"
fi
git -C "$repo" show "$bootstrap:neogeo/tools/bootstrap_debian.sh" > "$B/bootstrap.sh"
# The vendor's rolling URL changes between releases. Keep the public
# IR68 bootstrap and its SHA-256 verification unchanged.
if [[ -z ${VASM_ARCHIVE:-} ]]; then
    export VASM_ARCHIVE="$B/vasmm68k_mot_linux.tar.gz"
    curl -fsSL --proto '=https' --proto-redir '=https' --retry 3 \
        "https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/vasmm68k_mot_linux.tar.gz" \
        -o "$VASM_ARCHIVE"
fi
bash "$B/bootstrap.sh" "$IR68_KIT"
cd "$B/neo"
bash tools/compile_scene.sh
source port/build.sh
P=$B/neo/port
h=$B/host
for name in audio68 pad68 ir68_3d ir68_portal; do
    f=port/$name/lib.rs
    test -f "$f" || f=port/$name/src/lib.rs
    rustc --edition 2021 --crate-name "$name" --crate-type rlib -O "$f" -L dependency="$h" -o "$h/lib$name.rlib"
done
cd "$B/game"
export PD_ASSETS=$PWD/assets
export PYTHONPATH=$B/neo/console:$P/ir68_codegen
sha256sum --quiet -c ASSETS-SHA256.txt
rustc --edition 2021 --crate-name ir68_fps --crate-type rlib -O "$P/ir68_fps/lib.rs" --extern ir68_3d="$h/libir68_3d.rlib" -o "$h/libir68_fps.rlib"
dep=(-L "dependency=$h")
for lib in ir68_3d ir68_fps ir68_portal pad68 audio68; do dep+=(--extern "$lib=$h/lib$lib.rlib"); done
rustc --edition 2021 --crate-name ir68_2d --crate-type rlib -O "$P/ir68_2d/src/lib.rs" "${dep[@]}" -o "$h/libir68_2d.rlib"
rustc --edition 2021 atlas.rs "${dep[@]}" --extern ir68_2d="$h/libir68_2d.rlib" -o atlas
./atlas
pasmo --bin "$P/ir68_audio/ym2610.asm" driver.bin
python3 fx.py "$P/ir68_audio"
python3 art.py
./atlas pack
scene=$B/neo/build/scene
python3 "$P/ir68_codegen/compiler.py" --word-guards --out "$PWD/ir68demo.o" -- rustc "${common[@]:2}" -L "dependency=$scene" --extern ir68_2d="$scene/libir68_2d.rlib" --crate-name ir68demo game.rs
if grep -E 'move\.l[[:space:]]+(0x|\$)100220,' ir68demo.s; then
    echo "Unexpected 32-bit seed access" >&2
    exit 1
fi
python3 pack.py "$B/neo/console"
cp demo.neo campagne.neo
DUEL=1 python3 pack.py "$B/neo/console"
cp demo.neo duel.neo
CABINET=1 python3 pack.py "$B/neo/console"
cp demo.neo arcade.neo
cp campagne.neo demo.neo
python3 audit194.py demo.neo duel.neo arcade.neo
mkdir "$B/rom"
cp demo.neo "$B/rom/Pixel-Dungeon-$version.neo"
cp duel.neo "$B/rom/Pixel-Dungeon-$version-Finale.neo"
cp arcade.neo "$B/rom/Pixel-Dungeon-$version-Arcade.neo"
cd "$B/rom"
if [[ $mode == m201 || $mode == m206 ]]; then
    git -C "$game" show "$revision:Validation/$version/ROM-SHA256.txt" > SHA256SUMS.txt
elif [[ $mode == current ]]; then
    cat > SHA256SUMS.txt <<'HASHES'
a685c09096556d977b8839f026e8ac20679b085d94bb8a39ad347b1c2fd03dfd  Pixel-Dungeon-M200.neo
3a85e390c1160bc4ee9e3a1977a2bbe8b230983124f9b6d95beedf21180c1cc4  Pixel-Dungeon-M200-Finale.neo
2470c7e4dbb20eaa950bdd7d9eb48cda4d97ec710732ed08b9b2a12ecbdba359  Pixel-Dungeon-M200-Arcade.neo
HASHES
else
    git -C "$game" show "$revision:Validation/ROM-SHA256.txt" > SHA256SUMS.txt
fi
sha256sum -c SHA256SUMS.txt
echo "Verified ROMs ($mode): $PWD"
