 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; One split per call. Rejected candidates do not touch priority or chasm carry.
 ; Work buffers are local to the atlas. No BIOS save or card calls.
seed207 equ $108800
depth207 equ seed207+2
pending207 equ seed207+4
attempt207 equ seed207+6
carry207 equ seed207+8
weak207 equ seed207+9
rotation207 equ seed207+10
choices207 equ seed207+24
length207 equ seed207+38
used207 equ seed207+40
limit207 equ seed207+42
neighbors207 equ seed207+44
doors207 equ $108900
pages207 equ $109000

 ifd LAB207
 include "walk.inc"
 else
atlas207:
 movem.l d0-d7/a0-a6,-(sp)
 lea serial,a5
 cmpi.l #$41543237,(a5)
 beq.s .next
 move.l #$41543237,(a5)
 clr.l 4(a5)
 move.w #START207,seed207
 clr.w depth207
 clr.w attempt207
.next:
 cmpi.l #TOTAL207,4(a5)
 bhs.s .return
 bsr.w generate207
 tst.w d0
 beq.s .return
 move.l serial+4,d0
 lea pages207,a0
 btst #0,d0
 beq.s .page
 lea $800(a0),a0
.page:
 ifd MAP207
 move.l a0,-(sp)
 bsr.w carve207
 movea.l (sp)+,a0
 bsr.w mapout207
 else
 ifd GATES207
 bsr.w access207
 else
 bsr.w emit207
 endif
 endif
 addq.l #1,serial+4
 cmpi.w #24,depth207
 blo.s .return
 clr.w depth207
 addq.w #1,seed207
.return:
 movem.l (sp)+,d0-d7/a0-a6
 rts
 endif

generate207:
 lea result,a3
 tst.w attempt207
 bne.w .again
 tst.w depth207
 bne.s .advance
 clr.w carry207
 move.w seed207,d6
 lea rotation207,a0
 moveq #0,d0
.fill:
 move.w d0,d1
 addq.w #8,d1
 move.b d1,(a0,d0.w)
 addq.w #1,d0
 cmpi.w #14,d0
 blo.s .fill
 moveq #14,d0
.shuffle:
 random207
 move.w d0,d1
 mulu.w d6,d1
 swap d1
 move.b (a0),d2
 move.b (a0,d1.w),(a0)
 move.b d2,(a0,d1.w)
 addq.l #1,a0
 subq.w #1,d0
 cmpi.w #1,d0
 bhi.s .shuffle
.advance:
 moveq #0,d0
 move.w depth207,d0
 addq.w #1,d0
 move.w d0,d1
 divu.w #5,d0
 swap d0
 tst.w d0
 bne.s .regular
 addq.w #1,d1
 clr.b carry207
.regular:
 move.w d1,depth207
 mulu.w #40503,d1
 add.w seed207,d1
 move.w d1,pending207
.again:
 ifd GATES207
 move.b carry207,pitIn207
 endif
 addq.w #1,attempt207
 move.w pending207,d6
 moveq #7,d0
 cmpi.w #22,depth207
 blo.s .make
 moveq #6,d0
.make:
 bsr.w make207
 lea nodes207,a5
 tst.b 15(a3)
 beq.s .reject
 move.w depth207,d0
 cmpi.w #6,d0
 beq.s .shop
 cmpi.w #11,d0
 beq.s .shop
 cmpi.w #16,d0
 beq.s .shop
 cmpi.w #21,d0
 beq.s .roles
 st 14(a3)
 bra.s .roles
.shop:
 cmpi.b #2,15(a3)
 beq.s .roles
.reject:
 move.w d6,pending207
 moveq #0,d0
 rts
.roles:
 moveq #0,d0
 move.b 12(a3),d0
 lsl.w #4,d0
 move.b #1,type207(a5,d0.w)
 move.b 13(a3),d0
 andi.w #255,d0
 lsl.w #4,d0
 move.b #2,type207(a5,d0.w)
 move.b 14(a3),d0
 cmpi.b #255,d0
 beq.s .types
 andi.w #255,d0
 lsl.w #4,d0
 move.b #3,type207(a5,d0.w)
.types:
 clr.b weak207
 cmpi.w #21,depth207
 beq.s .doors
 bsr.w assign207
.doors:
 bsr.w place207
 move.b weak207,carry207
 move.w d6,4(a3)
 move.w attempt207,10(a3)
 clr.w attempt207
 moveq #1,d0
 rts

 ; Local special list follows campaign order. A pre-boss floor cannot
 ; generate a chasm asking for a pit on the next floor.
