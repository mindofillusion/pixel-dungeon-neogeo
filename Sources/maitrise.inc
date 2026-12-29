; M22. Les deux voies de chaque classe suivent l'ordre de HeroSubClass.
path22 equ campaign+128
chain22 equ campaign+130
validate22:
 move.w 128(a0),d0
 beq.s .quiet
 cmpi.w #2,180(a0)
 blo.s .bad
 move.w d0,d1
 subq.w #1,d1
 lsr.w #1,d1
 cmp.w 36(a0),d1
 bne.s .bad
 cmpi.w #1,d0
 beq.s .duration
 cmpi.w #8,d0
 beq.s .duration
.quiet:
 tst.w 130(a0)
 rts
.duration:
 cmpi.w #3,130(a0)
 bhi.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

choice22:
 move.w job,d0
 add.w d0,d0
 add.w S+116,d0
 sub.w #21,d0
 rts
learn22:
 clr.w S+118
 move.w #211,d0
 cmpi.w #2,bonekey
 blo.s .refuse
 move.w #212,d0
 tst.w path22
 bne.s .refuse
 bsr choice22
 move.w d0,path22
 clr.w S+116
 add.w #212,d0
 clr.w mode
 bra.w spend21
.refuse:
 clr.w mode
 clr.w S+116
 bra.w say21

overlay22:
 cmpi.w #24,S+116
 bhs.w .end
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #22,S+116
 blo.s .known
 cmpi.w #2,bonekey
 bhs.s .available
 move.w #211,d0
 bra.s .locked
.available:
 move.w path22,d0
 bne.s .fixed
 bsr choice22
 add.w #212,d0
 lea panel+160,a1
 bsr line7
 move.w #221,d0
 bra.s .bottom
.fixed:
 add.w #212,d0
.locked:
 lea panel+160,a1
 bsr line7
 move.w #222,d0
.bottom:
 lea panel+240,a1
 bra.w line7
.known:
 tst.w S+116
 bne.s .end
 move.w path22,d0
 beq.s .end
 subq.w #1,d0
 mulu.w #24,d0
 lea names22(pc),a0
 adda.w d0,a0
 lea panel+136,a1
 moveq #5,d0
.copy:
 move.l (a0)+,(a1)+
 dbra d0,.copy
.end:
 rts
names22: incbin "voies.bin"

; d7 = type d'action. Le tir ne prolonge pas un enchainement.
tick22:
 cmpi.w #8,path22
 bne.s .contact
 tst.w chain22
 beq.s .grass
 subq.w #1,chain22
.grass:
 cmpi.w #8,d7
 bne.s .end
 move.w player,d0
 lea terrain,a0
 cmpi.b #2,(a0,d0.w)
 bne.s .end
 move.w #3,chain22
 rts
.contact:
 cmpi.w #7,d7
 beq.s .hit
 cmpi.w #2,d7
 bne.s .reset
 tst.w power8
 bne.s .reset
.hit:
 cmpi.w #3,path22
 bne.s .combo
 tst.w spent8
 beq.s .end
 subq.w #1,spent8
 bne.s .end
 clr.w reload8
 rts
.combo:
 cmpi.w #1,path22
 bne.s .end
 cmpi.w #3,chain22
 bhs.s .end
 addq.w #1,chain22
 rts
.reset:
 clr.w chain22
.end:
 rts

; Les adversaires ordinaires accordent leur ame une seule fois.
soul22:
 cmpi.w #4,path22
 bne.s .end
 addq.w #2,hp
 move.w maxhp11,d0
 cmp.w hp,d0
 bhs.s .food
 move.w d0,hp
.food:
 tst.w level9
 beq.s .end
 subq.w #1,level9
 bra.w sync9
.end:
 rts
avoid22:
 cmpi.w #9,d7
 beq.s .end
 cmpi.w #6,path22
 bne.s .attack
 cmpi.w #8,d7
 bne.s .attack
 cmpi.w #36,level9
 bhs.s .attack
 btst #0,S+29
 beq.s .end
.attack:
 bra.w monsters
.end:
 rts

boss22:
 cmpi.w #1,path22
 bne.s .rage
 add.w chain22,d0
 rts
.rage:
 cmpi.w #2,path22
 bne.s .wand
 move.w hp,d1
 mulu.w #3,d1
 cmp.w maxhp11,d1
 bhi.s .end
 addq.w #4,d0
 rts
.wand:
 cmpi.w #3,path22
 bne.s .end
 addq.w #3,d0
 sub.w spent8,d0
.end:
 rts

