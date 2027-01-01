#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail
umask 077
if [[ $# -lt 1 || $# -gt 2 || ! -d $1 ]]; then
    echo "Usage: bash test-atlas.sh BIOS_DIRECTORY [--quick|--full|--survey|--exhaustive]" >&2
    exit 2
fi
root=$(cd "$(dirname "$0")" && pwd)
bios=$(realpath "$1")
level=${2:---full}
case "$level" in
    --quick) walk=(--quick); build=() ;;
    --full) walk=(); build=() ;;
    --survey) walk=(--survey); build=() ;;
    --exhaustive) walk=(); build=(--diagnostics) ;;
    *) echo "Unexpected mode: $level" >&2; exit 2 ;;
esac
jobs=${ATLAS_JOBS:-1}
if ! [[ "$jobs" =~ ^([1-9]|1[0-2])$ ]]; then
    echo "Expected ATLAS_JOBS in 1..12" >&2
    exit 2
fi
out=$(mktemp -d "${TMPDIR:-/tmp}/walk207.XXXXXXXX")
out=$(realpath "$out")
echo "Validation: $out"
export TMPDIR="$out"
bash "$root/test-geolith.sh" --prepare | tee "$out/prepare.log"
P=$(sed -n 's/^Bench: //p' "$out/prepare.log")
test -f "$P/input/bench.so"
M206_ROMS="$P/input" bash "$root/rebuild-atlas.sh" "${build[@]}" | tee "$out/build.log"
B=$(sed -n 's/^Atlas: //p' "$out/build.log")
test -f "$B/Pixel-Dungeon-M207-Atlas.neo"
python3 -Bu "$root/tools/geolith/atlas207.py" "$P/input" "$bios" \
    "$B/Pixel-Dungeon-M207-Atlas.neo" "$out/visits" "${walk[@]}" | tee "$out/visits.log"
if [[ $level == --exhaustive ]]; then
    python3 -Bu "$root/tools/geolith/atlas207.py" "$P/input" "$bios" \
        "$B/Pixel-Dungeon-M207-Atlas.neo" "$out/survey" --survey | tee "$out/survey.log"
    # Separate processes keep the core and its global state isolated.
    atlas_diagnostic() {
        set -euo pipefail
        local system=$1 test=$2 script=atlas
        local -a args=()
        case "$test" in
            network) script=network ;;
            sample) args=(--geometry --stop 2048) ;;
            maps) args=(--geometry) ;;
            gates) args=(--policy --stop 2048) ;;
            policy) args=(--policy) ;;
        esac
        echo "Starting $system $test"
        python3 -Bu "$root/tools/parity/$script.py" run "$system" "$B/$test.neo" "$bios" \
            "$P/input/bench.so" "${args[@]}" > "$out/$system-$test.log"
        tail -n 1 "$out/$system-$test.log"
    }
    export root P B bios out
    export -f atlas_diagnostic
    for test in maps policy roles network sample gates; do
        printf 'aes %s\nmvs %s\n' "$test" "$test"
    done | xargs -n 2 -P "$jobs" bash -c 'atlas_diagnostic "$1" "$2"' _
fi
echo "M207 Atlas OK $level"
