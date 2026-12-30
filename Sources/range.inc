 ; M8. Nombre de munitions depensees. Une partie M5-M7 arrive avec zero.
spent8 equ campaign+80
reload8 equ campaign+82
aim8 equ $100440
power8 equ $100442
; Dans le sac A vise, stick fait defiler les adversaires visibles, B annule.
dispatch8:
 clr.w power8
 move.w S+118,d0
 cmpi.w #50,d0
 beq.w engrave140
 cmpi.w #49,d0
 beq.w equip130
 cmpi.w #46,d0
 bhs.w cast79
 cmpi.w #45,d0
 beq.w use74
 cmpi.w #44,d0
 beq.w skill68
 cmpi.w #43,d0
 beq.w use64
 cmpi.w #42,d0
 beq.w choose63
 cmpi.w #41,d0
 beq.w pick62
 cmpi.w #40,d0
 beq.w purify57
 cmpi.w #39,d0
 beq.w reward56
 cmpi.w #38,d0
 beq.w talk55
 cmpi.w #35,d0
 beq.w talk46
 cmpi.w #36,d0
 beq.w mine46
 cmpi.w #37,d0
 beq.w reward46
 cmpi.w #34,d0
 beq.w wear41
 cmpi.w #32,d0
 beq.w grab40
 cmpi.w #33,d0
 beq.w unlock40
 cmpi.w #29,d0
 beq.w talk35
 cmpi.w #30,d0
 beq.w pick35
 cmpi.w #31,d0
 beq.w reward35
 cmpi.w #26,d0
 bhs.w examine33
 cmpi.w #25,d0
 beq.w select30
 cmpi.w #24,d0
 beq.w use29
 cmpi.w #23,d0
 beq.w brew28
 cmpi.w #21,d0
 beq.w sow27
 cmpi.w #22,d0
 beq.w pull27
 cmpi.w #20,d0
 beq.w wake23
 cmpi.w #19,d0
 beq.w learn22
 cmpi.w #16,d0
 beq.w talk21
 cmpi.w #17,d0
 beq.w reward21
 cmpi.w #18,d0
 beq.w pick21
 cmpi.w #15,d0
 beq.w drink16
 cmpi.w #14,d0
 beq.w upgrade15
 cmpi.w #13,d0
 beq.w sleep14
 cmpi.w #12,d0
 beq.w buy10
 cmpi.w #11,d0
 beq.w eat9
 cmpi.w #7,d0
 blo.w update
 clr.w S+118
 move.w #1,dirty
 cmpi.w #10,d0
 beq.w shoot8
 moveq #2,d1
 cmpi.w #9,d0
 bne.s .forward
 moveq #-2,d1
.forward:
 cmpi.w #7,d0
 bne.s .again
 move.w #-2,aim8
.again:
 moveq #3,d2
.loop:
 add.w d1,aim8
 and.w #6,aim8
 bsr valid8
 beq.s .found
 dbra d2,.loop
 moveq #115,d0
 bra.s failed8
.found:
 bsr ammo8
 tst.w d0
 bne.s .ready
 moveq #116,d0
 tst.w job
 beq.s failed8
 cmpi.w #1,job
 bne.s failed8
 moveq #117,d0
 bra.s failed8
.ready:
 move.w #7,S+116
 bra.w update

failed8:
 clr.w S+116
 move.w #8,S+116
 bsr notice4
 bra.w update

; Visee liee aux rayons d'eclairage du terrain actif.
valid8:
 lea mobs,a0
 move.w aim8,d3
 move.w (a0,d3.w),d4
 beq.s .no
 lea vision,a0
 tst.b (a0,d4.w)
 beq.s .no
 move.w player,d5
 and.w #31,d5
 move.w d4,d6
 and.w #31,d6
 sub.w d5,d6
 bpl.s .x
 neg.w d6
.x:
 move.w player,d5
 lsr.w #5,d5
 lsr.w #5,d4
 sub.w d5,d4
 bpl.s .y
 neg.w d4
.y:
 cmp.w d4,d6
 bhs.s .max
 move.w d4,d6
.max:
 moveq #5,d4
 tst.w job
 beq.s .range
 moveq #7,d4
 cmpi.w #2,job
 bne.s .range
 moveq #5,d4
.range:
 cmp.w d4,d6
 bhi.s .no
 moveq #0,d4
 rts
.no:
 moveq #1,d4
 rts
ammo8:
 moveq #8,d0
 cmpi.w #3,job
 beq.s .end
 cmpi.w #1,job
 bne.s .count
 moveq #3,d0
.count:
 sub.w spent8,d0
.end:
 rts

shoot8:
 tst.w charm17
 beq.s .free
 move.w #193,d0
 bra.w failed8
.free:
 bsr valid8
 bne.w .cancel
 bsr ammo8
 tst.w d0
 beq.w .cancel
 clr.w mode
 clr.w S+116
 move.w #1,action
 addq.w #1,S+28
 cmpi.w #3,job
 beq.s .free118
 addq.w #1,spent8
 cmpi.w #1,job
 bne.s .free118
 tst.w reload8
 bne.s .free118
 move.w #13,reload8
