; M58. Une ligne de 16 glyphes par mission, sans decouvrir les quetes futures.
row58:
 lsl.w #5,d0
 lea $52000.l,a0
 tst.w english170
 beq.s .fr176
 lea $75000.l,a0
.fr176:
 adda.w d0,a0
 rept 8
 move.l (a0)+,(a3)+
 endr
 rts

journal58:
 lea inventory18,a3
 moveq #0,d0
 bsr row58
 moveq #1,d0
 bsr row58
 moveq #3,d0
 tst.b quest21
 beq.s .ghost
 moveq #4,d0
 add.b quest21,d0
 cmpi.b #5,quest21
 blo.s .classic150
 beq.s .hunt150
 subq.w #3,d0
 bra.s .ghost
.hunt150:
 moveq #99,d0
 btst #1,campaign+304
 beq.s .ghost
 moveq #6,d0
 bra.s .ghost
.classic150:
 cmpi.b #1,quest21
 bne.s .ghost
 btst #0,seed+1
 beq.s .rats
 moveq #4,d0
 bra.s .ghost
.rats:
 move.b campaign+304,d1
 and.b #15,d1
 cmpi.b #15,d1
 bne.s .ghost
 moveq #6,d0
.ghost:
 bsr row58
 moveq #3,d0
 tst.b craft35
 beq.s .maker
 moveq #9,d0
 add.b craft35,d0
 cmpi.b #1,craft35
 bne.s .maker
 btst #0,seed+1
 bne.s .maker
 subq.w #1,d0
.maker:
 bsr row58
 moveq #3,d0
 tst.b forge46
 beq.s .smith
 moveq #18,d0
 cmpi.b #31,forge46
 beq.s .smith
 moveq #19,d0
 cmpi.b #47,forge46
 beq.s .smith
 moveq #0,d1
 move.b forge46,d1
 lsr.w #1,d1
 lea count11(pc),a0
 moveq #17,d0
 sub.b (a0,d1.w),d0
.smith:
 bsr row58
 moveq #3,d0
 tst.b imp55
 beq.s .imp
 moveq #24,d0
 tst.b imp55
 bmi.s .imp
 lea campaign,a0
 bsr monks55
 moveq #0,d0
 move.b imp55,d0
 sub.w d1,d0
 bpl.s .left
 moveq #0,d0
.left:
 add.w #20,d0
.imp:
 bsr row58
 moveq #2,d0
 bra.w row58

; M75. Les sept compteurs sont lus, jamais decrements dans les menus.
status75:
 lea inventory18,a3
 moveq #54,d3
.copy:
 move.w d3,d0
 bsr row58
 addq.w #1,d3
 cmpi.w #61,d3
 blo.s .copy
 move.w mind16,d0
 move.w #$2030,d1
 lea inventory18+40,a0
 jsr decimal.l
 move.w pure16,d0
 lea inventory18+56,a0
 jsr decimal.l
 lea counters75(pc),a1
 lea campaign,a2
 lea inventory18+88,a0
 moveq #4,d3
.count:
 move.w (a1)+,d0
 move.w (a2,d0.w),d0
 move.w #$4030,d1
 tst.w d0
 beq.s .inactive
 move.w #$3030,d1
.inactive:
 jsr decimal.l
 lea 28(a0),a0
 dbra d3,.count
 rts
counters75: dc.w 122,124,182,116,118

; M76. Meme identification que dans les deux selecteurs.
known76:
 lea inventory18,a3
 moveq #61,d0
 bsr row58
 moveq #0,d4
.colors:
 lea campaign,a0
 bsr effect16
 move.w d4,d0
 mulu.w #5,d0
 add.w #62,d0
 jsr known147.l
 bne.s .draw
 addq.w #1,d0
 add.w d2,d0
.draw:
 bsr row58
 addq.w #1,d4
 cmpi.w #4,d4
 blo.s .colors
 moveq #0,d4
