 ; Diagnostic only. One fresh floor per invocation. The host reads only
 ; the last committed page. No BIOS save, card or game state injection.
matrix207:
 movem.l d0-d7/a0-a6,-(sp)
 lea $10aff0,a0
 cmpi.l #$4d583237,(a0)
 beq.s .next
 move.l #$4d583237,(a0)
 clr.l 4(a0)
 move.w #BASE207,seed
 clr.w depth
.next:
 move.w #1,request
 addq.w #1,depth
 cmpi.w #27,depth
 blo.s .floor
 move.w #1,depth
 addq.w #1,seed
.floor:
 cmpi.w #1,depth
 bne.s .load
 clr.l S+120
 move.w #3,request
 move.w #30,hp
 move.w #1,flasks
 clr.w money
.load:
 move.w #4,mode
 jsr generate.l
 jsr archive.l
 lea $10b000,a1
 move.l $10aff4,d0
 btst #0,d0
 beq.s .page
 lea $1000(a1),a1
.page:
 lea S,a0
 moveq #31,d0
 bsr.s .copy
 lea liveMap207,a0
 moveq #63,d0
 bsr.s .copy
 lea current207,a0
 moveq #63,d0
 bsr.s .copy
 lea terrain,a0
 move.w #255,d0
 bsr.s .copy
 lea holes207,a0
 move.w #255,d0
 bsr.s .copy
 lea pages207,a0
 moveq #31,d0
 bsr.s .copy
 lea fuel207,a0
 move.w #255,d0
 bsr.s .copy
 addq.l #1,$10aff4
 movem.l (sp)+,d0-d7/a0-a6
 rts
.copy:
 move.l (a0)+,(a1)+
 dbra d0,.copy
 rts
