; Lancer de rayons entiers, les murs extérieurs arrêtent chaque rayon.
sight:
 lea vision,a0
 move.w #255,d0
.zero:
 clr.l (a0)+
 dbra d0,.zero
 lea vision,a1
 lea terrain,a2
 move.w player,d6
 move.b #1,(a1,d6.w)
 bsr rays64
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
 lea mobs,a4
 moveq #3,d7
.m:
 cmpi.w #2,d7
 bne.s .usual51
 cmpi.w #22,depth
 blo.s .usual51
 cmpi.w #24,depth
 bhi.s .usual51
 bsr shoot51
 tst.w hp
 beq.w .end51
 bra.w .next
.usual51:
 move.w (a4),d3
 beq.w .next
 lea vision,a1
 tst.b (a1,d3.w)
 beq.w .next
 bsr wake49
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
 move.w combat+2,d0
 mulu.w #25173,d0
 add.w #13849,d0
 move.w d0,combat+2
 lsr.w #8,d0
 and.w #1,d0
 addq.w #1,d0
 move.w #9,hurt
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
 bsr absorb82
 beq.w .next
 bsr hit23
 sub.w d0,hp
 bhi.s .next
 clr.w hp
 move.w #2,mode
 rts
.pursue:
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
 bne.s .next
.move:
 bsr crab17
 bsr mob27
.next:
 addq.l #2,a4
 dbra d7,.m
.end51:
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
.still:
 cmpi.w #4,mode
 beq.s .menu
 bsr archive53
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
