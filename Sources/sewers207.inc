 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Watabou SewerLevel.decorate, before SIGN. Presentation only.
 ; Work on a private plane, including during cold load and on ascent.
sewerPlane207 equ $10a800
sewerPaint207:
 cmpi.w #4,depth
 bhi.w .done
 movem.l d0-d7/a0-a4,-(sp)
 lea terrain,a0
 lea sewerPlane207,a1
 move.w #255,d7
.copy:
 move.l (a0)+,(a1)+
 dbra d7,.copy
 lea sewerPlane207,a0
 ; A secret door is not WALL. Spent access pickups and open barriers
 ; must consume exactly the same number of draws as at first entry.
 lea doorList207,a1
 lea keyCells207,a2
 move.w numberDoors207,d7
 subq.w #1,d7
 bmi.s .ready
.door:
 move.w (a1)+,d0
 move.b #5,(a0,d0.w)
 move.w (a2)+,d0
 beq.s .next
 move.b #36,(a0,d0.w)
.next:
 dbra d7,.door
.ready:
 ifd NATURE207
 cmpi.b #12,layout34
 bne.s .snapshotReady
 lea grassPlane207,a1
 moveq #33,d5
.overlay:
 move.w d5,d0
 lsr.w #3,d0
 move.w d5,d2
 not.w d2
 ifd ROOMS207
 lea deck207,a2
 btst d2,(a2,d0.w)
 beq.s .noDeck
 move.b #14,(a0,d5.w)
 bra.s .advanceGrass
.noDeck:
 endif
 btst d2,(a1,d0.w)
 beq.s .advanceGrass
 move.b #2,(a0,d5.w)
.advanceGrass:
 addq.w #1,d5
 cmpi.w #991,d5
 blo.s .overlay
.snapshotReady:
 endif
 ifd MATRIX207
 lea $10d000,a2
 btst #0,$10aff7
 beq.s .bank
 lea $800(a2),a2
.bank:
 movea.l a0,a1
 move.w #255,d7
.snapshot:
 move.l (a1)+,(a2)+
 dbra d7,.snapshot
 endif
 move.w seed,d6
 move.w depth,d0
 mulu.w #40503,d0
 eor.w d0,d6
 moveq #0,d5
.walls:
 cmpi.b #4,(a0,d5.w)
 bne.s .skip
 cmpi.b #9,32(a0,d5.w)
 bne.s .skip
 move.w #$4000,d2
 cmpi.w #32,d5
 blo.s .roll
 cmpi.b #4,-32(a0,d5.w)
 bne.s .skip
 move.w #$8000,d2
.roll:
 bsr.w .draw
 cmp.w d2,d6
 bhs.s .skip
 move.b #18,(a0,d5.w)
.skip:
 addq.w #1,d5
 cmpi.w #992,d5
 blo.s .walls
 move.b d5,$300001
 moveq #33,d5
.floor:
 cmpi.b #1,(a0,d5.w)
 bne.s .advance
 moveq #0,d2
 cmpi.b #4,1(a0,d5.w)
 bne.s .left
 addq.w #1,d2
.left:
 cmpi.b #4,-1(a0,d5.w)
 bne.s .down
 addq.w #1,d2
.down:
 cmpi.b #4,32(a0,d5.w)
 bne.s .up
 addq.w #1,d2
.up:
 cmpi.b #4,-32(a0,d5.w)
 bne.s .chance
 addq.w #1,d2
.chance:
 bsr.s .draw
 mulu.w d2,d2
 move.w d6,d1
 lsr.w #8,d1
 lsr.w #4,d1
 cmp.w d2,d1
 bhs.s .advance
 move.b #16,(a0,d5.w)
.advance:
 addq.w #1,d5
 cmpi.w #991,d5
 blo.s .floor
 ifd MATRIX207
 move.w #255,d7
.result:
 move.l (a0)+,(a2)+
 dbra d7,.result
 endif
 movem.l (sp)+,d0-d7/a0-a4
.done:
 rts
.draw:
 ; Same 16-bit generator family as the Atlas, no shared state/counter.
 mulu.w #25173,d6
 add.w #13849,d6
 rts
