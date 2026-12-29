; M25. Choisir une seule liaison manquante sans tirer de nombre supplementaire.
wall25 equ $10045a
edge25 equ $10045c
step25 equ $10045e
init25:
 clr.w wall25
 tst.w boss5
 bne.s .end
 cmpi.w #21,depth
 beq.s .end
 cmpi.w #26,depth
 beq.s .end
 moveq #0,d0
 move.w seed,d0
 add.w depth,d0
 divu.w #12,d0
 swap d0
 moveq #11,d4
 lea gates,a0
.loop:
 move.w d0,d1
 add.w d1,d1
 tst.w (a0,d1.w)
 beq.s .found
 addq.w #1,d0
 cmpi.w #12,d0
 blo.s .more
 moveq #0,d0
.more:
 dbra d4,.loop
.end:
 rts
.found:
 move.w d0,edge25
 moveq #1,d2
 cmpi.w #6,d0
 blo.s .axis
 moveq #32,d2
.axis:
 move.w d2,step25
 lea roots(pc),a0
 mulu.w #5,d2
 add.w (a0,d1.w),d2
 move.w d2,wall25
 move.w flags,d1
 btst d0,d1
 bne.w open25
 rts

near25:
 move.w wall25,d0
 beq.s .far
 bsr dist12
 cmpi.w #3,d0
 bls.s .near
.far:
 moveq #1,d0
 rts
.near:
 moveq #0,d0
 rts
search25:
 cmpi.w #1,d7
 bne.s .end
 bsr near25
 bne.s .end
 bsr open25
 move.w d7,-(sp)
 bsr sight
 move.w (sp)+,d7
 move.w #233,d0
 bra.w notice4
.end:
 rts
open25:
 move.w edge25,d0
 move.w flags,d1
 bset d0,d1
 move.w d1,flags
 move.w wall25,d0
 move.w step25,d1
 lea terrain,a0
 sub.w d1,d0
 sub.w d1,d0
 moveq #4,d2
.carve:
 cmpi.b #4,(a0,d0.w)
 bne.s .next
 move.b #1,(a0,d0.w)
.next:
 add.w d1,d0
 dbra d2,.carve
 clr.w wall25
 rts

hint25:
 tst.w mode
 bne.s .end
 tst.w S+116
 bne.s .end
 tst.w demo7
 bne.s .end
 tst.w amulet
 bne.s .end
 tst.w failcard
 bne.s .end
 cmpi.w #5100,idle7
 bhs.s .end
 bsr near25
 bne.s .end
 move.w #232,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

