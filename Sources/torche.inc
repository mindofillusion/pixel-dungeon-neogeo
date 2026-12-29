; M64. Un compteur par etage. 0 torche en place, 1 eteinte, 2..61 allumee.
light64 equ campaign+53
validate64:
 moveq #2,d1
.loop:
 move.b 53(a0,d1.w),d0
 beq.s .next
 cmpi.b #61,d0
 bhi.s .bad
 cmpi.b #5,169(a0)
 blo.s .bad
 move.w d1,d0
 add.w #22,d0
 cmp.b 61(a0),d0
 bhi.s .bad
.next:
 dbra d1,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

; d0 negatif hors des profondeurs modernes. Sinon a0 designe le compteur.
lamp64:
 move.w depth,d0
 sub.w #22,d0
 cmpi.w #2,d0
 bhi.s .skip
 cmpi.b #5,layout34
 blo.s .skip
 lea light64,a0
 adda.w d0,a0
 moveq #0,d0
 move.b (a0),d0
 rts
.skip:
 moveq #-1,d0
 rts

spawn64:
 bsr lamp64
 tst.w d0
 bne.s .end
 move.w entrance,d0
 lea terrain-1,a0
 move.b #43,(a0,d0.w)
.end:
 rts

use64:
 bsr lamp64
 move.b #62,(a0)
 move.w player,d0
 lea terrain,a0
 move.b #1,(a0,d0.w)
 move.w #382,d0
 bra.w spend21

tick64:
 tst.w action
 beq.s .end
 bsr lamp64
 cmpi.w #2,d0
 blt.s .end
 subq.b #1,(a0)
 cmpi.w #2,d0
 bne.s .end
 move.w #383,d0
 bra.w notice4
.end:
 rts

rays64:
 bsr lamp64
 lea $26000.l,a3
 cmpi.w #1,d0
 bhi.s .end
 lea $27000.l,a3
.end:
 rts

overlay64:
 tst.w mode
 bne.s .end
 bsr lamp64
 tst.w d0
 bmi.s .end
 cmpi.w #1,d0
 bhi.s .on
 move.l #$404f404d,panel+66
 move.l #$40424052,panel+70
 move.l #$40454020,panel+74
 rts
.on:
 move.l #$0054004f,panel+66
 move.l #$00520020,panel+70
 subq.w #1,d0
 lea panel+74,a0
 move.w #$0030,d1
 bra.w decimal
.end:
 rts
