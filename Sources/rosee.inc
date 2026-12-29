; M74. Table pour 14 valeurs de PV max et 11 volumes, calculee hors ligne.
dew74:
 moveq #0,d0
 move.w maxhp11,d0
 move.w d0,d1
 sub.w hp,d1
 sub.w #30,d0
 divu.w #5,d0
 mulu.w #11,d0
 add.b dew26,d0
 lea table74(pc),a0
 move.b (a0,d0.w),d0
 cmpi.w #3,job
 bne.s .cap
 add.b dew26,d0
.cap:
 cmp.w d1,d0
 bls.s .end
 move.w d1,d0
.end:
 rts
table74: incbin "rosee.bin"
 even

show74:
 move.w #416,d0
 lea panel+160,a1
 bsr line7
 lea panel+184,a0
 moveq #0,d0
 move.b dew26,d0
 move.w #$2030,d1
 bsr decimal
 bsr dew74
 move.w d0,d2
 lea panel+220,a0
 move.w #$2030,d1
 bsr decimal
 move.w #419,d0
 tst.b dew26
 beq.s .show
 move.w #420,d0
 tst.w d2
 beq.s .show
 move.w #417,d0
 cmpi.b #10,dew26
 blo.s .show
 addq.w #1,d0
.show:
 lea panel+240,a1
 bra.w line7

use74:
 clr.w S+118
 clr.w S+116
 clr.w mode
 move.w #419,d0
 tst.b dew26
 beq.w say21
 bsr dew74
 tst.w d0
 bne.s .drink
 move.w #420,d0
 bra.w say21
.drink:
 add.w d0,hp
 clr.b dew26
 move.b #130,last77
 move.w #421,d0
 bra.w spend21

