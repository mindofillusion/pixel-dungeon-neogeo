; M49. Bits 13 et 14 du mot des douze portes. Un seul dormeur par etage.
seed49:
 tst.w boss5
 bne.s .end
 cmpi.w #21,depth
 beq.s .end
 cmpi.w #26,depth
 beq.s .end
 jsr record4.l
 btst #7,4(a0)
 bne.s .end
 move.w depth,d0
 move.w seed,d1
 eor.w d1,d0
 btst #0,d0
 beq.s .east
 ori.w #$2000,flags
 rts
.east:
 ori.w #$4000,flags
.end:
 rts

clear49:
 btst #1,dead+1
 beq.s .third
 andi.w #$dfff,flags
.third:
 btst #2,dead+1
 beq.s .end
 andi.w #$bfff,flags
.end:
 rts

; d7 va de 3 a 0. Un reveil remplace l'action de cet ennemi.
wake49:
 move.w flags,d0
 moveq #15,d1
 sub.w d7,d1
 btst d1,d0
 beq.s .awake
 tst.w amulet
 beq.s .base191
 tst.w hard
 beq.s .base191
 cmpi.b #10,layout34
 bhs.s .wake
.base191:
 tst.w S+42
 beq.s .near
 cmp.w S+56,d3
 beq.s .wake
.near:
 move.w d3,d0
 bsr dist12
 cmpi.w #2,d0
 bhi.s .sleep
 cmpi.w #2,job
 bne.s .wake
 cmpi.w #1,d0
 bhi.s .sleep
 tst.w phase
 bne.s .sleep
.wake:
 moveq #15,d1
 sub.w d7,d1
 move.w flags,d0
 bclr d1,d0
 move.w d0,flags
.sleep:
 moveq #1,d0
 rts
.awake:
 moveq #0,d0
 rts

validate49:
 move.b 2(a2),d0
 and.b #$f0,d0
 beq.s .ok
 cmpi.b #$20,d0
 beq.s .second
 cmpi.b #$40,d0
 bne.s .bad
 tst.b 18(a2)
 beq.s .bad
 tst.w 12(a2)
 beq.s .bad
 btst #2,4(a2)
 bne.s .bad
 bra.s .visited
.second:
 tst.b 17(a2)
 beq.s .bad
 tst.w 10(a2)
 beq.s .bad
 btst #1,4(a2)
 bne.s .bad
.visited:
 btst #7,4(a2)
 beq.s .bad
 moveq #26,d0
 sub.w d3,d0
 cmpi.w #21,d0
 bhs.s .upper
.check:
 divu.w #5,d0
 swap d0
 tst.w d0
 beq.s .bad
.ok:
 moveq #0,d0
 rts
.upper:
 cmpi.w #21,d0
 beq.s .bad
 cmpi.w #26,d0
 bne.s .check
.bad:
 moveq #1,d0
 rts

