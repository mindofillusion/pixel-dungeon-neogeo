; M10. 4 magasins, de 1 a 2 articles par reference. 
; 0..1 potions utilisees (0-2), 2..3 rations (0-2), 4 ankh, 5 carte.
stock10 equ campaign+92
prices10: dc.b 10,6,35,12
limits10: dc.b 2,2,1,1
; Index de la boutique pour les profondeurs 6, 11, 16, 21.
store10:
 moveq #0,d0
 move.w depth,d0
 subq.w #6,d0
 divu.w #5,d0
 lea stock10,a0
 adda.w d0,a0
 rts
; d1 reference, d2 decalage, d3 nombre restant, d4 prix.
offer10:
 bsr store10
 move.w S+116,d1
 sub.w #10,d1
 move.w d1,d2
 add.w d2,d2
 moveq #0,d0
 move.b (a0),d0
 cmpi.w #3,d1
 bne.s .shift
 subq.w #1,d2
.shift:
 lsr.w d2,d0
 and.w #3,d0
 cmpi.w #2,d1
 blo.s .left
 and.w #1,d0
.left:
 lea limits10(pc),a1
 moveq #0,d3
 move.b (a1,d1.w),d3
 sub.w d0,d3
 lea prices10(pc),a1
 moveq #0,d4
 move.b (a1,d1.w),d4
 cmpi.b #1,ring41
 bne.s .full41
 subq.w #2,d4
.full41:
 rts

buy10:
 clr.w S+118
 bsr offer10
 move.w #137,d0
 tst.w d3
 beq.w .fail
 move.w #138,d0
 cmp.w money,d4
 bhi.w .fail
 move.w #139,d0
 tst.w d1
 bne.s .food
 cmpi.w #99,flasks
 bhs.w .fail
 addq.w #1,flasks
 bra.s .done
.food:
 cmpi.w #1,d1
 bne.s .ankh
 bsr init9
 cmpi.b #5,meals9
 bhs.w .fail
 bsr supply9
 bra.s .done
.ankh:
 cmpi.w #2,d1
 bne.s .map
 tst.w ankh
 bne.w .fail
 move.w #1,ankh
 bra.s .done
.map:
 bsr reveal10
.done:
 moveq #1,d0
 lsl.w d2,d0
 add.b d0,(a0)
 sub.w d4,money
 move.w #4,event4
 move.w #1,action
 move.w #1,dirty
 addq.w #1,S+28
 move.w d1,d0
 add.w #140,d0
.fail:
 clr.w S+116
 bsr notice4
 bra.w update

reveal10:
 lea history,a1
 moveq #7,d0
.loop:
 move.l #-1,(a1)+
 dbra d0,.loop
 rts
known10:
 bsr store10
 btst #5,(a0)
 beq.s .end
 bra.s reveal10
.end:
 rts

purify57:
 clr.w S+118
 move.w #367,d0
 cmpi.b #3,ring41
 bne.s .back
 cmpi.w #30,money
 blo.s .back
 sub.w #30,money
 move.b #4,ring41
 clr.w S+116
 move.w #366,d0
 bra.w spend21
.back:
 clr.w S+116
 bra.w say21

overlay10:
 tst.w mode
 bne.w .end
 cmpi.w #32,S+116
 bne.s .regular57
 move.w #364,d0
 lea panel+160,a1
 bsr line7
 move.w #365,d0
 lea panel+240,a1
 bra.w line7
.regular57:
 cmpi.w #13,S+116
 bhi.w .end
 cmpi.w #10,S+116
 blo.s .end
 bsr offer10
 move.w d1,d0
 add.w #132,d0
 lea panel+160,a1
 bsr line7
 lea panel+202,a0
 move.w #$0030,d1
 move.w d4,d0
 bsr decimal
 lea panel+230,a0
 move.w d3,d0
 move.w #$2030,d1
 tst.w d0
 bne.s .number
 move.w #$3030,d1
.number:
 bsr decimal
 move.w #136,d0
 cmpi.b #3,ring41
 bne.s .bottom57
 move.w #363,d0
.bottom57:
 lea panel+240,a1
 bra.w line7
.end:
 rts

check10:
 lea 92(a0),a1
 moveq #3,d1
 moveq #6,d2
.loop:
 move.b (a1)+,d0
 beq.s .next
 cmp.b 61(a0),d2
 bhi.s .bad
 cmpi.b #64,d0
 bhs.s .bad
 move.b d0,d3
 and.w #3,d3
 cmpi.w #3,d3
 beq.s .bad
 andi.b #12,d0
 cmpi.b #12,d0
 beq.s .bad
.next:
 addq.w #5,d2
 dbra d1,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
