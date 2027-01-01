 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Watabou Patch.generate for the default SewerLevel water/grass densities.
 ; Two rows of 32 bits per eight bytes. X=0 is the high bit of a row.
 ; Avoid sharing generator state with map topology, actors or combat.
patchOff207 equ $10ac00
patchCur207 equ $10ac80
grassPlane207 equ $10ad00
 ; a1 = room roles after all reservations. d6 is a local PRNG state.
nature207:
 movem.l d0-d7/a0-a6,-(sp)
 lea patchOff207,a2
 lea patchCur207,a3
 movea.l a3,a4
 ifd ROOMS207
 bsr.w roles207
 move.w #95,d7
 else
 moveq #63,d7
 endif
.clear:
 clr.l (a4)+
 dbra d7,.clear
 ifd MATRIX207
 lea $10e000,a4
 btst #0,$10aff7
 beq.s .bank
 lea 1024(a4),a4
.bank:
 movea.l a1,a5
 move.w #255,d7
.roles:
 move.l (a5)+,(a4)+
 dbra d7,.roles
 endif
 move.w depth,d6
 mulu.w #40503,d6
 add.w seed,d6
 move.w #29492,d4
 moveq #4,d7
 bsr.w patch207
 ; Keep forced special rooms and objects intact. Only STANDARD participates
 ; in the ambient masks. A role of zero denotes an already occupied cell.
 lea terrain,a0
 moveq #0,d5
.water:
 move.b (a1,d5.w),d1
 ifd ROOMS207
 cmpi.b #191,d1
 beq.s .pool
 endif
 cmpi.b #12,d1
 beq.s .pool
 cmpi.b #4,d1
 bne.s .next
 cmpi.b #1,(a0,d5.w)
 bne.s .next
 move.w d5,d0
 lsr.w #3,d0
 move.w d5,d2
 not.w d2
 btst d2,(a2,d0.w)
 beq.s .next
.pool:
 move.b #9,(a0,d5.w)
.next:
 addq.w #1,d5
 cmpi.w #1024,d5
 blo.s .water
 move.w #26215,d4
 moveq #3,d7
 bsr.w patch207
 lea grassPlane207,a4
 moveq #33,d5
.grass:
 move.b (a1,d5.w),d1
 ifd ROOMS207
 cmpi.b #142,d1
 bne.s .high
 move.w d5,d0
 lsr.w #3,d0
 move.w d5,d2
 not.w d2
 lea deck207,a6
 bset d2,(a6,d0.w)
 bra.w .skip
.high:
 cmpi.b #143,d1
 beq.w .garden
 endif
 cmpi.b #13,d1
 beq.s .garden
 cmpi.b #4,d1
 bne.w .skip
 cmpi.b #1,(a0,d5.w)
 bne.w .skip
 move.w d5,d0
 lsr.w #3,d0
 move.w d5,d2
 not.w d2
 btst d2,(a2,d0.w)
 beq.s .skip
 ; Watabou counts one plus the eight neighbours of a set mask bit.
 moveq #1,d4
 lea offsetsNature207(pc),a5
 moveq #7,d7
.count:
 move.w (a5)+,d1
 add.w d5,d1
 move.w d1,d3
 lsr.w #3,d3
 not.w d1
 btst d1,(a2,d3.w)
 beq.s .off
 addq.w #1,d4
.off:
 dbra d7,.count
 mulu.w #25173,d6
 add.w #13849,d6
 move.w d6,d1
 mulu.w #12,d1
 swap d1
 cmp.w d4,d1
 bhs.s .low
 move.b #2,(a0,d5.w)
.low:
 bset d2,(a4,d0.w)
 bra.s .skip
.garden:
 move.b #2,(a0,d5.w)
 move.w d5,d0
 lsr.w #3,d0
 move.w d5,d2
 not.w d2
 bset d2,(a4,d0.w)
.skip:
 addq.w #1,d5
 cmpi.w #991,d5
 blo.w .grass
 movem.l (sp)+,d0-d7/a0-a6
 rts
offsetsNature207: dc.w -33,-32,-31,-1,1,31,32,33

 ; For a neighbourhood of nine including the centre the patch survives
 ; exactly when five or more cells are set. Count all 30 inner columns
 ; simultaneously. Work on 32-bit bit planes, never across row boundaries.
 ; Input d4 cutoff, d7 passes minus one, a2 off, a3 cur. Output a2 off.
patch207:
 move.b d6,$300001
 movea.l a2,a4
 moveq #31,d3
.row:
 moveq #31,d2
 moveq #0,d0
.bit:
 mulu.w #25173,d6
 add.w #13849,d6
 move.w d6,d1
 sub.w d4,d1
 addx.l d0,d0
 dbra d2,.bit
 move.l d0,(a4)+
 dbra d3,.row
.pass:
 move.b d6,$300001
 movea.l a2,a4
 lea 4(a3),a5
 moveq #29,d5
.line:
 ; Vertical triples. A xor B xor C is the low bit (d0),
 ; (A & B) | ((A xor B) & C) the high bit (d1).
 move.l (a4)+,d0
 move.l d0,d1
 and.l (a4),d1
 move.l (a4),d2
 eor.l d2,d0
 move.l 4(a4),d2
 move.l d0,d3
 and.l d2,d3
 or.l d3,d1
 eor.l d2,d0
 ; Low triple across three columns. d2 parity, d3 carry.
 move.l d0,d2
 lsl.l #1,d2
 move.l d0,d3
 and.l d2,d3
 eor.l d0,d2
 lsr.l #1,d0
 move.l d2,d4
 and.l d0,d4
 or.l d4,d3
 eor.l d0,d2
 ; High triple across three columns. d0 parity, d4 carry.
 move.l d1,d0
 lsl.l #1,d0
 move.l d1,d4
 and.l d0,d4
 eor.l d1,d0
 lsr.l #1,d1
 move.l d7,-(sp)
 move.l d0,d7
 and.l d1,d7
 or.l d7,d4
 move.l (sp)+,d7
 eor.l d1,d0
 ; Total = 4*d4 + 2*(d0+d3) + d2. Without d4 all others must
 ; be set, with d4 any one suffices. Preserve the target's border.
 move.l d0,d1
 or.l d3,d1
 or.l d2,d1
 and.l d1,d4
 and.l d3,d0
 and.l d2,d0
 or.l d0,d4
 andi.l #$7ffffffe,d4
 move.l (a5),d1
 andi.l #$80000001,d1
 or.l d1,d4
 move.l d4,(a5)+
 dbra d5,.line
 exg a2,a3
 dbra d7,.pass
 rts
