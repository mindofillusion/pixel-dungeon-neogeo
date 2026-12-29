; M21. Le fantome attend a gauche de l'entree du deuxieme etage.
; 0 non rencontre, 1 mission, 2 rose, 3 arme, 4 armure.
quest21 equ campaign+127
validate21:
 moveq #0,d0
 move.b 127(a0),d0
 beq.s .ok
 cmpi.b #2,61(a0)
 blo.s .bad
 cmpi.b #4,d0
 bhi.s .bad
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
 move.b #1,terrain+824
 cmpi.b #3,quest21
 bhs.s .end
 move.b #3,terrain+824
 cmpi.b #1,quest21
 bne.s .end
 btst #0,seed+1
 beq.s .end
 move.b #30,terrain+528
.end:
 rts

talk21:
 clr.w S+118
 tst.b quest21
 bne.s .repeat
 move.b #1,quest21
 bsr ghost21
.repeat:
 btst #0,seed+1
 beq.s .rats
 cmpi.b #2,quest21
 beq.s .reward
 move.w #204,d0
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
 move.b #1,terrain+528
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
 move.b d0,quest21
 move.b #1,terrain+824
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

