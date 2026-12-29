; M29. Deux types de runes par campagne, ordre fixe par la graine.
read29 equ campaign+166
; a0 = debut PD68, d4 = famille. d0 disponible, d3 nombre lu.
stock29:
 move.w d4,d1
 mulu.w #20,d1
 lea 281(a0),a1
 adda.w d1,a1
 moveq #4,d1
 moveq #0,d0
.loop:
 btst #1,(a1)
 beq.s .next
 addq.w #1,d0
.next:
 lea 100(a1),a1
 dbra d1,.loop
 lea 51(a0),a1
 moveq #4,d1
.extra:
 btst d1,(a1,d4.w)
 beq.s .notaken
 addq.w #1,d0
.notaken:
 dbra d1,.extra
 lea 166(a0),a1
 moveq #0,d3
 move.b (a1,d4.w),d3
 sub.w d3,d0
 rts
validate29:
 moveq #1,d4
 bsr stock29
 bmi.s .bad
 moveq #0,d4
 bsr stock29
 bmi.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
choose29:
 move.w S+116,d4
 sub.w #28,d4
 move.w seed,d2
 eor.w d4,d2
 and.w #1,d2
 lea campaign,a0
 bra.w stock29

use29:
 bsr choose29
 tst.w d0
 bne.s .have
 move.w #268,d0
 bra.w refuse29
.have:
 tst.w d2
 beq.s .teleport
 bsr reveal10
 move.w #269,d0
 bra.w .consume
.teleport:
 tst.w boss5
 bne.w .blocked
 cmpi.w #26,depth
 beq.w .blocked
 tst.w amulet
 bne.w .blocked
 ; Ne pas perturber le tirage du combat ni celui de la generation.
 moveq #0,d0
 move.w seed,d0
 add.w depth,d0
 add.w player,d0
 add.w d3,d0
 divu.w #9,d0
 swap d0
 add.w d0,d0
 lea centres(pc),a0
 lea terrain,a1
 moveq #8,d1
.scan:
 move.w (a0,d0.w),d2
 cmp.w player,d2
 beq.s .skip
 cmp.w pos27,d2
 beq.s .skip
 cmpi.b #1,(a1,d2.w)
 bne.s .skip
 cmp.w mobs,d2
 beq.s .skip
 cmp.w mobs+2,d2
 beq.s .skip
 cmp.w mobs+4,d2
 beq.s .skip
 cmp.w mobs+6,d2
 bne.s .jump
.skip:
 addq.w #2,d0
 cmpi.w #18,d0
 blo.s .again
 moveq #0,d0
.again:
 dbra d1,.scan
.blocked:
 move.w #271,d0
 bra.s refuse29
.jump:
 move.w d2,player
 move.w d2,oldpos
 clr.w phase
 clr.b sap27
 move.w #270,d0
.consume:
 lea read29,a1
 addq.b #1,(a1,d4.w)
 move.b S+117,last77
 clr.w mode
 clr.w S+116
 bra.w spend21
refuse29:
 clr.w mode
 clr.w S+116
 clr.w S+118
 bra.w say21

; M86. d2 effet, d3 nombre lu. Z si inconnu. Ne modifie pas les stocks.
known86:
 tst.w d3
 bne.s .yes
 tst.w d2
 beq.s .no
 cmpi.w #2,job
 bne.s .no
.yes:
 ; d3 peut etre nul pour le voleur
 moveq #1,d3
 rts
.no:
 moveq #0,d3
 rts
overlay29:
 cmpi.w #1,mode
 bne.w .end
 cmpi.w #30,S+116
 bhs.w .end
 cmpi.w #28,S+116
 blo.s .end
 bsr choose29
 move.w d0,d5
 move.w #262,d0
 add.w d4,d0
 lea panel+80,a1
 bsr line7
 lea panel+140,a0
 move.w d5,d0
 move.w #$2030,d1
 bsr decimal
 move.w #264,d0
 bsr known86
 beq.s .show
 addq.w #1,d0
 add.w d2,d0
.show:
 lea panel+160,a1
 bsr line7
 move.w #267,d0
 lea panel+240,a1
 bra.w line7
.end:
 rts

