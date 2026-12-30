; M55. Seuil de morts de moines. Les trois etages ont onze moines et un mimique.
imp55 equ campaign+191
; a0 = debut de la campagne. d1 = morts 17..19, sans le coffre vivant.
monks55:
 moveq #18,d4
 btst #3,35(a0)
 beq.s .begin
 addq.w #1,d4
.begin:
 moveq #0,d1
 moveq #17,d3
 lea 604(a0),a1
.loop:
 moveq #0,d0
 move.b (a1),d0
 and.w #15,d0
 cmp.w d4,d3
 bne.s .all
 and.w #7,d0
.all:
 lea count11(pc),a2
 move.b (a2,d0.w),d0
 add.w d0,d1
 lea 20(a1),a1
 addq.w #1,d3
 cmpi.w #20,d3
 blo.s .loop
 rts

validate55:
 tst.b 191(a0)
 beq.s .ok
 cmpi.b #17,61(a0)
 blo.s .bad
 moveq #0,d2
 move.b 191(a0),d2
 and.w #127,d2
 cmpi.w #3,d2
 blo.s .bad
 cmpi.w #11,d2
 bhi.s .bad
 bsr monks55
 tst.b 191(a0)
 bmi.s .taken
 addq.w #3,d1
.taken:
 cmp.w d2,d1
 blo.s .bad
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

spawn55:
 cmpi.w #17,depth
 bne.s .end
 tst.b imp55
 bmi.s .end
 move.b #40,terrain+164
.end:
 rts

talk55:
 clr.w S+118
 lea campaign,a0
 bsr monks55
 tst.b imp55
 bne.s .report
 move.w #355,d0
 cmpi.w #11,d1
 bhs.w say21
 move.w d1,d0
 addq.w #3,d0
 cmpi.w #11,d0
 bls.s .accept
 moveq #11,d0
.accept:
 move.b d0,imp55
.report:
 moveq #0,d0
 move.b imp55,d0
 sub.w d1,d0
 bpl.s .count
 moveq #0,d0
.count:
 tst.w d0
 bne.s .progress
 move.w #30,S+116
 move.w #1,dirty
 jmp update.l
.progress:
 add.w #351,d0
 bra.w say21

; Appel avant archivage. Les autres morts ne changent pas le decompte.
ticket55:
 tst.b imp55
 ble.s .end
 cmpi.w #17,depth
 blo.s .end
 cmpi.w #19,depth
 bhi.s .end
 jsr record4.l
 move.b 4(a0),d0
 not.b d0
 and.b dead+1,d0
 and.b #15,d0
 tst.w mimic23
 beq.s .normal
 and.b #7,d0
.normal:
 tst.b d0
 beq.s .end
 lea campaign,a0
 bsr monks55
 moveq #0,d0
 move.b imp55,d0
 sub.w d1,d0
 ble.s .end
 add.w #350,d0
 bra.w notice4
.end:
 rts

reward56:
 bset #7,imp55
 move.b #1,terrain+164
 move.w #359,d0
 cmpi.w #30,S+116
 bne.s .sell
 move.b #3,ring41
 bra.s .finish
.sell:
 add.w #40,money
 addq.w #1,d0
.finish:
 clr.w S+116
 bra.w spend21

overlay56:
 tst.w mode
 bne.s .end
 move.w S+116,d0
 cmpi.w #30,d0
 blo.s .end
 cmpi.w #31,d0
 bhi.s .end
 add.w #326,d0
 lea panel+160,a1
 bsr line7
 move.w #358,d0
 cmpi.w #30,S+116
 bne.s .line
 move.w #362,d0
.line:
 lea panel+240,a1
 bra.w line7
.end:
 rts
