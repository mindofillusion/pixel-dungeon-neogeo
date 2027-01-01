; M46. Bit 0 pioche, bits 1 a 3 filons, bit 4 lame ou bit 5 maille.
forge46 equ campaign+190
validate46:
 move.b 190(a0),d0
 beq.s .ok
 cmpi.b #12,61(a0)
 blo.s .bad
 btst #0,d0
 beq.s .bad
 cmpi.b #15,d0
 bls.s .ok
 cmpi.b #31,d0
 beq.s .ok
 cmpi.b #47,d0
 bne.s .bad
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
ore46: dc.w 153,431,837
spawn46:
 cmpi.w #12,depth
 bne.s .end
 cmpi.b #15,forge46
 bhi.s .end
 put207 #38,npcB207,824
 tst.b forge46
 beq.s .end
 lea ore46(pc),a0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 lea orePlace207,a0
.classic207:
 endif
 lea terrain,a1
 moveq #1,d1
.loop:
 move.w (a0)+,d0
 btst d1,forge46
 bne.s .next
 move.b #39,(a1,d0.w)
.next:
 addq.w #1,d1
 cmpi.w #4,d1
 blo.s .loop
.end:
 rts
talk46:
 clr.w S+118
 cmpi.b #15,forge46
 beq.s .choice
 bset #0,forge46
 bsr spawn46
 move.w #334,d0
 bra.w say21
.choice:
 move.w #28,S+116
 move.w #1,dirty
 jmp update.l

mine46:
 lea ore46(pc),a0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 lea orePlace207,a0
.classic207:
 endif
 moveq #1,d1
 move.w player,d2
 move.w #334,d0
.scan:
 cmp.w (a0)+,d2
 bne.s .other
 bset d1,forge46
.other:
 btst d1,forge46
 beq.s .next
 addq.w #1,d0
.next:
 addq.w #1,d1
 cmpi.w #4,d1
 blo.s .scan
 lea terrain,a0
 move.b #1,(a0,d2.w)
 bra.w spend21

reward46:
 move.w S+116,d0
 sub.w #24,d0
 bset d0,forge46
 clr.w S+116
 put207 #1,npcB207,824
 add.w #337,d0
 bra.w spend21

overlay46:
 tst.w mode
 bne.s .end
 move.w S+116,d0
 cmpi.w #28,d0
 blo.s .end
 cmpi.w #29,d0
 bhi.s .end
 add.w #310,d0
 lea panel+160,a1
 bsr line7
 move.w #340,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

