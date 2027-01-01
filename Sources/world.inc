; Pixel Dungeon M5. La RAM de travail est indépendante de la carte.
S equ $100210
campaign equ $102000
terrain equ $103000
vision equ $103400
history equ campaign+800
rng equ $1002a0
combat equ $1002a4
gates equ S+88
mobs equ S+64
life equ S+72
; S est aussi la base des registres, noms explicites pour le pilote.
player equ S+2
depth equ S+4
hp equ S+6
money equ S+8
ticks equ S+10
flasks equ S+12
mode equ S+14
seed equ S+16
msg equ S+18
timer equ S+20
request equ S+30
dirty equ S+32
flags equ S+34
opened equ S+36
dead equ S+38
oldpos equ S+40
entrance equ S+44
exitpos equ S+46
phase equ S+48
action equ S+50
facing equ S+52
hurt equ S+54
chests equ S+80

; xorshift32. Retour d0, d1 détruit.
rand:
 move.l rng,d0
 move.l d0,d1
 lsl.l #8,d1
 lsl.l #5,d1
 eor.l d1,d0
 move.l d0,d1
 lsr.l #8,d1
 lsr.l #8,d1
 lsr.l #1,d1
 eor.l d1,d0
 move.l d0,d1
 lsl.l #5,d1
 eor.l d1,d0
 move.l d0,rng
 rts
record4:
 lea campaign+280,a0
 move.w depth,d0
 subq.w #1,d0
 mulu.w #20,d0
 adda.w d0,a0
 rts
archive:
 ifd CAMPAIGN207
 jsr retain207.l
 endif
 jsr purge51.l
 jsr clear49.l
 bsr record4
 move.w flags,2(a0)
 cmpi.w #1,depth
 bne.s .ordinary
 btst #0,opened+1
 beq.s .ordinary
 tst.w campaign+208
 bne.s .ordinary
 move.l #$00030001,campaign+208
 move.l #$80000003,campaign+212
 move.w #46,msg
.ordinary:
 move.w opened,(a0)
 move.w dead,d0
 or.b #128,d0
 move.b d0,4(a0)
 move.w pump,d0
 lsl.w #4,d0
 or.w beat,d0
 move.b d0,7(a0)
 move.l mobs,8(a0)
 move.l mobs+4,12(a0)
 move.b life+1,16(a0)
 move.b life+3,17(a0)
 move.b life+5,18(a0)
 move.b life+7,19(a0)
 move.w hp,campaign+64
 move.w money,campaign+66
 move.w flasks,campaign+68
 move.w flasks,campaign+202
 move.w #2,campaign+200
 move.w player,campaign+70
 move.w S+28,campaign+72
 move.w facing,campaign+74
 move.l combat,campaign+76
 rts
generate:
 cmpi.w #4,request
 beq.s .read51
 clr.l guard82
 clr.w aim51
 clr.w cool52
.read51:
 clr.w found45
 move.b d0,$300001
 cmpi.w #3,request
 bne.w .keep
 jsr clear205.l
 clr.w failcard
 lea campaign,a0
 move.w #207,d0
.zero:
 clr.l (a0)+
 dbra d0,.zero
 lea title3(pc),a0
 lea campaign,a1
 moveq #4,d0
.title:
 move.l (a0)+,(a1)+
 dbra d0,.title
 move.l #$00010001,campaign+192
 move.l #$50443638,campaign+20
 move.b #54,campaign+15
 move.l #$00060005,campaign+24
 move.l #$49523638,campaign+28
 move.w #$4d32,campaign+32
 move.w seed,campaign+34
 move.w S+120,job
 move.w S+122,hard
 bsr bonus5
 move.b #1,campaign+61
 ifd CAMPAIGN207
 ; The four prerecorded control scripts were authored for layout 10.
 move.b #10,layout34
 tst.w demo7
 bne.s .scripted207
 ifd NATURE207
 move.b #12,layout34
 else
 move.b #11,layout34
 endif
.scripted207:
 jsr reset207.l
 else
 move.b #10,layout34
 endif
 ; RegularLevel.nTraps: no new traps at depth one. Reuse the two spent
 ; flags so pre-M201 saves keep their original unresolved pressure plates.
 move.b #2,campaign+285
 move.b #2,campaign+286
 move.w #99,food
 bsr init9
 move.l #$9ab42017,combat
 move.w seed,d0
 eor.w d0,combat
