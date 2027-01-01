; M20. Un puits au deuxieme etage de chaque region.
dry20 equ campaign+126
validate20:
 cmpi.b #31,126(a0)
 bhi.s .bad
 moveq #4,d0
 moveq #22,d1
.loop:
 btst d0,126(a0)
 beq.s .next
 cmp.b 61(a0),d1
 bhi.s .bad
.next:
 subq.w #5,d1
 dbra d0,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

well20:
 move.w region5,d0
 mulu.w #5,d0
 addq.w #2,d0
 cmp.w depth,d0
 bne.s .end
 move.w seed,d0
 move.w d0,d1
 lsr.w #8,d1
 eor.w d1,d0
 add.w region5,d0
 and.w #3,d0
 add.w d0,d0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 lea terrain,a0
 adda.w wellPlace207,a0
 bra.s .placed207
.classic207:
 endif
 lea wells20(pc),a0
 move.w (a0,d0.w),d1
 lea terrain,a0
 adda.w d1,a0
 move.b #9,-33(a0)
 move.b #9,-32(a0)
 move.b #9,-1(a0)
 move.b #1,(a0)
 ifd CAMPAIGN207
.placed207:
 endif
 move.w region5,d0
 btst d0,dry20
 bne.s .end
 move.b #15,(a0)
.end:
 rts
wells20:
 dc.w 142,452,472,782

drink20:
 move.w region5,d0
 bset d0,dry20
 lea terrain,a0
 move.w player,d0
 move.b #1,(a0,d0.w)
 move.w maxhp11,hp
 clr.w acid
 clr.l poison19
 clr.w level9
 clr.l clock9
 bsr sync9
 move.w #202,d0
 bra.w notice4

