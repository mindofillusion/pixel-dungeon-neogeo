 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Diagnostic only. One deterministic partition per game step.
 ifd CAMPAIGN207
 ; Keep $107000..$1070ff for combat scheduling and damage history.
serial equ $107100
result equ $107110
 else
 org $80000
serial equ $107000
result equ $107010
 endif
todo equ $107b00
random207 macro
 mulu.w #25173,d6
 add.w #13849,d6
 ifd NET207
 addq.w #1,10(a3)
 endif
 endm
 ifd ATLAS207
 include "atlas.inc"
make207:
 else
partition:
 movem.l d0-d7/a0-a6,-(sp)
 lea serial,a5
 cmpi.l #$42535037,(a5)
 beq.s .next
 move.l #$42535037,(a5)
 clr.l 4(a5)
.next:
 move.l 4(a5),d6
 cmpi.l #131072,d6
 bhs.w .end
 lea result,a3
 ; A step can start in the frame that completed its predecessor.
 ; Alternate buffers so the host always reads the last completed one.
 btst #0,d6
 beq.s .buffer
 lea $500(a3),a3
.buffer:
 moveq #7,d0
 btst #16,d6
 beq.s .min
 moveq #6,d0
.min:
 endif
 move.w d0,(a3)
 move.w d6,2(a3)
 mulu.w d0,d0
 move.w d0,8(a3)
 clr.w 6(a3)
 ifd NET207
 clr.w 10(a3)
 lea 16(a3),a2
 else
 lea 10(a3),a2
 endif
 lea todo,a1
 move.l #$001f001f,(a1)
 clr.l -(a1)
.pop:
 movem.w (a1)+,d0-d3
 move.w d2,d4
 sub.w d0,d4
 move.w d3,d5
 sub.w d1,d5
 cmpi.w #9,d4
 bls.s .horizontal
 cmp.w (a3),d5
 blo.s .vertical
.horizontal:
 cmpi.w #9,d5
 bls.s .test
 cmp.w (a3),d4
 blo.s .across
.test:
 ; The supplied Java expression divides two integers. The controlled
 ; Math.random draw is strictly between 0 and 1, but always advances.
 random207
 cmp.w (a3),d4
 blo.w .emit
 cmp.w (a3),d5
 blo.w .emit
 cmpi.w #9,d4
 bhi.s .choice
 cmpi.w #9,d5
 bhi.s .choice
 move.w d4,d7
 mulu.w d5,d7
 cmp.w 8(a3),d7
 bls.w .emit
.choice:
 random207
 move.w d4,d7
 add.w d5,d7
 subq.w #4,d7
 mulu.w d6,d7
 swap d7
 addq.w #2,d7
 cmp.w d4,d7
 bhs.s .across
.vertical:
 subq.w #6,d4
 ifnd NET207
 beq.s .splitx
 endif
 random207
 mulu.w d6,d4
 swap d4
.splitx:
 add.w d0,d4
 addq.w #3,d4
 ; Push right, then left. MOVEM order follows register order in RAM.
 move.w d3,-(a1)
 move.w d2,-(a1)
 move.w d1,-(a1)
 move.w d4,-(a1)
 move.w d4,d2
 movem.w d0-d3,-(a1)
 bra.w .pop
.across:
 subq.w #6,d5
 ifnd NET207
 beq.s .splity
 endif
 random207
 mulu.w d6,d5
 swap d5
.splity:
 add.w d1,d5
 addq.w #3,d5
 move.w d3,-(a1)
 move.w d2,-(a1)
 move.w d5,-(a1)
 move.w d0,-(a1)
 move.w d5,d3
 movem.w d0-d3,-(a1)
 bra.w .pop
.emit:
 move.b d0,(a2)+
 move.b d1,(a2)+
 move.b d2,(a2)+
 move.b d3,(a2)+
 addq.w #1,6(a3)
 cmpa.l #todo+4,a1
 blo.w .pop
 move.w d6,4(a3)
 clr.w 8(a3)
 ; Earlier children are always left of or above later ones. Rooms share
 ; a usable edge when the intersection spans at least three units.
 ifd NET207
 lea 16(a3),a0
 movea.l a2,a4
 else
 lea 10(a3),a0
 endif
 moveq #0,d6
.outer:
 lea 4(a0),a1
 move.w d6,d7
.inner:
 addq.w #1,d7
 cmp.w 6(a3),d7
 bhs.s .advance
 move.b 2(a0),d0
 cmp.b (a1),d0
 bne.s .below
 move.b 1(a0),d0
 cmp.b 1(a1),d0
 bhs.s .top
 move.b 1(a1),d0
.top:
 addq.b #3,d0
 cmp.b 3(a0),d0
 bhi.s .skip
 cmp.b 3(a1),d0
 bhi.s .skip
 bra.s .link
.below:
 move.b 3(a0),d0
 cmp.b 1(a1),d0
 bne.s .skip
 move.b (a0),d0
 cmp.b (a1),d0
 bhs.s .left
 move.b (a1),d0
.left:
 addq.b #3,d0
 cmp.b 2(a0),d0
 bhi.s .skip
 cmp.b 2(a1),d0
 bhi.s .skip
.link:
 move.b d6,(a2)+
 move.b d7,(a2)+
 addq.w #1,8(a3)
.skip:
 addq.l #4,a1
 bra.s .inner
.advance:
 addq.l #4,a0
 addq.w #1,d6
 cmp.w 6(a3),d6
 blo.s .outer
 ifd NET207
 bsr.w network207
 lea serial,a5
 endif
 ifd ATLAS207
 rts
 else
 addq.l #1,4(a5)
.end:
 movem.l (sp)+,d0-d7/a0-a6
 rts
 endif
 ifd NET207
 include "network.inc"
 endif
