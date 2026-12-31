; M30. La derniere commande confirmee est propre a chaque partie.
last77 equ campaign+62
validate77:
 moveq #0,d0
 move.b 62(a0),d0
 beq.s .ok
 cmpi.w #130,d0
 beq.s .dew
 cmpi.w #28,d0
 bhs.s .rune
 sub.w #16,d0
 cmpi.w #3,d0
 bhi.s .bad
 tst.b 106(a0,d0.w)
 beq.s .bad
 bra.s .ok
.rune:
 sub.w #28,d0
 cmpi.w #1,d0
 bhi.s .bad
 lea 166(a0),a1
 tst.b (a1,d0.w)
 beq.s .bad
 bra.s .ok
.dew:
 moveq #22,d0
 lea 133(a0),a1
.plot:
 tst.b (a1,d0.w)
 bne.s .ok
 dbra d0,.plot
.bad:
 moveq #1,d0
 rts
.ok:
 moveq #0,d0
 rts
quick30 equ campaign+168
select30:
 move.w S+116,d0
 sub.w #30,d0
 move.b d0,quick30
 clr.w S+118
 lea actions30(pc),a0
 move.b (a0,d0.w),d0
 move.w d0,S+116
 move.w #1,dirty
 cmpi.w #7,d0
 bne.s .rest
 move.w d0,S+118
 bra.w dispatch8
.rest:
 cmpi.w #13,d0
 beq.w sleep14
 jmp update.l
actions30: dc.b 16,28,24,14,22,7,13,9

overlay30:
 cmpi.w #1,mode
 bne.w .end
 move.w S+116,d0
 cmpi.w #30,d0
 blo.w .end
 cmpi.w #220,d0
 blo.s .normal205
 move.w #608,d0
 lea panel+160,a1
 bsr line7
 move.w #609,d0
 lea panel+240,a1
 bra.w line7
.normal205:
 cmpi.w #180,d0
 blo.s .prior83
 move.w #444,d0
 lea panel+160,a1
 bsr line7
 move.w #445,d0
 lea panel+240,a1
 bra.w line7
.prior83:
 cmpi.w #160,d0
 blo.s .old76
 move.w #424,d0
 lea panel+160,a1
 bsr line7
 move.w #425,d0
 lea panel+240,a1
 bra.w line7
.old76:
 cmpi.w #140,d0
 blo.s .dew75
 move.w #422,d0
 lea panel+160,a1
 bsr line7
 move.w #423,d0
 lea panel+240,a1
 bra.w line7
.dew75:
 cmpi.w #130,d0
 bhs.w show74
 cmpi.w #80,d0
 blo.w .guide67
 cmpi.w #1,campaign+36
 bne.s .other69
 move.w #399,d0
 lea panel+160,a1
 bsr line7
 move.w #400,d0
 lea panel+240,a1
 bra.w line7
.other69:
 cmpi.w #2,campaign+36
 bne.s .warrior
 and.l #65535,d0
 sub.w #80,d0
 divu.w #10,d0
 add.w #403,d0
 lea panel+160,a1
 bsr line7
 move.w #408,d0
 lea panel+240,a1
 bra.w line7
.warrior:
 tst.w campaign+36
 bne.s .passive
 and.l #65535,d0
 sub.w #80,d0
 divu.w #10,d0
 add.w #390,d0
 lea panel+160,a1
 bsr line7
 move.w #395,d0
 lea panel+240,a1
 bra.w line7
.passive:
 move.w #411,d0
 lea panel+160,a1
 bsr line7
 move.w #412,d0
 lea panel+240,a1
 bra.w line7
.guide67:
 cmpi.w #78,d0
 blo.s .prior197
 add.w #513,d0
 bra.w .help65
.prior197:
 cmpi.w #76,d0
 blo.s .prior78
 add.w #357,d0
 bra.w .help65
.prior78:
 cmpi.w #74,d0
 blo.s .prior72
 add.w #340,d0
 bra.w .help65
.prior72:
 cmpi.w #70,d0
 blo.s .gear65
 add.w #314,d0
 bra.w .help65
.gear65:
 cmpi.w #60,d0
 blo.s .book59
 move.w #370,d0
 lea panel+160,a1
 bsr line7
 move.w #371,d0
 lea panel+240,a1
 bra.w line7
.book59:
 cmpi.w #50,d0
 blo.s .normal58
 move.w #368,d0
 lea panel+160,a1
 bsr line7
 move.w #369,d0
 lea panel+240,a1
 bra.w line7
.normal58:
 cmpi.w #40,d0
 blo.s .quick38
 add.w #268,d0
.help65:
 lea panel+160,a1
 bsr line7
 move.w #318,d0
 lea panel+240,a1
 bra.w line7
.quick38:
 add.w #242,d0
 lea panel+160,a1
 bsr line7
 move.w #280,d0
 moveq #0,d1
 move.b last77,d1
 beq.s .show77
 move.w #432,d0
 cmpi.w #130,d1
 beq.s .show77
 move.w #410,d0
 cmpi.w #28,d1
 blo.s .label77
 move.w #402,d0
.label77:
 add.w d1,d0
.show77:
 lea panel+240,a1
 bra.w line7
.end:
 rts

