; M13. Recuperation naturelle, 1 PV tous les 10 tours hors famine.
regen13:
 cmpi.w #36,level9
 bhs.s .end
 move.w hp,d0
 ble.s .end
 cmp.w maxhp11,d0
 bhs.s .end
 moveq #0,d0
 move.w S+28,d0
 divu.w #10,d0
 swap d0
 tst.w d0
 bne.s .end
 addq.w #1,hp
.end:
 rts

; M9. La jauge 0..36 exprime les dizaines d'unites du jeu Java.
tag9 equ campaign+84
meals9 equ campaign+85
level9 equ campaign+86
clock9 equ campaign+88
pain9 equ campaign+90
extra9 equ $100444

check9:
 tst.b 84(a0)
 bne.s .new
 move.l 84(a0),d0
 or.l 88(a0),d0
 rts
.new:
 cmpi.b #9,84(a0)
 bne.s .bad
 cmpi.b #5,85(a0)
 bhi.s .bad
 cmpi.w #36,86(a0)
 bhi.s .bad
 cmpi.w #9,90(a0)
 bhi.s .bad
 moveq #10,d0
 cmpi.w #2,36(a0)
 bne.s .normal
 moveq #12,d0
.normal:
 cmp.w 88(a0),d0
 bls.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

init9:
 tst.b tag9
 bne.s .end
 move.w #$0901,tag9
 moveq #99,d0
 sub.w food,d0
 mulu.w #36,d0
 divu.w #99,d0
 move.w d0,level9
.end:
 rts

supply9:
 cmpi.b #5,meals9
 bhs.s .end
 addq.b #1,meals9
.end:
 rts

hunger9:
 bsr init9
 tst.w amulet
 bne.w .end
 moveq #10,d0
 cmpi.w #2,job
 bne.s .tick
 moveq #12,d0
.tick:
 cmpi.b #2,ring41
 bne.s .advance41
 cmpi.w #36,level9
 bhs.s .advance41
 btst #0,S+29
 bne.w .end
.advance41:
 cmpi.b #3,ring41
 bne.s .plain56
 addq.w #1,clock9
.plain56:
 addq.w #1,clock9
 tst.w hard
 beq.s .clock
 addq.w #1,clock9
.clock:
 cmp.w clock9,d0
 bhi.s .end
 sub.w d0,clock9
 cmpi.w #36,level9
 bhs.s .starve
 addq.w #1,level9
 bsr sync9
 move.w level9,d0
 cmpi.w #26,d0
 bne.s .starving
 moveq #122,d0
 bra.w notice4
.starving:
 cmpi.w #36,d0
 bne.s .end
 moveq #123,d0
 bra.w notice4
.starve:
 ; Densite de 30 % sans perturber le tirage du combat.
 addq.w #3,pain9
 cmpi.w #10,pain9
 blo.s .end
 sub.w #10,pain9
 move.w #602,pending201
 record205 3,#1
 subq.w #1,hp
 moveq #58,d0
 bra.w notice4
.end:
 rts
sync9:
 moveq #36,d0
 sub.w level9,d0
 mulu.w #99,d0
 divu.w #36,d0
 move.w d0,food
 rts

eat9:
 clr.w S+118
 clr.w S+116
 clr.w mode
 move.w #1,dirty
 bsr init9
 moveq #124,d0
 tst.b meals9
 beq.w .error
 moveq #125,d0
 cmpi.w #26,level9
 blo.w .error
 subq.b #1,meals9
 sub.w #26,level9
 clr.w pain9
 bsr sync9
 tst.w job
 bne.s .mage
 addq.w #5,hp
 move.w maxhp11,d0
 cmp.w hp,d0
 bhs.s .ok
 move.w maxhp11,hp
 bra.s .ok
.mage:
 cmpi.w #1,job
 bne.s .ok
 tst.w spent8
 beq.s .ok
 subq.w #1,spent8
 bne.s .ok
 clr.w reload8
.ok:
 addq.w #1,S+28
 move.w #1,action
 move.w #2,extra9
 moveq #126,d0
.error:
 bsr notice4
 bra.w update

; Trois tours dont les ripostes. Arret immediat a la mort.
actions9:
 bsr gas151
 move.w d0,-(sp)
 bsr chapterturn
.again:
 tst.w mode
 bne.s .end
 tst.w extra9
 beq.s .end
 subq.w #1,extra9
 addq.w #1,S+28
 bsr chapterturn
 bra.s .again
.end:
 clr.w extra9
 move.w (sp)+,d0
 beq.s .finish151
 tst.w mode
 bne.s .finish151
 move.w #547,d0
 bra.w notice4
.finish151:
 rts

state9:
 moveq #0,d0
 move.b meals9,d0
 move.w level9,d2
 tst.b tag9
 bne.s .end
 moveq #1,d0
 moveq #99,d2
 sub.w food,d2
 mulu.w #36,d2
 divu.w #99,d2
.end:
 rts
hud9:
 bsr state9
 move.w #$2030,d1
 move.w #$2098,panel+104
 cmpi.w #26,d2
 blo.s .number
 move.w #$0030,d1
 move.l #$00460041,panel+102
 move.l #$0049004d,panel+106
 tst.w english170
 beq.s .starve177
 move.l #$0048004e,panel+102
 move.l #$00470052,panel+106
.starve177:
 cmpi.w #36,d2
 blo.s .number
 move.w #$3030,d1
 move.l #$30463041,panel+102
 move.l #$304d3021,panel+106
 tst.w english170
 beq.s .number
 move.l #$3048304e,panel+102
 move.l #$30473021,panel+106
.number:
 lea panel+110,a0
 bra.w decimal

overlay9:
 cmpi.w #1,mode
 bne.s .end
 cmpi.w #9,S+116
 bne.s .end
 bsr state9
 moveq #127,d0
 cmpi.w #26,d2
 blo.s .show
 move.w #128,d0
 cmpi.w #36,d2
 blo.s .show
 move.w #129,d0
.show:
 lea panel+160,a1
 bsr line7
 bsr state9
 lea panel+190,a0
 move.w #$2030,d1
 bsr decimal
 move.w #130,d0
 cmpi.w #1,job
 bhi.s .commands88
 move.w #446,d0
 add.w job,d0
.commands88:
 lea panel+240,a1
 bra.w line7
.end:
 rts

