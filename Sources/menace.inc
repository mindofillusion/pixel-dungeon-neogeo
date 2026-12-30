; M39. En preparation de la prochaine image, recolorer uniquement les
; cases de sol visibles. Aucun ajout a la boucle de publication VRAM.
tint39:
 tst.w pump
 beq.w .end
 move.w mobs,d0
 beq.w .end
 lea vision,a0
 tst.b (a0,d0.w)
 beq.w .end
 move.w d0,d1
 and.w #31,d1
 sub.w baseX,d1
 subq.w #2,d1
 lsr.w #5,d0
 sub.w baseY,d0
 subq.w #2,d0
 lea table39(pc),a1
 moveq #4,d6
.column:
 cmpi.w #21,d1
 bhs.s .next
 move.w d1,d2
 mulu.w #52,d2
 lea buffer,a0
 adda.w d2,a0
 moveq #4,d5
 move.w d0,d3
.row:
 cmpi.w #13,d3
 bhs.s .skip
 move.w d3,d2
 lsl.w #2,d2
 move.w (a0,d2.w),d4
 cmpi.w #128,d4
 bhs.s .skip
 move.b (a1,d4.w),d4
 beq.s .skip
 move.b 2(a0,d2.w),d7
 cmpi.b #64,d7
 blo.s .visible
 cmpi.b #96,d7
 blo.s .skip
.visible:
 cmpi.w #1,pump
 bne.s .paint
 addq.w #1,d4
.paint:
 move.w d4,(a0,d2.w)
.skip:
 addq.w #1,d3
 dbra d5,.row
.next:
 addq.w #1,d1
 dbra d6,.column
.end:
 rts
table39: incbin "tint.bin"

alert39:
 tst.w mode
 bne.s .end
 tst.w pump
 beq.s .end
 tst.w demo7
 bne.s .end
 cmpi.w #5100,idle7
 bhs.s .end
 tst.w failcard
 bne.s .end
 move.w mobs,d0
 beq.s .end
 lea vision,a0
 tst.b (a0,d0.w)
 beq.s .end
 move.w #321,d0
 cmpi.w #3,boss5
 bne.s .count146
 tst.b gas12
 beq.s .count146
 move.w #542,d0
.count146:
 sub.w pump,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

