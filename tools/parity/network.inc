 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Diagnostic network phase. a3 points to the trace header, a4 to raw contacts.
 ; Children appear in split order. The contact list is already lexicographic.
nodes207 equ $107b00
arcs207 equ nodes207+1600
queue207 equ arcs207+1176
active207 equ queue207+256
nactive207 equ active207+200
goal207 equ nactive207+2
cost207 equ goal207+2
tries207 equ cost207+2
 ; Each node is addressed by index * 16. All offsets are bytes.
begin207 equ 0
size207 equ 2
dist207 equ 4
price207 equ 6
live207 equ 8
queued207 equ 9
degree207 equ 10
number207 equ 11
valid207 equ 12
type207 equ 13
shop207 equ 14

network207:
 lea nodes207,a5
 lea arcs207,a2
 move.w 4(a3),d6
 move.w #$ff00,14(a3)
 clr.w nactive207
 move.w #12,tries207
 ; Room attributes and exact contact counts for compact adjacency lists.
 lea 16(a3),a0
 movea.l a5,a1
 moveq #0,d0
.init:
 clr.l (a1)
 move.l #1,4(a1)
 clr.l 8(a1)
 clr.l 12(a1)
 move.b d0,number207(a1)
 move.b 2(a0),d1
 sub.b (a0),d1
 move.b 3(a0),d2
 sub.b 1(a0),d2
 cmp.b d2,d1
 bls.s .test
 move.b d2,d1
.test:
 cmpi.b #4,d1
 shs valid207(a1)
 cmpi.b #5,d1
 shs shop207(a1)
 addq.l #4,a0
 lea 16(a1),a1
 addq.w #1,d0
 cmp.w 6(a3),d0
 blo.s .init
 movea.l a4,a0
 move.w 8(a3),d3
 add.w d3,d3
 subq.w #1,d3
 moveq #0,d0
.count:
 move.b (a0)+,d0
 lsl.w #4,d0
 addq.w #2,size207(a5,d0.w)
 clr.w d0
 dbra d3,.count
 moveq #0,d0
 moveq #0,d1
.prefix:
 move.w d1,begin207(a5,d0.w)
 add.w size207(a5,d0.w),d1
 clr.w size207(a5,d0.w)
 addi.w #16,d0
 lea (a5,d0.w),a0
 cmpa.l a1,a0
 blo.s .prefix
 movea.l a4,a0
 move.w 8(a3),d3
 subq.w #1,d3
.pair:
 moveq #0,d0
 moveq #0,d1
 move.b (a0)+,d0
 move.b (a0)+,d1
 lsl.w #4,d0
 lsl.w #4,d1
 move.w begin207(a5,d0.w),d2
 add.w size207(a5,d0.w),d2
 move.w d1,(a2,d2.w)
 addq.w #2,size207(a5,d0.w)
 move.w begin207(a5,d1.w),d2
 add.w size207(a5,d1.w),d2
 move.w d0,(a2,d2.w)
 addq.w #2,size207(a5,d1.w)
 dbra d3,.pair
 clr.w 8(a3)
 movea.l a4,a6
 ; Java checks retry++ > 10 after computing the twelfth distance.
 ifd ATLAS207
 cmpi.w #21,depth207
 beq.w .lastpair
 endif
.entrance:
 random207
 move.w d6,d4
 mulu.w 6(a3),d4
 swap d4
 move.b d4,12(a3)
 lsl.w #4,d4
 tst.b valid207(a5,d4.w)
 beq.s .entrance
.exit:
 random207
 move.w d6,d5
 mulu.w 6(a3),d5
 swap d5
 move.b d5,13(a3)
 lsl.w #4,d5
 cmp.w d4,d5
 beq.s .exit
 tst.b valid207(a5,d5.w)
 beq.s .exit
 ifd ATLAS207
 bra.w .distance
 ; LastShopLevel limits the two inner loops too. The exit needs a
 ; 6x6 span and must be clear of the north border.
.lastpair:
 moveq #10,d7
