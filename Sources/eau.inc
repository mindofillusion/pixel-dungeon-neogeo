; M44. Seules les cellules visibles et libres sont candidates.
count44 equ $100478
cells44 equ $10047a
collect44:
 cmpi.w #32,d1
 bne.s .end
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
 lea cells44,a6
 move.w d3,(a6,d2.w)
 addq.w #1,count44
.end:
 rts

stream44:
 move.w count44,d0
 beq.s .end
 subq.w #1,d0
 move.w region5,d1
 lsl.w #3,d1
 add.w #232,d1
 move.w ticks,d2
 lsr.w #3,d2
 and.w #7,d2
 add.w d2,d1
 lea cells44,a1
.loop:
 move.w (a1)+,(a5)
 move.w d1,2(a5)
 dbra d0,.loop
.end:
 rts

