 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Geometry pass, after door assignment. All offsets are row-major.
board207 equ $103000
owners207 equ $103400
entry207 equ $108c00
leave207 equ entry207+2
post207 equ entry207+4
kind207 equ entry207+6
numberR207 equ entry207+8
left207 equ entry207+10
top207 equ entry207+12
right207 equ entry207+14
bottom207 equ entry207+16
width207 equ entry207+18
height207 equ entry207+20
cx207 equ entry207+22
cy207 equ entry207+24
axis207 equ entry207+26
low207 equ entry207+28
high207 equ entry207+30
edges207 equ entry207+32
perim207 equ entry207+34
joints207 equ $108c40
ring207 equ $108d00

carve207:
 lea result,a3
 move.w 4(a3),d6
 lea board207,a0
 lea owners207,a1
 move.w #255,d0
.clear:
 move.l #$04040404,(a0)+
 clr.l (a1)+
 dbra d0,.clear
 move.w 6(a3),d0
 lsl.w #2,d0
 addi.w #16,d0
 move.w d0,edges207
 clr.w numberR207
.room:
 move.w numberR207,d0
 lsl.w #4,d0
 lea nodes207,a0
 moveq #0,d1
 move.b type207(a0,d0.w),d1
 beq.w .next
 move.w d1,kind207
 lsr.w #2,d0
 lea 16(a3,d0.w),a1
 lea left207,a0
 moveq #3,d0
 moveq #0,d2
.bounds:
 move.b (a1)+,d2
 move.w d2,(a0)+
 dbra d0,.bounds
 move.w right207,d0
 sub.w left207,d0
 move.w d0,width207
 move.w bottom207,d1
 sub.w top207,d1
 move.w d1,height207
 move.w top207,d2
 addq.w #1,d2
 lsl.w #5,d2
 add.w left207,d2
 addq.w #1,d2
 move.w kind207,d5
 lea owners207,a0
 lea board207,a1
 subq.w #2,d1
.row:
 move.w d0,d4
 subq.w #2,d4
.cell:
 move.b d5,(a0,d2.w)
 cmpi.w #5,d5
 beq.s .open
 cmpi.w #6,d5
 beq.s .open
 move.b #1,(a1,d2.w)
.open:
 addq.w #1,d2
 dbra d4,.cell
 addi.w #33,d2
 sub.w d0,d2
 dbra d1,.row
 cmpi.w #5,d5
 beq.s .tunnel
 cmpi.w #6,d5
 beq.s .passage
 cmpi.w #2,d5
 bhi.s .next
 ; Room.random(1)
 random207
 subq.w #3,d0
 mulu.w d6,d0
 swap d0
 add.w left207,d0
 addq.w #2,d0
 random207
 move.w height207,d1
 subq.w #3,d1
 mulu.w d6,d1
 swap d1
 add.w top207,d1
 addq.w #2,d1
 lsl.w #5,d1
 add.w d1,d0
 cmpi.w #1,d5
 bne.s .exit
 move.w d0,entry207
 move.b #7,(a1,d0.w)
 bra.s .next
.exit:
 move.w d0,leave207
 move.b #8,(a1,d0.w)
 bra.s .next
.tunnel:
 bsr.w tunnel207
 bra.s .next
.passage:
 bsr.w passage207
.next:
 addq.w #1,numberR207
 move.w numberR207,d0
 cmp.w 6(a3),d0
 blo.w .room
 move.w d6,post207
 ; Carve open thresholds between two corridors and traversable doors elsewhere.
 move.w edges207,d0
 lea (a3,d0.w),a0
 lea doors207,a1
 lea nodes207,a2
 lea board207,a4
 move.w 8(a3),d7
 subq.w #1,d7
.edge:
 moveq #1,d3
 moveq #1,d2
.side:
 moveq #0,d0
 move.b (a0)+,d0
 lsl.w #4,d0
 move.b type207(a2,d0.w),d1
 subq.b #5,d1
 cmpi.b #1,d1
 bls.s .hall
 moveq #5,d3
.hall:
 dbra d2,.side
 moveq #0,d0
 moveq #0,d1
 move.b (a1)+,d0
 move.b (a1)+,d1
 lsl.w #5,d1
 add.w d1,d0
 move.b d3,(a4,d0.w)
 dbra d7,.edge
 rts

 ; Enumerate doors in insertion order. The clamped position just inside
 ; the room is shared by the two corridor painters.
each207:
 move.w edges207,d0
 lea (a3,d0.w),a4
 lea doors207,a5
 move.w 8(a3),d7
 subq.w #1,d7
.loop:
 move.b numberR207+1,d0
 cmp.b (a4),d0
 beq.s .match
 cmp.b 1(a4),d0
 bne.s .skip
.match:
 moveq #0,d0
 moveq #0,d1
 move.b (a5),d0
 move.b 1(a5),d1
 cmp.w left207,d0
 bne.s .right
 addq.w #1,d0
.right:
 cmp.w right207,d0
 bne.s .top
 subq.w #1,d0
.top:
 cmp.w top207,d1
 bne.s .bottom
 addq.w #1,d1
.bottom:
 cmp.w bottom207,d1
 bne.s .call
 subq.w #1,d1