.keep:
 cmpi.w #4,request
 beq.s .resume
 lea history,a0
 moveq #7,d0
.forget:
 clr.l (a0)+
 dbra d0,.forget
.resume:
 ifd CAMPAIGN207
 jsr fixed207.l
 endif
 bsr biome5
 move.w depth,d0
 move.b d0,campaign+60
 cmp.b campaign+61,d0
 bls.s .known
 move.b d0,campaign+61
.known:
 bsr record4
 move.w 2(a0),flags
 move.w (a0),opened
 moveq #0,d0
 move.b 4(a0),d0
 and.w #15,d0
 move.w d0,dead
 move.l campaign+28,d0
 move.l campaign+32,d1
 eor.l d1,d0
 move.w depth,d1
 subq.w #1,d1
 lsl.w #2,d1
 lea salts(pc),a0
 move.l (a0,d1.w),d1
 eor.l d1,d0
.base:
 move.l d0,rng
 bsr rand
 bsr rand
 lea terrain,a6
 move.l a6,a0
 move.w #255,d0
.wall:
 move.l #$04040404,(a0)+
 dbra d0,.wall
 lea gates,a0
 moveq #5,d0
.empty:
 clr.l (a0)+
 dbra d0,.empty
 ifd CAMPAIGN207
 cmpi.b #11,layout34
 ifd NATURE207
 blo.s .old
 else
 bne.s .old
 endif
 tst.w boss5
 bne.s .old
 cmpi.w #26,depth
 beq.s .old
 jsr floor207.l
 bra.w .hp
.old:
 endif
 lea centres(pc),a4
 moveq #8,d7
.rooms:
 move.w (a4)+,d6
 bsr rand
 ; M101. Le même tirage choisit le contour des six pièces latérales.
 cmpi.b #7,layout34
 blo.s .rect101
 move.w d7,d1
 andi.w #3,d1
 beq.s .rect101
 move.w d0,d1
 lsr.w #4,d1
 andi.w #3,d1
 beq.s .rect101
 lsl.w #3,d1
 lea shapes101-8(pc),a0
 adda.w d1,a0
 sub.w #96,d6
 moveq #6,d4
.row101:
 moveq #0,d5
 move.b (a0)+,d5
 bmi.s .skip101
 lea (a6,d6.w),a1
 suba.w d5,a1
 add.w d5,d5
.fill101:
 move.b #1,(a1)+
 dbra d5,.fill101
.skip101:
 add.w #32,d6
 dbra d4,.row101
 bra.s .done101
.rect101:
 moveq #2,d2
 btst #0,d0
 beq.s .l
 addq.w #1,d2
.l:
 moveq #2,d3
 btst #1,d0
 beq.s .r
 addq.w #1,d3
.r:
 sub.w d2,d6
 add.w d3,d2
 moveq #4,d4
 sub.w #64,d6
 btst #2,d0
 beq.s .u
 sub.w #32,d6
 addq.w #1,d4
.u:
 btst #3,d0
 beq.s .bot
 addq.w #1,d4
.bot:
 lea (a6,d6.w),a1
 move.w d2,d5
.fill:
 move.b #1,(a1)+
 dbra d5,.fill
 add.w #32,d6
 dbra d4,.bot
.done101:
 dbra d7,.rooms
 ; Kruskal sur les douze arêtes de la grille, puis quelques boucles.
 lea $100300,a4
 moveq #11,d7
.init:
 move.b d7,(a4,d7.w)
 move.b d7,16(a4,d7.w)
 dbra d7,.init
 moveq #11,d7
.shuffle:
 bsr rand
 move.w d7,d1
 addq.w #1,d1
 mulu.w d1,d0
 swap d0
 move.b (a4,d0.w),d1
 move.b (a4,d7.w),(a4,d0.w)
 move.b d1,(a4,d7.w)
 subq.w #1,d7
 bne.s .shuffle
 move.b #3,12(a4)
 lea ends(pc),a3
 moveq #11,d7
