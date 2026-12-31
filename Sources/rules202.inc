; SPDX-License-Identifier: GPL-3.0-or-later
; Scalar contracts from Watabou ca458a2. Inputs are unsigned words.
; No I/O, global addresses or combat RNG. Preserve registers not mentioned.

; Hero.maxExp. d0 = level -> XP to next level.
xp202:
 mulu.w #5,d0
 addq.w #5,d0
 rts

; Armor.DR. d0 = tier, d1 = effective level, d2 = glyph (0/1).
armor206:
 addq.w #2,d1
 add.w d2,d1
 mulu.w d1,d0
 rts

; PoisonTrap.trigger, before resistance. d0 = depth -> ticks.
duration202:
 lsr.w #1,d0
 addq.w #4,d0
 rts

; Poison.act, before decrement. d0 = positive whole ticks -> damage.
venom202:
 and.l #$ffff,d0
 divu.w #3,d0
 and.l #$ffff,d0
 addq.w #1,d0
 rts

; Char.hit. d0,d1 already scaled attack and defense rolls, d2 magic.
; Compare after doubling attack for magic. Unsigned rolls <=32767.
hit202:
 tst.w d2
 beq.s .compare
 add.w d0,d0
.compare:
 cmp.w d1,d0
 shs d0
 and.w #1,d0
 rts

; Char.spend. d0 cost in Q8.8 ticks, d1 bit 0 slow, bit 1 speed.
; Both modifiers cancel. Caller bounds base cost to 127 ticks.
cost202:
 cmpi.w #1,d1
 bne.s .speed
 add.w d0,d0
 rts
.speed:
 cmpi.w #2,d1
 bne.s .end
 lsr.w #1,d0
.end:
 rts

; Actor.postpone: d0 relative deadline, d1 minimum, same clock base.
postpone202:
 cmp.w d1,d0
 bhs.s .end
 move.w d1,d0
.end:
 rts

; Ballistica.cast for a 32x32 grid with a solid outer border.
; d0 source and d1 target (distinct interior cells), d2 flags (1 magic,
; 2 collide with actors). a0 = grid byte per cell, 1 wall, 2 blocks LOS,
; 4 occupied. Mark passable OR avoid as non-wall. a1 = 34-word trace.
; Output d0 impact, d1 count including the duplicate target on clear paths.
; Clobbers d2-d7/a1-a3. Caller rejects self-aim and border sources.
cast202:
 move.w d1,a2
 move.w d2,a3
 move.w d0,d3
 and.w #31,d3
 move.w d1,d4
 and.w #31,d4
 sub.w d3,d4
 move.w d0,d3
 lsr.w #5,d3
 lsr.w #5,d1
 sub.w d3,d1
 moveq #1,d5
 tst.w d4
 bgt.s .right
 neg.w d4
 moveq #-1,d5
.right:
 moveq #32,d6
 tst.w d1
 bgt.s .down
 neg.w d1
 moveq #-32,d6
.down:
 cmp.w d1,d4
 bhi.s .major
 exg d4,d1
 exg d5,d6
.major:
 move.w d4,d3
 lsr.w #1,d3
 moveq #1,d7
 move.w d0,(a1)+
.next:
 add.w d5,d0
 add.w d1,d3
 cmp.w d4,d3
 blo.s .point
 sub.w d4,d3
 add.w d6,d0
.point:
 move.b (a0,d0.w),d2
 btst #0,d2
 bne.s .wall
 move.w d0,(a1)+
 addq.w #1,d7
 btst #1,d2
 bne.s .done
 btst #2,d2
 beq.s .aim
 move.w a3,d2
 btst #1,d2
 bne.s .done
.aim:
 cmpa.w d0,a2
 bne.s .next
 move.w a3,d2
 btst #0,d2
 bne.s .next
 move.w d0,(a1)+
 addq.w #1,d7
.done:
 move.w d7,d1
 rts
.wall:
 move.w -2(a1),d0
 bra.s .done
