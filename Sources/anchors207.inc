 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; M206 emits its original instructions in the absence of CAMPAIGN207.
put207 macro
 ifd CAMPAIGN207
 movem.l d6/a5,-(sp)
 move.w \2,d6
 lea terrain,a5
 move.b \1,(a5,d6.w)
 movem.l (sp)+,d6/a5
 else
 move.b \1,terrain+\3
 endif
 endm
plateA207 macro
 ifd CAMPAIGN207
 move.w first207,\1
 else
 move.w entrance,\1
 addq.w #1,\1
 endif
 endm
plateB207 macro
 ifd CAMPAIGN207
 \1.w second207,\2
 else
 ifc '\1','cmp'
 cmpi.w #494,\2
 else
 move.w #494,\2
 endif
 endif
 endm

 ifd CAMPAIGN207
NET207 equ 1
ATLAS207 equ 1
MAP207 equ 1
GATES207 equ 1
START207 equ 0
TOTAL207 equ 0
liveMap207 equ $109800
store207 equ liveMap207+2
first207 equ store207+2
second207 equ first207+2
npcA207 equ second207+2
npcB207 equ npcA207+2
rose207 equ npcB207+2
wand207 equ rose207+2
lock207 equ wand207+2
ironN207 equ lock207+2
ironS207 equ ironN207+2
brew207 equ ironS207+2
lampPlace207 equ brew207+2
garden207 equ lampPlace207+2
book207 equ garden207+2
wellPlace207 equ book207+2
numberDoors207 equ $109830
doorList207 equ $109840
cacheKey207 equ $109890
cacheTop207 equ $109892
cacheState207 equ $109900
extension207 equ $109b00
staged207 equ $109c00
current207 equ $109d00
keyCells207 equ $109d10
picked207 equ $109d60
held207 equ $109d90
trial207 equ $109d92
pitIndex207 equ $109d94
trials207 equ $109d96
orePlace207 equ $109da0
fall207 equ $109db0
jump207 equ fall207+2
landing207 equ fall207+4
slow207 equ fall207+6
weakId207 equ fall207+8
phaseKey207 equ fall207+10
pitCell207 equ fall207+12
flames207 equ $109dc0
throw207 equ flames207+2
target207 equ flames207+4
holes207 equ $10a000
fuel207 equ $10a400
 endif