.pick:
 moveq #0,d2
 move.b (a4,d7.w),d2
 moveq #0,d3
 moveq #0,d4
 move.b (a3,d2.w),d3
 move.b 12(a3,d2.w),d4
 move.b 16(a4,d3.w),d3
 move.b 16(a4,d4.w),d4
 cmp.b d3,d4
 bne.s .join
 bsr rand
 ; Quatre cycles possibles après l'arbre de connexion. Conserver un
 ; passage caché hors des égouts et préserver le tirage des anciens plans.
 cmpi.b #8,layout34
 blo.s .classic102
 move.w region5,d1
 beq.s .classic102
 tst.b 12(a4)
 beq.s .skip
 lea rates102(pc),a0
 and.w #7,d0
 cmp.b (a0,d1.w),d0
 bhs.s .skip
 subq.b #1,12(a4)
 bra.s .link
.classic102:
 and.w #3,d0
 bne.s .skip
 bra.s .link
.join:
 moveq #8,d5
.union:
 cmp.b 16(a4,d5.w),d4
 bne.s .other
 move.b d3,16(a4,d5.w)
.other:
 dbra d5,.union
.link:
 bsr connect
.skip:
 dbra d7,.pick
 ; Petits bassins et herbe dans les salles. Les passages restent praticables.
 move.b d0,$300001
 lea centres(pc),a4
 moveq #8,d7
.green:
 move.w (a4)+,d6
 bsr rand
 moveq #2,d2
 btst #0,d0
 beq.s .grass
 moveq #9,d2
.grass:
 sub.w #66,d6
 btst #1,d0
 beq.s .west
 addq.w #3,d6
.west:
 btst #2,d0
 beq.s .north
 add.w #96,d6
.north:
 lea (a6,d6.w),a0
 move.b d2,(a0)
 move.b d2,1(a0)
 move.b d2,32(a0)
 btst #3,d0
 beq.s .small
 move.b d2,33(a0)
.small:
 dbra d7,.green
 ; Positions stables par étage, décalages de part et d'autre des centres.
 move.w #165,entrance
 move.w #825,exitpos
 btst #0,depth+1
 bne.s .entry
 move.w #825,entrance
 move.w #165,exitpos
.entry:
 ; Une sortie latérale ou en retrait évite le trajet systématique de centre à centre.
 bsr rand
 moveq #1,d2
 btst #0,d0
 beq.s .east
 moveq #-1,d2
.east:
 btst #1,d0
 beq.s .side
 add.w #32,d2
.side:
 add.w d2,exitpos
 move.w entrance,d0
 move.b #7,(a6,d0.w)
 move.w exitpos,d0
 move.b #8,(a6,d0.w)
 move.w entrance,player
 cmpi.w #2,request
 bne.s .arrival
 move.w exitpos,player
.arrival:
 move.w player,oldpos
 clr.w phase
 clr.w hurt
 clr.w S+42
 bsr rand
 move.w entrance,d2
 add.w #34,d2
 btst #4,d0
 beq.s .ch
 subq.w #4,d2
.ch:
 move.w d2,chests
 move.w #493,d3
 btst #5,d0
 beq.s .ch2
 addq.w #4,d3
.ch2:
 move.w d3,chests+2
 move.w opened,d0
 move.b #10,(a6,d2.w)
 btst #0,d0
 beq.s .c2
 move.b #11,(a6,d2.w)
.c2:
 move.b #10,(a6,d3.w)
 btst #1,d0
 beq.s .rats
 move.b #11,(a6,d3.w)
.rats:
 move.w entrance,d2
 sub.w #31,d2
 move.w d2,mobs
 move.w #495,mobs+2
 bsr rand
 move.w #175,mobs+4
 btst #2,d0
 beq.s .third
 move.w #815,mobs+4
.third:
 move.w #505,mobs+6
 cmpi.w #1,depth
 bne.s .hp
 clr.w mobs+6
.hp:
 moveq #0,d2
 move.w dead,d4
 lea mobs,a1
 lea life,a2
.alive:
 move.w #8,(a2)
 cmpi.w #3,depth
 blo.s .weak
 move.w #12,(a2)
 cmpi.w #4,depth
 bne.s .weak
 move.w #14,(a2)
.weak:
 btst d2,d4
 beq.s .next
 clr.w (a1)
 clr.w (a2)
.next:
 addq.l #2,a1
 addq.l #2,a2
 addq.w #1,d2
 cmpi.w #4,d2
 blo.s .alive
 bsr special5
 jsr seed49.l
 bsr record4
 clr.w pump
 clr.w beat
 btst #7,4(a0)
 beq.s .fresh
 moveq #0,d0
 move.b 7(a0),d0
 move.w d0,d1
 and.w #15,d1
 move.w d1,beat
 lsr.w #4,d0
 move.w d0,pump
 move.l 8(a0),mobs
 move.l 12(a0),mobs+4
 lea life,a1
 lea 16(a0),a0
 moveq #3,d1
