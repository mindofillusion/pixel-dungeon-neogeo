 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Independent threshold experiment. No changes to the walking cartridge.
pitIn207 equ $108c00
pitId207 equ pitIn207+2
odds207 equ pitIn207+4
policy207 equ $108d00

 ; Door.Type ordinal for each Atlas role. Door.set keeps the higher priority.
doorKinds207:
 dc.b 0,2,2,2,2,1,1,6,6,2,2,6,2,2,6,6,2,5,6,6,6,0

access207:
 movea.l a0,a6
 move.w seed207,(a0)+
 move.b depth207+1,(a0)+
 move.b 9(a3),(a0)+
 clr.l (a0)+
 clr.w (a0)+
 move.w 4(a3),d6
 move.w #-1,pitId207
 moveq #0,d0
 move.w depth207,d0
 cmpi.w #6,d0
 bhs.s .deep
 moveq #12,d1
 sub.w d0,d1
 bra.s .rates
.deep:
 moveq #6,d1
.rates:
 move.w d1,odds207
 lea nodes207,a5
 lea doorKinds207(pc),a1
 movea.l a5,a2
 move.w 6(a3),d7
 subq.w #1,d7
.room:
 moveq #0,d0
 move.b type207(a2),d0
 move.b (a1,d0.w),d1
 move.b d1,valid207(a2)
 cmpi.b #7,d0
 bne.s .regular
 moveq #0,d0
 move.b number207(a2),d0
 move.w d0,pitId207
 bra.s .later
.regular:
 cmpi.b #6,d1
 bne.s .storage
 addq.b #1,8(a6)
.storage:
 cmpi.b #5,d1
 bne.s .later
 addq.b #1,9(a6)
.later:
 lea 16(a2),a2
 dbra d7,.room
 ; For each edge, join two standard rooms when their common span and
 ; combined widths or heights pass RegularLevel.joinRooms.
 lea policy207,a2
 movea.l a4,a1
 move.w 8(a3),d7
 subq.w #1,d7
.pair:
 moveq #0,d0
 moveq #0,d1
 move.b (a1)+,d0
 move.b (a1)+,d1
 lsl.w #4,d0
 lsl.w #4,d1
 move.b valid207(a5,d0.w),d2
 cmp.b valid207(a5,d1.w),d2
 bhs.s .max
 move.b valid207(a5,d1.w),d2
.max:
 cmpi.b #4,type207(a5,d0.w)
 bne.s .set
 cmpi.b #4,type207(a5,d1.w)
 bne.s .set
 bsr.w join207
.set:
 move.b d2,(a2)+
 dbra d7,.pair
 ; Each door is visited twice, in room order and connection insertion
 ; order. Count positive secret rolls separately from the final tile.
 moveq #0,d5
.outer:
 lea policy207,a2
 movea.l a4,a1
 movea.l a0,a5
 move.w 8(a3),d7
 subq.w #1,d7
.edge:
 cmp.b (a1),d5
 beq.s .paint
 cmp.b 1(a1),d5
 bne.s .next
.paint:
 move.b (a2),d0
 cmpi.b #12,d0
 beq.s .write
 cmpi.b #6,d0
 bne.s .fire
 moveq #9,d0
 bra.s .write
.fire:
 cmpi.b #5,d0
 bne.s .normal
 random207
 move.w d6,d1
 mulu.w #3,d1
 swap d1
 moveq #10,d0
 tst.w d1
 bne.s .write
 moveq #11,d0
 bra.s .write
.normal:
 cmpi.b #2,d0
 bne.s .other
 moveq #5,d0
 cmpi.w #1,depth207
 beq.s .write
 random207
 move.w d6,d1
 mulu.w odds207,d1
 swap d1
 tst.w d1
 bne.s .write
 addq.w #1,6(a6)
 moveq #6,d0
 bra.s .write
.other:
 tst.b d0
 beq.s .empty
 moveq #13,d0
 bra.s .write
.empty:
 moveq #1,d0
.write:
 move.b d0,(a5)
.next:
 addq.l #2,a1
 addq.l #1,a2
 addq.l #1,a5
 dbra d7,.edge
 addq.w #1,d5
 cmp.w 6(a3),d5
 blo.w .outer
 move.w d6,4(a6)
 movea.l a5,a0
 lea nodes207,a5
 moveq #0,d7
 move.b 8(a6),d7
 add.b 9(a6),d7
 beq.s .fall
 subq.w #1,d7
.drop:
 moveq #-1,d5
 bsr.w pick207
 bsr.w output207
 dbra d7,.drop
.fall:
 moveq #-2,d0
 tst.b pitIn207
 beq.s .landing
 move.w pitId207,d0
 bmi.s .respawn
 bsr.w randomCell207
 bra.s .landing
.respawn:
 moveq #99,d5
 bsr.w pick207
.landing:
 bsr.w output207
 move.w d6,d0
 bra.w output207

 ; randomDropCell uses standard rooms. The empty visibility and actor
 ; masks allow the respawn fallback to use at most ten groups of ten.
pick207:
 random207
 move.w d6,d0
 mulu.w 6(a3),d0
 swap d0
 move.w d0,d1
 lsl.w #4,d1
 cmpi.b #4,type207(a5,d1.w)
 beq.s randomCell207
 dbra d5,pick207
 moveq #-1,d0
 rts
randomCell207:
 lsl.w #2,d0
 lea 16(a3,d0.w),a1
 moveq #0,d0
 moveq #0,d1
 move.b (a1),d0
 move.b 1(a1),d1
 addq.w #1,d0
 addq.w #1,d1
 moveq #0,d2
 move.b 2(a1),d2
 sub.w d0,d2
 random207
 mulu.w d6,d2
 swap d2
 add.w d2,d0
 moveq #0,d2
 move.b 3(a1),d2
 sub.w d1,d2
 random207
 mulu.w d6,d2
 swap d2
 add.w d2,d1
 lsl.w #5,d1
 add.w d1,d0
 rts

output207:
 ror.w #8,d0
 move.b d0,(a0)+
 rol.w #8,d0
 move.b d0,(a0)+
 rts

 ; The adjacency pass already established intersection length >=3.
 ; It equals the larger perpendicular span only for identical intervals.
join207:
 movem.l a0-a1,-(sp)
 lsr.w #2,d0
 lsr.w #2,d1
 lea 16(a3,d0.w),a0
 lea 16(a3,d1.w),a1
 move.b (a0),d0
 cmp.b 2(a1),d0
 beq.s .vertical
 move.b (a1),d0
 cmp.b 2(a0),d0
 beq.s .vertical
 move.b (a0),d0
 cmp.b (a1),d0
 bne.s .height
 move.b 2(a0),d0
 cmp.b 2(a1),d0
 beq.s .return
.height:
 addq.l #1,a0
 addq.l #1,a1
 bra.s .width
.vertical:
 move.b 1(a0),d0
 cmp.b 1(a1),d0
 bne.s .width
 move.b 3(a0),d0
 cmp.b 3(a1),d0
 beq.s .return
.width:
 move.b 2(a0),d0
 sub.b (a0),d0
 add.b 2(a1),d0
 sub.b (a1),d0
 cmpi.b #9,d0
 bhi.s .return
 moveq #12,d2
.return:
 movem.l (sp)+,a0-a1
 rts
