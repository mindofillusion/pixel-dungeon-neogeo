; M40. Une cle et une serrure par region. Les bits de cle restent definis
; apres ouverture pour ne jamais replacer la cle dans le donjon.
iron40 equ campaign+187
locks40 equ campaign+188
ring41 equ campaign+189
validate40:
 cmpi.b #4,189(a0)
 bhi.s .bad
 cmpi.b #3,189(a0)
 blo.s .usual
 tst.b 191(a0)
 bpl.s .bad
 bra.s .mask
.usual:
 tst.b 189(a0)
 beq.s .mask
 tst.b 188(a0)
 beq.s .bad
.mask:
 move.b 187(a0),d0
 cmpi.b #31,d0
 bhi.s .bad
 not.b d0
 and.b 188(a0),d0
 bne.s .bad
 moveq #4,d0
 moveq #24,d1
.loop:
 btst d0,187(a0)
 beq.s .next
 cmp.b 61(a0),d1
 bhi.s .bad
.next:
 subq.w #5,d1
 dbra d0,.loop
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
spawn40:
 move.w region5,d1
 move.w d1,d0
 mulu.w #5,d0
 addq.w #4,d0
 ifd CAMPAIGN207
 cmp.w depth,d0
 bne.w .end
 else
 cmp.w depth,d0
 bne.s .end
 endif
 put207 #11,lock207,431
 btst d1,locks40
 bne.s .end
 put207 #37,lock207,431
 btst d1,iron40
 bne.s .end
 move.w seed,d0
 btst d1,d0
 bne.s .south
 put207 #36,ironN207,153
 rts
.south:
 put207 #36,ironS207,837
.end:
 rts

grab40:
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 jsr pickup207.l
 tst.w d0
 bne.w spend21
.classic207:
 endif
 move.w region5,d1
 bset d1,iron40
 lea terrain,a0
 move.w player,d0
 move.b #1,(a0,d0.w)
 move.w #323,d0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .message
 move.w #626,d0
.message:
 endif
 bra.w spend21
unlock40:
 clr.w S+118
 move.w region5,d1
 btst d1,iron40
 bne.s .open
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .hint
 move.w #627,d0
 bra.w say21
.hint:
 endif
 move.w #324,d0
 move.w seed,d2
 btst d1,d2
 beq.w say21
 addq.w #1,d0
 bra.w say21
.open:
 cmpi.b #3,ring41
 bne.s .free56
 move.w #361,d0
 bra.w say21
.free56:
 move.w #24,S+116
 move.w #1,dirty
 jmp update.l
wear41:
 move.w S+116,d0
 sub.w #23,d0
 move.b d0,ring41
 clr.w S+116
 move.w region5,d1
 bset d1,locks40
 put207 #11,lock207,431
 add.w #15,money
 add.w #329,d0
 bra.w spend21

overlay41:
 tst.w mode
 bne.s .end
 move.w S+116,d0
 cmpi.w #24,d0
 blo.s .end
 cmpi.w #25,d0
 bhi.s .end
 add.w #303,d0
 lea panel+160,a1
 bsr line7
 move.w #329,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

