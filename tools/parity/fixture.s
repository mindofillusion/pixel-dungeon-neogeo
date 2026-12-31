; Test cartridge only. Execute one case per frame. All observations via RAM.
 org $80000
serial equ $107000
result equ $107010
cells equ $107100
fixture202:
 movem.l d0-d7/a0-a6,-(sp)
 cmpi.l #$50443232,serial
 beq.s .next
 move.l #$50443232,serial
 clr.w serial+4
.next:
 move.w serial+4,d7
 cmpi.w #count,d7
 bhs.w .end
 lsl.w #3,d7
 lea inputs(pc),a4
 adda.w d7,a4
 lea result,a5
 move.w (a4)+,d3
 move.w (a4)+,d0
 move.w (a4)+,d1
 move.w (a4)+,d2
 add.w d3,d3
 move.w .table(pc,d3.w),d3
 jsr .table(pc,d3.w)
 addq.w #1,serial+4
.end:
 movem.l (sp)+,d0-d7/a0-a6
 rts
.table:
 dc.w .xp-.table,.trap-.table,.poison-.table,.clock-.table,.hit-.table,.ray-.table
 dc.w .dr-.table
.dr:
 bsr.w armor206
 move.w d0,(a5)
 rts
.xp:
 bsr.w xp202
 move.w d0,(a5)
 rts
.trap:
 ; Minimum input for the Random.Int branch of RegularLevel.nTraps.
 cmpi.w #1,d0
 shi d0
 and.w #1,d0
 move.w d0,(a5)
 rts
.poison:
 bsr.w duration202
 move.w d0,d4
 move.w d4,(a5)+
.tick:
 move.w d4,d0
 bsr.w venom202
 move.w d0,(a5)+
 subq.w #1,d4
 bne.s .tick
 rts
.clock:
 move.w d0,d1
 move.w #256,d0
 bsr.w cost202
 move.w d0,(a5)+
 move.w #768,d0
 bsr.w cost202
 add.w -2(a5),d0
 move.w d0,(a5)+
 sub.w #256,d0
 move.w #512,d1
 bsr.w postpone202
 move.w d0,(a5)
 rts
.hit:
 mulu.w #10,d0
 mulu.w #5,d1
 bsr.w hit202
 move.w d0,(a5)
 rts
.ray:
 move.w d2,d6
 lsl.w #5,d1
 add.w d0,d1
 add.w #528,d1
 move.w d1,d5
 lea cells,a0
 move.w #1023,d7
.fill:
 moveq #1,d4
 cmpi.w #32,d7
 blo.s .store
 cmpi.w #992,d7
 bhs.s .store
 move.w d7,d3
 and.w #31,d3
 beq.s .store
 cmpi.w #31,d3
 beq.s .store
 moveq #0,d4
.store:
 move.b d4,(a0,d7.w)
 dbra d7,.fill
 movem.w d5-d6,-(sp)
 lea 4(a5),a1
 move.w #528,d0
 moveq #2,d2
 bsr.w cast202
 movem.w (sp)+,d5-d6
 move.w 6(a5),d3
 move.b .flags(pc,d6.w),(a0,d3.w)
 move.w d5,d1
 moveq #2,d2
 cmpi.w #4,d6
 bne.s .cast
 moveq #3,d2
.cast:
 lea 4(a5),a1
 move.w #528,d0
 bsr.w cast202
 move.w d0,(a5)+
 move.w d1,(a5)
 rts
.flags: dc.b 0,1,2,4,0,0
 include "rules202.inc"
inputs: incbin "inputs.bin"
count equ (*-inputs)/8
