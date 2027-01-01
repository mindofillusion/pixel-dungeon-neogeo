; M63. Un livre au choix par region. Les deux masques sont exclusifs.
books63 equ campaign+51
validate63:
 move.b 51(a0),d0
 and.b 52(a0),d0
 bne.s .bad
 move.b 51(a0),d0
 or.b 52(a0),d0
 beq.s .ok
 cmpi.b #4,169(a0)
 blo.s .bad
 cmpi.b #31,d0
 bhi.s .bad
 moveq #4,d1
 moveq #24,d2
.loop:
 btst d1,d0
 beq.s .next
 cmp.b 61(a0),d2
 bhi.s .bad
.next:
 subq.w #5,d2
 dbra d1,.loop
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

spawn63:
 cmpi.b #4,layout34
 blo.s .end
 move.w region5,d0
 mulu.w #5,d0
 addq.w #4,d0
 cmp.w depth,d0
 bne.s .end
 move.w region5,d0
 move.b books63,d1
 or.b books63+1,d1
 btst d0,d1
 bne.s .end
 move.w #185,d2
 move.w seed,d1
 btst d0,d1
 bne.s .north
 move.w #805,d2
.north:
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 move.w book207,d2
.classic207:
 endif
 lea terrain,a0
 move.b #42,(a0,d2.w)
.end:
 rts

choose63:
 clr.w S+118
 move.w S+116,d0
 sub.w #34,d0
 clr.w S+116
 lea books63,a0
 move.w region5,d1
 bset d1,(a0,d0.w)
 move.w player,d1
 lea terrain,a0
 move.b #1,(a0,d1.w)
 add.w #379,d0
 bra.w spend21

overlay63:
 tst.w mode
 bne.s .end
 move.w S+116,d0
 cmpi.w #34,d0
 blo.s .end
 cmpi.w #35,d0
 bhi.s .end
 add.w #342,d0
 lea panel+160,a1
 bsr line7
 move.w #378,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts
