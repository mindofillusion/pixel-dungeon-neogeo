; M140. Deux bits par arme. 0 neutre, 1 KA, 2 YR. Pas de double emploi.
marks140 equ campaign+278
validate140:
 moveq #0,d0
 move.b 278(a0),d0
 cmpi.w #64,d0
 bhs.s .bad
 moveq #0,d1
.loop:
 move.w d0,d2
 and.w #3,d2
 beq.s .next
 cmpi.w #3,d2
 beq.s .bad
 tst.w d1
 beq.s .next
 move.w d1,d2
 subq.w #1,d2
 btst d2,281(a0)
 beq.s .bad
.next:
 lsr.w #2,d0
 addq.w #1,d1
 cmpi.w #3,d1
 blo.s .loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

; d4 = famille, d5 = stock, d2 = décalage. Le choix reste réversible.
check140:
 jsr choose29.l
 move.w d0,d5
 moveq #0,d2
 move.b hand130,d2
 add.w d2,d2
 moveq #0,d1
 move.b marks140,d1
 lsr.w d2,d1
 move.w #524,d0
 and.w #3,d1
 bne.s .end
 addq.w #1,d0
 tst.w d5
 beq.s .end
 move.w #523,d0
.end:
 rts

engrave140:
 clr.w S+118
 bsr check140
 cmpi.w #523,d0
 beq.s .go
 jmp update.l
.go:
 move.w d4,d1
 addq.w #1,d1
 lsl.w d2,d1
 or.b d1,marks140
 clr.w S+116
 clr.w mode
 move.w #526,d0
 add.w d4,d0
 jmp spend21.l

view140:
 bsr check140
 cmpi.w #524,d0
 bne.s .hint
 move.w #535,d0
 add.w d1,d0
.hint:
 lea panel+240,a1
 jsr line7.l
 move.w #521,d0
 add.w d4,d0
 lea panel+160,a1
 jsr line7.l
 moveq #0,d0
 move.b hand130,d0
 add.w #533,d0
 lea panel+80,a1
 jsr line7.l
 lea panel+140,a0
 move.w d5,d0
 move.w #$2030,d1
 jmp decimal.l

status141:
 cmpi.w #204,S+116
 bhs.s .end
 cmpi.w #500,d0
 bhi.s .end
 moveq #0,d1
 move.b marks140,d1
 add.w d2,d2
 lsr.w d2,d1
 and.w #3,d1
 beq.s .end
 sub.w #499,d0
 add.w d0,d0
 add.w #528,d0
 add.w d1,d0
.end:
 rts
