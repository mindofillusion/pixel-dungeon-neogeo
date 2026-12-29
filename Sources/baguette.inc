; M35. Mission de prison. Un octet, valable aussi avant la rencontre.
craft35 equ campaign+186
spawn35:
 cmpi.w #7,depth
 bne.s .end
 cmpi.b #3,craft35
 bhs.s .end
 move.b #33,terrain+164
 cmpi.b #2,craft35
 beq.s .end
 move.w seed,d0
 and.w #1,d0
 add.w #34,d0
 move.b d0,terrain+527
.end:
 rts

talk35:
 clr.w S+118
 cmpi.b #2,craft35
 beq.s .offer
 move.b #1,craft35
 move.w seed,d0
 and.w #1,d0
 add.w #299,d0
 bra.w say21
.offer:
 move.w #22,S+116
 move.w #1,dirty
 bra.w update

pick35:
 move.b #2,craft35
 move.b #1,terrain+527
 move.w #302,d0
 bra.w spend21

reward35:
 move.w S+116,d0
 clr.w S+116
 sub.w #19,d0
 move.b d0,craft35
 move.b #1,terrain+164
 add.w #303,d0
 bra.w spend21

magic35:
 cmpi.b #3,craft35
 bne.s .green
 addq.w #2,d0
 rts
.green:
 cmpi.b #4,craft35
 bne.s .end
 addq.w #2,hp
 move.w maxhp11,d1
 cmp.w hp,d1
 bhs.s .end
 move.w d1,hp
.end:
 rts

overlay35:
 tst.w mode
 bne.s .end
 move.w S+116,d0
 cmpi.w #22,d0
 blo.s .end
 cmpi.w #23,d0
 bhi.s .end
 add.w #281,d0
 lea panel+160,a1
 bsr line7
 move.w #305,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

