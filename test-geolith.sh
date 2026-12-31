#!/usr/bin/env bash
# Build the public frontend and stage a reusable, BIOS-free bench.
set -euo pipefail
umask 077
root=$(cd "$(dirname "$0")" && pwd)
if [[ $# != 1 || $1 == --help ]]; then
    echo "Usage: bash test-geolith.sh BIOS_DIRECTORY | --prepare"
    exit 2
fi
stage=$(mktemp -d "${TMPDIR:-/tmp}/m206.XXXXXXXX")
echo "Bench: $stage"
rev=b165a0dfbfcb3b048f6da3f61cbeab2cc57f9a43
archive=1abc89ed277bd4b6307edf9987b9dcce5c6cea407859ff549ac21863d881c743
release=https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206
fetch() {
    curl -fsSL --proto '=https' --retry 3 "$1" -o "$2"
}
if [[ -n ${GEOLITH_TGZ:-} ]]; then
    cp -- "$GEOLITH_TGZ" "$stage/core.tgz"
else
    fetch "https://codeload.github.com/libretro/geolith-libretro/tar.gz/$rev" "$stage/core.tgz"
fi
mkdir "$stage/core" "$stage/input"
(
    cd "$stage"
    echo "$archive  core.tgz" | sha256sum -c -
    tar -xzf core.tgz --strip-components=1 -C core
    cp "$root"/tools/geolith/{Makefile,bridge.c} core/
    make -C core -j4 >build.log 2>&1 || { tail -30 build.log >&2; exit 1; }
    cp core/bench.so input/
)
while read -r hash file; do
    if [[ -n ${M206_ROMS:-} ]]; then
        cp -- "$M206_ROMS/$file" "$stage/input/$file"
    else
        fetch "$release/$file" "$stage/input/$file"
    fi
done < "$root/Validation/M206/ROM-SHA256.txt"
cp "$root"/Sources/{*.py,scenarios.txt,CARDS-SHA256.txt,finale.ref} "$stage/input/"
find "$root/Cartes" -type f \( -name '*.mcr' -o -name '*.ref' \) -exec cp -t "$stage/input" {} +
cp "$root/Validation/M206/ROM-SHA256.txt" "$stage/input/"
cp "$root"/tools/geolith/legacy/{*.mcr,legacy.sha256} "$stage/input/"
cp "$root"/tools/geolith/{run.py,audit.py} "$stage/"
cp "$root/Validation/M206/expected.sha256" "$stage/"
(
    cd "$stage/input"
    sha256sum -c ROM-SHA256.txt
    sha256sum --quiet -c CARDS-SHA256.txt
    sha256sum --quiet -c legacy.sha256
    sha256sum bench.so
    python3 -IB qualifier.py
)
if [[ $1 == --prepare ]]; then
    echo "Run: python3 -IB '$stage/run.py' BIOS_DIRECTORY"
else
    exec python3 -IB "$stage/run.py" "$1"
fi
