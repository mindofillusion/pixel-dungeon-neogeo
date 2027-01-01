; PD68 M5
job equ campaign+36
hard equ campaign+38
amulet equ campaign+40
blessing equ campaign+42
relics equ campaign+44
boss5 equ S+112
region5 equ $1002d4
skin5 equ $1002d6
bonus5:
 cmpi.w #2,job
 bne.s .ranger
 move.w #45,money
.ranger:
 cmpi.w #3,job
 bne.s .done
 move.w #5,flasks
.done:
 rts

biome5:
 move.w depth,d0
 subq.w #1,d0
 and.l #65535,d0
 divu.w #5,d0
 cmp.w #4,d0
 bls.s .ok
 moveq #4,d0
.ok:
 move.w d0,region5
 mulu.w #20,d0
 move.w d0,skin5
 clr.w boss5
 move.w depth,d0
 and.l #65535,d0
 divu.w #5,d0
 move.w d0,d1
 swap d0
 tst.w d0
 bne.s .done
 move.w d1,boss5
.done:
 rts
special5:
 cmpi.w #26,depth
 beq.w temple5
 cmpi.w #21,depth
 beq.s .safe
 tst.w boss5
 beq.s .ordinary
 bsr arena
 move.w boss5,d0
 subq.w #1,d0
 mulu.w #4,d0
 add.w d0,life
 cmpi.w #2,request
 bne.s .ordinary
 move.w exitpos,player
 move.w player,oldpos
.ordinary:
 rts
.safe:
 clr.l mobs
 clr.l mobs+4
 clr.l life
 clr.l life+4
 rts
extras5:
 cmpi.w #26,depth
 beq.s .done
 tst.w boss5
 beq.s .shop
 move.w boss5,d0
 add.w #81,d0
 bra.s .label
.shop:
 cmpi.w #6,depth
 beq.s .place
 cmpi.w #11,depth
 beq.s .place
 cmpi.w #16,depth
 beq.s .place
 cmpi.w #21,depth
 bne.s .done
.place:
 bsr known10
 ifd CAMPAIGN207
 move.w store207,d0
 lea terrain,a0
 else
 move.w entrance,d0
 subq.w #1,d0
 lea terrain,a0
 endif
 move.b #27,(a0,d0.w)
 moveq #72,d0
.label:
 cmpi.w #4,request
 beq.s .done
 bsr notice4
.done:
 rts
temple5:
 lea terrain,a0
 move.w #255,d0
.wall:
 move.l #$04040404,(a0)+
 dbra d0,.wall
 lea terrain+33,a0
 moveq #6,d0
.row:
 moveq #6,d1
.col:
 moveq #9,d2
 tst.w d0
 beq.s .lava
 tst.w d1
 beq.s .lava
 cmp.w #6,d1
 beq.s .lava
 cmp.w #6,d0
 beq.s .lava
 moveq #1,d2
.lava:
 move.b d2,(a0)+
 dbra d1,.col
 lea 25(a0),a0
 dbra d0,.row
 move.w #228,entrance
 move.w #228,player
 move.w #228,oldpos
 move.w #132,exitpos
 move.b #7,terrain+228
 move.b #12,terrain+131
 move.b #12,terrain+133
 move.b #28,terrain+132
 tst.w amulet
 beq.s .new
 move.b #29,terrain+132
.new:
 clr.l chests
 lea gates,a1
 moveq #5,d0
.clear:
 clr.l (a1)+
 dbra d0,.clear
 clr.l mobs
 clr.l mobs+4
 clr.l life
 clr.l life+4
 cmpi.w #4,request
 beq.s .end
 moveq #67,d0
 bra.w notice4
.end:
 rts

take5:
 tst.w amulet
 bne.s .taken
 move.w #1,amulet
 move.l #$00040001,campaign+216
 move.b #29,terrain+132
 move.w maxhp11,hp
 move.w #99,food
 clr.w level9
 clr.l clock9
 clr.w acid
 bsr route5
 moveq #68,d0
 tst.w hard
 beq.s .notify192
 cmpi.b #10,layout34
 blo.s .notify192
 move.w #585,d0
