 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Watabou StandardPainter: stripes and safe water bridges. Keep the
 ; already reserved actors and landmarks. Mark special ground before Patch.
deck207    equ $10ad80
bounds207  equ $10ae00
doorXY207  equ $10ae08
deltaX207  equ $10ae10
deltaY207  equ $10ae12
centerX207 equ $10ae14
roomDraw207 macro
 mulu.w #25173,d6
 add.w #13849,d6
 endm

roles207:
 movem.l d0-d7/a0-a6,-(sp)
 lea result,a3
 lea nodes207,a5
 lea 16(a3),a4
 moveq #0,d7
.room:
 cmpi.b #4,type207(a5)
 bne.w .next
 ; Independent selection per room. No changes to the Atlas random stream.
 move.w depth,d6
 mulu.w #40503,d6
 add.w seed,d6
 move.w d7,d0
 mulu.w #32749,d0
 add.w d0,d6
 roomDraw207
 cmpi.w #13108,d6
 bhs.w .next
 roomDraw207
 move.w d6,d5
 mulu.w #6,d5
 swap d5
 cmpi.w #2,d5
 beq.s .size
 cmpi.w #4,d5
 bne.w .next
 cmpi.b #2,degree207(a5)
 bne.w .next
.size:
 lea bounds207,a6
 moveq #0,d0
 moveq #0,d1
 moveq #3,d2
.bounds:
 move.b (a4,d0.w),d1
 move.w d1,(a6)+
 addq.w #1,d0
 dbra d2,.bounds
 move.w bounds207+4,d3
 sub.w bounds207,d3
 move.w bounds207+6,d4
 sub.w bounds207+2,d4
 cmpi.w #4,d5
 beq.s .bridge
 cmpi.w #4,d3
 bhs.s .stripe
 cmpi.w #4,d4
 blo.w .next
.stripe:
 ; Rows on square or tall rectangles. Columns only if wider.
 cmp.w d4,d3
 shi d5
 ext.w d5
 bra.s .paint
.bridge:
 cmpi.w #4,d3
 blo.w .next
 cmpi.w #4,d4
 blo.w .next
 cmpi.w #4,depth
 beq.s .paint
 roomDraw207
 cmpi.w #21846,d6
 blo.w .next
.paint:
 move.w bounds207+2,d0
 lsl.w #5,d0
 add.w bounds207,d0
 moveq #1,d1
.row:
 addi.w #32,d0
 moveq #1,d2
.cell:
 move.w d0,d7
 add.w d2,d7
 cmpi.b #4,(a1,d7.w)
 bne.s .advance
 cmpi.w #4,d5
 bne.s .band
 move.b #191,(a1,d7.w)
 bra.s .advance
.band:
 move.b #142,(a1,d7.w)
 tst.w d5
 beq.s .horizontal
 btst #0,d2
 bra.s .parity
.horizontal:
 btst #0,d1
.parity:
 bne.s .advance
 move.b #143,(a1,d7.w)
.advance:
 addq.w #1,d2
 cmp.w d3,d2
 blo.s .cell
 addq.w #1,d1
 cmp.w d4,d1
 blo.s .row
 ; Recover the room number after using d7 as an index.
 move.l a4,d7
 sub.l a3,d7
 sub.w #16,d7
 lsr.w #2,d7
 cmpi.w #4,d5
 bne.s .next
 bsr.w bridge207
.next:
 addq.l #4,a4
 lea 16(a5),a5
 addq.w #1,d7
 cmp.w 6(a3),d7
 blo.w .room
 movem.l (sp)+,d0-d7/a0-a6
 rts

bridge207:
 movem.l d0-d7/a0-a6,-(sp)
 move.w edges207,d0
 lea (a3,d0.w),a0
 lea doors207,a2
 lea doorXY207,a6
 move.w 8(a3),d0
 subq.w #1,d0
.link:
 cmp.b (a0),d7
 beq.s .match
 cmp.b 1(a0),d7
 bne.s .more
