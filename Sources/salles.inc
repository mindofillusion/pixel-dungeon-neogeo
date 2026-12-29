; M34. Laisser les deux axes libres. Ne jamais modifier les salles de
; depart, de sortie et du coffre central. Les anciennes cartes gardent
; leur geometrie, meme sur un etage qui n'a jamais ete visite.
layout34 equ campaign+169
decorate34:
 tst.b layout34
 beq.w .end
 tst.w boss5
 bne.w .end
 cmpi.w #21,depth
 beq.w .end
 cmpi.w #26,depth
 beq.w .end
 lea motifs34(pc),a0
 move.w region5,d0
 lsl.w #2,d0
 adda.w d0,a0
 move.w seed,d0
 move.w d0,d1
 lsr.w #8,d1
 eor.w d1,d0
 move.w depth,d1
 eor.w d1,d0
 lea rooms34(pc),a1
 lea terrain,a2
 moveq #5,d4
.room:
 move.w (a1)+,d1
 lea diag34(pc),a3
 moveq #3,d3
.corner:
 move.w (a3)+,d2
 add.w d1,d2
 and.w #3,d0
 cmpi.b #1,(a2,d2.w)
 bne.s .next
 move.b (a0,d0.w),(a2,d2.w)
.next:
 addq.w #1,d0
 dbra d3,.corner
 addq.w #1,d0
 dbra d4,.room
.end:
 rts
rooms34: dc.w 175,185,485,505,805,815
diag34: dc.w -33,-31,33,31
motifs34: dc.b 9,9,4,9,4,4,1,1,4,2,4,2,4,4,4,4,4,4,4,9


; M61. Une bande discontinue au nord et au sud des salles secondaires.
; Garder les axes praticables sans herbe ni eau supplementaires.
feeling61:
 cmpi.b #2,layout34
 blo.s .end
 tst.w boss5
 bne.s .end
 cmpi.w #21,depth
 beq.s .end
 cmpi.w #26,depth
 beq.s .end
 move.w seed,d0
 move.w d0,d1
 lsr.w #8,d1
 eor.w d1,d0
 move.w depth,d1
 eor.w d1,d0
 and.w #3,d0
 moveq #9,d1
 cmpi.w #1,d0
 beq.s .start
 cmpi.w #2,d0
 bne.s .end
 moveq #2,d1
.start:
 lea rooms34(pc),a0
 lea terrain,a2
 moveq #5,d4
.room:
 move.w (a0)+,d2
 lea edges61(pc),a1
 moveq #7,d5
.cell:
 move.w (a1)+,d3
 add.w d2,d3
 cmpi.b #1,(a2,d3.w)
 bne.s .next
 move.b d1,(a2,d3.w)
.next:
 dbra d5,.cell
 dbra d4,.room
.end:
 rts
edges61: dc.w -66,-65,-63,-62,62,63,65,66