assign207:
 move.w 6(a3),d0
 lsl.w #4,d0
 move.w d0,limit207
 moveq #0,d0
 move.w depth207,d0
 divu.w #5,d0
 swap d0
 move.w d0,d3
 lea rotation207,a0
 lea choices207,a1
 moveq #13,d1
 moveq #0,d2
.copy:
 move.b (a0)+,d0
 cmpi.w #4,d3
 bne.s .take
 cmpi.b #9,d0
 beq.s .skip
.take:
 move.b d0,(a1)+
 addq.w #1,d2
.skip:
 dbra d1,.copy
 move.w d2,length207
 clr.w used207
 moveq #0,d4
.room:
 tst.b type207(a5,d4.w)
 bne.w .next
 cmpi.b #1,degree207(a5,d4.w)
 bne.w .next
 tst.w length207
 beq.w .maybe
 tst.b valid207(a5,d4.w)
 beq.w .maybe
 random207
 move.w used207,d0
 mulu.w d0,d0
 addq.w #2,d0
 mulu.w d6,d0
 swap d0
 tst.w d0
 bne.w .maybe
 tst.b carry207
 beq.s .select
 clr.b carry207
 move.b #7,type207(a5,d4.w)
 ; PIT excludes eight types. Retain MAGIC_WELL, POOL, GARDEN,
 ; TRAPS, STORAGE and ALTAR (ordinal minus 8 in the bit mask).
 move.w #$2334,d3
 lea choices207,a0
 movea.l a0,a1
 move.w length207,d1
 subq.w #1,d1
 clr.w length207
.pit:
 move.b (a0)+,d0
 subq.b #8,d0
 btst d0,d3
 beq.s .removed
 addq.b #8,d0
 move.b d0,(a1)+
 addq.w #1,length207
.removed:
 dbra d1,.pit
 bra.w .picked
.select:
 lea choices207,a0
 move.w length207,d2
 moveq #0,d0
 move.w depth207,d0
 divu.w #5,d0
 swap d0
 cmpi.w #2,d0
 bne.s .random
 moveq #0,d0
.lab:
 cmpi.b #19,(a0,d0.w)
 beq.s .choose
 addq.w #1,d0
 cmp.w d2,d0
 blo.s .lab
.random:
 random207
 move.w d6,d0
 mulu.w d2,d0
 swap d0
 random207
 move.w d6,d1
 mulu.w d2,d1
 swap d1
 cmp.w d0,d1
 bhs.s .choose
 move.w d1,d0
.choose:
 move.b (a0,d0.w),d3
 move.b d3,type207(a5,d4.w)
 cmpi.b #9,d3
 bne.s .strip
 move.b #1,weak207
.strip:
 subq.w #1,d2
 move.w d2,length207
 bra.s .test
.shift:
 move.b 1(a0,d0.w),(a0,d0.w)
 addq.w #1,d0
.test:
 cmp.w d2,d0
 blo.s .shift
 lea rotation207,a0
.find:
 cmp.b (a0),d3
 beq.s .rotate
 addq.l #1,a0
 bra.s .find
.rotate:
 cmpa.l #rotation207+13,a0
 bhs.s .end
 move.b 1(a0),(a0)+
 bra.s .rotate
.end:
 move.b d3,(a0)
.picked:
 addq.w #1,used207
 bra.s .next
.maybe:
 random207
 tst.w d6
 bmi.s .next
 bsr.w extra207
.next:
 addi.w #16,d4
 cmp.w limit207,d4
 blo.w .room
 moveq #0,d4
 moveq #0,d7
 moveq #5,d3
 move.w depth207,d0
 cmpi.w #6,d0
 blo.s .ordinary
 cmpi.w #9,d0
 bls.s .passage
 cmpi.w #16,d0
 blo.s .ordinary
 cmpi.w #19,d0
 bhi.s .ordinary
.passage:
 moveq #6,d3
.ordinary:
 tst.b type207(a5,d4.w)
 bne.s .later
 moveq #0,d0
 move.b degree207(a5,d4.w),d0
 beq.s .later
 random207
 mulu.w d0,d0
 mulu.w d6,d0
 swap d0
 tst.w d0
 bne.s .tunnel
 move.b #4,type207(a5,d4.w)
 addq.w #1,d7
 bra.s .later
.tunnel:
 move.b d3,type207(a5,d4.w)
.later:
 addi.w #16,d4
 cmp.w limit207,d4
 blo.s .ordinary
.enough:
 cmpi.w #4,d7
 bhs.s .return
 random207
 move.w d6,d4
 mulu.w 6(a3),d4
 swap d4
 lsl.w #4,d4
 cmp.b type207(a5,d4.w),d3
 bne.s .enough
 move.b #4,type207(a5,d4.w)
 addq.w #1,d7
 bra.s .enough
