; Lancer de rayons entiers, les murs extérieurs arrêtent chaque rayon.
sight:
 ifd CAMPAIGN207
 movem.l d0-d3/a0-a2,-(sp)
 jsr occupy207.l
 movem.l (sp)+,d0-d3/a0-a2
 endif
 lea vision,a0
 move.w #255,d0
.zero:
 clr.l (a0)+
 dbra d0,.zero
 lea vision,a1
 lea terrain,a2
 move.w player,d6
 move.b #1,(a1,d6.w)
 jsr rays64.l
.ray:
 move.w (a3)+,d7
 bmi.s .finish
.point:
 move.w (a3)+,d0
 add.w d6,d0
 move.b #1,(a1,d0.w)
 move.b (a2,d0.w),d1
 cmp.b #4,d1
 beq.s .block
 cmp.b #5,d1
 beq.s .block
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .visible207
 cmp.b #12,d1
 beq.s .block
.visible207:
 endif
 dbra d7,.point
 bra.s .ray
.block:
 add.w d7,d7
 adda.w d7,a3
 bra.s .ray
.finish:
 rts

; Les rats n'agissent qu'une fois par action consommée.
monsters:
 jsr begin204.l
.slice:
 lea mobs,a4
 moveq #3,d7
.m:
 btst d7,due204+1
 beq.w .next
 cmpi.w #2,d7
 bne.s .usual51
 cmpi.w #22,depth
 blo.s .usual51
 cmpi.w #24,depth
 bhi.s .usual51
 jsr shoot51.l
 tst.w hp
 beq.w .end51
 bra.w .next
.usual51:
 move.w (a4),d3
 beq.w .next
 lea vision,a1
 tst.b (a1,d3.w)
 bne.s .visible191
 ; En défi, les survivants hors champ rejoignent le point d'arrivée.
 tst.w amulet
 beq.w .next
 tst.w hard
 beq.w .next
 cmpi.b #10,layout34
 blo.w .next
 jsr wake49.l
 bne.w .next
 lea call191.l,a0
 moveq #0,d0
 move.b (a0,d3.w),d0
 beq.w .next
 moveq #-32,d2
 cmpi.w #1,d0
 beq.s .try191
 moveq #32,d2
 cmpi.w #2,d0
 beq.s .try191
 moveq #-1,d2
 cmpi.w #4,d0
 beq.s .try191
 moveq #1,d2
.try191:
 bsr canwalk
 bne.w .next
 cmp.w player,d2
 beq.w .next
 bra.w .move
.visible191:
 jsr wake49.l
 bne.w .next
 move.w player,d4
 move.w d3,d0
 and.w #31,d0
 move.w d4,d1
 and.w #31,d1
 sub.w d0,d1
 and.w #$ffe0,d4
 move.w d3,d0
 and.w #$ffe0,d0
 sub.w d0,d4
 moveq #0,d5
 tst.w d1
 beq.s .dy
 moveq #1,d5
 tst.w d1
 bpl.s .dy
 neg.w d1
 neg.w d5
.dy:
 moveq #0,d6
 tst.w d4
 beq.s .near
 moveq #32,d6
 tst.w d4
 bpl.s .near
 neg.w d4
 neg.w d6
.near:
 cmp.w #1,d1
 bhi.w .pursue
 cmp.w #32,d4
 bhi.w .pursue
 ; Interdire la diagonale entre deux obstacles pour les deux camps.
 tst.w d5
 beq.s .bite
 tst.w d6
 beq.s .bite
 move.w d5,d2
 bsr canwalk
 beq.s .bite
 move.w d6,d2
 bsr canwalk
 bne.w .next
.bite:
 jsr swing204.l
 jsr roll205.l
 beq.w .next
 move.w combat+2,d0
 mulu.w #25173,d0
 add.w #13849,d0
 move.w d0,combat+2
 lsr.w #8,d0
 and.w #1,d0
 addq.w #1,d0
 cmpi.w #6,campaign+24
 beq.s .announce
 move.w #9,hurt
.announce:
 cmpi.w #95,timer
 bne.s .regular30
 cmpi.w #223,msg
 beq.s .sword
 cmpi.w #258,msg
 blo.s .regular30
 cmpi.w #261,msg
 bls.s .sword
.regular30:
 cmpi.w #84,timer
 bne.s .warn
 cmpi.w #2,msg
 beq.s .sword
 cmpi.w #4,msg
 beq.s .sword
.warn:
 move.w #21,msg
 move.w #45,timer
.sword:
 tst.w campaign+214
 beq.s .damage
 subq.w #1,campaign+214
 move.w #47,msg
 move.w #60,timer
 bra.w .next
.damage:
 cmpi.w #6,campaign+24
 beq.s .modern206
 cmpi.w #3,depth
 blo.s .base
 tst.w mail4
 bne.s .base
 addq.w #1,d0
.base:
 move.w region5,d1
 addq.w #1,d1
 lsr.w #1,d1
 add.w d1,d0
 cmpi.w #4,bonekey
 blo.s .plain72
 subq.w #1,d0
