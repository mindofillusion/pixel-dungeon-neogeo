; M130. Le code nul conserve la formule historique. Le coffre prouve
; la possession, sans dupliquer l'inventaire dans la sauvegarde.
hand130 equ campaign+276
validate130:
 moveq #0,d0
 move.b 276(a0),d0
 move.w #281,d1
 bsr owned130
 bne.s .end
 move.b 277(a0),d0
 move.w #301,d1
 bsr owned130
.end:
 rts

; d0 = objet, a0 = debut de la sauvegarde. Z si disponible.
owned130:
 tst.w d0
 beq.s .end
 cmpi.w #2,d0
 bhi.s .no
 subq.w #1,d0
 btst d0,(a0,d1.w)
 beq.s .no
 moveq #0,d0
.end:
 rts
.no:
 moveq #1,d0
 rts

choice130:
 move.w S+116,d2
 sub.w #200,d2
 lea hand130,a2
 move.w #281,d1
 cmpi.w #4,d2
 blo.s .weapon
 subq.w #4,d2
 addq.l #1,a2
 move.w #301,d1
.weapon:
 move.w d2,d0
 lea campaign,a0
 bsr owned130
 bne.s .locked
 move.w #499,d0
 cmp.b (a2),d2
 beq.s .end
 addq.w #1,d0
.end:
 rts
.locked:
 move.w #500,d0
 cmpi.w #281,d1
 beq.s .key
 addq.w #8,d0
.key:
 add.w d2,d0
 rts

equip130:
 clr.w S+118
 bsr choice130
 cmpi.w #500,d0
 bne.s .stay
 move.b d2,(a2)
 move.w #503,d0
 cmpi.w #204,S+116
 blo.s .done
 move.w #511,d0
.done:
 clr.w S+116
 clr.w mode
 jmp spend21.l
.stay:
 jmp update.l

overlay130:
 cmpi.w #1,mode
 bne.w .end
 move.w S+116,d0
 cmpi.w #220,d0
 bhs.w .end
 cmpi.w #200,d0
 blo.w .end
 cmpi.w #208,d0
 bhs.w view140
 cmpi.w #204,d0
 blo.s .weapon
 cmpi.w #6,campaign+24
 bne.s .old
 add.w #413,d0
 cmpi.w #617,d0
 bne.s .draw
 tst.w mail4
 beq.s .draw
 move.w #620,d0
 bra.s .draw
.old:
 addq.w #5,d0
.weapon:
 add.w #296,d0
.draw:
 lea panel+160,a1
 jsr line7.l
 move.w weapon15,d0
 cmpi.w #204,S+116
 blo.s .grade
 cmpi.w #6,campaign+24
 bne.s .rank
 move.w S+116,d0
 sub.w #204,d0
 jsr dr206.l
 lea panel+200,a0
 move.w #$2030,d1
 jsr decimal.l
.rank:
 move.w armor15,d0
.grade:
 add.w d0,panel+238
 bsr choice130
 bsr status141
 cmpi.w #499,d0
 bne.s .line
 cmpi.w #204,S+116
 blo.s .line
 move.w #508,d0
.line:
 lea panel+240,a1
 jmp line7.l
.end:
 rts

; M131. Même libellé dans le sac et le journal. Préserver le grade.
label131:
 bsr armorLabel132
 tst.b hand130
 beq.s .end
 lea names131(pc),a0
 tst.w english170
 beq.s .hand175
 lea $74140.l,a0
.hand175:
 cmpi.b #1,hand130
 beq.s .copy
 lea 10(a0),a0
.copy:
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.w (a0),(a1)
.end:
 rts
names131:
 dc.w $2044,$2041,$2047,$2055,$2045
 dc.w $204d,$2041,$2053,$2053,$2045

body132 equ campaign+277
armorLabel132:
 tst.b body132
 beq.s .end
 lea names132(pc),a0
 tst.w english170
 beq.s .body175
 lea $74154.l,a0
.body175:
 cmpi.b #1,body132
 beq.s .copy
 lea 12(a0),a0
.copy:
 move.l (a0)+,16(a1)
 move.l (a0)+,20(a1)
 move.l (a0),24(a1)
.end:
 rts
names132:
 dc.w $2043,$2055,$2049,$2052,$2020,$2020
 dc.w $2050,$204c,$2041,$2051,$2055,$2045

; M132. Ajustement avant les réductions et le minimum d'un point.
absorb132:
 tst.b body132
 beq.s .end
 cmpi.b #1,body132
 bne.s .plate
 cmpi.w #4,d0
 blo.s .guard
 bra.s .weak
.plate:
 cmpi.w #4,d0
 bhs.s .guard
.weak:
 addq.w #1,d0
 rts
.guard:
 subq.w #1,d0
.end:
 rts

; M135. Les avertissements spécifiques de la fiche restent prioritaires.
advice135:
 cmpi.w #2,depth
 bne.s .ordinary153
 cmpi.b #5,quest21
 bne.s .ordinary153
 cmpi.w #2,aim8
 bne.s .ordinary153
 move.w #549,d0
 cmpi.w #7,life+2
 bls.s .end153
 subq.w #1,d0
.end153:
 rts
.ordinary153:
 cmpi.w #297,d0
 bne.s .end
 tst.w boss5
 bne.s .end
 tst.w disarm17
 bne.s .end
 tst.w charm17
 bne.s .end
 tst.b hand130
 beq.s .end
 lea life,a0
 move.w aim8,d1
 move.w #517,d0
 cmpi.b #1,hand130
 beq.s .dagger
 addq.w #2,d0
 cmpi.w #6,(a0,d1.w)
 bls.s .end
 addq.w #1,d0
 rts
.dagger:
 cmpi.w #6,(a0,d1.w)
 bhi.s .end
 addq.w #1,d0
.end:
 rts