.free118:
 bsr damage118
 bsr magic35
 move.w d0,power8
 move.w #10,S+42
 lea mobs,a0
 lea life,a1
 move.w (a0,d3.w),S+56
 move.w S+56,target32
 clr.w seed80
 move.w #18,flight32
 tst.w boss5
 beq.s .normal
 move.w #2,event4
 bra.w update
.normal:
 sub.w d0,(a1,d3.w)
 bhi.s .hit
 clr.w (a1,d3.w)
 clr.w (a0,d3.w)
 lsr.w #1,d3
 moveq #1,d0
 lsl.w d3,d0
 or.w d0,dead
 addq.w #2,money
 moveq #3,d0
 bra.s .event
.hit:
 moveq #118,d0
 bsr interrupt52
.event:
 bsr notice4
 bra.w update
.cancel:
 moveq #115,d0
 bra.w failed8

; d3 index en octets, d6 portée. Aucun coût, soin ou tirage.
damage118:
 moveq #5,d0
 cmpi.w #3,job
 beq.s .bow
 cmpi.w #1,job
 bne.s .dart
 moveq #9,d0
 bra.s .strike
.dart:
 cmpi.w #2,job
 bne.s .strike
 moveq #7,d0
 bra.s .strike
.bow:
 moveq #4,d0
 cmpi.w #1,d6
 bhi.s .bonus87
 moveq #2,d0
.bonus87:
 add.w str16,d0
.strike:
 cmpi.w #7,path22
 bne.s .power22
 addq.w #2,d0
.power22:
 move.w d3,d1
 lsr.w #1,d1
 add.w #12,d1
 move.w flags,d2
 btst d1,d2
 beq.s .ordinary50
 addq.w #2,d0
.ordinary50:
 cmpi.b #3,ring41
 blo.s .plain56
 addq.w #3,d0
.plain56:
 cmpi.b #3,craft35
 bne.s .water
 addq.w #2,d0
.water:
 bsr wet117
 bne.s .end
 addq.w #2,d0
.end:
 rts

recharge8:
 tst.w reload8
 beq.s .end
 subq.w #1,reload8
 bne.s .end
 subq.w #1,spent8
 beq.s .end
 move.w #12,reload8
.end:
 rts

map8:
 bsr markers45
 bsr markers16
 bsr target144
 cmpi.w #1,mode
 bne.s .end
 cmpi.w #11,S+116
 beq.s .mark33
 cmpi.w #7,S+116
 bne.s .end
.mark33:
 lea mobs,a0
 move.w aim8,d1
 move.w (a0,d1.w),d0
 move.w d0,d1
 and.w #30,d0
 and.w #$3c0,d1
 lsr.w #1,d1
 add.w d1,d0
 lea mapbuf,a0
 move.w #$0058,(a0,d0.w)
.end:
 rts

overlay8:
 cmpi.w #1,mode
 bne.w .end
 tst.w demo7
 bne.w .end
 move.w S+116,d0
 beq.s .bag
 cmpi.w #7,d0
 blo.w .end
 beq.s .bag
 move.w msg,d0
 lea panel+160,a1
 bsr line7
 moveq #121,d0
 bra.w .bottom
.bag:
 move.w job,d0
 add.w #111,d0
 lea panel+160,a1
 bsr line7
 cmpi.w #3,job
 beq.s .choice
 bsr ammo8
 lea panel+202,a0
 move.w #$2030,d1
 bsr decimal
.choice:
 moveq #119,d0
 tst.w S+116
 beq.w .bottom
 bsr valid8
 lea life,a0
 move.w (a0,d3.w),d0
 lea panel+230,a0
 move.w #$3030,d1
 bsr decimal
 move.w d6,d0
 lea panel+216,a0
 move.w #$1030,d1
 bsr decimal
 tst.w charm17
 bne.s .blocked118
 bsr damage118
 tst.w boss5
 beq.s .plain156
 tst.w aim8
 bne.s .plain156
 bsr armor156
.plain156:
 move.w d0,d5
 move.w #477,d0
 bsr wet117
 bne.s .show118
 move.w #478,d0
.show118:
 lea panel+240,a1
 bsr line7
 lea panel+254,a0
 move.w d5,d0
 move.w #$2030,d1
 bra.w decimal
.blocked118:
 move.w #495,d0
.bottom:
 lea panel+240,a1
 bra.w line7
.end:
 rts

 ; Même lecture de terrain à la prévisualisation et au tir.
wet117:
 cmpi.w #1,job
 bne.s .end
 lea mobs,a0
 move.w aim8,d1
 move.w (a0,d1.w),d1
 lea terrain,a0
 cmpi.b #9,(a0,d1.w)
.end:
 rts

check8:
 cmpi.w #3,36(a0)
 beq.s .empty
 cmpi.w #1,36(a0)
 beq.s .mage
 cmpi.w #8,80(a0)
 bhi.s .bad
 tst.w 82(a0)
 rts
.mage:
 cmpi.w #3,80(a0)
 bhi.s .bad
 tst.w 80(a0)
 beq.s .empty
 move.w 82(a0),d0
 subq.w #1,d0
 cmpi.w #11,d0
 bhi.s .bad
 moveq #0,d0
 rts
.empty:
 tst.l 80(a0)
 rts
.bad:
 moveq #1,d0
 rts
