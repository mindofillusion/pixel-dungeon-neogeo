; M33. C depuis la visee ou son avis de refus. Indice commun avec la visee.
examine33:
 clr.w S+118
 move.w #1,dirty
 moveq #2,d1
 cmpi.w #28,d0
 bne.s .init
 moveq #-2,d1
.init:
 moveq #3,d2
 cmpi.w #26,d0
 bne.s .advance
 cmpi.w #7,S+116
 beq.s .check
 move.w #-2,aim8
.advance:
 add.w d1,aim8
 and.w #6,aim8
.check:
 lea mobs,a0
 move.w aim8,d3
 move.w (a0,d3.w),d4
 beq.s .next
 lea vision,a0
 tst.b (a0,d4.w)
 bne.s .yes
.next:
 dbra d2,.advance
 moveq #115,d0
 bra.w failed8
.yes:
 move.w #11,S+116
 bra.w update

overlay33:
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #11,S+116
 bne.w .end
 move.w boss5,d0
 beq.s .ordinary
 tst.w aim8
 bne.s .ally
 add.w #288,d0
 bra.w .print
.ally:
 move.w #294,d0
 cmpi.w #4,boss5
 beq.w .print
 addq.w #1,d0
 cmpi.w #2,aim8
 beq.w .print
 addq.w #1,d0
 bra.w .print
.ordinary:
 tst.w mimic23
 beq.s .normal
 cmpi.w #6,aim8
 bne.s .normal
 move.w #288,d0
 bra.w .print
.normal:
 cmpi.w #2,aim8
 bne.s .region51
 cmpi.w #22,depth
 blo.s .region51
 cmpi.w #24,depth
 bhi.s .region51
 move.w #344,d0
 bra.w .print
.region51:
 move.w region5,d0
 beq.s .sewers
 add.w #283,d0
 bra.w .print
.sewers:
 move.w #281,d0
 cmpi.w #3,depth
 blo.s .print
 addq.w #1,d0
 cmpi.w #3,depth
 beq.w .print
 addq.w #1,d0
.print:
 lea panel+160,a1
 bsr line7
 lea life,a0
 move.w aim8,d1
 moveq #0,d0
 move.w (a0,d1.w),d0
 lea panel+230,a0
 move.w #$1030,d1
 divu.w #100,d0
 add.w d1,d0
 move.w d0,(a0)+
 swap d0
 bsr decimal
 move.w #297,d0
 move.w aim8,d1
 lsr.w #1,d1
 add.w #12,d1
 move.w flags,d2
 btst d1,d2
 beq.s .line49
 move.w #343,d0
.line49:
 lea panel+240,a1
 bra.w line7
.end:
 rts

