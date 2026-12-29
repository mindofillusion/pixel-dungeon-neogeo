; M14. Le repos ne donne aucun soin direct. Un tour ordinaire par mise a jour.
rest14 equ $100452
neutral14 equ $100454
before14 equ $100456
restpad14:
 tst.w rest14
 beq.s .end
 move.w pad7,d0
 or.w start7,d0
 bne.s .input
 move.w #1,neutral14
 rts
.input:
 clr.w pad7
 tst.w neutral14
 bne.s .cancel
 and.w #$ff7f,d0
 beq.s .end
.cancel:
 clr.w rest14
 move.w #1,gate7
 move.w #157,d0
 bra.w notice4
.end:
 rts

sleep14:
 clr.w S+118
 clr.w S+116
 clr.w mode
 clr.w neutral14
 move.w #1,dirty
 move.w #1,rest14
 bra.s wait14

step14:
 tst.w rest14
 beq.w dispatch8
 tst.w mode
 beq.s wait14
 clr.w rest14
 bra.w dispatch8
wait14:
 move.w #158,d0
 move.w hp,d1
 cmp.w maxhp11,d1
 bhs.w .halt
 move.w #159,d0
 cmpi.w #36,level9
 bhs.w .halt
 move.w #160,d0
 tst.l poison19
 bne.w .halt
 tst.w acid
 bne.w .halt
 tst.w boss5
 beq.s .look
 tst.w mobs
 bne.w .halt
.look:
 lea mobs,a0
 lea vision,a1
 moveq #3,d2
.next:
 move.w (a0)+,d1
 beq.s .more
 tst.b (a1,d1.w)
 bne.w .halt
.more:
 dbra d2,.next
 move.w hp,before14
 addq.w #1,S+28
 move.w #1,dirty
 move.w #1,action
 move.w #156,d0
 bsr notice4
 bsr update
 tst.w mode
 bne.s .dead
 move.w #161,d0
 move.w hp,d1
 cmp.w before14,d1
 blo.s .stop
 move.w #158,d0
 cmp.w maxhp11,d1
 bhs.s .stop
 move.w #159,d0
 cmpi.w #36,level9
 bhs.s .stop
 rts
.dead:
 clr.w rest14
 rts
.halt:
 bsr .stop
 bra.w update
.stop:
 tst.w neutral14
 bne.s .clear
 move.w #1,gate7
.clear:
 clr.w rest14
 bra.w notice4

overlay14:
 tst.w rest14
 beq.s .end
 move.w #156,d0
 lea panel+160,a1
 bsr line7
 move.w #162,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts
