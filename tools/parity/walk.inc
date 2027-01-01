 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Independent walking cartridge. No card, credit handler or save writer.
 bra.w boot207
 bra.w frame207
viewer207 equ $100600
mode207 equ viewer207+4
keys207 equ viewer207+6
hold207 equ viewer207+8
target207 equ viewer207+10
digit207 equ viewer207+12
lang207 equ viewer207+14
hero207 equ viewer207+16
tick207 equ viewer207+18
face207 equ viewer207+20
cameraX207 equ viewer207+22
cameraY207 equ viewer207+24
reverse207 equ viewer207+26
title207 equ viewer207+28
region207 equ viewer207+30
refresh207 equ viewer207+32
stats207 equ viewer207+34
step207 equ viewer207+36
oldHero207 equ viewer207+38
oldX207 equ viewer207+40
oldY207 equ viewer207+42
baseX207 equ viewer207+44
baseY207 equ viewer207+46
cache207 equ $104000
tiles207 equ $104400
text207 equ $104900

boot207:
 movem.l d0-d7/a0-a6,-(sp)
 lea $20000.l,a0
 lea $400000.l,a1
 move.w #4095,d0
.colors:
 move.w (a0)+,(a1)+
 dbra d0,.colors
 move.b d0,$300001
 lea viewer207,a0
 moveq #15,d0
.zero:
 clr.l (a0)+
 dbra d0,.zero
 move.l #$41544c37,viewer207
 lea $3c0000.l,a5
 move.w #1,4(a5)
 move.w #$8001,(a5)
 moveq #23,d0
.zoom:
 move.w #$0fff,2(a5)
 dbra d0,.zoom
 clr.w $401ffe.l
 bsr.w clear207
 move.w #1,target207
 move.w #4,digit207
 st title207
 bsr.w new207
 movem.l (sp)+,d0-d7/a0-a6
 rts

frame207:
 movem.l d0-d7/a0-a6,-(sp)
 move.b d0,$300001
 addq.w #1,tick207
 tst.w step207
 beq.s .still
 subq.w #1,step207
.still:
 tst.w refresh207
 beq.s .read
 bsr.w show207
 clr.w refresh207
.read:
 moveq #0,d0
 move.b $300000,d0
 not.b d0
 move.w keys207,d1
 move.w d0,keys207
 not.w d1
 and.w d0,d1
 tst.w mode207
 beq.w .load
 tst.w d0
 bne.s .pressed
 clr.w hold207
 bra.w .animate
.pressed:
 tst.w d1
 beq.s .held
 move.w #17,hold207
 bra.s .edge
.held:
 tst.w hold207
 beq.w .animate
 subq.w #1,hold207
 bne.w .animate
 move.w #7,hold207
 move.w d0,d1
 andi.w #15,d1
 beq.w .animate
.edge:
 cmpi.w #1,mode207
 beq.w .title
 cmpi.w #3,mode207
 beq.w .map
 btst #7,d1
 bne.w .open
 btst #6,d1
 bne.w .next
 btst #5,d1
 bne.w .previous
 btst #4,d1
 beq.s .walk
 move.w hero207,d0
 cmp.w leave207,d0
 beq.w .next
 cmp.w entry207,d0
 beq.w .previous
 bra.w .open
.walk:
 move.w hero207,d0
 btst #0,d1
 beq.s .down
 subi.w #32,d0
 bra.s .test
.down:
 btst #1,d1
 beq.s .left
 addi.w #32,d0
 bra.s .test
.left:
 btst #2,d1
 beq.s .right
 move.w #1,face207
 subq.w #1,d0
 bra.s .test
.right:
 btst #3,d1
 beq.w .end
 clr.w face207
 addq.w #1,d0
.test:
 lea board207,a0
 cmpi.b #4,(a0,d0.w)
 beq.w .end
 ; Door.enter / leave. This viewer has no heaps that can hold doors open.
 move.w hero207,d1
 cmpi.b #6,(a0,d1.w)
 bne.s .enter
 move.b #5,(a0,d1.w)
.enter:
 moveq #32,d1
 cmpi.b #5,(a0,d0.w)
 bne.s .sound
 move.b #6,(a0,d0.w)
 moveq #34,d1
.sound:
 move.b d1,$320000
 move.w hero207,oldHero207
 move.w cameraX207,oldX207
 move.w cameraY207,oldY207
 move.w #8,step207
 move.w d0,hero207
 bsr.w view207
 move.w #2,refresh207
 bra.w .end

.open:
 move.w #3,mode207
 bra.w .refresh
.map:
 btst #7,d1
 bne.s .close
 btst #4,d1
 bne.w .menu
 btst #5,d1
 bne.s .previous
 btst #6,d1
 bne.s .next
 bra.w .end
.close:
 move.w #2,mode207
 bra.w .refresh
.next:
 cmpi.w #24,depth207
 bhs.w .menu
 clr.w reverse207
 bra.s .transition
.previous:
 cmpi.w #1,depth207
 bls.w .menu
 move.w #1,reverse207
 ; Return to state immediately before the requested previous floor.
 move.w depth207,d0
 bsr.s .back
 bsr.s .back
 move.w d0,depth207
 beq.s .transition
 lsl.w #4,d0
 lea cache207,a0
 lea (a0,d0.w),a0
 lea carry207,a1
 moveq #3,d0
.restore:
 move.l (a0)+,(a1)+
 dbra d0,.restore
.transition:
 move.b #42,$320000
 clr.w mode207
 clr.w hold207
 move.w #1,refresh207
 bra.w .end
.back:
 subq.w #1,d0
 beq.s .ret
 andi.l #65535,d0
 move.l d0,d1
 divu.w #5,d1
 swap d1
 tst.w d1
 bne.s .ret
 subq.w #1,d0
.ret:
 rts

.menu:
 move.w #1,mode207
 bra.w .refresh
.title:
 btst #4,d1
 beq.s .language
 bsr.w new207
 bra.w .end
.language:
 btst #7,d1
 beq.s .edit
 eori.w #1,lang207
 bra.w .refresh
.edit:
 btst #5,d1
 beq.s .leftdigit
 move.w #1,target207
 move.w #4,digit207
 bra.w .refresh
.leftdigit:
 btst #2,d1
 beq.s .rightdigit
 subq.w #1,digit207
 bpl.w .refresh
 move.w #4,digit207
 bra.w .refresh
.rightdigit:
 btst #3,d1
 beq.s .value
 addq.w #1,digit207
 cmpi.w #5,digit207
 blo.w .refresh
 clr.w digit207
 bra.w .refresh
.value:
 lea .scale(pc),a0
 move.w digit207,d0
 add.w d0,d0
 move.w (a0,d0.w),d0
 btst #0,d1
 bne.s .inc
 btst #1,d1
 beq.w .end
 neg.w d0
.inc:
 add.w d0,target207
 bra.w .refresh
.scale:
 dc.w 10000,1000,100,10,1
.load:
 bsr.w generate207
 tst.w d0
 beq.w .end
 ; Save only the 14 priority bytes and the two chasm flags in volatile RAM.
 move.w depth207,d0
 lsl.w #4,d0
 lea cache207,a0
 lea (a0,d0.w),a0
 lea carry207,a1
 moveq #3,d0
.save:
 move.l (a1)+,(a0)+
 dbra d0,.save
 move.w 10(a3),stats207
 bsr.w carve207
 bsr.w outlineMap207
 move.w entry207,hero207
 tst.w reverse207
 beq.s .arrived
 move.w leave207,hero207
.arrived:
 clr.w step207
 bsr.w view207
 move.w #2,mode207
 tst.w title207
 beq.s .refresh
 clr.w title207
 move.w #1,mode207
.refresh:
 move.w #1,refresh207
 bra.s .end
.animate:
 cmpi.w #2,mode207
 bne.s .end
 bsr.w pose207
.end:
 movem.l (sp)+,d0-d7/a0-a6
 rts

new207:
 move.w target207,seed207
 clr.w depth207
 clr.w attempt207
 clr.w reverse207
 clr.w mode207
 clr.w hold207
 move.w #1,refresh207
 rts

view207:
 move.w hero207,d0
 move.w d0,d1
 andi.w #31,d0
 lsr.w #5,d1
 subi.w #9,d0
 bpl.s .x
 clr.w d0
.x:
 cmpi.w #11,d0
 bls.s .y
 moveq #11,d0
.y:
 subq.w #5,d1
 bpl.s .bottom
 clr.w d1
.bottom:
 cmpi.w #19,d1
 bls.s .store
 moveq #19,d1
.store:
 move.w d0,cameraX207
 move.w d1,cameraY207
 tst.w step207
 beq.s .base
 cmp.w oldX207,d0
 bls.s .checkY
 move.w oldX207,d0
.checkY:
 cmp.w oldY207,d1
 bls.s .base
 move.w oldY207,d1
.base:
 move.w d0,baseX207
 move.w d1,baseY207
 lsl.w #5,d1
 add.w d0,d1
 moveq #0,d2
 move.w depth207,d2
 subq.w #1,d2
 cmpi.w #20,d2
 bne.s .divide
 moveq #19,d2
.divide:
 divu.w #5,d2
 move.w d2,region207
 mulu.w #20,d2
 lea board207,a0
 lea tiles207,a1
 moveq #20,d7
.col:
 move.w d1,d5
 moveq #12,d4
.row:
 moveq #0,d0
 move.b (a0,d5.w),d0
 cmpi.w #4,d0
 bne.s .visible
 lea outline207,a2
 tst.b (a2,d5.w)
 bne.s .visible
 moveq #0,d0
 bra.s .common
.visible:
 tst.w d2
 beq.s .sewers
 cmpi.w #7,d0
 bhs.s .common
 add.w d2,d0
 addi.w #124,d0
 move.w d0,d3
 subi.w #103,d0
 bra.s .put
.sewers:
 move.w d5,d3
 mulu.w #197,d3
 andi.w #224,d3
 bne.s .common
 cmpi.w #4,d0
 bne.s .floor
 btst #6,d5
 bne.s .common
 btst #1,d5
 bne.s .common
 moveq #18,d0
 bra.s .common
.floor:
 cmpi.w #1,d0
 bne.s .common
 moveq #16,d0
.common:
 move.w d0,d3
 addi.w #32,d3
 addi.w #9,d0
.put:
 lsl.w #8,d3
 move.w d0,(a1)+
 move.w d3,(a1)+
 addi.w #32,d5
 dbra d4,.row
 addq.w #1,d1
 dbra d7,.col
 move.w #1,refresh207
 rts

pose207:
 lea $3c0000.l,a5
 move.w #1,4(a5)
 move.w #1408,(a5)
 move.w step207,d7
 beq.s .idle
 moveq #7,d0
 sub.w d7,d0
 lsr.w #1,d0
 addq.w #3,d0
 bra.s .publish
.idle:
 move.w tick207,d0
 lsr.w #5,d0
 andi.w #1,d0
 addq.w #1,d0
.publish:
 move.w d0,2(a5)
 move.w face207,d0
 ori.w #$1000,d0
 move.w d0,2(a5)
 add.w d7,d7
 move.w cameraX207,d4
 sub.w oldX207,d4
 muls.w d7,d4
 move.w cameraY207,d5
 sub.w oldY207,d5
 muls.w d7,d5
 move.w baseX207,d0
 sub.w cameraX207,d0
 lsl.w #4,d0
 add.w d4,d0
 lsl.w #7,d0
 move.w #$8401,(a5)
 rept 21
 move.w d0,2(a5)
 addi.w #2048,d0
 endr
 move.w cameraY207,d0
 sub.w baseY207,d0
 lsl.w #4,d0
 addi.w #488,d0
 sub.w d5,d0
 lsl.w #7,d0
 ori.w #13,d0
 move.w #$8201,(a5)
 rept 21
 move.w d0,2(a5)
 endr
 move.w hero207,d1
 move.w d1,d0
 andi.w #31,d0
 move.w oldHero207,d2
 move.w d2,d3
 andi.w #31,d2
 sub.w d0,d2
 muls.w d7,d2
 sub.w cameraX207,d0
 lsl.w #4,d0
 add.w d2,d0
 add.w d4,d0
 lsl.w #7,d0
 move.w #$8416,(a5)
 move.w d0,2(a5)
 lsr.w #5,d1
 lsr.w #5,d3
 sub.w d1,d3
 muls.w d7,d3
 sub.w cameraY207,d1
 lsl.w #4,d1
 add.w d3,d1
 add.w d5,d1
 move.w #490,d0
 sub.w d1,d0
 lsl.w #7,d0
 ori.w #1,d0
 move.w #$8216,(a5)
 move.w d0,2(a5)
 rts

clear207:
 lea $3c0000.l,a5
 move.w #1,4(a5)
 move.w #$7000,(a5)
 move.w #1279,d0
.cl:
 move.w #0,2(a5)
 dbra d0,.cl
 rts

show207:
 lea $3c0000.l,a5
 move.w #1,4(a5)
 cmpi.w #2,mode207
 beq.s .field
 cmpi.w #1,mode207
 beq.s .field
 move.w #$8201,(a5)
 moveq #21,d0
.hide:
 move.w #0,2(a5)
 dbra d0,.hide
 bra.w .text
.field:
 lea tiles207,a0
 moveq #64,d1
 moveq #20,d0
.col:
 move.w d1,(a5)
 rept 26
 move.w (a0)+,2(a5)
 endr
 addi.w #64,d1
 dbra d0,.col
 bsr.w pose207
 cmpi.w #2,mode207
 beq.s .text
 move.w #$8216,(a5)
 move.w #0,2(a5)
.text:
 move.w mode207,d0
 move.w d0,d1
 add.w d0,d0
 add.w lang207,d0
 mulu.w #2240,d0
 lea panels207.l,a0
 adda.l d0,a0
 lea text207,a1
 move.w #559,d0
.copy:
 move.l (a0)+,(a1)+
 dbra d0,.copy
 cmpi.w #1,d1
 beq.s .title
 tst.w d1
 beq.w .send
 lea text207+80+48,a0
 moveq #0,d0
 move.w seed207,d0
 move.w #$2030,d1
 moveq #4,d2
 bsr.w decimal207
 lea text207+80+74,a0
 moveq #0,d0
 move.w depth207,d0
 move.w #$0030,d1
 moveq #1,d2
 bsr.w decimal207
 bsr.w names207
 cmpi.w #3,mode207
 bne.w .send
 bsr.w mini207
 bra.w .send
.title:
 lea text207+13*80+42,a0
 moveq #0,d0
 move.w target207,d0
 move.w #$0030,d1
 moveq #4,d2
 bsr.w decimal207
 lea text207+14*80+34,a0
 move.w digit207,d0
 add.w d0,d0
 move.w #$2004,(a0,d0.w)
.send:
 lea text207,a0
 move.w #32,4(a5)
 cmpi.w #2,refresh207
 bne.s .all
 lea 26*80(a0),a0
 move.w #$701b,d1
 moveq #0,d0
 bra.s .row
.all:
 move.w #$7001,d1
 moveq #27,d0
.row:
 move.w d1,(a5)
 rept 40
 move.w (a0)+,2(a5)
 endr
 addq.w #1,d1
 dbra d0,.row
 move.w #1,4(a5)
 rts