.notify192:
 bra.w notice4
.taken:
 moveq #71,d0
 bra.w notice4
trade5:
 rts
quest5:
 move.w player,d0
 cmp.w chests+2,d0
 bne.s .end
 cmpi.w #7,depth
 beq.s .grant
 cmpi.w #12,depth
 beq.s .grant
 cmpi.w #17,depth
 bne.s .end
.grant:
 addq.w #1,relics
 moveq #75,d0
 cmpi.w #3,relics
 bne.w notice4
 move.w #1,blessing
 moveq #76,d0
 bra.w notice4
.end:
 rts
reward5:
 clr.w acid
 add.w #12,hp
 move.w maxhp11,d0
 cmp.w hp,d0
 bhs.s .rest
 move.w d0,hp
.rest:
 bsr supply9
 cmpi.w #99,flasks
 bhs.s .full
 addq.w #1,flasks
.full:
 rts

; Champ de directions vers la remontée. File de 1024 mots, chaque case
; est insérée au plus une fois. La logique Rust exécute les pas ordinaires.
call191 equ $106c00
route5:
 tst.w amulet
 beq.w .end
 move.b d0,$300001
 tst.w hard
 beq.s .hero
 cmpi.b #10,layout34
 blo.s .hero
 tst.w boss5
 bne.s .hero
 move.l mobs,d0
 or.l mobs+4,d0
 beq.s .hero
 ; L'appel part de l'escalier par lequel le héros remonte.
 lea call191,a1
 move.w exitpos,d0
 bsr.s .fill
.hero:
 lea $106000,a1
 move.w entrance,d0
.fill:
 move.w d0,-(sp)
 move.l a1,-(sp)
 move.w #255,d0
.zero:
 clr.l (a1)+
 dbra d0,.zero
 movea.l (sp)+,a1
 lea $106400,a2
 move.l a2,a3
 lea terrain,a4
 move.w (sp),d0
 move.w d0,(a3)+
 move.b #16,(a1,d0.w)
.loop:
 cmpa.l a3,a2
 beq.s .stop
 move.w (a2)+,d1
 move.b d1,$300001
 move.w d1,d0
 sub.w #32,d0
 moveq #2,d2
 bsr.s .visit
 move.w d1,d0
 add.w #32,d0
 moveq #1,d2
 bsr.s .visit
 move.w d1,d0
 subq.w #1,d0
 moveq #8,d2
 bsr.s .visit
 move.w d1,d0
 addq.w #1,d0
 moveq #4,d2
 bsr.s .visit
 bra.s .loop
.stop:
 move.w (sp)+,d0
 clr.b (a1,d0.w)
.end:
 rts
.visit:
 tst.b (a1,d0.w)
 bne.s .skip
 cmpi.b #4,(a4,d0.w)
 beq.s .skip
 cmpi.b #12,(a4,d0.w)
 beq.s .skip
 move.b d2,(a1,d0.w)
 move.w d0,(a3)+
.skip:
 rts

peaceful5:
 ifd CAMPAIGN207
 tst.w liveMap207
 bne.w search25
 endif
 rts
bosslabel5:
 tst.w english170
 beq.s .names177
 cmpi.w #4,boss5
 bne.s .names177
 move.l #$004b004e,(a0)+
 move.w #$0047,(a0)+
 rts
.names177:
 lea names5(pc),a1
 move.w boss5,d0
 mulu.w #6,d0
 adda.w d0,a1
 move.l (a1)+,(a0)+
 move.w (a1),(a0)+
 rts
names5:
 dc.w 0,0,0,$47,$4f,$4f,$54,$45,$4e,$44,$4d,$33,$52,$4f,$49,$59,$4f,$47

