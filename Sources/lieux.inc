; M62. Jardin et chaudron partagent un etage. Un bit de recolte par region.
garden62 equ campaign+50
roots81 equ campaign+63
spawn62:
 cmpi.b #3,layout34
 ifd NATURE207
 blo.w .end
 else
 blo.s .end
 endif
 move.w region5,d0
 mulu.w #5,d0
 addq.w #3,d0
 cmp.w depth,d0
 bne.s .end
 move.w region5,d0
 move.w seed,d1
 move.w #185,d2
 btst d0,d1
 beq.s .north
 move.w #805,d2
.north:
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 move.w garden207,d2
.classic207:
 endif
 lea terrain,a0
 adda.w d2,a0
 btst d0,garden62
 bne.s .grass
 move.b #41,(a0)
.grass:
 lea rows62(pc),a1
 moveq #7,d1
.loop:
 move.w (a1)+,d2
 cmpi.b #1,(a0,d2.w)
 bne.s .next
 ifd NATURE207
 ; Before rendering, vision still holds the immutable room roles. Never
 ; regrow a tuft on an emptied pickup or spent trap during a cold load.
 cmpi.b #12,layout34
 bne.s .plant
 lea (a0,d2.w),a6
 tst.b vision-terrain(a6)
 beq.s .next
 cmpi.w #3,depth
 bne.s .plant
 cmpi.b #14,sewerPlane207-terrain(a6)
 beq.s .next
.plant:
 endif
 move.b #2,(a0,d2.w)
.next:
 dbra d1,.loop
.end:
 rts
rows62: dc.w -34,-30,-2,2,30,34,-32,32

pick62:
 clr.w S+118
 move.w #374,d0
 cmpi.b #6,sun26
 bhi.w say21
 move.w region5,d1
 bset d1,garden62
 bne.w say21
 addq.b #3,sun26
 addq.b #1,roots81
 lea terrain,a0
 move.w player,d1
 move.b #1,(a0,d1.w)
 move.w #373,d0
 bra.w spend21

; d3 est deja le nombre de recoltes simples, d0 la charge totale des graines.
validate62:
 moveq #0,d1
 tst.b 50(a0)
 beq.s .ok
 cmpi.b #3,169(a0)
 blo.s .bad
 cmpi.b #31,50(a0)
 bhi.s .bad
 moveq #4,d4
 moveq #23,d2
.loop:
 btst d4,50(a0)
 beq.s .next
 cmp.b 61(a0),d2
 bhi.s .bad
 addq.w #3,d3
 addq.w #1,d1
.next:
 subq.w #5,d2
 dbra d4,.loop
.ok:
 cmpi.b #3,159(a0)
 bne.s .shield
 subq.w #1,d1
 bmi.s .bad
.shield:
 tst.b 272(a0)
 beq.s .stock
 subq.w #1,d1
 bmi.s .bad
.stock:
 cmp.b 63(a0),d1
 blo.s .bad
 cmp.w d0,d3
 blo.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
