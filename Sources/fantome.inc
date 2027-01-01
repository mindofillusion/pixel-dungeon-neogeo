; M21. Le fantome attend a gauche de l'entree du deuxieme etage.
; 0 non rencontre, 1 mission, 2 rose, 3 arme, 4 armure.
; 5 chasse au rat fetide, 6 et 7 recompense correspondante.
quest21 equ campaign+127
validate21:
 moveq #0,d0
 move.b 127(a0),d0
 beq.s .ok
 cmpi.b #2,61(a0)
 blo.s .bad
 cmpi.b #4,d0
 bhi.w ratcheck150
 cmpi.b #1,d0
 beq.s .ok
 btst #0,35(a0)
 bne.s .rose
 cmpi.b #2,d0
 beq.s .bad
 move.b 304(a0),d1
 and.b #15,d1
 cmpi.b #15,d1
 bne.s .bad
.rose:
 cmpi.b #2,d0
 beq.s .ok
 cmpi.b #3,d0
 bne.s .armor
 tst.w 102(a0)
 beq.s .bad
 bra.s .ok
.armor:
 tst.w 104(a0)
 beq.s .bad
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
ghost21:
 cmpi.w #2,depth
 bne.s .end
 put207 #1,npcB207,824
 cmpi.b #5,quest21
 beq.s .present
 cmpi.b #3,quest21
 bhs.s .end
.present:
 put207 #3,npcB207,824
 cmpi.b #1,quest21
 bne.s .end
 btst #0,seed+1
 beq.s .end
 put207 #30,rose207,528
.end:
 rts

talk21:
 clr.w S+118
 tst.b quest21
 bne.s .repeat
 move.b #1,quest21
 move.w seed,d0
 and.w #3,d0
 bne.s .ordinary
 tst.w mobs+2
 beq.s .ordinary
 move.b #5,quest21
 addq.w #7,life+2
.ordinary:
 bsr ghost21
.repeat:
 cmpi.b #5,quest21
 bne.s .classic
 btst #1,dead+1
 bne.s .reward
 move.w #545,d0
 bra.w say21
.classic:
 btst #0,seed+1
 beq.s .rats
 cmpi.b #2,quest21
 beq.s .reward
 move.w #204,d0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .hint207
 move.w #628,d0
.hint207:
 endif
 bra.w say21
.rats:
 cmpi.w #15,dead
 beq.s .reward
 move.w #205,d0
 bra.w say21
.reward:
 move.w #20,S+116
 bra.w update

pick21:
 move.b #2,quest21
 put207 #1,rose207,528
 move.w #207,d0
 bra.w spend21
reward21:
 move.w S+116,d0
 clr.w S+116
 clr.w S+118
 lea weapon15,a0
 cmpi.w #20,d0
 beq.s .test
 addq.l #2,a0
.test:
 cmpi.w #3,(a0)
 blo.s .grant
 move.w #167,d0
 bra.w say21
.grant:
 addq.w #1,(a0)
 sub.w #17,d0
 move.w d0,d1
 cmpi.b #5,quest21
 bne.s .store
 addq.w #3,d1
.store:
 move.b d1,quest21
 put207 #1,npcB207,824
 add.w #165,d0
spend21:
 clr.w S+118
 addq.w #1,S+28
 move.w #1,action
say21:
 move.w #1,dirty
 bsr notice4
 bra.w update

overlay21:
 cmpi.w #22,S+116
 bhs.s .end
 cmpi.w #20,S+116
 blo.s .end
 move.w S+116,d0
 add.w #188,d0
 lea panel+160,a1
 bsr line7
 move.w #210,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts


ratcheck150:
 cmpi.b #7,d0
 bhi.s .bad
 move.w 34(a0),d1
 and.w #3,d1
 bne.s .bad
 btst #1,304(a0)
 bne.s .killed
 cmpi.b #5,d0
 bne.s .bad
 tst.w 310(a0)
 beq.s .bad
 tst.b 317(a0)
 beq.s .bad
 cmpi.b #15,317(a0)
 bhi.s .bad
 bra.s .ok
.killed:
 tst.w 310(a0)
 bne.s .bad
 tst.b 317(a0)
 bne.s .bad
 cmpi.b #5,d0
 beq.s .ok
 cmpi.b #6,d0
 bne.s .mail
 tst.w 102(a0)
 beq.s .bad
 bra.s .ok
.mail:
 tst.w 104(a0)
 beq.s .bad
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

; M151. Une seule bouffée au franchissement de la moitié de vie.
; Un tir ne déclenche pas l'immobilisation du héros.
gas151:
 cmpi.w #7,event4
 bne.s .no
 cmpi.w #2,depth
 bne.s .no
 cmpi.b #5,quest21
 bne.s .no
 tst.w pure16
 bne.s .no
 move.w mobs+2,d0
 beq.s .no
 cmp.w S+56,d0
 bne.s .no
 cmpi.b #8,campaign+317
 blo.s .no
 cmpi.w #7,life+2
 bhi.s .no
 move.w #1,extra9
 moveq #1,d0
 rts
.no:
 moveq #0,d0
 rts