.runes:
 move.w d4,d0
 mulu.w #3,d0
 add.w #82,d0
 lea read29,a1
 moveq #0,d3
 move.b (a1,d4.w),d3
 move.w seed,d2
 eor.w d4,d2
 and.w #1,d2
 bsr known86
 beq.s .name
 addq.w #1,d0
 add.w d2,d0
.name:
 bsr row58
 addq.w #1,d4
 cmpi.w #2,d4
 blo.s .runes
 rts

; M83. La localisation d'une plante est limitee au numero de niveau.
botany83:
 lea inventory18,a3
 moveq #88,d0
 bsr row58
 moveq #89,d0
 bsr row58
 moveq #0,d0
 move.b sun26,d0
 add.w d0,inventory18+40
 move.b fire26,d0
 add.w d0,inventory18+52
 move.b roots81,d0
 add.w d0,inventory18+62
 moveq #90,d0
 add.b plant27,d0
 bsr row58
 moveq #98,d0
 tst.b floor27
 beq.s .absent
 moveq #94,d0
 bsr row58
 moveq #0,d0
 move.b floor27,d0
 move.w #$1030,d1
 lea inventory18+120,a0
 jsr decimal.l
 bra.s .guard
.absent:
 bsr row58
.guard:
 moveq #95,d0
 bsr row58
 moveq #96,d0
 bsr row58
 moveq #97,d0
 bsr row58
 moveq #0,d0
 move.b guard82,d0
 move.w #$2030,d1
 lea inventory18+152,a0
 jsr decimal.l
 moveq #0,d0
 move.b sap27,d0
 lea inventory18+184,a0
 jmp decimal.l

gear59:
 lea inventory18,a3
 moveq #25,d0
 bsr row58
 moveq #26,d0
 bsr row58
 lea inventory18+32,a1
 jsr label131.l
 move.w weapon15,d0
 add.w d0,inventory18+44
 move.w armor15,d0
 add.w d0,inventory18+62
 moveq #27,d0
 cmpi.b #31,forge46
 blo.s .smith
 addq.w #1,d0
 cmpi.b #47,forge46
 bne.s .smith
 addq.w #1,d0
.smith:
 bsr row58
 moveq #0,d2
 moveq #30,d0
 cmpi.b #3,craft35
 blo.s .wand
 addq.w #1,d0
 moveq #2,d2
 cmpi.b #3,craft35
 beq.s .wand
 moveq #0,d2
 addq.w #1,d0
.wand:
 bsr row58
 moveq #33,d0
 add.b ring41,d0
 bsr row58
 cmpi.b #3,ring41
 bne.s .free
 moveq #38,d0
 bsr row58
 cmpi.w #4,bonekey
 bhs.s .royal
 moveq #39,d0
 bra.w row58
.free:
 blo.s .sum
 addq.w #3,d2
.sum:
 moveq #40,d0
 bsr row58
 add.w d2,inventory18+186
 cmpi.w #4,bonekey
 bhs.s .royal
 moveq #1,d0
 bra.w row58
.royal:
 moveq #41,d0
 bra.w row58

armor67:
 lea inventory18,a3
 moveq #42,d0
 bsr row58
 moveq #43,d0
 add.w campaign+36,d0
 bsr row58
 moveq #47,d0
 cmpi.w #3,hp
 bhs.s .cost
 moveq #52,d0
.cost:
 bsr row58
 moveq #48,d0
 bsr row58
 moveq #49,d0
 bsr row58
 moveq #50,d0
 cmpi.w #3,hp
 bhs.s .value
 moveq #53,d0
 bsr row58
 bra.s .done
.value:
 bsr row58
 moveq #0,d0
 move.w hp,d0
 move.w d0,d2
 divu.w #3,d0
 sub.w d0,d2
 lea inventory18+80,a0
 move.w #$3030,d1
 jsr decimal.l
 move.w d2,d0
 lea inventory18+176,a0
 move.w #$2030,d1
 jsr decimal.l
.done:
 moveq #51,d0
 bra.w row58
