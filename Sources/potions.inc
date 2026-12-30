; M16. Les quatre compteurs sont indexes par couleur, pas par effet.
used16 equ campaign+106
mind16 equ campaign+110
pure16 equ campaign+112
str16 equ campaign+114
; a0 = debut de l'image PD68. d4 = couleur 0..3. d2 = effet.
effect16:
 moveq #0,d0
 move.w 34(a0),d0
 move.w d0,d1
 lsr.w #8,d1
 eor.w d1,d0
 divu.w #24,d0
 swap d0
 lsl.w #2,d0
 add.w d4,d0
 lea permutations16(pc),a1
 moveq #0,d2
 move.b (a1,d0.w),d2
 rts
permutations16: incbin "flasks.bin"
; Pour une couleur, lire le premier coffre de chaque chapitre.
stock16:
 move.w d4,d0
 mulu.w #20,d0
 lea 281(a0),a1
 adda.w d0,a1
 moveq #4,d1
 moveq #0,d0
.count:
 btst #0,(a1)
 beq.s .next
 addq.w #1,d0
.next:
 lea 100(a1),a1
 dbra d1,.count
 bsr extra28
 lea 106(a0),a1
 moveq #0,d3
 move.b (a1,d4.w),d3
 sub.w d3,d0
 rts
validate16:
 cmpi.w #20,110(a0)
 bhi.s .bad
 cmpi.w #5,112(a0)
 bhi.s .bad
 moveq #3,d4
.loop:
 bsr effect16
 bsr stock16
 bmi.s .bad
 cmpi.w #1,d2
 bne.s .duration
 cmp.w 114(a0),d3
 bne.s .bad
.duration:
 tst.w d3
 bne.s .next
 cmpi.w #2,d2
 bne.s .gas
 tst.w 110(a0)
 bne.s .bad
.gas:
 cmpi.w #3,d2
 bne.s .next
 tst.w 112(a0)
 bne.s .bad
.next:
 dbra d4,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

choose16:
 move.w S+116,d4
 sub.w #16,d4
 lea campaign,a0
 bsr effect16
 bra.w stock16
drink16:
 clr.w S+118
 bsr choose16
 move.w #180,d1
 tst.w d0
 beq.w .empty
 addq.b #1,(a1,d4.w)
 move.b S+117,last77
 clr.w mode
 clr.w S+116
 addq.w #1,S+28
 move.w #1,action
 move.w #1,dirty
 move.w #181,d1
 add.w d2,d1
 tst.w d2
 bne.s .strength
 move.w maxhp11,hp
 clr.w poison19
 clr.w acid
 bra.s .done
.strength:
 cmpi.w #1,d2
 bne.s .mind
 addq.w #1,str16
 bra.s .done
.mind:
 cmpi.w #2,d2
 bne.s .purity
 move.w #21,mind16
 bra.s .done
.purity:
 move.w #6,pure16
 clr.w acid
 clr.b gas12
 clr.w center12
 bra.s .done
.empty:
 clr.w mode
 clr.w S+116
 move.w #1,dirty
.done:
 move.w d1,d0
 bsr notice4
 bra.w update

tick16:
 tst.w mind16
 beq.s .gas
 subq.w #1,mind16
.gas:
 tst.w pure16
 beq.s .end
 subq.w #1,pure16
 beq.s .end
 clr.w acid
.end:
 rts

; Les exclamations sur le plan ne revelent ni les sols ni les lignes de tir.
markers16:
 tst.w mind16
 beq.s .end
 lea mobs,a1
 lea mapbuf,a0
 moveq #3,d3
.scan:
 move.w (a1)+,d0
 beq.s .next
 move.w d0,d1
 and.w #30,d0
 and.w #$3c0,d1
 lsr.w #1,d1
 add.w d1,d0
 move.w #$3021,(a0,d0.w)
.next:
 dbra d3,.scan
.end:
 rts

; M147. Z si la couleur est identifiée, y compris par la recette.
; d4 couleur, d2 effet. Ne modifie ni les lectures ni les consommations.
known147:
 lea used16,a1
 tst.b (a1,d4.w)
 bne.s .yes
 tst.w d2
 bne.s .purity
 tst.b brews28
 bne.s .yes
 bra.s .no
.purity:
 cmpi.w #3,d2
 bne.s .warrior
 tst.b brews28+1
 bne.s .yes
 bra.s .no
.warrior:
 cmpi.w #1,d2
 bne.s .no
 tst.w job
 rts
.yes:
 moveq #0,d1
 rts
.no:
 moveq #1,d1
 rts

overlay16:
 cmpi.w #20,S+116
 bhs.w .end
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #16,S+116
 blo.w .summary
 bsr choose16
 move.w d0,d5
 move.w d4,d0
 add.w #172,d0
 lea panel+80,a1
 bsr line7
 lea panel+134,a0
 move.w d5,d0
 move.w #$2030,d1
 bsr decimal
 move.w #185,d0
 bsr known147
 bne.s .effect
 move.w d2,d0
 add.w #176,d0
.effect:
 cmpi.w #176,d0
 bne.s .standard145
 move.w #539,d0
 lea panel+160,a1
 bsr line7
 move.w maxhp11,d0
 sub.w hp,d0
 lea panel+182,a0
 move.w #$2030,d1
 bsr decimal
 bra.s .buttons145
.standard145:
 lea panel+160,a1
 bsr line7
.buttons145:
 move.w #186,d0
 lea panel+240,a1
 bra.w line7
.summary:
 cmpi.w #9,S+116
 bne.s .end
 move.w #187,d0
 lea panel+160,a1
 bsr line7
 lea panel+178,a0
 bsr state9
 move.w #$2030,d1
 bsr decimal
 lea panel+198,a0
 move.w mind16,d0
 move.w #$1030,d1
 bsr decimal
 lea panel+214,a0
 move.w pure16,d0
 move.w #$1030,d1
 bsr decimal
 lea panel+232,a0
 move.w str16,d0
 move.w #$2030,d1
 bra.w decimal
.end:
 rts
