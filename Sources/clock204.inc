; M204. Ordinary monster deadlines on a half-turn grid.
; Stable order within a slice is slot 0..3 (d7 = 3..0).
; For these actors each cost is exactly one or two half-turns.
; Bit n of beat is due at +1/2, clear means due now. On an arena
; beat remains the original phase counter and this routine is never called.
due204 equ $107000
late204 equ $107002
begin204:
 clr.w late204
 moveq #15,d0
 cmpi.w #6,campaign+24
 bne.s .ready
 move.w beat,d0
 eori.w #15,d0
.ready:
 move.w d0,due204
 rts

; One movement costs 1 / baseSpeed. Mimics never borrow regional speed.
walk204:
 cmpi.w #6,campaign+24
 beq.s .modern
 jmp crab17.l
.modern:
 move.w d2,(a4)
 cmpi.w #4,depth
 beq.s .fast
 cmpi.w #2,region5
 bne.s .end
.fast:
 tst.w d7
 bne.s .due
 tst.w mimic23
 bne.s .end
.due:
 bchg d7,beat+1
 cmpi.w #4,depth
 bne.s .end
 tst.w late204
 beq.s .end
 move.w #188,msg
 move.w #45,timer
.end:
 rts

; Monk.attackDelay = 0.5, movement stays at one turn.
swing204:
 cmpi.w #6,campaign+24
 bne.s .end
 cmpi.w #3,region5
 bne.s .end
 tst.w d7
 bne.s .due
 tst.w mimic23
 bne.s .end
.due:
 bchg d7,beat+1
.end:
 rts

again204:
 tst.w late204
 bne.s .no
 cmpi.w #6,campaign+24
 bne.s .no
 move.w #1,late204
 move.w beat,due204
 rts
.no:
 moveq #0,d0
 rts
