; M82. Bouclier vegetal lie a la case du heros.
guard82 equ campaign+272
stock82:
 lea sun26,a0
 cmpi.w #2,d2
 bne.s .end
 lea roots81-2,a0
.end:
 rts

validate82:
 tst.b 272(a0)
 bne.s .active
 tst.l 272(a0)
 rts
.active:
 move.b 273(a0),d0
 cmp.b 60(a0),d0
 bne.s .invalid
 cmpi.b #25,d0
 bhs.s .invalid
 cmpi.b #21,d0
 beq.s .invalid
 and.l #255,d0
 divu.w #5,d0
 swap d0
 tst.w d0
 beq.s .invalid
 move.w 274(a0),d0
 cmp.w 70(a0),d0
 bne.s .invalid
 bsr derive11
 cmp.b 272(a0),d0
 blo.s .invalid
 moveq #0,d0
 rts
.invalid:
 moveq #1,d0
 rts

shield82:
 move.b maxhp11+1,guard82
 move.b depth+1,guard82+1
 move.w player,guard82+2
 move.w #442,d0
 bra.w notice4

check82:
 tst.b guard82
 beq.s .done
 move.w player,d0
 cmp.w guard82+2,d0
 beq.s .done
 clr.l guard82
.done:
 rts

; d0 = degats apres armure. Retour Z si la racine arrete tout.
absorb82:
 tst.b guard82
 beq.s .finish
 cmp.b guard82,d0
 bhs.s .break
 sub.b d0,guard82
 bra.s .full
.break:
 sub.b guard82,d0
 clr.l guard82
 tst.w d0
 bne.s .finish
.full:
 move.w #443,msg
 move.w #65,timer
 moveq #0,d0
.finish:
 tst.w d0
 rts

