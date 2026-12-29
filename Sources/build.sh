#!/bin/bash
set -euo pipefail
A=${IR68_KIT:-/srv/ir68/atelier}
W=$PWD
cd "$A"
source env.sh
source <(grep '^common=' port/build.sh)
R=${IR68_BASE:-$A/tmp/phare17-r31}
P=$R/commun/port
C=$R/commun/console
D=${IR68_BINUTILS:-$A/tmp/doom-mvs-r4/tools/usr}
export PATH=$D/bin:$PATH LD_LIBRARY_PATH=$D/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH
export TMPDIR="$W" IR68_VASM=$A/vasmm68k_mot IR68_AS=$W/adapter.py PYTHONPATH=$C:$P/ir68_codegen:$PYTHONPATH
rc=$A/sysroot/usr/bin/rustc
cd "$W"
cp "$R"/{adapter,spill68,bool68}.py ./
chmod +x adapter.py
if [[ ${FAST:-0} != 1 ]]; then
h=$A/tmp/ajouts-amiga-28/strips/host
"$rc" --edition 2021 --crate-name ir68_3d --crate-type rlib -O "$P/ir68_3d/lib.rs" -o libir68_3d.rlib
"$rc" --edition 2021 --crate-name ir68_fps --crate-type rlib -O "$P/ir68_fps/lib.rs" --extern ir68_3d=libir68_3d.rlib -o libir68_fps.rlib
"$rc" --edition 2021 --crate-name ir68_2d --crate-type rlib -O "$P/ir68_2d/src/lib.rs" --extern ir68_3d=libir68_3d.rlib --extern ir68_fps=libir68_fps.rlib --extern ir68_portal=$h/libir68_portal.rlib --extern pad68=$h/libpad68.rlib --extern audio68=$h/libaudio68.rlib -L dependency=$h -o libir68_2d.rlib
"$rc" --edition 2021 atlas.rs -L dependency=. -L dependency=$h --extern ir68_2d=libir68_2d.rlib --extern ir68_3d=libir68_3d.rlib -o atlas
./atlas
fi
if [[ ${CODE:-0} != 1 ]]; then
 if [[ ! -x "$W/pasmo/usr/bin/pasmo" ]]; then
   dpkg-deb -x "$A/console/pasmo_0.5.3-8_amd64.deb" "$W/pasmo"
 fi
 "$W/pasmo/usr/bin/pasmo" --bin "$P/ir68_audio/ym2610.asm" driver.bin
 python3 fx.py "$P/ir68_audio"
 python3 art.py
 ./atlas pack
fi
python3 "$P/ir68_codegen/compiler.py" --word-guards --out "$W/ir68demo.o" -- "$rc" "${common[@]:2}" -L "dependency=$R/m68k" --extern ir68_2d="$R/m68k/libir68_2d.rlib" --crate-name ir68demo game.rs
# LLVM 19 peut élargir une lecture de la graine en avalant le message voisin.
if grep -E 'move\.l[[:space:]]+(0x|\$)100220,' assemble.s; then
 echo "Lecture longue indue de la graine 16 bits" >&2
 exit 1
fi
python3 pack.py "$C"
# Fin de la construction.
