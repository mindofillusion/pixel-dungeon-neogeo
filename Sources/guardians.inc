; M12. Etat dans la reserve de la campagne.
jumps12 equ campaign+96
king12 equ campaign+97
yog12 equ campaign+98
gas12 equ campaign+99
center12 equ campaign+100

; Distance de Chebyshev entre d0 et le joueur.
dist12:
 move.w player,d1
between60:
 move.w d1,d2
 and.w #31,d1
 move.w d0,d3
 and.w #31,d3
 sub.w d3,d1
 bpl.s .x
 neg.w d1
.x:
 lsr.w #5,d0
 lsr.w #5,d2
 sub.w d2,d0
 bpl.s .y
 neg.w d0
.y:
 cmp.w d1,d0
 bhs.s .end
 move.w d1,d0
.end:
 rts

; Les renforts sont en cases 1 et 2 de la fiche du gardien.
; Aucun deplacement sur une case occupee ni sur les escaliers.
summon12:
 move.w mobs,d3
 lea around12(pc),a3
 lea mobs+2,a4
 lea life+2,a5
 moveq #1,d5
 moveq #7,d4
.next:
 move.w (a3)+,d2
 bsr canwalk
 bne.s .skip
 cmp.w player,d2
 beq.s .skip
 move.w d2,(a4)+
 move.w d6,(a5)+
 dbra d5,.skip
 rts
.skip:
 dbra d4,.next
 rts
around12: dc.w -1,1,-32,32,-33,-31,31,33

; Ennemis proches. Les poings sont fixes et le Roi reste mobile.
danger12:
 cmpi.w #3,boss5
 bne.s .support
 tst.b gas12
 beq.w .end
 subq.b #1,gas12
 tst.w pure16
 bne.w .end
 move.w center12,d0
 bsr dist12
 cmp.w #2,d0
 bhi.w .end
 record205 7,#3
 subq.w #3,hp
 move.w #8,hurt
 move.w #149,d0
 bra.w notice4
.support:
 cmpi.w #4,boss5
 blo.w .end
 bsr regrow157
 tst.w mobs+2
 beq.s .second
 move.w mobs+2,d0
 bsr dist12
 cmp.w #1,d0
 bhi.s .second
 jsr rot201.l
 record205 42,#2
 subq.w #2,hp
 move.w #8,hurt
 cmpi.w #5,boss5
 bne.s .second
 tst.w pure16
 bne.s .second
 move.w #3,acid
.second:
 tst.w mobs+4
 beq.w .end
 move.w mobs+4,d0
 bsr dist12
 cmp.w #1,d0
 bls.s .burn
 cmpi.w #5,boss5
 bne.s .end
 cmp.w #4,d0
 bhi.s .end
 btst #0,S+29
 bne.s .end
 lea vision,a0
 move.w mobs+4,d2
 tst.b (a0,d2.w)
 beq.s .end
.burn:
 jsr fist201.l
 record205 41,#2
 subq.w #2,hp
 move.w #8,hurt
 ; M158. Seul le contact avec le poing ardent peut enflammer.
 cmpi.w #5,boss5
 bne.s .end
 cmpi.w #1,d0
 bhi.s .end
 lea terrain,a0
 move.w player,d1
 cmpi.b #9,(a0,d1.w)
 beq.s .end
 tst.w burn19
 bne.s .end
 move.w #2,burn19
.end:
 rts

; Une invocation par combat, y compris si le joueur quitte l'arene.
phase12:
 cmpi.w #2,boss5
 beq.w tengu12
 cmpi.w #4,boss5
 beq.s .king
 cmpi.w #5,boss5
 bne.s .normal
 tst.b yog12
 bne.s .normal
 move.b #1,yog12
 moveq #14,d6
 bsr summon12
 move.w #151,d0
 bra.s event12
.king:
 tst.b king12
 beq.s .call154
 bsr guards154
 bra.s .normal
.call154:
 cmpi.w #60,life
 bhi.s .normal
 move.b #1,king12
 moveq #12,d6
 bsr summon12
 move.w #150,d0
 bra.s event12
.normal:
 moveq #0,d0
 rts
event12:
 clr.w pump
 clr.w beat
 bsr notice4
 moveq #1,d0
 rts

; Deux bonds au plus. Les zones de reception evitent les piliers.
tengu12:
 tst.b jumps12
 bne.s .second
 cmpi.w #58,life
 bhi.s .stay
 bra.s .go