decimal207:
 divu.w #10,d0
 swap d0
 or.w d1,d0
 move.w d0,(a0)
 subq.l #2,a0
 clr.w d0
 swap d0
 dbra d2,decimal207
 rts

names207:
 lea words207.l,a0
 tst.w lang207
 beq.s .fr
 lea 864(a0),a0
.fr:
 lea text207+80+4,a1
 move.w region207,d0
 addi.w #22,d0
 moveq #4,d3
 bsr.s .print
 lea text207+26*80+4,a1
 lea owners207,a2
 move.w hero207,d2
 moveq #0,d0
 move.b (a2,d2.w),d0
 moveq #7,d3
 bsr.s .print
 cmpi.w #3,mode207
 bne.s .done
 lea text207+21*80+70,a0
 moveq #0,d0
 move.w stats207,d0
 moveq #1,d2
 move.w #$1030,d1
 bsr.s decimal207
.done:
 rts
.print:
 lsl.w #5,d0
 lea (a0,d0.w),a2
 move.w d3,d0
.loop:
 move.l (a2)+,(a1)+
 dbra d0,.loop
 rts

mini207:
 lea board207,a0
 lea text207+5*80+4,a1
 moveq #0,d6
 moveq #15,d7
.line:
 moveq #15,d5
.cell:
 move.w #$4080,d0
 moveq #0,d4
 move.w d6,d1
 bsr.w .bit
 addq.w #1,d1
 bsr.w .bit
 addi.w #31,d1
 bsr.w .bit
 addq.w #1,d1
 bsr.w .bit
 move.w hero207,d1
 andi.w #$ffde,d1
 cmp.w d6,d1
 bne.s .put
 move.w #$308f,d0
.put:
 move.w d0,(a1)+
 addq.w #2,d6
 dbra d5,.cell
 adda.w #48,a1
 addi.w #32,d6
 dbra d7,.line
 ; One blue dot per shop or special room. Preserve staircase and player markers.
 lea result+16,a0
 lea nodes207,a1
 move.w result+6,d7
 subq.w #1,d7
.special:
 move.b type207(a1),d0
 cmpi.b #3,d0
 beq.s .mark
 cmpi.b #7,d0
 blo.s .later
.mark:
 moveq #0,d0
 moveq #0,d1
 move.b (a0),d0
 add.b 2(a0),d0
 lsr.w #2,d0
 add.w d0,d0
 move.b 1(a0),d1
 add.b 3(a0),d1
 lsr.w #2,d1
 mulu.w #80,d1
 add.w d1,d0
 lea text207+5*80+4,a2
 cmpi.w #$4080,(a2,d0.w)
 blo.s .later
 move.w #$508f,(a2,d0.w)
.later:
 lea 16(a1),a1
 addq.l #4,a0
 dbra d7,.special
 rts
.bit:
 move.b (a0,d1.w),d2
 cmpi.b #4,d2
 beq.s .end
 bset d4,d0
 cmpi.b #7,d2
 bne.s .exit
 move.w #$208f,d0
.exit:
 cmpi.b #8,d2
 bne.s .end
 move.w #$008f,d0
.end:
 addq.w #1,d4
 rts

 ; Mask the solid interior of unused walls. Keep all eight neighbors of
 ; every walkable cell. The topology audit guarantees a closed outer rim.
outline207 equ $103800
outlineMap207:
 lea outline207,a0
 move.w #255,d0
.clear:
 clr.l (a0)+
 dbra d0,.clear
 lea board207,a0
 lea outline207,a1
 move.w #1023,d0
.cell:
 cmpi.b #4,(a0)+
 beq.s .next
 st -33(a1)
 st -32(a1)
 st -31(a1)
 st -1(a1)
 st 1(a1)
 st 31(a1)
 st 32(a1)
 st 33(a1)
.next:
 addq.l #1,a1
 dbra d0,.cell
 rts

panels207:
 incbin "panels207.bin"
words207:
 incbin "words207.bin"
