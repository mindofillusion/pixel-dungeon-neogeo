; M43. Cache de quatre couples (adresse SCB1, sequence dans la ROM).
count43 equ $100466
slots43 equ $100468
seq43 equ $50000
locate43:
 lea mobs,a0
 lea slots43,a1
 lea seq43.l,a2
 moveq #3,d7
.loop:
 move.w (a0)+,d1
 beq.w .next
 lea vision,a3
 tst.b (a3,d1.w)
 beq.w .next
 move.w d1,d0
 and.w #31,d0
 sub.w baseX,d0
 cmpi.w #21,d0
 bhs.w .next
 lsr.w #5,d1
 sub.w baseY,d1
 cmpi.w #13,d1
 bhs.w .next
 move.w d0,d2
 mulu.w #52,d2
 move.w d1,d3
 lsl.w #2,d3
 add.w d3,d2
 lea buffer,a3
 move.w (a3,d2.w),d3
 cmpi.w #128,d3
 bhs.w .next
 moveq #15,d4
 sub.w d7,d4
 move.w flags,d5
 btst d4,d5
 beq.s .live49
 lea $50c40.l,a6
 moveq #0,d4
 move.b (a6,d3.w),d4
 beq.w .next
 add.w #256,d4
 move.w d4,(a3,d2.w)
 bra.w .next
.live49:
 cmpi.w #108,d3
 blo.s .rat163
 cmpi.w #109,d3
 bhi.s .rat163
 sub.w #108,d3
 add.w d3,d3
 add.w #3438,d3
 bra.s .animated152
.rat163:
 cmpi.w #22,d3
 bne.s .plain152
 cmpi.w #2,d7
 bne.s .plain152
 cmpi.b #5,quest21
 bne.s .plain152
 cmpi.w #2,depth
 bne.s .plain152
 move.w #3434,(a3,d2.w)
 move.w #$fb00,2(a3,d2.w)
 move.w #3264,d3
 bra.s .animated152
.plain152:
 add.w d3,d3
 move.w (a2,d3.w),d3
 beq.w .next
.animated152:
 addq.w #1,d0
 lsl.w #6,d0
 add.w d1,d1
 add.w d1,d0
 move.w d0,(a1)+
 move.w d3,(a1)+
 addq.w #1,count43
.next:
 dbra d7,.loop
 rts

animate43:
 move.w count43,d0
 beq.s .end
 subq.w #1,d0
 moveq #0,d1
 move.w ticks,d1
 divu.w #240,d1
 swap d1
 lea seq43.l,a0
 adda.w d1,a0
 lea slots43,a1
.loop:
 moveq #0,d2
 move.w (a1)+,(a5)
 move.w (a1)+,d3
 cmpi.w #3438,d3
 blo.s .seq163
 move.w d3,d2
 moveq #0,d4
 move.w ticks,d4
 divu.w #90,d4
 swap d4
 cmpi.w #60,d4
 blo.s .send152
 addq.w #1,d2
 bra.s .send152
.seq163:
 move.b (a0,d3.w),d2
 cmpi.w #3264,d3
 blo.s .send152
 add.w #3434,d2
.send152:
 move.w d2,2(a5)
 dbra d0,.loop
.end:
 rts