.call:
 jsr (a6)
.skip:
 addq.l #2,a4
 addq.l #2,a5
 dbra d7,.loop
 rts

tunnel207:
 lea width207,a0
 lea left207,a1
 lea cx207,a2
 moveq #1,d2
.center:
 move.w (a0)+,d0
 lsr.w #1,d0
 bcc.s .even
 random207
 tst.w d6
 bpl.s .even
 addq.w #1,d0
.even:
 add.w (a1)+,d0
 move.w d0,(a2)+
 dbra d2,.center
 clr.w axis207
 move.w width207,d0
 cmp.w height207,d0
 bhi.s .horizontal
 blo.s .vertical
 random207
 tst.w d6
 bpl.s .horizontal
.vertical:
 st axis207
.horizontal:
 move.w #32,low207
 clr.w high207
 lea board207,a2
 lea .branch(pc),a6
 bsr.w each207
 move.w low207,d0
 moveq #1,d2
 move.w cy207,d1
 lsl.w #5,d1
 add.w d0,d1
 tst.w axis207
 beq.s .span
 moveq #32,d2
 move.w d0,d1
 lsl.w #5,d1
 add.w cx207,d1
.span:
 move.b #1,(a2,d1.w)
 add.w d2,d1
 addq.w #1,d0
 cmp.w high207,d0
 bls.s .span
 rts
.branch:
 move.w d1,d2
 lsl.w #5,d2
 add.w d0,d2
 moveq #32,d3
 move.w cy207,d4
 tst.w axis207
 beq.s .range
 exg d0,d1
 moveq #1,d3
 move.w cx207,d4
.range:
 cmp.w low207,d0
 bhs.s .max
 move.w d0,low207
.max:
 cmp.w high207,d0
 bls.s .carve
 move.w d0,high207
.carve:
 sub.w d1,d4
 bpl.s .walk
 neg.w d3
 neg.w d4
.walk:
 move.b #1,(a2,d2.w)
 add.w d3,d2
 dbra d4,.walk
 rts

 ; PassagePainter perimeter, clockwise from the inner top-left corner.
 ; Use a presence mask in perimeter order. Duplicate joints do not change
 ; the largest gap. With only one distinct joint the original paints a loop.
passage207:
 lea ring207,a0
 move.w top207,d0
 addq.w #1,d0
 lsl.w #5,d0
 add.w left207,d0
 addq.w #1,d0
 move.w width207,d1
 subq.w #3,d1
 move.w height207,d2
 subq.w #3,d2
 move.w d1,d3
.top:
 move.w d0,(a0)+
 addq.w #1,d0
 dbra d3,.top
 move.w d2,d3
.right:
 move.w d0,(a0)+
 addi.w #32,d0
 dbra d3,.right
 move.w d1,d3
.bottom:
 move.w d0,(a0)+
 subq.w #1,d0
 dbra d3,.bottom
 move.w d2,d3
.left:
 move.w d0,(a0)+
 subi.w #32,d0
 dbra d3,.left
 move.w width207,d0
 add.w height207,d0
 subq.w #4,d0
 add.w d0,d0
 move.w d0,perim207
 lea joints207,a0
 subq.w #1,d0
.clear:
 clr.b (a0)+
 dbra d0,.clear
 lea joints207,a0
 lea ring207,a1
 lea .mark(pc),a6
 bsr.w each207
 moveq #0,d0
.first:
 tst.b (a0,d0.w)
 bne.s .found
 addq.w #1,d0
 bra.s .first
.found:
 move.w perim207,d1
.last:
 subq.w #1,d1
 tst.b (a0,d1.w)
 beq.s .last
 move.w d0,d2
 add.w perim207,d2
 sub.w d1,d2
 move.w d0,d3
 move.w d0,d4
.scan:
 addq.w #1,d3
 cmp.w perim207,d3
 bhs.s .paint
 tst.b (a0,d3.w)
 beq.s .scan
 move.w d3,d5
 sub.w d4,d5
 cmp.w d2,d5
 bls.s .next
 move.w d5,d2
 move.w d3,d0
 move.w d4,d1
.next:
 move.w d3,d4
 bra.s .scan
.paint:
 lea board207,a2
.line:
 move.w d0,d3
 add.w d3,d3
 move.w (a1,d3.w),d4
 move.b #1,(a2,d4.w)
 addq.w #1,d0
 cmp.w perim207,d0
 blo.s .test
 moveq #0,d0
.test:
 cmp.w d1,d0
 bne.s .line
 add.w d0,d0
 move.w (a1,d0.w),d4
 move.b #1,(a2,d4.w)
 rts
.mark:
 lsl.w #5,d1
 add.w d1,d0
 moveq #0,d2
 moveq #0,d3
.search:
 cmp.w (a1,d2.w),d0
 beq.s .joint
 addq.w #2,d2
 addq.w #1,d3
 cmp.w perim207,d3
 blo.s .search
 illegal
.joint:
 st (a0,d3.w)
 rts

mapout207:
 move.w seed207,(a0)+
 move.w depth207,(a0)+
 move.w post207,(a0)+
 lea board207,a1
 move.w #255,d0
.copy:
 move.l (a1)+,(a0)+
 dbra d0,.copy
 rts