.plain72:
 bsr protect15
 bra.s .earth
.modern206:
 jsr melee206.l
 beq.w .next
.earth:
 bsr absorb82
 beq.w .next
 bsr hit23
 move.w #9,hurt
 move.w #601,pending201
 record205 43,d0
 sub.w d0,hp
 bhi.s .next
 clr.w hp
 move.w #2,mode
 rts
.pursue:
 ; M121. Vol en diagonale, sans franchir deux angles fermes.
 bsr flying122
 bne.s .axes
 tst.w d5
 beq.s .axes
 tst.w d6
 beq.s .axes
 move.w d5,d2
 bsr canwalk
 beq.s .flight
 move.w d6,d2
 bsr canwalk
 bne.s .axes
.flight:
 move.w d5,d2
 add.w d6,d2
 bsr canwalk
 beq.s .move
.axes:
 ; Priorité à l'axe le plus long, puis essai du second.
 lsl.w #5,d1
 cmp.w d4,d1
 bhs.s .horizontal
 exg d5,d6
.horizontal:
 move.w d5,d2
 bsr canwalk
 beq.s .move
 move.w d6,d2
 bsr canwalk
 beq.s .move
 bsr flank123
 bne.s .next
.move:
 jsr walk204.l
 bsr flying122
 beq.s .next
 bsr snare113
 bsr mob27
 tst.w hp
 ble.w revive
.next:
 addq.l #2,a4
 dbra d7,.m
 jsr again204.l
 bne.w .slice
.end51:
 rts
; M123. Le gnoll aligne peut contourner un obstacle par un flanc
; qui offre aussi une case d'avance. Aucune diagonale gratuite.
flank123:
 cmpi.w #3,depth
 bne.s .no
 tst.w d6
 bne.s .no
 tst.w d7
 bne.s .direction
 tst.w mimic23
 bne.s .no
.direction:
 moveq #1,d4
 move.w d5,d0
 and.w #1,d0
 beq.s .first
 moveq #32,d4
.first:
 bsr.s .test
 beq.s .yes
 neg.w d4
.test:
 move.w (a4),d3
 move.w d4,d2
 bsr canwalk
 bne.s .no
 move.w d2,d3
 move.w d5,d2
 bsr canwalk
 bne.s .no
 move.w d3,d2
 move.w (a4),d3
 moveq #0,d0
.yes:
 rts
.no:
 moveq #1,d0
 rts

; Z si chauve-souris. Le quatrième emplacement peut être un mimique.
flying122:
 cmpi.w #2,region5
 bne.s .end
 tst.w d7
 bne.s .yes
 tst.w mimic23
 rts
.yes:
 moveq #0,d0
.end:
 rts

canwalk:
 tst.w d2
 beq.s .no
 add.w d3,d2
 lea terrain,a0
 move.b (a0,d2.w),d0
 cmp.b #4,d0
 beq.s .no
 cmp.b #5,d0
 ifd CAMPAIGN207
 bne.s .past207
 tst.w liveMap207
 beq.s .no
.past207:
 else
 beq.s .no
 endif
 cmp.b #12,d0
 beq.s .no
 cmp.w entrance,d2
 beq.s .no
 cmp.w exitpos,d2
 beq.s .no
 cmp.w mobs,d2
 beq.s .no
 cmp.w mobs+2,d2
 beq.s .no
 cmp.w mobs+4,d2
 beq.s .no
 cmp.w mobs+6,d2
 beq.s .no
 moveq #0,d0
 rts
.no:
 moveq #1,d0
 rts

update:
 cmpi.w #120,timer
 bhs.s .hold
 clr.w failcard
.hold:
 tst.w S+118
 beq.s .normal
 move.w mode,-(sp)
 bsr manage
 move.w (sp)+,d0
 cmpi.w #30,msg
 blo.s .normal
 cmpi.w #38,msg
 bhi.s .normal
 move.w d0,d1
 cmpi.w #4,d1
 beq.s .restore
 cmpi.w #2,d1
 bne.s .normal
.restore:
 move.w d1,mode
.normal:
 tst.w request
 beq.s .here
 move.w #1,pending6
 bsr generate
.here:
 cmpi.w #1,mode
 bne.s .ready73
 move.w S+116,d0
 cmp.w last73,d0
 beq.s .ready73
 move.w #1,dirty
.ready73:
 tst.w dirty
 beq.s .end
 bsr tick64
 bsr sight
 tst.w action
 beq.s .still
 clr.w action
 bsr actions9
 ifd CAMPAIGN207
 jsr occupy207.l
 endif
.still:
 cmpi.w #4,mode
 beq.s .menu
 jsr archive53.l
.menu:
 bsr prepare
 tst.w pending6
 beq.s .ready
 clr.w pending6
 tst.w mode
 bne.s .ready
 tst.w demo7
 bne.s .ready
 bsr checkpoint6
.ready:
 clr.w dirty
 move.w #1,upload
.end:
 rts
