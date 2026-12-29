; M37. Calcul borne sans diviser si la fiche de classe est absente.
gauge37:
 move.w hp,d0
 ble.s .empty
 move.w maxhp11,d1
 beq.s .empty
 mulu.w #56,d0
 subq.l #1,d0
 divu.w d1,d0
 addq.w #1,d0
 bra.s .level
.empty:
 moveq #0,d0
.level:
 move.w #$2099,d1
 cmpi.w #28,d0
 bhi.s .start
 move.w #$0099,d1
 cmpi.w #14,d0
 bhi.s .start
 move.w #$3099,d1
.start:
 lea panel+82,a0
 moveq #6,d3
.loop:
 move.w d1,d2
 cmpi.w #8,d0
 blo.s .tail
 addq.w #8,d2
 subq.w #8,d0
 bra.s .put
.tail:
 add.w d0,d2
 moveq #0,d0
.put:
 move.w d2,(a0)+
 dbra d3,.loop
 move.w campaign+214,d0
 beq.s .end
 move.w #$2095,panel+98
 add.w #$2030,d0
 move.w d0,panel+100
.end:
 rts

