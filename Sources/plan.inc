; M45. Un point doit avoir ete vu sur sa case exacte. Le simple souvenir
; des quatre cases d'une cellule ne suffit pas. Reinitialise a la generation.
found45 equ $1004da
spots45: dc.w 185,805,164,824,528,527,431,153,837,142,452,472,782
discover45:
 lea spots45(pc),a0
 lea vision,a1
 moveq #12,d2
 move.w found45,d0
.loop:
 move.w (a0)+,d1
 tst.b (a1,d1.w)
 beq.s .next
 bset d2,d0
.next:
 dbra d2,.loop
 move.w d0,found45
 rts

markers45:
 lea spots45(pc),a0
 lea terrain,a1
 lea mapbuf,a2
 move.w found45,d5
 moveq #12,d4
.loop:
 move.w (a0)+,d0
 btst d4,d5
 beq.w .next
 move.b (a1,d0.w),d1
 move.w #$204a,d2
 cmpi.b #41,d1
 beq.w .add
 move.w #$504c,d2
 cmpi.b #42,d1
 beq.w .add
 move.w #$0054,d2
 cmpi.b #43,d1
 beq.w .add
 move.w #$203f,d2
 cmpi.b #40,d1
 beq.s .add
 cmpi.b #38,d1
 beq.s .add
 cmpi.b #33,d1
 beq.s .add
 cmpi.b #3,d1
 beq.s .add
 cmpi.b #39,d1
 beq.s .quest
 cmpi.b #30,d1
 beq.s .quest
 cmpi.b #34,d1
 beq.s .quest
 cmpi.b #35,d1
 beq.s .quest
 move.w #$5050,d2
 cmpi.b #15,d1
 beq.s .add
 move.w #$0093,d2
 cmpi.b #36,d1
 beq.s .add
 move.w #$0043,d2
 cmpi.b #37,d1
 bne.s .next
 bra.s .add
.quest:
 move.w #$004f,d2
.add:
 move.w d0,d1
 and.w #30,d0
 and.w #$3c0,d1
 lsr.w #1,d1
 add.w d1,d0
 cmpi.w #$308f,(a2,d0.w)
 beq.s .next
 move.w d2,(a2,d0.w)
.next:
 dbra d4,.loop
 rts

