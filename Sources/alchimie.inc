; M28. Masques de recettes, un seul brassage par chaudron.
brews28 equ campaign+164
; d0 = graines possedees, d3 = parcelles recoltees, a0 = debut PD68.
validate28:
 move.b 164(a0),d1
 move.b 165(a0),d2
 and.b d1,d2
 bne.s .bad
 or.b 165(a0),d1
 cmpi.b #31,d1
 bhi.s .bad
 cmpi.b #3,159(a0)
 beq.s .count
 tst.b 159(a0)
 beq.s .count
 addq.w #1,d0
.count:
 moveq #4,d4
 moveq #23,d2
.loop:
 btst d4,d1
 beq.s .next
 cmp.b 61(a0),d2
 bhi.s .bad
 addq.w #3,d0
.next:
 subq.w #5,d2
 dbra d4,.loop
 bra.w validate62
.bad:
 moveq #1,d0
 rts
; d2 identifie l'effet pour la couleur demandee. d0 cumule les acquisitions.
extra28:
 tst.w d2
 bne.s .purity
 move.b 164(a0),d3
 bra.s .sum
.purity:
 cmpi.w #3,d2
 bne.s .end
 move.b 165(a0),d3
.sum:
 moveq #4,d1
.loop:
 btst d1,d3
 beq.s .next
 addq.w #1,d0
.next:
 dbra d1,.loop
.end:
 rts

init28:
 move.w region5,d0
 mulu.w #5,d0
 addq.w #3,d0
 cmp.w depth,d0
 bne.s .end
 ifd CAMPAIGN207
 move.w brew207,d0
 lea terrain,a0
 else
 move.w entrance,d0
 lea terrain+32,a0
 endif
 move.b #32,(a0,d0.w)
.end:
 rts
spent28:
 move.w region5,d1
 move.b brews28,d0
 or.b brews28+1,d0
 btst d1,d0
 rts
brew28:
 clr.w S+118
 move.w S+116,d2
 sub.w #26,d2
 clr.w S+116
 bsr spent28
 beq.s .choose
 move.w #256,d0
 bra.w say21
.choose:
 lea sun26,a0
 cmpi.b #3,(a0,d2.w)
 bhs.s .boil
 move.w #257,d0
 bra.w say21
.boil:
 subq.b #3,(a0,d2.w)
 lea brews28,a0
 bset d1,(a0,d2.w)
 move.w d2,d5
 mulu.w #3,d5
 moveq #3,d4
 lea campaign,a0
.find:
 bsr effect16
 cmp.w d2,d5
 beq.s .color
 dbra d4,.find
.color:
 move.w d4,d0
 add.w #258,d0
 bra.w spend21
overlay28:
 cmpi.w #28,S+116
 bhs.w .end
 cmpi.w #26,S+116
 blo.s .end
 bsr spent28
 bne.s .dry
 move.w S+116,d0
 add.w #227,d0
 lea panel+160,a1
 bsr line7
 lea sun26,a0
 move.w S+116,d1
 sub.w #26,d1
 moveq #0,d0
 move.b (a0,d1.w),d0
 move.w d0,d4
 lea panel+220,a0
 move.w #$2030,d1
 bsr decimal
 move.w #255,d0
 cmpi.w #3,d4
 bhs.s .tip
 move.w #544,d0
 sub.w d4,d0
 bra.s .tip
.dry:
 move.w #256,d0
 lea panel+160,a1
 bsr line7
 move.w #222,d0
.tip:
 lea panel+240,a1
 bra.w line7
.end:
 rts