.return:
 rts

 ; A dead end may join a neighboring inactive room. Exclude its
 ; only existing neighbor and special rooms, as in assignRoomType.
extra207:
 move.b number207(a5,d4.w),d0
 movea.l a4,a0
.seek:
 move.b (a0)+,d1
 move.b (a0)+,d2
 cmp.b d1,d0
 beq.s .got
 cmp.b d2,d0
 bne.s .seek
 move.b d1,d2
.got:
 moveq #0,d7
 move.w begin207(a5,d4.w),d1
 lea (a2,d1.w),a1
 lea neighbors207,a0
 move.w size207(a5,d4.w),d1
 lsr.w #1,d1
 subq.w #1,d1
.edge:
 move.w (a1)+,d5
 cmp.b number207(a5,d5.w),d2
 beq.s .skip
 cmpi.b #7,type207(a5,d5.w)
 bhs.s .skip
 move.w d5,(a0)+
 addq.w #1,d7
.skip:
 dbra d1,.edge
 cmpi.w #2,d7
 blo.s .return
 random207
 mulu.w d6,d7
 swap d7
 add.w d7,d7
 lea neighbors207,a0
 move.w (a0,d7.w),d5
 bsr.w connect207
.return:
 rts

 ; The first endpoint visited places a door, in connection insertion order.
 ; A zero word is safe as a sentinel (all doors are strictly inside the map).
place207:
 lea doors207,a0
 move.w 8(a3),d0
 subq.w #1,d0
.clear:
 clr.w (a0)+
 dbra d0,.clear
 moveq #0,d7
.room:
 lea doors207,a0
 movea.l a4,a1
.edge:
 tst.w (a0)
 bne.w .skip
 cmp.b (a1),d7
 beq.s .door
 cmp.b 1(a1),d7
 bne.w .skip
.door:
 moveq #0,d0
 move.b (a1),d0
 lsl.w #2,d0
 lea 16(a3,d0.w),a2
 moveq #0,d1
 move.b 1(a1),d1
 lsl.w #2,d1
 lea 16(a3,d1.w),a5
 moveq #0,d0
 moveq #0,d1
 moveq #0,d2
 moveq #0,d3
 move.b (a2),d0
 cmp.b (a5),d0
 bhs.s .left
 move.b (a5),d0
.left:
 move.b 1(a2),d1
 cmp.b 1(a5),d1
 bhs.s .top
 move.b 1(a5),d1
.top:
 move.b 2(a2),d2
 cmp.b 2(a5),d2
 bls.s .right
 move.b 2(a5),d2
.right:
 random207
 cmp.b d0,d2
 beq.s .vertical
 addq.w #1,d0
 sub.w d0,d2
 mulu.w d6,d2
 swap d2
 add.w d2,d0
 bra.s .put
.vertical:
 move.b 3(a2),d3
 cmp.b 3(a5),d3
 bls.s .bottom
 move.b 3(a5),d3
.bottom:
 addq.w #1,d1
 sub.w d1,d3
 mulu.w d6,d3
 swap d3
 add.w d3,d1
.put:
 move.b d0,(a0)
 move.b d1,1(a0)
.skip:
 addq.l #2,a0
 addq.l #2,a1
 cmpa.l a6,a1
 blo.w .edge
 addq.w #1,d7
 cmp.w 6(a3),d7
 blo.w .room
 lea nodes207,a5
 rts

 ifd MAP207
 include "map.inc"
 endif

 ifd GATES207
 include "gates.inc"
 endif

 ; Packed host trace. Room records are five bytes, so all following
 ; output uses byte accesses even when the room count is odd.
emit207:
 move.w seed207,(a0)+
 move.b depth207+1,(a0)+
 move.b 11(a3),(a0)+
 move.w 2(a3),(a0)+
 move.w 4(a3),(a0)+
 move.l 6(a3),(a0)+
 move.w 12(a3),(a0)+
 move.b 14(a3),(a0)+
 move.b weak207,(a0)+
 lea rotation207,a1
 moveq #6,d0
.priority:
 move.w (a1)+,(a0)+
 dbra d0,.priority
 lea 16(a3),a1
 lea nodes207,a2
 move.w 6(a3),d0
 subq.w #1,d0
.room:
 move.b (a1)+,(a0)+
 move.b (a1)+,(a0)+
 move.b (a1)+,(a0)+
 move.b (a1)+,(a0)+
 move.b type207(a2),(a0)+
 lea 16(a2),a2
 dbra d0,.room
 lea doors207,a2
 move.w 8(a3),d0
 subq.w #1,d0
.edge:
 move.b (a1)+,(a0)+
 move.b (a1)+,(a0)+
 move.b (a2)+,(a0)+
 move.b (a2)+,(a0)+
 dbra d0,.edge
 rts
