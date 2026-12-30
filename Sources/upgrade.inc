; M15. Un parchemin pour chaque premier coffre ouvert a l'entree d'un biome.
weapon15 equ campaign+102
armor15 equ campaign+104
; a0 = debut de la campagne ou du tampon de relecture.
stock15:
 lea 281(a0),a1
 moveq #4,d1
 moveq #0,d0
.count:
 btst #0,(a1)
 beq.s .next
 addq.w #1,d0
.next:
 lea 100(a1),a1
 dbra d1,.count
 cmpi.b #5,127(a0)
 beq.s .ranks
 cmpi.b #3,127(a0)
 blo.s .ranks
 addq.w #1,d0
.ranks:
 sub.w 102(a0),d0
 sub.w 104(a0),d0
 rts
validate15:
 cmpi.w #3,102(a0)
 bhi.s .bad
 cmpi.w #3,104(a0)
 bhi.s .bad
 bsr stock15
 tst.w d0
 bmi.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
upgrade15:
 clr.w S+118
 clr.w mode
 move.w #1,dirty
 lea campaign,a0
 bsr stock15
 move.w #166,d2
 tst.w d0
 beq.s .done
 lea weapon15,a1
 cmpi.w #14,S+116
 beq.s .check
 addq.l #2,a1
.check:
 move.w #167,d2
 cmpi.w #3,(a1)
 bhs.s .done
 addq.w #1,(a1)
 move.w S+116,d2
 add.w #154,d2
 addq.w #1,S+28
 move.w #1,action
.done:
 clr.w S+116
 move.w d2,d0
 bsr notice4
 bra.w update

overlay15:
 cmpi.w #16,S+116
 bhs.w .end
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #9,S+116
 bne.s .rank
 move.w #170,d0
 lea panel+80,a1
 bra.w line7
.rank:
 cmpi.w #14,S+116
 blo.s .end
 move.w S+116,d0
 add.w #149,d0
 lea panel+160,a1
 bsr line7
 move.w weapon15,d0
 cmpi.w #14,S+116
 beq.s .show
 move.w armor15,d0
.show:
 lea panel+190,a0
 move.w #$2030,d1
 bsr decimal
 lea campaign,a0
 bsr stock15
 lea panel+226,a0
 move.w #$0030,d1
 bsr decimal
 move.w #512,d0
 cmpi.w #14,S+116
 bne.s .line130
 move.w #504,d0
.line130:
 lea panel+240,a1
 bra.w line7
.end:
 rts

; Les protections ne reduisent pas les coups ordinaires a zero.
protect15:
 jsr absorb132.l
 cmpi.w #8,path22
 bne.s .base
 tst.w chain22
 beq.s .base
 subq.w #2,d0
.base:
 cmpi.b #47,forge46
 bne.s .plain47
 subq.w #2,d0
.plain47:
 sub.w armor15,d0
 bgt.s .ok
 moveq #1,d0
.ok:
 rts
