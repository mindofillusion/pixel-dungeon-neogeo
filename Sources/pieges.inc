; M19. Deux compteurs PD68, une nature deduite de la graine et de la case.
poison19 equ campaign+122
burn19 equ campaign+124
validate19:
 cmpi.w #4,122(a0)
 bhi.s .bad
 cmpi.w #3,124(a0)
 bhi.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

; d1 = numero de case. Preserver les pointeurs des deux pieges.
kind19:
 moveq #0,d0
 move.w seed,d0
 add.w depth,d0
 subq.w #2,d0
 cmpi.w #494,d1
 bne.s .first
 addq.w #1,d0
.first:
 divu.w #3,d0
 swap d0
 and.l #3,d0
 rts
reveal19:
 bsr kind19
 add.w #194,d0
 bra.w notice4
spring19:
 bsr kind19
 tst.w d0
 beq.s .shock
 cmpi.w #1,d0
 bne.s .fire
 move.w #4,poison19
 move.w #198,d0
 rts
.fire:
 subq.w #1,hp
 move.w #3,burn19
 move.w #199,d0
 rts
.shock:
 subq.w #4,hp
 move.w #197,d0
 rts
tick19:
 tst.w poison19
 beq.s .fire
 subq.w #1,poison19
 subq.w #1,hp
 move.w #9,hurt
.fire:
 tst.w burn19
 beq.s .done
 lea terrain,a0
 move.w player,d0
 cmpi.b #9,(a0,d0.w)
 bne.s .damage
 clr.w burn19
 move.w #200,d0
 bra.w notice4
.damage:
 subq.w #1,burn19
 subq.w #1,hp
 move.w #9,hurt
.done:
 rts

; Ligne du sac prioritaire en cas de blessure dans la duree.
show19:
 move.w poison19,d0
 or.w burn19,d0
 beq.s .end
 lea row19(pc),a0
 lea inventory18+192,a1
 moveq #7,d1
.copy:
 move.l (a0)+,(a1)+
 dbra d1,.copy
 move.w poison19,d0
 add.w d0,inventory18+206
 move.w burn19,d0
 add.w d0,inventory18+222
.end:
 rts
row19: incbin "pieges.bin"

