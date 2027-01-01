; M79. La mire est transitoire et la vegetation est enregistree par M27.
cursor79 equ $104482
step79 equ $104484
span79 equ $104486
blocked79 equ $104488
cast79:
 clr.w S+118
 move.w #1,dirty
 cmpi.w #47,d0
 beq.w move79
 cmpi.w #48,d0
 beq.w send79
 move.w #244,d0
 tst.b plant27
 bne.s .reject
 move.w #243,d0
 tst.w boss5
 bne.s .reject
 cmpi.w #21,depth
 beq.s .reject
 cmpi.w #26,depth
 beq.s .reject
 move.w S+116,d1
 sub.w #24,d1
 move.w d1,d2
 bsr stock82
 move.w #242,d0
 tst.b (a0,d1.w)
 beq.s .reject
 clr.w mode
 add.w #12,S+116
 clr.l cursor79
 clr.l span79
 bra.w update
.reject:
 clr.w mode
 clr.w S+116
 bra.w say21

move79:
 move.w S+22,d0
 and.w #15,d0
 moveq #0,d6
 moveq #0,d7
 btst #0,d0
 beq.s .down
 moveq #-32,d6
.down:
 btst #1,d0
 beq.s .left
 moveq #32,d6
.left:
 btst #2,d0
 beq.s .right
 moveq #-1,d7
.right:
 btst #3,d0
 beq.s .sum
 moveq #1,d7
.sum:
 move.w d6,d4
 add.w d7,d4
.aim:
 moveq #1,d5
 cmp.w step79,d4
 bne.s .new
 cmpi.w #3,span79
 bhs.s .new
 add.w span79,d5
.new:
 move.w d4,step79
 move.w d5,span79
 move.w player,d3
.loop:
 tst.w d6
 beq.s .step
 tst.w d7
 beq.s .step
 move.w d6,d2
 bsr edge80
 beq.s .step
 move.w d7,d2
 bsr edge80
 bne.s .stop
.step:
 move.w d4,d2
 bsr canwalk
 tst.w d0
 bne.s .stop
 lea vision,a0
 tst.b (a0,d2.w)
 beq.s .stop
 move.w d2,d3
 subq.w #1,d5
 bne.s .loop
 lea terrain,a0
 cmpi.b #1,(a0,d3.w)
 beq.s .land112
 cmpi.b #25,(a0,d3.w)
 bne.s .stop
.land112:
 move.w d3,cursor79
 clr.w blocked79
 bra.w update
.stop:
 clr.w cursor79
 move.w #1,blocked79
 bra.w update

edge80:
 add.w d3,d2
 lea terrain,a0
 move.b (a0,d2.w),d0
 cmpi.b #4,d0
 beq.s .wall
 cmpi.b #5,d0
 beq.s .wall
 cmpi.b #12,d0
 beq.s .wall
 moveq #0,d0
 rts
.wall:
 moveq #1,d0
 rts

seed80 equ $10448a
send79:
 tst.w cursor79
 beq.w update
 move.w S+116,d0
 sub.w #36,d0
 move.w d0,d2
 bsr stock82
 tst.b (a0,d0.w)
 beq.w update
 subq.b #1,(a0,d0.w)
 addq.b #1,d0
 move.b d0,plant27
 move.b depth+1,floor27
 move.w cursor79,pos27
 move.w cursor79,target32
 move.w d0,seed80
 move.w #18,flight32
 clr.w S+116
 move.w cursor79,d1
 lea terrain,a0
 move.w #439,d0
 cmpi.b #25,(a0,d1.w)
 bne.s .end112
 bsr clear112
 move.w #465,d0
.end112:
 bra.w spend21

; d1 = piège exposé. Le premier piège suit l'entrée, le second reste en 494.
clear112:
 lea terrain,a0
 move.b #1,(a0,d1.w)
 jsr record4.l
 plateB207 cmp,d1
 bne.s .first
 move.b #2,6(a0)
 rts
.first:
 move.b #2,5(a0)
 rts

hint79:
 tst.w mode
 bne.s .end
 move.w S+116,d0
 cmpi.w #36,d0
 blo.s .end
 add.w #399,d0
 cmpi.w #437,d0
 bne.s .aim82
 move.w #441,d0
.aim82:
 tst.w blocked79
 beq.s .label
 move.w #438,d0
.label:
 move.w cursor79,d1
 beq.s .show112
 lea terrain,a0
 cmpi.b #25,(a0,d1.w)
 bne.s .show112
 move.w #464,d0
.show112:
 lea panel+160,a1
 bsr line7
 lea panel+240,a1
 move.w #437,d0
 bra.w line7
.end:
 rts

