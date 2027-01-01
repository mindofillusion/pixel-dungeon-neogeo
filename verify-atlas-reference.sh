#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# No emulator, BIOS or network. Requires the reviewed game and engine snapshots.
set -euo pipefail
umask 077
if [[ $# != 2 ]]; then
    echo "Usage: bash verify-atlas-reference.sh GAME_ARCHIVE.zip PD_CLASSES_DIRECTORY" >&2
    exit 2
fi
root=$(cd "$(dirname "$0")" && pwd)
zip=$(realpath "$1")
engine=$(realpath "$2")
P=$root/tools/parity
V=$root/Validation/M207
out=$(mktemp -d "${TMPDIR:-/tmp}/watabou207.XXXXXXXX")
cd "$out"
echo "Reference: $PWD"
python3 -B "$root/tools/test_upstream.py"
python3 -B "$root/tools/test_storage.py"
python3 -B "$root/tools/oracle.py" "$zip"
python3 -B "$P/test_access.py"
python3 -B "$P/test_atlas.py"
python3 -B "$P/partition.py" reference "$zip" rooms.bin
python3 -B "$P/access.py" rooms.bin --retry > retry207.log
cmp retry207.log "$root/Validation/M206/diagnostics/retry207.log"
python3 -B "$P/network.py" reference "$zip" "$engine" networks.bin
python3 -B "$P/atlas.py" reference "$zip" "$engine" atlas.bin
python3 -B "$P/atlas.py" reference "$zip" "$engine" fullmap.bin --geometry
python3 -B "$P/atlas.py" reference "$zip" "$engine" policy.bin --policy
python3 -B "$P/witness.py" atlas.bin fullmap.bin > witnesses.tsv
cmp witnesses.tsv "$P/witnesses.tsv"
python3 -B "$P/budget207.py" networks.bin atlas.bin fullmap.bin > budget207.txt
gcc -O3 -std=c11 -Wall -Wextra -Werror "$P/reach.c" -o reach
gcc -O3 -std=c11 -Wall -Wextra -Werror "$P/gates.c" -o gates
./reach < fullmap.bin > reach.tsv 2> reach.log || { cat reach.log >&2; exit 1; }
./gates atlas.bin fullmap.bin policy.bin > gates.tsv 2> gates.log || { cat gates.log >&2; exit 1; }
python3 -B "$P/access_budget.py" policy.bin > access_budget.txt
for f in budget207.txt access_budget.txt reach.tsv reach.log gates.tsv gates.log; do
    cmp "$f" "$V/$f"
done
echo "M207 Java and host checks OK"
