; M53. Ecart des PV reels entre deux images de campagne consecutives.
life53 equ $1004dc
foes53 equ $1004de
span53 equ $1004e0
archive53:
 tst.w mode
 bne.w .skip
 tst.w pending6
 bne.w .skip
 bsr ticket55
 move.w campaign+64,-(sp)
 jsr record4.l
 lea 16(a0),a0
 lea life,a1
 moveq #0,d2
 moveq #3,d3
.loop:
 moveq #0,d1
 move.b (a0)+,d1
 sub.w (a1)+,d1
 bls.s .next
 add.w d1,d2
.next:
 dbra d3,.loop
 move.w d2,-(sp)
 bsr archive11
 move.w (sp)+,d2
 move.w (sp)+,d0
 sub.w hp,d0
 bne.s .display
 tst.w d2
 beq.s .end
.display:
 move.w #57,span53
 move.w d0,life53
 cmpi.w #99,d2
 bls.s .save
 moveq #99,d2
.save:
 move.w d2,foes53
.end:
 rts
.skip:
 clr.w span53
 bra.w archive11

impact53:
 tst.w mode
 beq.s .play
 clr.w span53
 rts
.play:
 tst.w span53
 beq.s .end
 subq.w #1,span53
 lea panel+66,a0
 move.w foes53,d0
 beq.s .blank
 move.w #$0091,(a0)+
 move.w #$0030,d1
 jsr decimal.l
 bra.s .health
.blank:
 move.l #$10201020,(a0)+
 move.w #$1020,(a0)+
.health:
 move.w life53,d0
 beq.s .zero
 bmi.s .plus
 move.w #$302d,(a0)+
 move.w #$3030,d1
 jmp decimal.l
.plus:
 neg.w d0
 move.w #$202b,(a0)+
 move.w #$2030,d1
 jmp decimal.l
.zero:
 move.l #$10201020,(a0)+
 move.w #$1020,(a0)+
.end:
 rts