.findin:
 random207
 move.w d6,d4
 mulu.w 6(a3),d4
 swap d4
 move.b d4,12(a3)
 lsl.w #4,d4
 tst.b valid207(a5,d4.w)
 bne.s .tryout
 dbra d7,.findin
 bra.w .done
.tryout:
 moveq #10,d7
.findout:
 random207
 move.w d6,d5
 mulu.w 6(a3),d5
 swap d5
 move.b d5,13(a3)
 lsl.w #4,d5
 cmp.w d4,d5
 beq.s .reject
 move.w d5,d0
 lsr.w #2,d0
 lea 16(a3,d0.w),a1
 tst.b 1(a1)
 beq.s .reject
 move.b 2(a1),d0
 sub.b (a1),d0
 cmpi.b #6,d0
 blo.s .reject
 move.b 3(a1),d0
 sub.b 1(a1),d0
 cmpi.b #6,d0
 bhs.s .distance
.reject:
 dbra d7,.findout
 bra.w .done
.distance:
 endif
 bsr.w distances207
 subq.w #1,tries207
 beq.w .done
 move.w dist207(a5,d4.w),d0
 move.w d0,cost207
 addq.w #1,d0
 mulu.w d0,d0
 cmp.w 6(a3),d0
 ifd ATLAS207
 bhi.s .selected
 cmpi.w #21,depth207
 beq.w .lastpair
 bra.w .entrance
.selected:
 else
 bls.s .entrance
 endif
 bsr.w activate207
 move.w d4,-(sp)
 moveq #1,d7
 bsr.w path207
 move.w (sp)+,d4
 bsr.w distances207
 moveq #0,d7
 bsr.w path207
 ifd ATLAS207
 cmpi.w #21,depth207
 beq.w .lastshop
 endif
 ; floor(n * (0.5 + s/327680)). Correct the only float32 boundary
 ; discrepancy for 8..100 rooms and all 65536 draws.
 random207
 move.w 6(a3),d1
 move.w d1,d0
 mulu.w d6,d0
 mulu.w #40960,d1
 lsl.l #2,d1
 add.l d1,d0
 swap d0
 andi.l #$ffff,d0
 divu.w #5,d0
 cmpi.w #80,6(a3)
 bne.s .target
 cmpi.w #53248,d6
 bne.s .target
 subq.w #1,d0
.target:
 move.w d0,goal207
 lea active207,a0
.grow:
 move.w nactive207,d0
 cmp.w goal207,d0
 bhs.s .store
 random207
 mulu.w d6,d0
 swap d0
 add.w d0,d0
 move.w (a0,d0.w),d4
 random207
 move.w size207(a5,d4.w),d1
 lsr.w #1,d1
 mulu.w d6,d1
 swap d1
 add.w d1,d1
 add.w begin207(a5,d4.w),d1
 move.w (a2,d1.w),d5
 tst.b live207(a5,d5.w)
 bne.s .grow
 bsr.w connect207
 bra.s .grow
.store:
 move.b #1,15(a3)
 movea.l a4,a0
 move.b 12(a3),d1
.next:
 cmpa.l a6,a0
 ifd ATLAS207
 bhs.w .done
 else
 bhs.s .done
 endif
 cmp.b (a0),d1
 bne.s .again
 moveq #0,d0
 move.b 1(a0),d0
 lsl.w #4,d0
 cmpi.b #1,degree207(a5,d0.w)
 bne.s .again
 tst.b shop207(a5,d0.w)
 beq.s .again
 move.b 1(a0),14(a3)
 move.b #2,15(a3)
 bra.s .done
.again:
 addq.l #2,a0
 bra.s .next
 ifd ATLAS207
 bra.s .done
.lastshop:
 moveq #0,d0
 moveq #0,d1
 moveq #0,d2
 moveq #0,d3
 lea 16(a3),a0
 movea.l a5,a1
.largest:
 tst.b degree207(a1)
 beq.s .later
 cmp.b 12(a3),d0
 beq.s .later
 cmp.b 13(a3),d0
 beq.s .later
 move.b #6,type207(a1)
 move.b 2(a0),d1
 sub.b (a0),d1
 move.b 3(a0),d2
 sub.b 1(a0),d2
 mulu.w d2,d1
 cmp.w d3,d1
 bls.s .later
 move.w d1,d3
 move.b d0,14(a3)
