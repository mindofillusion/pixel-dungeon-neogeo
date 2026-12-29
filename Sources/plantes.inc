; M27. Une plante active par campagne. La graine est consommee a la plantation.
plant27 equ campaign+159
floor27 equ campaign+160
sap27 equ campaign+161
pos27 equ campaign+162
validate27:
 cmpi.b #2,161(a0)
 bhi.s .bad
 tst.b 159(a0)
 bne.s .active
 tst.b 160(a0)
 bne.s .bad
 tst.w 162(a0)
 rts
.active:
 cmpi.b #3,159(a0)
 bhi.s .bad
 moveq #0,d0
 move.b 160(a0),d0
 beq.s .bad
 cmp.b 61(a0),d0
 bhi.s .bad
 cmpi.w #25,d0
 bhs.s .bad
 cmpi.w #21,d0
 beq.s .bad
 divu.w #5,d0
 swap d0
 tst.w d0
 beq.s .bad
 move.w 162(a0),d0
 bra.w bounds3
.bad:
 moveq #1,d0
 rts

remove27:
 clr.b plant27
 clr.b floor27
 clr.w pos27
 rts
sow27:
 move.w #244,d0
 tst.b plant27
 bne.s .refuse
 move.w #243,d0
 tst.w boss5
 bne.s .refuse
 cmpi.w #21,depth
 beq.s .refuse
 cmpi.w #26,depth
 beq.s .refuse
 lea terrain,a0
 move.w player,d1
 cmpi.b #1,(a0,d1.w)
 bne.s .refuse
 move.w S+116,d2
 sub.w #24,d2
 bsr stock82
 move.w #242,d0
 tst.b (a0,d2.w)
 beq.s .refuse
 subq.b #1,(a0,d2.w)
 addq.b #1,d2
 move.b d2,plant27
 move.b depth+1,floor27
 move.w d1,pos27
 move.w #245,d0
 bra.s use27
.refuse:
 clr.w mode
 clr.w S+116
 clr.w S+118
 bra.w say21
pull27:
 clr.w S+118
 tst.b plant27
 beq.w update
 bsr remove27
 move.w #246,d0
use27:
 clr.w mode
 clr.w S+116
 bra.w spend21

step27:
 cmpi.w #8,d7
 beq.s .move
 tst.b sap27
 beq.w .end
 subq.b #1,sap27
 bra.s .heal
.move:
 clr.b sap27
 move.b depth+1,d0
 cmp.b floor27,d0
 bne.w .end
 move.w player,d0
 cmp.w pos27,d0
 bne.w .end
 move.b plant27,d0
 bsr remove27
 cmpi.b #3,d0
 beq.w shield82
 cmpi.b #1,d0
 bne.s .fire
 move.b #2,sap27
.heal:
 moveq #0,d0
 move.w maxhp11,d0
 divu.w #10,d0
 add.w d0,hp
 move.w maxhp11,d0
 cmp.w hp,d0
 bhi.s .show
 move.w d0,hp
 clr.b sap27
.show:
 move.w #247,d0
 bra.w notice4
.fire:
 move.w #3,burn19
 move.w #248,d0
 bra.w notice4
.end:
 rts

; Les monstres disposent des quatre cases paralleles de vie.
mob27:
 move.b depth+1,d0
 cmp.b floor27,d0
 bne.w .end
 move.w (a4),d0
 cmp.w pos27,d0
 bne.w .end
 move.b plant27,d0
 bsr remove27
 cmpi.b #2,d0
 beq.s .fire
 move.w #249,d0
 bra.w notice4
.fire:
 subq.w #8,8(a4)
 bhi.s .hit
 clr.w (a4)
 clr.w 8(a4)
 moveq #3,d0
 sub.w d7,d0
 bset d0,dead+1
 addq.w #2,money
 bsr soul22
.hit:
 move.w #250,d0
 bra.w notice4
.end:
 rts

overlay27:
 cmpi.w #27,S+116
 bhs.w .end
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #24,S+116
 blo.w .end
 move.w S+116,d0
 add.w #214,d0
 cmpi.w #240,d0
 bne.s .name82
 move.w #440,d0
.name82:
 lea panel+80,a1
 bsr line7
 move.w S+116,d2
 sub.w #24,d2
 bsr stock82
 moveq #0,d0
 move.b (a0,d2.w),d0
 lea panel+140,a0
 move.w #$2030,d1
 bsr decimal
 move.w #240,d0
 tst.b plant27
 beq.s .caption
 move.w #241,d0
.caption:
 lea panel+160,a1
 bsr line7
 move.w #251,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

