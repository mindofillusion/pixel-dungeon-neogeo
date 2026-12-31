; M73. Fin du tampon ecran a $104444, debut du panneau a $104500.
last73 equ $104480
footer73:
 moveq #0,d0
 move.w S+116,d0
 move.w d0,last73
 beq.w .end
 cmpi.w #80,d0
 bhs.s .armor
 cmpi.w #70,d0
 bhs.w .guide
 cmpi.w #60,d0
 bhs.s .gear
 cmpi.w #50,d0
 bhs.s .missions
 cmpi.w #40,d0
 bhs.s .guide
 cmpi.w #30,d0
 bhs.s .quick
 lea lookup73(pc),a0
 move.b (a0,d0.w),d0
 bra.s .strip
.armor:
 cmpi.w #220,d0
 blo.s .engraving205
 moveq #21,d0
 bra.s .strip
.engraving205:
 cmpi.w #208,d0
 blo.s .below140
 moveq #8,d0
 bra.s .strip
.below140:
 cmpi.w #200,d0
 blo.s .normal130
 moveq #4,d0
 bra.s .strip
.normal130:
 cmpi.w #180,d0
 blo.s .carnet
 moveq #20,d0
 bra.s .strip
.carnet:
 cmpi.w #160,d0
 blo.s .effects
 moveq #19,d0
 bra.s .strip
.effects:
 cmpi.w #140,d0
 blo.s .dew
 moveq #18,d0
 bra.s .strip
.dew:
 cmpi.w #130,d0
 blo.s .normal
 moveq #17,d0
 bra.s .strip
.normal:
 moveq #13,d0
 btst #0,job+1
 beq.s .strip
 moveq #14,d0
 bra.s .strip
.gear:
 moveq #12,d0
 bra.s .strip
.missions:
 moveq #11,d0
 bra.s .strip
.guide:
 moveq #10,d0
 bra.s .strip
.quick:
 moveq #9,d0
.strip:
 mulu.w #144,d0
 lea $25110.l,a0
 tst.w english170
 beq.s .strip175
 lea $73110.l,a0
.strip175:
 adda.l d0,a0
 lea buffer+552,a1
 moveq #8,d1
.col:
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 lea 36(a1),a1
 dbra d1,.col
.end:
 rts
lookup73:
 dc.b 0,0,0,0,0,0,15,1,16,2
 dc.b 0,3,0,0,4,4,5,5,5,5
 dc.b 0,0,6,6,7,7,7,0,8,8

