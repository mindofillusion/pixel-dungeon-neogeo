#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail
umask 077
variant=classic
extra=()
if [[ ${1:-} == --nature ]]; then
    variant=nature
    extra=(--nature)
    shift
fi
if [[ $# -lt 1 || $# -gt 2 || ! -d $1 ]]; then
    echo "Usage: bash test-campaign.sh [--nature] BIOS_DIRECTORY [--quick|--full|--survey|--boundary|--sewer|--sample|--gardens|--migration|--exhaustive]" >&2
    exit 2
fi
root=$(cd "$(dirname "$0")" && pwd)
bios=$(realpath "$1")
level=${2:---full}
case "$level" in
    --quick) mode=quick; count=16 ;;
    --full) mode=full; count=256 ;;
    --survey) mode=survey; count=1024 ;;
    --boundary) mode=boundary; count=16 ;;
    --sewer|--sample|--gardens|--migration)
        [[ $variant == nature ]] || { echo "Use --nature for $level" >&2; exit 2; }
        mode=${level#--}
        count=64
        if [[ $mode == sample ]]; then count=1024; fi
        if [[ $mode == gardens ]]; then count=128; fi
        if [[ $mode == migration ]]; then count=16; fi ;;
    --exhaustive) mode=full; count=4096 ;;
    *) echo "Unexpected mode: $level" >&2; exit 2 ;;
esac
jobs=${CAMPAIGN_JOBS:-1}
if ! [[ "$jobs" =~ ^([1-9]|1[0-2])$ ]]; then
    echo "Expected CAMPAIGN_JOBS in 1..12" >&2
    exit 2
fi
out=$(mktemp -d "${TMPDIR:-/tmp}/play207.XXXXXXXX")
out=$(realpath "$out")
echo "Validation: $out"
export TMPDIR="$out"
bash "$root/test-geolith.sh" --prepare | tee "$out/prepare.log"
P=$(sed -n 's/^Bench: //p' "$out/prepare.log")
test -f "$P/input/bench.so"
M206_ROMS="$P/input" bash "$root/rebuild-campaign.sh" "${extra[@]}" --matrix | tee "$out/build.log"
B=$(sed -n 's/^Campaign: //p' "$out/build.log")
play="$B/Pixel-Dungeon-M207-Campaign.neo"
if [[ $variant == nature ]]; then
    play="$B/Pixel-Dungeon-M207-Sewers.neo"
    if [[ $mode == migration ]]; then
        cp "$B/Pixel-Dungeon-M207-Campaign.neo" "$P/input/"
    fi
    python3 -IBu "$root/tools/geolith/sewer_cards.py" "$P/input" "$bios" \
        "$B/Pixel-Dungeon-M207-Campaign.neo" "$play" "$out/cross" | tee "$out/cross.log"
fi
python3 -IBu "$root/tools/geolith/title207.py" "$P/input" "$bios" \
    "$play" "$out/titles" | tee "$out/titles.log"
python3 -IBu "$root/tools/geolith/suite207.py" "$P/input" "$bios" \
    "$play" "$out/routes" --mode "$mode" --jobs "$jobs" | tee "$out/routes.log"

matrix() {
    set -euo pipefail
    local base=$1 rom="$B/matrix.neo" sys
    local profile=()
    if [[ $variant == nature ]]; then
        rom="$B/nature-matrix.neo"
        profile=(--nature)
    fi
    if (( base )); then
        rom="$B/matrix-$base.neo"
        python3 -B "$root/tools/campaign207.py" "$B/vasmm68k_mot" "$B/base.neo" "$rom" --matrix --base "$base" "${profile[@]}"
    fi
    local trace=()
    for sys in aes mvs; do
        trace=()
        if [[ $sys == aes && -n ${CAMPAIGN_REFERENCE:-} && $count == 4096 ]]; then
            trace=(--trace "$out/$base.bin")
        fi
        if [[ $variant == nature ]]; then
            trace+=(--nature --sewers "$out/$sys-$base.bin")
        fi
        python3 -IBu "$root/tools/geolith/matrix207.py" "$sys" "$rom" "$bios" "$P/input/bench.so" \
            --base "$base" --count "$count" "${trace[@]}" >"$out/$sys-$base.log"
        tail -2 "$out/$sys-$base.log"
    done
    if [[ $variant == nature ]]; then
        cmp "$out/aes-$base.bin" "$out/mvs-$base.bin"
    fi
    cmp <(awk '/^aes / {print $2,$3,$NF}' "$out/aes-$base.log") \
        <(awk '/^mvs / {print $2,$3,$NF}' "$out/mvs-$base.log")
}
if [[ $level == --exhaustive ]]; then
    export -f matrix
    export root bios out P B count variant
    seq 0 4096 61440 | xargs -P "$jobs" -n1 bash -c 'matrix "$1"' _
    python3 -IB "$root/tools/geolith/summary207.py" "$out" | tee "$out/matrix.txt"
    checks="$root/Validation/M207-Campaign"
    if [[ $variant == nature ]]; then
        checks="$root/Validation/M207-Sewers"
    fi
    cmp <(grep '^sha256_of_' "$out/matrix.txt") \
        <(grep '^sha256_of_' "$checks/matrix.txt")
    if [[ -n ${CAMPAIGN_REFERENCE:-} ]]; then
        python3 -IBu "$root/tools/parity/compare_campaign.py" "$CAMPAIGN_REFERENCE" "$out" | tee "$out/reference.log"
        # The nature build changes raw water/grass cells, never the projected
        # geometry. Each raw block must still match its own Geolith digest.
        if [[ $variant == nature ]]; then
            cmp <(head -16 "$out/reference.log") <(awk 'NR>1 && NR<18 {print $1,$2,$7}' "$out/matrix.txt")
            cmp <(tail -1 "$out/reference.log") <(tail -1 "$root/Validation/M207-Campaign/reference.txt")
        else
            cmp "$out/reference.log" "$root/Validation/M207-Campaign/reference.txt"
        fi
    fi
else
    matrix 0
fi
if [[ $variant == nature ]]; then
    seeds=$count
    if [[ $level == --exhaustive ]]; then seeds=65536; fi
    python3 -IBu "$root/tools/parity/door_prefix.py" "$out" --count "$seeds" | tee "$out/doors.log"
    python3 -IBu "$root/tools/parity/sewer_state.py" "$out" --count "$seeds" | tee "$out/grass-budget.log"
    if [[ -n ${SEWER_ZIP:-} ]]; then
        python3 -IBu "$root/tools/parity/sewer_reference.py" "$SEWER_ZIP" "$out" \
            --nature --count "$seeds" | tee "$out/sewer-java.log"
        if [[ -n ${SEWER_ENGINE:-} ]]; then
            python3 -IBu "$root/tools/parity/sewer_rooms.py" "$SEWER_ZIP" "$SEWER_ENGINE" \
                --live "$out" --count "$seeds" | tee "$out/rooms-java.log"
        fi
    fi
fi
echo "OK $level"
