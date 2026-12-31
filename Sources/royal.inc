; M68. Le stick arme le bond, A le confirme. Aucun cout en cas de refus.
skill68:
 clr.w S+118
 moveq #0,d0
 move.w S+116,d0
 clr.w S+116
 clr.w mode
 cmpi.w #3,hp
 blo.w low68
 cmpi.w #4,bonekey
 blo.w fail68
 cmpi.w #3,campaign+36
 beq.w wave69
 cmpi.w #1,campaign+36
 beq.w wave69
 cmpi.w #2,campaign+36
 beq.w smoke70
 tst.w campaign+36
 bne.w fail68
 sub.w #90,d0
 cmpi.w #39,d0
 bhi.w fail68
 divu.w #10,d0
 add.w d0,d0
 lea steps68(pc),a0
 move.w (a0,d0.w),d4
 move.w player,d3
 moveq #1,d5
.path:
 move.w d4,d2
 bsr canwalk
 tst.w d0
 bne.s fail68
 lea vision,a0
 tst.b (a0,d2.w)
 beq.s fail68
 move.w d2,d3
 dbra d5,.path
 lea terrain,a0
 cmpi.b #1,(a0,d3.w)
 bne.s fail68
 move.w d3,player
 move.w d3,oldpos
 clr.w phase
 move.w #396,d0
pay68:
 moveq #0,d1
 move.w hp,d1
 divu.w #3,d1
 record205 13,d1
 sub.w d1,hp
 bra.w spend21
steps68: dc.w -32,32,-1,1
fail68:
 move.w #397,d0
 bra.w say21
low68:
 move.w #398,d0
 bra.w say21

; M69. Un front de feu unique. L'evenement 9 retient la riposte de ce tour.
wave69:
 tst.w boss5
 bne.w empty69
 tst.w charm17
 bne.w held69
 moveq #0,d7
 moveq #0,d3
 lea mobs,a2
 lea life,a3
 lea vision,a4
.loop:
 move.w (a2,d3.w),d4
 beq.s .next
 tst.b (a4,d4.w)
 beq.s .next
 addq.w #1,d7
 move.w d4,S+56
 bsr interrupt52
 move.w d3,d2
 lsr.w #1,d2
 moveq #12,d1
 add.w d2,d1
 move.w flags,d0
 moveq #0,d6
 bclr d1,d0
 beq.s .awake71
 moveq #2,d6
.awake71:
 move.w d0,flags
 moveq #12,d5
 cmpi.w #3,job
 bne.s .strike71
 bsr blades71
.strike71:
 sub.w d5,(a3,d3.w)
 bhi.s .next
 clr.w (a3,d3.w)
 clr.w (a2,d3.w)
 move.w dead,d0
 bset d2,d0
 move.w d0,dead
 addq.w #2,money
.next:
 addq.w #2,d3
 cmpi.w #8,d3
 blo.s .loop
 tst.w d7
 beq.s empty69
 cmpi.w #3,job
 bne.s .mage
 move.w S+56,target32
 clr.w seed80
 move.w #18,flight32
 move.w #10,S+42
 move.w #413,d0
 bra.w pay68
.mage:
 move.w #9,event4
 move.w #10,S+42
 move.w #401,d0
 bra.w pay68
empty69:
 move.w #402,d0
 bra.w say21
held69:
 move.w #193,d0
 bra.w say21

; M71. Degats d'une frappe de la chasseuse, bonus de surprise dans d6.
blades71:
 move.w S+28,d5
 and.w #1,d5
 addq.w #4,d5
 add.w d6,d5
 add.w campaign+114,d5
 tst.w campaign+116
 bne.s .end
 add.w weapon15,d5
 tst.w blade
 beq.s .forge
 addq.w #3,d5
.forge:
 cmpi.b #31,forge46
 bne.s .end
 addq.w #2,d5
.end:
 rts

; M70. Le voleur peut traverser deux cases occupees mais aucun mur.
smoke70:
 sub.w #90,d0
 cmpi.w #39,d0
 bhi.s .bad
 divu.w #10,d0
 add.w d0,d0
 lea steps68(pc),a0
 move.w (a0,d0.w),d4
 move.w player,d3
 moveq #1,d5
 lea terrain,a0
.air:
 add.w d4,d3
 cmpi.b #4,(a0,d3.w)
 beq.s .bad
 cmpi.b #5,(a0,d3.w)
 beq.s .bad
 dbra d5,.air
 move.w d4,d2
 bsr canwalk
 tst.w d0
 bne.s .bad
 lea vision,a0
 tst.b (a0,d2.w)
 beq.s .bad
 lea terrain,a0
 cmpi.b #1,(a0,d2.w)
 bne.s .bad
 move.w d2,player
 move.w d2,oldpos
 clr.w phase
 clr.w aim51
 move.w #9,event4
 move.w #409,d0
 bra.w pay68
.bad:
 move.w #410,d0
 bra.w say21

