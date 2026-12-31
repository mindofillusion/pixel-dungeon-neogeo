; M205. Opposed melee rolls, Char.hit with 8-bit fractions. The campaign
; already persists two RNG words. Damage and accuracy use separate words.
next205 equ $107004
miss205 equ $107006

; d7 slot in reverse order. d0 index in the shared history / stat tables.
kind205:
 moveq #7,d0
 tst.w d7
 bne.s .species
 tst.w mimic23
 bne.s .end
.species:
 move.w region5,d0
 bne.s .regional
 cmpi.w #2,depth
 bne.s .normal
 cmpi.b #5,quest21
 bne.s .normal
 cmpi.w #2,d7
 bne.s .normal
 moveq #8,d0
 bra.s .end
.normal:
 cmpi.w #3,depth
 blo.s .end
 addq.w #1,d0
 cmpi.w #4,depth
 blo.s .end
 addq.w #1,d0
 bra.s .end
.regional:
 addq.w #2,d0
.end:
 rts

; rat, gnoll, crab, skeleton, bat, monk, succubus, mimic, fetid rat, scorpio.
; Bytes: attack, defense. Mimics use 9+depth and half that value.
stats205: dc.b 8,3,11,4,12,5,12,9,16,15,30,30,40,25,0,0,12,5,36,24
skills205:
 bsr.s kind205
 cmpi.w #7,d0
 bne.s .scorpio
 move.w depth,d0
 addq.w #8,d0
 addq.w #1,d0
 move.w d0,d1
 lsr.w #1,d1
 rts
.scorpio:
 cmpi.w #6,d0
 bne.s .read
 cmpi.w #2,d7
 bne.s .read
 moveq #9,d0
.read:
 add.w d0,d0
 lea stats205(pc),a0
 moveq #0,d1
 move.b 1(a0,d0.w),d1
 move.b (a0,d0.w),d0
 rts

; Return two successive samples d3,d4 and next state d5. Never touch
; layout RNG and never advance on a cancelled action.
draw205:
 move.w combat,d5
 mulu.w #25173,d5
 add.w #13849,d5
 move.w d5,d3
 lsr.w #8,d3
 mulu.w #25173,d5
 add.w #13849,d5
 move.w d5,d4
 lsr.w #8,d4
 rts

prepare205:
 tst.w mode
 bne.w .end
 tst.w phase
 bne.w .end
 cmpi.w #6,campaign+24
 bne.w .end
 movem.l d0-d7/a0,-(sp)
 clr.w miss205
 bsr.s draw205
 move.w d5,next205
 move.w level11,d6
 add.w #9,d6
 cmpi.b #1,hand130
 bne.s .ready
 tst.w disarm17
 bne.s .ready
 mulu.w #6,d6
 divu.w #5,d6
.ready:
 mulu.w d3,d6
 moveq #3,d7
.slot:
 bsr.w skills205
 mulu.w d4,d1
 move.w d6,d0
 moveq #0,d2
 bsr.w hit202
 bne.s .next
 moveq #3,d0
 sub.w d7,d0
 move.w d0,d1
 add.w #12,d1
 move.w flags,d2
 btst d1,d2
 bne.s .next
 bset d0,miss205+1
.next:
 dbra d7,.slot
 movem.l (sp)+,d0-d7/a0
.end:
 rts

roll205:
 cmpi.w #6,campaign+24
 beq.s .modern
 moveq #1,d0
 rts
.modern:
 movem.l d1-d5/a0,-(sp)
 bsr.w draw205
 move.w d5,combat
 bsr.w skills205
 mulu.w d3,d0
 move.w level11,d1
 addq.w #4,d1
 mulu.w d4,d1
 moveq #0,d2
 bsr.w hit202
 bne.s .done
 tst.w pending201
 bne.s .done
 cmpi.w #610,msg
 beq.s .done
 move.w #611,msg
 move.w #45,timer
.done:
 movem.l (sp)+,d1-d5/a0
 tst.w d0
 rts
