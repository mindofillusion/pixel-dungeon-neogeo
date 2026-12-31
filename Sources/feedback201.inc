; M201. Presentation only. No campaign or input changes, no gameplay RNG.
cause201 equ $1004f4
pending201 equ $1004f6
fire201 equ $1004f8
origin201 equ $1004fa
span201 equ $1004fc
loss206 equ $107008

; Terrain.INACTIVE_TRAP. Read the existing persistent state, never replace
; a monster or change the collision map. New floor one has no plates.
plate201:
 cmpi.w #1,depth
 beq.s .end
 cmpi.w #1,d0
 beq.s .floor
 cmpi.w #16,d0
 bne.s .end
.floor:
 move.w entrance,d2
 addq.w #1,d2
 cmp.w d5,d2
 beq.s .first
 cmpi.w #494,d5
 bne.s .end
 moveq #6,d3
 bra.s .lookup
.first:
 moveq #5,d3
.lookup:
 move.w depth,d2
 subq.w #1,d2
 mulu.w #20,d2
 add.w d3,d2
 lea campaign+280,a6
 cmpi.b #2,(a6,d2.w)
 bne.s .end
 move.w #6425,d0
.end:
 rts

rot201:
 cmpi.w #5,boss5
 bne.s .guard
 move.w #600,pending201
 rts
.guard:
 move.w #601,pending201
 rts
fist201:
 cmpi.w #5,boss5
 bne.s rot201
 cmpi.w #1,d0
 bhi.s .shot
 move.w #599,pending201
 rts
.shot:
 move.w #598,pending201
 move.w mobs+4,origin201
 move.w #18,fire201
 rts

; Controls row only. Leave menu, card, event and targeting text alone.
feedback201:
 tst.w mode
 bne.w .hide
 tst.w S+116
 bne.w .end
 tst.w failcard
 bne.w .end
 tst.w pending201
 beq.s .check
 move.w #65,span201
 move.w pending201,cause201
 clr.w pending201
.check:
 move.w cause201,d0
 beq.s .end
 tst.w span201
 beq.s .end
 subq.w #1,span201
 lea panel+240,a1
 cmpi.w #6,campaign+24
 blo.s .original
 cmpi.w #595,d0
 beq.w tick206
 cmpi.w #605,d0
 beq.w both206
 cmpi.w #612,d0
 beq.w plate206
.original:
 jsr line7.l
 move.w cause201,d0
 move.w poison19,d1
 cmpi.w #595,d0
 beq.s .count
 move.w burn19,d1
 cmpi.w #596,d0
 beq.s .count
 cmpi.w #597,d0
 bne.s .end
 move.w acid,d1
.count:
 lea panel+240,a0
 moveq #39,d0
.find:
 cmpi.b #48,1(a0)
 beq.s .write
 addq.l #2,a0
 dbra d0,.find
.end:
 rts
.write:
 add.b d1,1(a0)
 rts
.hide:
 clr.l cause201
 rts

; Fill numeric placeholders in either locale, without assuming alignment.
tick206:
 move.w #613,d0
 jsr line7.l
 move.w loss206,d1
 bsr.s number206
 bra.s duration206
both206:
 move.w #614,d0
 jsr line7.l
 move.w loss206,d1
 addq.w #1,d1
 bra.s number206
plate206:
 move.w #615,d0
 jsr line7.l
 lea panel+240,a0
duration206:
.find:
 cmpa.l #panel+318,a0
 bhs.s .end
 cmpi.b #48,1(a0)
 beq.s .found
 addq.l #2,a0
 bra.s .find
.end:
 rts
.found:
 move.w poison19,d0
 move.w #$3030,d1
 jmp decimal.l
number206:
 lea panel+240,a0
 moveq #39,d0
.find:
 cmpi.b #48,1(a0)
 beq.s .found
 addq.l #2,a0
 dbra d0,.find
 rts
.found:
 add.b d1,1(a0)
 addq.l #2,a0
 rts

; Sprite 24, independent of the hero's missile (23). Signed countdown:
; positive = BurningFistSprite shadow shot, negative = PoisonTrap splash.
projectile201:
 tst.w mode
 bne.w .reset
 move.w fire201,d2
 beq.w .off
 bmi.s .cloud
 subq.w #1,fire201
 subq.w #1,d2
 and.w #$fffe,d2
 move.w #6418,d6
 btst #1,d2
 beq.s .shade
 addq.w #1,d6
.shade:
 cmpi.w #2,d2
 bhi.s .shadow
 move.w #6420,d6
.shadow:
 move.w #$0e00,d7
 bra.s .position
.cloud:
 addq.w #1,fire201
 neg.w d2
 subq.w #1,d2
 lsr.w #3,d2
 move.w #6424,d6
 sub.w d2,d6
 move.w #$0f00,d7
 moveq #16,d2
.position:
 move.w origin201,d0
 move.w player,d1
 move.w d0,d3
 and.w #31,d3
 move.w d1,d4
 and.w #31,d4
 sub.w d4,d3
 muls.w d2,d3
 add.w heroX,d3
 lsl.w #7,d3
 move.w #$8418,(a5)
 move.w d3,2(a5)
 lsr.w #5,d0
 lsr.w #5,d1
 sub.w d1,d0
 muls.w d2,d0
 add.w heroY,d0
 move.w #504,d1
 sub.w d0,d1
 lsl.w #7,d1
 or.w #1,d1
 move.w #$8218,(a5)
 move.w d1,2(a5)
 move.w #1536,(a5)
 move.w d6,2(a5)
 move.w d7,2(a5)
 rts
.reset:
 clr.w fire201
.off:
 move.w #$8218,(a5)
 move.w #0,2(a5)
 rts
