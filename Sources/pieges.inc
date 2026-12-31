; M19. Deux compteurs PD68, une nature deduite de la graine et de la case.
poison19 equ campaign+122
burn19 equ campaign+124
validate19:
 cmpi.w #6,24(a0)
 blo.s .classic
 cmpi.w #16,122(a0)
 bhi.s .bad
 bra.s .burn
.classic:
 cmpi.w #4,122(a0)
 bhi.s .bad
.burn:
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
 beq.w .shock
 cmpi.w #1,d0
 bne.s .fire
 move.w player,origin201
 move.w #-32,fire201
 cmpi.w #6,campaign+24
 blo.s .classic206
 move.w depth,d0
 jsr duration202.l
 move.w d0,poison19
 move.w #612,pending201
 move.w #612,d0
 rts
.classic206:
 move.w #4,poison19
 move.w #606,pending201
 move.w #198,d0
 rts
.fire:
 record205 4,#1
 subq.w #1,hp
 move.w #603,pending201
 move.w #3,burn19
 move.w #199,d0
 rts
.shock:
 move.w #604,pending201
 record205 5,#4
 subq.w #4,hp
 move.w #197,d0
 rts
; M113. Une dalle révélée arrête le double pas et frappe l'occupant.
; Les monstres subissent des dégâts immédiats, sans compteur par ennemi.
snare113:
 move.w (a4),d1
 lea terrain,a0
 cmpi.b #25,(a0,d1.w)
 bne.s .done
 bsr clear112
 bsr kind19
 move.w d0,d4
 add.w #466,d4
 lea harm113(pc),a0
 move.b (a0,d0.w),d0
 sub.w d0,8(a4)
 bhi.s .notice
 move.w #469,d4
 bra.w fall125
.notice:
 move.w d4,d0
 bra.w notice4
.done:
 rts
harm113: dc.b 4,3,5,0
 ; Même portée de deux cases pour l'action et le conseil de désarmement.
 ; d1 cible, d2 joueur, résultat HI si la dalle est hors de portée.
reach114:
 move.w d1,d3
 and.w #31,d3
 move.w d2,d4
 and.w #31,d4
 sub.w d3,d4
 addq.w #2,d4
 cmp.w #4,d4
 bhi.s .end
 sub.w d1,d2
 add.w #66,d2
 cmp.w #132,d2
.end:
 rts

help114:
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
 lea terrain,a0
 move.w entrance,d1
 addq.w #1,d1
 cmpi.b #25,(a0,d1.w)
 bne.s .other
 move.w player,d2
 bsr reach114
 bls.s .show
.other:
 move.w #494,d1
 cmpi.b #25,(a0,d1.w)
 bne.s .end
 move.w player,d2
 bsr reach114
 bhi.s .end
.show:
 bsr kind19
 add.w #470,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

; M115. L'eau à portée de main exige une case orthogonale.
bank115:
 move.w burn19,d0
 or.w acid,d0
 beq.s .dry
 move.w player,d0
 lea terrain,a0
 adda.w d0,a0
 cmpi.b #9,-1(a0)
 beq.s .end
 cmpi.b #9,1(a0)
 beq.s .end
 cmpi.b #9,-32(a0)
 beq.s .end
 cmpi.b #9,32(a0)
.end:
 rts
.dry:
 moveq #1,d0
 rts
rinse115:
 cmpi.w #1,d7
 bne.s .end
 btst #7,S+23
 beq.s .end
 bsr bank115
 bne.s .end
 ; Un rinçage remplace la fouille. Aucun déclenchement simultané.
 moveq #10,d7
 clr.w burn19
 clr.w acid
 move.w #474,d0
 bra.w notice4
.end:
 rts
waterhint115:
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
 bsr bank115
 beq.s .rinse
 cmpi.w #1,boss5
 bne.s .end
 move.w mobs,d0
 beq.s .end
 lea vision,a0
 tst.b (a0,d0.w)
 beq.s .end
 lea terrain,a0
 cmpi.b #9,(a0,d0.w)
 bne.s .end
 move.w #475,d0
 bra.s .label
.rinse:
 move.w #473,d0
.label:
 lea panel+240,a1
 bra.w line7
.end:
 rts

tick19:
 tst.w poison19
 beq.s .fire
 move.w #595,pending201
 moveq #1,d0
 cmpi.w #6,campaign+24
 blo.s .old206
 move.w poison19,d0
 jsr venom202.l
.old206:
 move.w d0,loss206
 subq.w #1,poison19
 record205 0,d0
 sub.w d0,hp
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
 cmpi.w #595,pending201
 bne.s .single201
 move.w #605,pending201
 bra.s .burn201
.single201:
 move.w #596,pending201
.burn201:
 subq.w #1,burn19
 record205 1,#1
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
 tst.w english170
 beq.s .row175
 lea $74120.l,a0
.row175:
 lea inventory18+192,a1
 moveq #7,d1
.copy:
 move.l (a0)+,(a1)+
 dbra d1,.copy
 move.w poison19,d0
 cmpi.w #10,d0
 blo.s .digit
 move.w #$3031,inventory18+204
 sub.w #10,d0
.digit:
 add.w d0,inventory18+206
 move.w burn19,d0
 add.w d0,inventory18+222
.end:
 rts
row19: incbin "pieges.bin"

