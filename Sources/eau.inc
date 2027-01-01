; M44. Seules les cellules visibles et libres sont candidates.
count44 equ $100478
cells44 equ $10047a
collect44:
 cmpi.w #32,d1
 ifd SINK207
 bne.w .end
 else
 bne.s .end
 endif
 tst.w pump
 bne.s .end
 move.w count44,d2
 cmpi.w #48,d2
 bhs.s .end
 add.w d2,d2
 moveq #21,d3
 sub.w d6,d3
 lsl.w #6,d3
 add.w #24,d3
 sub.w d4,d3
 sub.w d4,d3
 ifd SINK207
 ; Upper bits tag the existing VRAM address. Never queue another sprite.
 cmpi.w #18,d0
 bne.s .water
 ori.w #$8000,d3
 bra.s .slot
.water:
 tst.w liveMap207
 beq.s .slot
 cmpi.w #4,depth
 bhi.s .slot
 cmpi.w #32,d5
 blo.s .slot
 lea sewerPlane207,a6
 cmpi.b #18,-32(a6,d5.w)
 bne.s .slot
 lea vision,a6
 tst.b -32(a6,d5.w)
 beq.s .slot
 ori.w #$4000,d3
.slot:
 endif
 lea cells44,a6
 move.w d3,(a6,d2.w)
 addq.w #1,count44
.end:
 rts

stream44:
 move.w count44,d0
 ifd SINK207
 beq.w .end
 else
 beq.s .end
 endif
 subq.w #1,d0
 move.w region5,d1
 lsl.w #3,d1
 add.w #232,d1
 move.w ticks,d2
 lsr.w #3,d2
 and.w #7,d2
 add.w d2,d1
 lea cells44,a1
 ifd SINK207
 tst.w liveMap207
 beq.s .loop
 cmpi.w #4,depth
 bhi.s .loop
 moveq #0,d2
 move.w ticks,d2
 divu.w #30,d2
 swap d2
 andi.l #65535,d2
 divu.w #3,d2
 addi.w #6521,d2
.sinks:
 move.w (a1)+,d3
 bmi.s .drain
 btst #14,d3
 bne.s .ripple
 move.w d3,(a5)
 move.w d1,2(a5)
 bra.s .next
.ripple:
 andi.w #$3fff,d3
 move.w d3,(a5)
 move.w d2,d3
 addi.w #10,d3
 move.w d3,2(a5)
 bra.s .next
.drain:
 andi.w #$3fff,d3
 move.w d3,(a5)
 move.w d2,2(a5)
.next:
 dbra d0,.sinks
 rts
 endif
.loop:
 move.w (a1)+,(a5)
 move.w d1,2(a5)
 dbra d0,.loop
.end:
 rts