.second:
 cmpi.b #1,jumps12
 bne.s .stay
 cmpi.w #28,life
 bhi.s .stay
.go:
 addq.b #1,jumps12
 move.w player,d0
 and.w #31,d0
 cmp.w #15,d0
 bhi.s .west
 move.w #500,mobs
 bra.s .jump
.west:
 move.w #490,mobs
.jump:
 move.w #146,d0
 bra.s event12
.stay:
 moveq #0,d0
 rts

; d0 puissance, S+56 contient la cible exacte du corps a corps ou de la visee.
strike12:
 move.w S+56,d1
 cmp.w mobs,d1
 beq.s .main
 lea mobs+2,a0
 lea life+2,a1
 cmp.w (a0),d1
 beq.s .ally
 addq.l #2,a0
 addq.l #2,a1
 cmp.w (a0),d1
 bne.s .main
.ally:
 sub.w d0,(a1)
 bhi.s .hit
 clr.w (a0)
 clr.w (a1)
 move.w #153,d0
 bra.s .return
.hit:
 move.w #152,d0
.return:
 bsr notice4
 moveq #1,d1
 rts
.main:
 bsr armor156
 moveq #0,d1
 rts
; M157. Le poing putréfié récupère sur l'eau si on interrompt les coups.
regrow157:
 cmpi.w #5,boss5
 bne.s .end
 move.w mobs+2,d0
 beq.s .end
 cmpi.w #2,d7
 bne.s .tile
 cmp.w S+56,d0
 beq.s .end
.tile:
 lea terrain,a0
 cmpi.b #9,(a0,d0.w)
 bne.s .end
 cmpi.w #14,life+2
 bhs.s .end
 addq.w #1,life+2
.end:
 rts

; M156. Même protection du corps en visée et à l'impact. Aucun effet de bord.
armor156:
 cmpi.w #4,boss5
 bne.s .fists
 tst.w pump
 bne.s .finish
 subq.w #2,d0
 bgt.s .finish
 moveq #1,d0
 rts
.fists:
 cmpi.w #5,boss5
 bne.s .finish
 tst.w mobs+2
 beq.s .right
 lsr.w #1,d0
.right:
 tst.w mobs+4
 beq.s .min
 lsr.w #1,d0
.min:
 tst.w d0
 bne.s .finish
 moveq #1,d0
.finish:
 rts

; Controles de lecture des etats propres aux cinq arenes.
validate12:
 cmpi.b #2,96(a0)
 bhi.s .bad
 cmpi.b #1,97(a0)
 bhi.s .bad
 cmpi.b #1,98(a0)
 bhi.s .bad
 cmpi.b #2,99(a0)
 bhi.s .bad
 tst.b 99(a0)
 beq.s .king
 move.w 100(a0),d0
 bsr bounds3
 bne.s .bad
.king:
 lea 660(a0),a1
 lea 97(a0),a2
 moveq #1,d2
.loop:
 tst.b (a2)+
 bne.s .armed
 tst.l 10(a1)
 bne.s .bad
.armed:
 tst.w 14(a1)
 bne.s .bad
 cmpi.b #14,17(a1)
 bhi.s .bad
 cmpi.b #14,18(a1)
 bhi.s .bad
 lea 100(a1),a1
 dbra d2,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

; M154. Les gardes frappent avant le déplacement. Une seule case
; tous les deux tours sur un axe qui réduit la distance de Manhattan.
guards154:
 btst #0,S+29
 bne.s .end
 lea mobs+2,a4
 moveq #1,d6
.loop:
 move.w (a4),d0
 beq.s .next
 lea vision,a0
 tst.b (a0,d0.w)
 beq.s .next
 bsr dist12
 cmpi.w #1,d0
 bls.s .next
 move.w (a4),d3
 move.w player,d0
 and.w #$ffe0,d0
 move.w d3,d1
 and.w #$ffe0,d1
 moveq #32,d2
 cmp.w d1,d0
 beq.s .across
 bhi.s .north
 neg.w d2
.north:
 jsr canwalk.l
 beq.s .walk
.across:
 move.w player,d0
 and.w #31,d0
 move.w d3,d1
 and.w #31,d1
 moveq #1,d2
 cmp.w d1,d0
 beq.s .next
 bhi.s .test
 neg.w d2
.test:
 jsr canwalk.l
 bne.s .next
.walk:
 move.w d2,(a4)
.next:
 addq.l #2,a4
 dbra d6,.loop
.end:
 rts