.restore:
 move.b (a0)+,d0
 move.w d0,(a1)+
 dbra d1,.restore
.fresh:
 cmpi.w #4,request
 bne.s .done
 move.w campaign+70,player
 move.w player,oldpos
.done:
 ifd CAMPAIGN207
 jsr anchors207.l
 endif
 bsr extras5
 bsr traps4
 bsr well20
 bsr ghost21
 bsr init23
 clr.w swing31
 clr.l cause201
 clr.l fire201
 clr.w flight32
 ifd CAMPAIGN207
 tst.w liveMap207
 bne.s .skip25
 endif
 bsr init25
 jsr decorate34.l
 jsr feeling61.l
 ifd CAMPAIGN207
.skip25:
 endif
 jsr spawn62.l
 jsr spawn63.l
 jsr spawn64.l
 bsr restore26
 bsr init28
 jsr spawn35.l
 jsr spawn40.l
 jsr spawn46.l
 jsr spawn55.l
 bsr route5
 ifd CAMPAIGN207
 tst.w fall207
 beq.s .nofall
 jsr land207.l
.nofall:
 endif
 clr.w request
 move.w #1,dirty
 move.b d0,$300001
 rts

connect:
 ; d2 numéro d'arête, d0 et d3 préservés.
 move.w d2,d4
 add.w d4,d4
 lea roots(pc),a0
 move.w (a0,d4.w),d5
 moveq #1,d6
 cmpi.w #6,d2
 blo.s .horizontal
 moveq #32,d6
.horizontal:
 lea (a6,d5.w),a1
 ; M100. Deux coudes déterministes. Lecture du dernier tirage sans
 ; avancer le générateur. Pas transversal signé dans d3.
 movem.l d0/d3,-(sp)
 moveq #0,d3
 cmpi.b #6,layout34
 blo.s .straight100
 move.w rng+2,d0
 lsr.w d2,d0
 andi.w #3,d0
 beq.s .straight100
 cmpi.w #3,d0
 beq.s .straight100
 moveq #1,d3
 cmpi.w #1,d6
 bne.s .sign100
 moveq #32,d3
.sign100:
 cmpi.w #1,d0
 beq.s .straight100
 neg.w d3
.straight100:
 moveq #8,d1
.carve:
 adda.w d6,a1
 move.b #1,(a1)
 cmpi.w #6,d1
 bne.s .back100
 adda.w d3,a1
 move.b #1,(a1)
.back100:
 cmpi.w #2,d1
 bne.s .gate100
 suba.w d3,a1
 move.b #1,(a1)
.gate100:
 cmpi.w #4,d1
 bne.s .nodoor
 lea gates,a0
 move.l a1,d5
 sub.l a6,d5
 move.w d5,(a0,d4.w)
 move.b #5,(a1)
 move.w flags,d5
 btst d2,d5
 beq.s .nodoor
 move.b #6,(a1)
.nodoor:
 dbra d1,.carve
 movem.l (sp)+,d0/d3
 rts
rates102: dc.b 0,1,4,6,0,0
shapes101:
 dc.b 1,2,3,3,3,2,1,0
 dc.b 2,2,2,3,2,2,2,0
 dc.b $ff,3,3,3,3,3,$ff,0
salts: dc.l $0,$a73c51db,$73fa4631,$d0951387,$f260ce49,$b54cda56
 dc.l $5384540f,$f1bbcdc8,$8ff34781,$2e2ac13a,$cc623af3,$6a99b4ac
 dc.l $8d12e65,$a708a81e,$454021d7,$e3779b90,$81af1549,$1fe68f02
 dc.l $be1e08bb,$5c558274,$fa8cfc2d,$98c475e6,$36fbef9f,$d5336958
 dc.l $736ae311,$11a25cca
centres: dc.w 165,175,185,485,495,505,805,815,825
roots: dc.w 165,175,485,495,805,815,165,175,185,485,495,505
ends: dc.b 0,1,3,4,6,7,0,1,2,3,4,5
 dc.b 1,2,4,5,7,8,3,4,5,6,7,8
