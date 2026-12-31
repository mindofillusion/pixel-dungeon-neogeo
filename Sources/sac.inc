; M18. Sept lignes FIX dans le volet libre du sac. Calcul hors VBlank.
inventory18 equ $104900
bag18:
 cmpi.w #220,S+116
 bhs.w show205
 cmpi.w #200,S+116
 bhs.w .normal38
 cmpi.w #180,S+116
 bhs.w botany83
 cmpi.w #160,S+116
 bhs.w known76
 cmpi.w #140,S+116
 bhs.w status75
 cmpi.w #130,S+116
 bhs.w .normal38
 cmpi.w #80,S+116
 bhs.w armor67
 move.w S+116,d0
 cmpi.w #70,d0
 blo.s .prior65
 sub.w #60,d0
 bra.s .help65
.prior65:
 cmpi.w #60,S+116
 bhs.w gear59
 cmpi.w #50,S+116
 bhs.w journal58
 cmpi.w #40,S+116
 blo.s .normal38
 move.w S+116,d0
 sub.w #40,d0
.help65:
 mulu.w #224,d0
 lea help38.l,a0
 tst.w english170
 beq.s .help174
 lea $78000.l,a0
.help174:
 adda.w d0,a0
 lea inventory18,a1
 moveq #55,d0
.copy38:
 move.l (a0)+,(a1)+
 dbra d0,.copy38
 rts
.normal38:
 lea inventory18,a1
 lea labels18(pc),a0
 tst.w english170
 beq.s .bag175
 lea $74000.l,a0
.bag175:
 moveq #55,d0
.copy:
 move.l (a0)+,(a1)+
 dbra d0,.copy
 lea inventory18,a1
 jsr label131.l
 move.w weapon15,d0
 add.w d0,inventory18+12
 move.w armor15,d0
 add.w d0,inventory18+30
 lea campaign,a0
 bsr stock15
 lea inventory18+60,a0
 move.w #$0030,d1
 bsr decimal
 bsr state9
 lea inventory18+76,a0
 move.w #$2030,d1
 bsr decimal
 move.w d2,d0
 move.w #$2030,d1
 cmpi.w #26,d0
 blo.s .food
 move.w #$0030,d1
 cmpi.w #36,d0
 blo.s .food
 move.w #$3030,d1
.food:
 lea inventory18+92,a0
 bsr decimal
 moveq #3,d4
.stock:
 lea campaign,a0
 bsr effect16
 bsr stock16
 cmpi.w #10,d0
 blo.s .single
 moveq #-5,d0
.single:
 move.w d4,d1
 lsl.w #2,d1
 lea inventory18+112,a0
 add.w d0,(a0,d1.w)
 dbra d4,.stock
 lea inventory18+142,a0
 move.w mind16,d0
 move.w #$1030,d1
 bsr decimal
 lea inventory18+156,a0
 move.w pure16,d0
 move.w #$1030,d1
 bsr decimal
 lea inventory18+188,a0
 move.w str16,d0
 move.w #$2030,d1
 bsr decimal
 lea inventory18+172,a0
 moveq #0,d0
 move.b dew26,d0
 move.w #$2030,d1
 bsr decimal
 moveq #0,d0
 move.b sun26,d0
 add.w d0,inventory18+200
 move.b fire26,d0
 add.w d0,inventory18+212
 move.b roots81,d0
 add.w d0,inventory18+222
 move.w disarm17,d0
 lea labels18+224(pc),a0
 tst.w english170
 beq.s .effect175
 lea $740e0.l,a0
.effect175:
 tst.w d0
 bne.s .effect
 move.w charm17,d0
 beq.s .end
 lea 32(a0),a0
.effect:
 lea inventory18+192,a1
 moveq #7,d1
.line:
 move.l (a0)+,(a1)+
 dbra d1,.line
 add.w d0,inventory18+222
.end:
 bra.w show19
help38 equ $76000
labels18: incbin "sac.bin"

; L'increment 32 est deja selectionne par drawmap.
write18:
 lea inventory18,a0
 move.w #$72a7,d0
 moveq #6,d1
.row:
 move.w d0,(a5)
 rept 16
 move.w (a0)+,2(a5)
 endr
 addq.w #2,d0
 dbra d1,.row
 rts