.match:
 moveq #0,d1
 move.b (a2),d1
 move.w d1,(a6)+
 move.b 1(a2),d1
 move.w d1,(a6)+
.more:
 addq.l #2,a0
 addq.l #2,a2
 dbra d0,.link
 ; Compute deltas before moving both endpoints one step into the room.
 lea doorXY207,a0
 move.w (a0),d0
 sub.w 4(a0),d0
 bpl.s .dx
 neg.w d0
.dx:
 move.w d0,deltaX207
 move.w 2(a0),d0
 sub.w 6(a0),d0
 bpl.s .dy
 neg.w d0
.dy:
 move.w d0,deltaY207
 moveq #0,d7
 moveq #0,d5
.in:
 move.w (a0,d7.w),d0
 cmp.w bounds207,d0
 bne.s .right
 addq.w #1,(a0,d7.w)
 bra.s .end
.right:
 cmp.w bounds207+4,d0
 bne.s .top
 subq.w #1,(a0,d7.w)
 bra.s .end
.top:
 tst.w d7
 bne.s .second
 moveq #1,d5
.second:
 move.w 2(a0,d7.w),d0
 cmp.w bounds207+2,d0
 bne.s .bottom
 addq.w #1,2(a0,d7.w)
 bra.s .end
.bottom:
 subq.w #1,2(a0,d7.w)
.end:
 addq.w #4,d7
 cmpi.w #8,d7
 blo.s .in
 move.w 2(a0),d1
 lsl.w #5,d1
 move.w 6(a0),d2
 lsl.w #5,d2
 move.w d1,d0
 add.w (a0),d0
 move.w d2,d7
 add.w 4(a0),d7
 cmp.w deltaX207,d3
 beq.s .center
 cmp.w deltaY207,d4
 beq.s .center
 ; Same-wall and perpendicular connections share the same elbow rule.
 tst.w d5
 beq.s .vertical
 add.w (a0),d2
 move.w d2,d1
 bra.s .elbow
.vertical:
 add.w 4(a0),d1
.elbow:
 bsr.w deckLine207
 move.w d7,d1
 bsr.w deckLine207
 bra.w .return
.center:
 ; Room.center draws both odd axes even when only one coordinate is used.
 move.w d3,d5
 lsr.w #1,d5
 bcc.s .cx
 roomDraw207
 tst.w d6
 bpl.s .cx
 addq.w #1,d5
.cx:
 add.w bounds207,d5
 move.w d5,centerX207
 move.w d4,d5
 lsr.w #1,d5
 bcc.s .cy
 roomDraw207
 tst.w d6
 bpl.s .cy
 addq.w #1,d5
.cy:
 add.w bounds207+2,d5
 lsl.w #5,d5
 cmp.w deltaX207,d3
 bne.s .north
 add.w centerX207,d1
 add.w centerX207,d2
 bra.s .segments
.north:
 move.w d5,d1
 add.w (a0),d1
 move.w d5,d2
 add.w 4(a0),d2
.segments:
 bsr.s deckLine207
 move.w d2,d1
 bsr.s deckLine207
 move.w d7,d1
 bsr.s deckLine207
.return:
 movem.l (sp)+,d0-d7/a0-a6
 rts

 ; Draw inclusive horizontal or vertical segment d0..d1. Only touch
 ; water in this standard room. Occupied cells already have dry ground.
deckLine207:
 move.w d1,d3
 sub.w d0,d3
 moveq #1,d4
 andi.w #31,d3
 bne.s .sign
 moveq #32,d4
.sign:
 cmp.w d0,d1
 bhs.s .loop
 neg.w d4
.loop:
 cmpi.b #191,(a1,d0.w)
 bne.s .skip
 move.b #142,(a1,d0.w)
.skip:
 cmp.w d1,d0
 beq.s .done
 add.w d4,d0
 bra.s .loop
.done:
 rts
