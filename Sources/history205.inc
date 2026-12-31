; Six most recent HP losses, newest first. Presentation-only, session
; local. Reset on a new run, successful load or end of paid credit.
recent205 equ $107010
clear205:
 clr.l recent205
 clr.l recent205+4
 clr.l recent205+8
 clr.l recent205+12
 clr.l recent205+16
 clr.l recent205+20
 rts

loss205:
 tst.w hp
 ble.w .end
 tst.w d1
 ble.w .end
 cmp.w hp,d1
 bls.s .type
 move.w hp,d1
.type:
 cmpi.w #40,d0
 blo.w .store
 beq.s .boss
 cmpi.w #41,d0
 beq.s .second
 cmpi.w #42,d0
 beq.s .first
 ; Ordinary monster. d7 is reverse order, zero denotes slot four.
 moveq #26,d0
 tst.w d7
 bne.s .species
 tst.w mimic23
 bne.s .store
.species:
 move.w region5,d0
 bne.s .regional
 moveq #19,d0
 cmpi.w #2,depth
 bne.s .normal
 cmpi.b #5,quest21
 bne.s .normal
 cmpi.w #2,d7
 bne.s .normal
 moveq #27,d0
 bra.s .store
.normal:
 cmpi.w #3,depth
 blo.s .store
 addq.w #1,d0
 cmpi.w #4,depth
 blo.s .store
 addq.w #1,d0
 bra.s .store
.regional:
 add.w #21,d0
 bra.s .store
.boss:
 move.w boss5,d0
 add.w #13,d0
 bra.s .store
.first:
 moveq #9,d0
 bra.s .guard
.second:
 moveq #10,d0
 cmpi.w #598,pending201
 bne.s .guard
 moveq #11,d0
.guard:
 cmpi.w #5,boss5
 beq.s .store
 moveq #8,d0
.store:
 lea recent205+24,a0
 moveq #4,d2
.shift:
 move.l -8(a0),-(a0)
 dbra d2,.shift
 move.w depth,recent205
 move.b d0,recent205+2
 move.b d1,recent205+3
.end:
 rts

show205:
 lea inventory18,a0
 lea french205(pc),a1
 tst.w english170
 beq.s .title
 lea english205(pc),a1
.title:
 move.w #$2030,d1
 moveq #15,d3
.header:
 move.b (a1)+,d1
 move.w d1,(a0)+
 dbra d3,.header
 lea recent205,a2
 moveq #5,d4
.row:
 move.w (a2)+,d0
 beq.s .blank
 move.w #$1030,d1
 jsr decimal.l
 move.w #$0020,(a0)+
 moveq #0,d0
 move.b (a2)+,d0
 mulu.w #10,d0
 lea (a1,d0.w),a3
 moveq #9,d3
.name:
 moveq #0,d1
 move.b (a3)+,d1
 move.w d1,(a0)+
 dbra d3,.name
 move.w #$302d,(a0)+
 move.w #$3030,d1
 move.b (a2)+,d0
 jsr decimal.l
 bra.s .next
.blank:
 addq.l #2,a2
 moveq #15,d3
.space:
 move.w #$0020,(a0)+
 dbra d3,.space
.next:
 dbra d4,.row
 rts
french205:
 dc.b "ET DEGATS     PV"
 dc.b "POISON    " ; 0
 dc.b "BRULURE   " ; 1
 dc.b "ACIDE     " ; 2
 dc.b "FAMINE    " ; 3
 dc.b "FEU DALLE " ; 4
 dc.b "FOUDRE    " ; 5
 dc.b "SQUELETTE " ; 6
 dc.b "GAZ       " ; 7
 dc.b "GARDE     " ; 8
 dc.b "PUTREFIE  " ; 9
 dc.b "POING FEU " ; 10
 dc.b "TIR POING " ; 11
 dc.b "SCORPION  " ; 12
 dc.b "ARMURE    " ; 13
 dc.b "GOO       " ; 14
 dc.b "TENGU     " ; 15
 dc.b "DM 300    " ; 16
 dc.b "ROI NAIN  " ; 17
 dc.b "YOG       " ; 18
 dc.b "RAT       " ; 19
 dc.b "GNOLL     " ; 20
 dc.b "CRABE     " ; 21
 dc.b "SQUELETTE " ; 22
 dc.b "CH SOURIS " ; 23
 dc.b "MOINE     " ; 24
 dc.b "SUCCUBE   " ; 25
 dc.b "MIMIQUE   " ; 26
 dc.b "RAT FETIDE" ; 27
english205:
 dc.b "FL DAMAGE     HP"
 dc.b "POISON    " ; 0
 dc.b "BURNING   " ; 1
 dc.b "ACID      " ; 2
 dc.b "HUNGER    " ; 3
 dc.b "FIRE TRAP " ; 4
 dc.b "LIGHTNING " ; 5
 dc.b "BONE BLAST" ; 6
 dc.b "GAS       " ; 7
 dc.b "GUARD     " ; 8
 dc.b "ROT FIST  " ; 9
 dc.b "FIRE FIST " ; 10
 dc.b "FIST SHOT " ; 11
 dc.b "SCORPIO   " ; 12
 dc.b "ARMOR     " ; 13
 dc.b "GOO       " ; 14
 dc.b "TENGU     " ; 15
 dc.b "DM 300    " ; 16
 dc.b "KING      " ; 17
 dc.b "YOG       " ; 18
 dc.b "RAT       " ; 19
 dc.b "GNOLL     " ; 20
 dc.b "CRAB      " ; 21
 dc.b "SKELETON  " ; 22
 dc.b "BAT       " ; 23
 dc.b "MONK      " ; 24
 dc.b "SUCCUBUS  " ; 25
 dc.b "MIMIC     " ; 26
 dc.b "FETID RAT " ; 27
