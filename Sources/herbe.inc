; M26. Vingt etages ordinaires de neuf salles. Le marche du 21 est exclu.
plots26 equ campaign+133
sun26 equ campaign+156
fire26 equ campaign+157
dew26 equ campaign+158

validate26:
 cmpi.b #9,156(a0)
 bhi.s .bad
 cmpi.b #9,157(a0)
 bhi.s .bad
 cmpi.b #10,158(a0)
 bhi.s .bad
 ; Les bits au-dela du dernier etage visite doivent rester libres.
 moveq #0,d1
 move.b 61(a0),d1
 move.w d1,d0
 divu.w #5,d0
 sub.w d0,d1
 cmpi.b #21,61(a0)
 blo.s .groups
 subq.w #1,d1
.groups:
 mulu.w #9,d1
 lea 133(a0),a1
 moveq #0,d2
 moveq #0,d3
.loop:
 move.w d2,d0
 lsr.w #3,d0
 btst d2,(a1,d0.w)
 beq.s .next
 cmp.w d1,d2
 bhs.s .bad
 addq.w #1,d3
.next:
 addq.w #1,d2
 cmpi.w #184,d2
 blo.s .loop
 cmp.b 158(a0),d3
 blo.s .bad
 moveq #0,d0
 move.b 156(a0),d0
 add.b 157(a0),d0
 bra.w validate28
.bad:
 moveq #1,d0
 rts

; d4 = salle 0..8, retour d0 numero de bit, a1 octet du masque.
index26:
 move.w depth,d0
 subq.w #1,d0
 sub.w region5,d0
 cmpi.w #22,depth
 blo.s .direct
 subq.w #1,d0
.direct:
 mulu.w #9,d0
 add.w d4,d0
 move.w d0,d1
 lsr.w #3,d1
 lea plots26,a1
 adda.w d1,a1
 rts
restore26:
 tst.w boss5
 bne.s .end
 cmpi.w #21,depth
 beq.s .end
 cmpi.w #26,depth
 beq.s .end
 moveq #8,d4
.loop:
 bsr index26
 btst d0,(a1)
 beq.s .next
 bsr cut26
.next:
 dbra d4,.loop
.end:
 rts

cut26:
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 moveq #0,d0
 move.w d4,d0
 divu.w #3,d0
 move.w d0,d1
 swap d0
 mulu.w #10,d0
 mulu.w #320,d1
 lea terrain,a0
 adda.w d0,a0
 adda.w d1,a0
 moveq #9,d2
 cmpi.w #20,d0
 blo.s .height
 moveq #11,d2
.height:
 moveq #9,d3
 cmpi.w #640,d1
 blo.s .line
 moveq #11,d3
.line:
 move.w d2,d1
.cell:
 cmpi.b #2,(a0,d1.w)
 bne.s .skip
 move.b #1,(a0,d1.w)
.skip:
 dbra d1,.cell
 lea 32(a0),a0
 dbra d3,.line
 rts
.classic207:
 endif
 move.w d4,d0
 add.w d0,d0
 lea centres(pc),a0
 move.w (a0,d0.w),d0
 lea terrain-66,a0
 adda.w d0,a0
 moveq #4,d1
.row:
 moveq #4,d2
.col:
 cmpi.b #2,(a0)
 bne.s .next
 move.b #1,(a0)
.next:
 addq.l #1,a0
 dbra d2,.col
 lea 27(a0),a0
 dbra d1,.row
 rts

harvest26:
 cmpi.w #8,d7
 bne.w .end
 cmpi.w #21,depth
 beq.w .end
 moveq #0,d0
 move.w player,d0
 lea terrain,a0
 cmpi.b #2,(a0,d0.w)
 bne.w .end
 move.w d0,d4
 and.l #31,d4
 divu.w #10,d4
 ifd CAMPAIGN207
 cmpi.w #3,d4
 blo.s .y
 moveq #2,d4
.y:
 endif
 lsr.w #5,d0
 divu.w #10,d0
 ifd CAMPAIGN207
 cmpi.w #3,d0
 blo.s .group
 moveq #2,d0
.group:
 endif
 mulu.w #3,d0
 add.w d0,d4
 bsr index26
 bset d0,(a1)
 bne.s .end
 bsr cut26
 cmpi.b #10,dew26
 bhs.s .seed
 addq.b #1,dew26
.seed:
 add.w depth,d4
 add.w seed,d4
 and.w #1,d4
 lea sun26,a1
 move.w #234,d0
 cmpi.b #9,(a1,d4.w)
 bhs.s .full
 addq.b #1,(a1,d4.w)
 add.w d4,d0
 bra.w notice4
.full:
 move.w #236,d0
 bra.w notice4
.end:
 rts