.later:
 lea 16(a1),a1
 addq.l #4,a0
 addq.w #1,d0
 cmp.w 6(a3),d0
 blo.s .largest
 cmpi.w #30,d3
 blo.s .done
 move.b #2,15(a3)
 endif
.done:
 move.w d6,4(a3)
 rts

 ; Reverse weighted shortest distances, relaxation with a 128-slot FIFO.
 ; Each vertex has at most one pending entry, even if a shorter route appears.
distances207:
 move.w 6(a3),d0
 subq.w #1,d0
 movea.l a5,a0
.reset:
 move.w #$7fff,dist207(a0)
 lea 16(a0),a0
 dbra d0,.reset
 lea queue207,a0
 move.w d5,(a0)
 clr.w dist207(a5,d5.w)
 st queued207(a5,d5.w)
 moveq #0,d0
 moveq #2,d1
.pop:
 move.w (a0,d0.w),d2
 addq.b #2,d0
 clr.b queued207(a5,d2.w)
 move.w dist207(a5,d2.w),d3
 add.w price207(a5,d2.w),d3
 move.w begin207(a5,d2.w),d7
 lea (a2,d7.w),a1
 move.w size207(a5,d2.w),d7
 lsr.w #1,d7
 subq.w #1,d7
.edge:
 move.w (a1)+,d2
 cmp.w dist207(a5,d2.w),d3
 bhs.s .next
 move.w d3,dist207(a5,d2.w)
 tst.b queued207(a5,d2.w)
 bne.s .next
 st queued207(a5,d2.w)
 move.w d2,(a0,d1.w)
 addq.b #2,d1
.next:
 dbra d7,.edge
 cmp.w d1,d0
 bne.s .pop
 rts

 ; Follow the first neighbor with the lowest distance, even on the
 ; weighted pass. Penalties do not enter this comparison a second time.
path207:
 move.w d5,-(sp)
.step:
 move.w dist207(a5,d4.w),d0
 move.w begin207(a5,d4.w),d1
 lea (a2,d1.w),a1
 move.w size207(a5,d4.w),d1
 lsr.w #1,d1
 subq.w #1,d1
.scan:
 move.w (a1)+,d2
 cmp.w dist207(a5,d2.w),d0
 bls.s .skip
 move.w dist207(a5,d2.w),d0
 move.w d2,d5
.skip:
 dbra d1,.scan
 tst.w d7
 beq.s .second
 move.w cost207,price207(a5,d5.w)
 ifd ATLAS207
 cmpi.w #21,depth207
 beq.s .advance
 endif
 bra.s .link
.second:
 ; Room.connect is idempotent and symmetric.
 move.b number207(a5,d4.w),d2
 move.b number207(a5,d5.w),d3
 movea.l a4,a1
.duplicate:
 cmpa.l a6,a1
 bhs.s .link
 cmp.b (a1),d2
 bne.s .reverse
 cmp.b 1(a1),d3
 beq.s .advance
.reverse:
 cmp.b (a1),d3
 bne.s .more
 cmp.b 1(a1),d2
 beq.s .advance
.more:
 addq.l #2,a1
 bra.s .duplicate
.link:
 bsr.s connect207
.advance:
 move.w d5,d4
 cmp.w (sp),d4
 bne.w .step
 move.w (sp)+,d5
 rts

connect207:
 move.b number207(a5,d4.w),(a6)+
 move.b number207(a5,d5.w),(a6)+
 addq.w #1,8(a3)
 addq.b #1,degree207(a5,d4.w)
 addq.b #1,degree207(a5,d5.w)
 tst.b live207(a5,d5.w)
 bne.s .done
 move.w d4,-(sp)
 move.w d5,d4
 bsr.s activate207
 move.w (sp)+,d4
.done:
 rts

activate207:
 st live207(a5,d4.w)
 move.w nactive207,d0
 add.w d0,d0
 lea active207,a0
 move.w d4,(a0,d0.w)
 addq.w #1,nactive207
 rts
