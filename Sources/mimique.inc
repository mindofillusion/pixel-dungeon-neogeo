; M23. Le quatrieme emplacement accueille un coffre vivant.
mimic23 equ $100458
flags23 equ campaign+132
; d4 = region, a0 = debut PD68, d0 = etage du mimique.
floor23:
 move.w 34(a0),d0
 lsr.w d4,d0
 and.w #1,d0
 addq.w #3,d0
 move.w d4,d1
 mulu.w #5,d1
 add.w d1,d0
 rts
validate23:
 cmpi.b #31,132(a0)
 bhi.s .bad
 moveq #4,d4
.loop:
 btst d4,132(a0)
 beq.s .next
 bsr floor23
 cmp.b 61(a0),d0
 bhi.s .bad
 subq.w #1,d0
 mulu.w #20,d0
 lea 280(a0),a1
 adda.w d0,a1
 btst #3,4(a1)
 bne.s .dead
 btst #1,1(a1)
 bne.s .bad
 tst.w 14(a1)
 beq.s .empty
 move.b 19(a1),d0
 beq.s .bad
 cmpi.b #20,d0
 bhi.s .bad
 bra.s .next
.dead:
 tst.w 14(a1)
 bne.s .bad
.empty:
 tst.b 19(a1)
 bne.s .bad
.next:
 dbra d4,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

init23:
 clr.w mimic23
 move.w region5,d4
 lea campaign,a0
 bsr floor23
 cmp.w depth,d0
 bne.s .end
 bsr record4
 btst #7,4(a0)
 bne.s .import
 bset d4,flags23
 clr.w mobs+6
 clr.w life+6
.import:
 btst d4,flags23
 beq.s .end
 move.w #1,mimic23
.end:
 rts

wake23:
 clr.w S+118
 move.w #224,d0
 tst.w mobs+6
 bne.w say21
 move.w player,d3
 lea dirs23(pc),a1
 moveq #3,d4
.try:
 move.w (a1)+,d2
 bsr canwalk
 beq.s .start
 dbra d4,.try
 move.w #225,d0
 bra.w say21
.start:
 move.w d2,mobs+6
 move.w region5,d0
 add.w d0,d0
 add.w #12,d0
 move.w d0,life+6
 move.w #223,d0
 bra.w spend21
dirs23:
 dc.w -32,32,1,-1

; Ecarter les pouvoirs locaux du costume et de la morsure.
hit23:
 tst.w d7
 bne.s .normal
 tst.w mimic23
 beq.s .normal
 addq.w #1,d0
 rts
.normal:
 bra.w bite17

