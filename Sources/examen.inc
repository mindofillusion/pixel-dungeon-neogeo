; M33. C depuis la visee ou son avis de refus. Indice commun avec la visee.
examine33:
 clr.w S+118
 move.w #1,dirty
 moveq #2,d1
 cmpi.w #28,d0
 bne.s .init
 moveq #-2,d1
.init:
 moveq #3,d2
 cmpi.w #26,d0
 bne.s .advance
 cmpi.w #7,S+116
 beq.s .check
 move.w #-2,aim8
.advance:
 add.w d1,aim8
 and.w #6,aim8
.check:
 lea mobs,a0
 move.w aim8,d3
 move.w (a0,d3.w),d4
 beq.s .next
 lea vision,a0
 tst.b (a0,d4.w)
 bne.s .yes
.next:
 dbra d2,.advance
 moveq #115,d0
 bra.w failed8
.yes:
 move.w #11,S+116
 jmp update.l

overlay33:
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #11,S+116
 bne.w .end
 move.w boss5,d0
 beq.s .ordinary
 tst.w aim8
 bne.s .ally
 add.w #288,d0
 bra.w .print
.ally:
 move.w #294,d0
 cmpi.w #4,boss5
 beq.w .print
 addq.w #1,d0
 cmpi.w #2,aim8
 beq.w .print
 addq.w #1,d0
 bra.w .print
.ordinary:
 tst.w mimic23
 beq.s .normal
 cmpi.w #6,aim8
 bne.s .normal
 move.w #288,d0
 bra.w .print
.normal:
 cmpi.w #2,depth
 bne.s .regular150
 cmpi.b #5,quest21
 bne.s .regular150
 cmpi.w #2,aim8
 bne.s .regular150
 move.w #546,d0
 bra.w .print
.regular150:
 cmpi.w #2,aim8
 bne.s .region51
 cmpi.w #22,depth
 blo.s .region51
 cmpi.w #24,depth
 bhi.s .region51
 move.w #344,d0
 bra.w .print
.region51:
 move.w region5,d0
 beq.s .sewers
 add.w #283,d0
 bra.w .print
.sewers:
 move.w #281,d0
 cmpi.w #3,depth
 blo.s .print
 addq.w #1,d0
 cmpi.w #3,depth
 beq.w .print
 addq.w #1,d0
.print:
 lea panel+160,a1
 bsr line7
 lea life,a0
 move.w aim8,d1
 moveq #0,d0
 move.w (a0,d1.w),d0
 lea panel+230,a0
 move.w #$1030,d1
 divu.w #100,d0
 add.w d1,d0
 move.w d0,(a0)+
 swap d0
 bsr decimal
 bsr advice124
 jsr advice135.l
 bsr advice155
 bsr advice157
 bsr advice159
 move.w aim8,d1
 lsr.w #1,d1
 add.w #12,d1
 move.w flags,d2
 btst d1,d2
 beq.s .line49
 move.w #343,d0
.line49:
 lea panel+240,a1
 bra.w line7
.end:
 rts


; M155. La destination dépend de la colonne à l'instant du coup.
advice155:
 cmpi.w #2,boss5
 bne.s .end
 move.w #554,d0
 cmpi.b #2,jumps12
 bhs.s .end
 move.w #550,d0
 tst.b jumps12
 beq.s .side
 addq.w #2,d0
.side:
 move.w player,d1
 and.w #31,d1
 cmpi.w #15,d1
 bls.s .end
 addq.w #1,d0
.end:
 rts

; M157. Le conseil de Yog varie avec le nombre de poings.
advice157:
 cmpi.w #5,boss5
 bne.s .end
 tst.w aim8
 bne.s .ally
 move.w #555,d0
 tst.w mobs+2
 beq.s .fire
 addq.w #1,d0
.fire:
 tst.w mobs+4
 beq.s .end
 addq.w #1,d0
 rts
.ally:
 move.w #560,d0
 cmpi.w #2,aim8
 bne.s .end
 move.w #558,d0
 move.w mobs+2,d1
 lea terrain,a0
 cmpi.b #9,(a0,d1.w)
 bne.s .end
 addq.w #1,d0
.end:
 rts

; M159. Ne modifier que le conseil des trois autres gardiens.
advice159:
 cmpi.w #1,boss5
 bne.s .dm
 move.w #561,d0
 move.w mobs,d1
 lea terrain,a0
 cmpi.b #9,(a0,d1.w)
 bne.s .end
 addq.w #1,d0
 rts
.dm:
 cmpi.w #3,boss5
 bne.s .king
 move.w #563,d0
 tst.b gas12
 bne.s .end
 addq.w #1,d0
 tst.w pure16
 beq.s .end
 addq.w #1,d0
 rts
.king:
 cmpi.w #4,boss5
 bne.s .end
 tst.w aim8
 bne.s .guard
 move.w #566,d0
 tst.w pump
 beq.s .end
 addq.w #1,d0
 rts
.guard:
 move.w aim8,d1
 lea mobs,a0
 move.w (a0,d1.w),d0
 bsr dist12
 cmpi.w #1,d0
 bhi.s .step
 move.w #568,d0
 rts
.step:
 move.w #569,d0
 btst #0,S+29
 beq.s .end
 addq.w #1,d0
.end:
 rts

; M124. Les conseils gardent la priorité au sommeil dans overlay33.
advice124:
 move.w #297,d0
 tst.w boss5
 bne.s .end
 cmpi.w #6,aim8
 bne.s .which
 tst.w mimic23
 bne.s .end
.which:
 tst.w region5
 beq.s .end
 cmpi.w #1,region5
 beq.s .bones
 cmpi.w #2,region5
 beq.s .bat
 cmpi.w #22,depth
 blo.s .spell
 cmpi.w #2,aim8
 bne.s .spell
 move.w #480,d0
 tst.w aim51
 bne.s .end
 addq.w #1,d0
 tst.w cool52
 bne.s .end
 addq.w #1,d0
.end:
 rts
.bones:
 lea mobs,a0
 move.w aim8,d1
 move.w (a0,d1.w),d0
 bsr dist12
 cmpi.w #1,d0
 bhi.s .safe
 move.w #483,d0
 rts
.safe:
 move.w #484,d0
 rts
.bat:
 move.w #485,d0
 rts
.spell:
 move.w #486,d0
 cmpi.w #1,delay17
 bls.s .end
 addq.w #1,d0
 rts
