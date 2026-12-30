#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Diagnostic only. No ROM, BIOS, card, or modification of the IR68 kit.
set -euo pipefail
src="$(cd "$(dirname "$0")"/Sources && pwd)"
bench=$(mktemp -d)
printf 'IR68 test files: %s\n' "$bench"
kit=${IR68_KIT:-/srv/ir68/atelier}
tools=${IR68_BINUTILS:-$kit/tmp/doom-mvs-r4/tools/usr}
export LD_LIBRARY_PATH=$tools/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH:-}
grep -q '^# LLVM' "$src/build.sh"
for sample in game single double; do
 for mode in on off; do
  work=$bench/$sample-$mode
  mkdir "$work"
  cd "$work"
  sed '/^# LLVM/,$d' "$src/build.sh" > compile.sh
  grep -q -- '--word-guards' compile.sh
  if [[ $mode == off ]]; then sed -i 's/ --word-guards / /' compile.sh; fi
  case $sample in
   game) cp "$src/game.rs" . ;;
   single) cat > game.rs <<'RUST'
#![no_std]
#[no_mangle]
pub unsafe extern "C" fn seed32() -> u32 {
    (core::ptr::read_volatile(0x100220 as *const u16) as u32) << 16
}
RUST
   ;;
   double) cat > game.rs <<'RUST'
#![no_std]
#[no_mangle]
pub unsafe extern "C" fn double() -> u32 {
    let a=core::ptr::read_volatile(0x100220 as *const u16);
    let b=core::ptr::read_volatile(0x100220 as *const u16);
    ((b as u32) << 16) | (a as u32)
}
RUST
   ;;
  esac
  FAST=1 CODE=1 bash compile.sh
  "$tools/bin/m68k-linux-gnu-objdump" -d ir68demo.o > object.txt
  sha256sum ir68demo.o
  if [[ $sample != game ]]; then
    grep 'load volatile i16' ir68demo.ll
    cat object.txt
    if grep -Eq 'movel[[:space:]]+100220[[:space:]]' object.txt; then
      printf 'WARNING: %s guards=%s reads 32 bits for a 16-bit volatile access\n' "$sample" "$mode" >&2
    fi
  fi
 done
done
if cmp "$bench/game-on/ir68demo.o" "$bench/game-off/ir68demo.o"; then
 echo "Game objects match"
else
 echo "Game objects differ"
fi
# Reaching this point means the experiment ran. Review warnings and object.txt.
