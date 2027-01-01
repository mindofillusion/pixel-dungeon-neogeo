buffer equ $104000
upload equ $1002b0
baseX equ $1002b2
baseY equ $1002b4
fromX equ $1002b6
fromY equ $1002b8
toX equ $1002ba
toY equ $1002bc
heroX equ $1002be
heroY equ $1002c0
panel equ $104500
; d0 = case. d1,d2 = origine de la caméra dans le 32x32.
camera:
 move.w d0,d1
 and.w #31,d1
 sub.w #9,d1
 bpl.s .xpos
 moveq #0,d1
.xpos:
 cmpi.w #11,d1
 bls.s .xok
 moveq #11,d1
.xok:
 move.w d0,d2
 lsr.w #5,d2
 subq.w #5,d2
 bpl.s .ypos
 moveq #0,d2
.ypos:
 cmpi.w #19,d2
 bls.s .end
 moveq #19,d2
.end:
 rts

prepare:
 clr.w count43
 clr.w count44
 bsr minimap
 tst.w mode
 beq.s .world
 lea $24000.l,a0
 tst.w english170
 beq.s .panels175
 lea $72000.l,a0
.panels175:
 move.w mode,d0
 subq.w #1,d0
 cmpi.w #3,d0
 bne.s .old85
 lea $54000.l,a0
 tst.w english170
 beq.s .fr170
 lea $56000.l,a0
.fr170:
 move.w S+120,d0
 and.w #3,d0
.old85:
 mulu.w #1092,d0
 adda.l d0,a0
 lea buffer,a1
 move.w #272,d1
.copy:
 move.l (a0)+,(a1)+
 dbra d1,.copy
 cmpi.w #1,mode
 beq.w footer73
 rts
.world:
 jsr discover45.l
 move.w player,d0
 bsr camera
 move.w d1,toX
 move.w d2,toY
 move.w d1,baseX
 move.w d2,baseY
 tst.w phase
 beq.s .fixed
 move.w oldpos,d0
 bsr camera
.fixed:
 move.w d1,fromX
 move.w d2,fromY
 cmp.w baseX,d1
 bge.s .x
 move.w d1,baseX
.x:
 cmp.w baseY,d2
 bge.s .y
 move.w d2,baseY
.y:
 lea history,a4
.first:
 lea vision,a2
 lea terrain,a3
 lea buffer,a1
 move.w baseY,d7
 lsl.w #5,d7
 add.w baseX,d7
 moveq #20,d6
.column:
 move.w d7,d5
 moveq #12,d4
.row:
 moveq #0,d0
 moveq #32,d1
 tst.b (a2,d5.w)
 beq.w .dark
 move.b (a3,d5.w),d0
 ifd SEWERS207
 tst.w liveMap207
 beq.s .oldLook
 cmpi.w #4,depth
 bhi.s .oldLook
 ifd NATURE207
 cmpi.b #2,d0
 beq.s .sewer
 endif
 cmpi.b #1,d0
 beq.s .sewer
 cmpi.b #4,d0
 bne.s .oldLook
.sewer:
 bsr.w sewerTile207
 bra.s .remember
.oldLook:
 endif
 ; Variantes graphiques stables, indépendantes du terrain de collision.
 move.w d5,d2
 mulu.w #197,d2
 lsr.w #5,d2
 and.w #7,d2
 cmpi.b #4,d0
 bne.s .floor
 tst.w d2
 bne.s .remember
 moveq #18,d0
 bra.s .remember
.floor:
 cmpi.b #1,d0
 bne.s .plants
 tst.w d2
 bne.s .remember
 moveq #16,d0
 bra.s .remember
.plants:
 cmpi.b #2,d0
 bne.s .remember
 btst #1,d2
 beq.s .remember
 moveq #17,d0
.remember:
 jsr plate201.l
 move.w d5,d2
 bsr bit4
 bset d3,(a4,d2.w)
 cmp.w mobs,d5
 beq.s .rat
 cmp.w mobs+2,d5
 beq.s .rat
 cmp.w mobs+4,d5
 beq.s .rat
 cmp.w mobs+6,d5
 bne.w .store
.rat:
 tst.w d5
 beq.w .store
 tst.w boss5
 beq.s .smallrat
 cmp.w mobs,d5
 beq.s .chief12
 moveq #30,d0
 cmpi.w #4,boss5
 beq.w .store
 moveq #31,d0
 cmp.w mobs+2,d5
 beq.w .store
 moveq #3,d0
 bra.w .store
.chief12:
 moveq #19,d0
 tst.w pump
 beq.s .hit
 moveq #20,d0
.hit:
 tst.w S+42
 beq.w .store
 moveq #21,d0
 bra.w .store
.smallrat:
 tst.w mimic23
 beq.s .ordinary23
 cmp.w mobs+6,d5
 bne.s .ordinary23
 moveq #31,d0
 bra.w .common
.ordinary23:
 cmp.w mobs+2,d5
 bne.s .others51
 cmpi.w #22,depth
 blo.s .others51
 cmpi.w #24,depth
 bhi.s .others51
 move.w #$d900,d1
 move.w #284,d0
 btst #5,flags
 bne.w .put5
 move.w #283,d0
 tst.w S+42
 beq.s .idle51
 cmp.w S+56,d5
 beq.w .put5
.idle51:
 move.w #282,d0
 tst.w aim51
 bne.w .put5
 subq.w #1,d0
 bra.w .put5
.others51:
 moveq #13,d0
 cmpi.w #3,depth
 blo.s .flashing
 moveq #22,d0
 cmpi.w #3,depth
 beq.s .flashing
 moveq #23,d0
.flashing:
 tst.w S+42
 beq.w .store
 cmp.w S+56,d5
 bne.s .store
 cmpi.w #13,d0
 beq.s .redrat
 addq.w #4,d0
 bra.w .store
.redrat:
 moveq #14,d0
 bra.w .store
.dark:
 move.w d5,d2
 bsr bit4
 btst d3,(a4,d2.w)
 beq.s .unknown
 move.b (a3,d5.w),d0
 ifd SEWERS207
 tst.w liveMap207
 beq.s .unknown
 cmpi.w #4,depth
 bhi.s .unknown
 bsr.w sewerTile207
 endif
.unknown:
 moveq #64,d1
.store:
 cmpi.w #6425,d0
 bne.s .regular201
 move.w #$8e00,d1
 bra.w .put5
.regular201:
 ifd CAMPAIGN207
 cmpi.w #36,d0
 bne.s .solid207
 tst.w liveMap207
 beq.s .regular207
 lea fuel207,a6
 cmpi.b #2,(a6,d5.w)
 bne.s .regular207
 move.w #6520,d0
 bra.s .palette207
.solid207:
 cmpi.w #12,d0
 bne.s .regular207
 tst.w liveMap207
 beq.s .regular207
 lea holes207,a6
 move.w region5,d0
 tst.b (a6,d5.w)
 beq.s .barrier207
 addq.w #5,d0
 bra.s .key207
.barrier207:
 lea fuel207,a6
 tst.b (a6,d5.w)
 beq.s .key207
 addi.w #10,d0
 cmpi.b #11,(a6,d5.w)
 bne.s .key207
 addq.w #5,d0
.key207:
 addi.w #6500,d0
.palette207:
 move.w #$8f00,d1
 bra.w .put5
.regular207:
 endif
 tst.w mode
 bne.s .plot79
 cmpi.w #36,S+116
 blo.s .plot79
 cmp.w cursor79,d5
 bne.s .plot79
 move.w #288,d0
 move.w #$0200,d1
 bra.w .put5
.plot79:
 cmp.w pos27,d5
 bne.s .plain27
 move.b depth+1,d2
 cmp.b floor27,d2
 bne.s .plain27
 cmpi.w #32,d1
 bne.s .plain27
 moveq #0,d0
 move.b plant27,d0
 cmpi.w #3,d0
 bne.s .common82
 move.w #290,d0
 move.w #$fa00,d1
 bra.w .put5
.common82:
 move.w d0,d1
 add.w #247,d1
 lsl.w #8,d1
 add.w #144,d0
 bra.w .put5
.plain27:
 cmpi.w #12,d0
 bne.s .plank110
 cmpi.w #26,depth
 beq.s .old110
 move.w #3431,d0
 bra.s .color110
.plank110:
 cmpi.w #44,d0
 blo.s .old110
 add.w #3388,d0
.color110:
 cmpi.w #32,d1
 beq.s .lit110
 move.w #$fd00,d1
 bra.w .put5
.lit110:
 move.w #$fc00,d1
 bra.w .put5
.old110:
 cmpi.w #43,d0
 bne.s .regular64
 move.w #287,d0
 move.w #$fa00,d1
 bra.w .put5
.regular64:
 cmpi.w #42,d0
 bne.s .regular63
 move.w #286,d0
 move.w #$fa00,d1
 bra.w .put5
.regular63:
 cmpi.w #41,d0
 bne.s .regular62
 move.w #145,d0
 move.w #$f800,d1
 bra.w .put5
.regular62:
 cmpi.w #40,d0
 bne.s .lower55
 move.w #285,d0
 move.w #$fe00,d1
 bra.w .put5
.lower55:
 cmpi.w #38,d0
 blo.s .normal46
 move.w #$fe00,d1
 cmpi.w #38,d0
 beq.s .npc46
 move.w #$ff00,d1
.npc46:
 add.w #234,d0
 bra.w .put5
.normal46:
 cmpi.w #36,d0
 blo.s .under40
 add.w #154,d0
 move.w #$ff00,d1
 bra.w .put5
.under40:
 cmpi.w #33,d0
 blo.s .cook35
 move.w #$fe00,d1
 cmpi.w #33,d0
 beq.s .npc35
 move.w #$ff00,d1
.npc35:
 add.w #132,d0
 bra.w .put5
.cook35:
 cmpi.w #32,d0
 bne.s .next28
 move.w #147,d0
 move.w #$fa00,d1
 bra.w .put5
.next28:
 ifd SINK207
 cmpi.w #18,d0
 bne.s .water207
 tst.w liveMap207
 beq.s .dry44
 cmpi.w #4,depth
 bhi.s .dry44
 jsr collect44.l
 bra.s .dry44
.water207:
 endif
 cmpi.w #9,d0
 bne.s .dry44
 jsr collect44.l
.dry44:
 ifd ROOMS207
 cmpi.w #1,d0
 bne.s .normalFloor
 tst.w liveMap207
 beq.s .normalFloor
 cmpi.w #4,depth
 bhi.s .normalFloor
 lea sewerPlane207,a6
 cmpi.b #14,(a6,d5.w)
 bne.s .normalFloor
 addq.w #1,d1
 lsl.w #8,d1
 move.w #6541,d0
 bra.w .put5
.normalFloor:
 endif
 tst.w skin5
 beq.s .common
 cmpi.w #32,d1
 bne.w .dark201
 lea mapping5(pc),a6
 moveq #0,d2
 move.b (a6,d0.w),d2
 beq.s .common
 add.w skin5,d2
 add.w #124,d2
 move.w d2,d1
 lsl.w #8,d1
 move.w d2,d0
 sub.w #103,d0
 bra.s .put5
.common:
 add.w d0,d1
 lsl.w #8,d1
 add.w #9,d0
.put5:
 move.w d0,(a1)+
 move.w d1,(a1)+
 add.w #32,d5
 dbra d4,.row
 addq.w #1,d7
 dbra d6,.column
 jsr halo161.l
 jsr tint39.l
 jmp locate43.l

 ; Keep unknown tiles black. Only replace remembered static terrain.
.dark201:
 cmpi.w #18,d0
 bhi.w .common
 lea shades201(pc),a6
 moveq #0,d2
 move.b (a6,d0.w),d2
 beq.w .common
 add.w region5,d2
 subq.w #1,d2
 move.w d2,d1
 lsl.w #8,d1
 moveq #0,d2
 lea mapping5(pc),a6
 move.b (a6,d0.w),d2
 add.w skin5,d2
 add.w #21,d2
 move.w d2,d0
 bra.w .put5
 ifd SEWERS207
 ; Check both the current terrain and its initial variant. Never cover
 ; a newly placed object, a revealed passage or an inactive plate.
sewerTile207:
 lea sewerPlane207,a6
 ifd NATURE207
 cmpi.b #12,layout34
 bne.s .classic
 cmpi.b #2,(a6,d5.w)
 bne.s .classic
 cmpi.b #2,d0
 bne.s .low
 moveq #17,d0
 rts
.low:
 cmpi.b #1,d0
 bne.s .done
 moveq #2,d0
 rts
.classic:
 ; Retain the old high-grass variant on layout 11.
 cmpi.b #2,d0
 bne.s .normal
 cmpi.w #32,d1
 bne.s .done
 btst #1,d2
 beq.s .done
 moveq #17,d0
 rts
.normal:
 endif
 cmpi.b #1,d0
 bne.s .wall
 cmpi.b #16,(a6,d5.w)
 bne.s .done
 moveq #16,d0
 rts
.wall:
 cmpi.b #4,d0
 bne.s .done
 cmpi.b #18,(a6,d5.w)
 bne.s .done
 moveq #18,d0
.done:
 rts
 endif
shades201: dc.b 0,10,24,0,6,28,0,0,0,0,0,0,0,0,0,0,10,24,6,0
mapping5: dc.b 0,1,2,8,4,5,6,0,0,9,0,0,12,13,14,0
 dc.b 1,2,4,15,16,17,13,13,1,0,14,18,19,1,3,7
; Les 21 colonnes de 13 tuiles laissent une case pour l'interpolation.
; M52. Envoyer la pose avant la carte, au debut de la publication.
pose52:
 move.w ticks,d1
 lsr.w #5,d1
 and.w #1,d1
 addq.w #1,d1
 tst.w phase
 beq.s .attack31
 clr.w swing31
 moveq #7,d1
 sub.w phase,d1
 lsr.w #1,d1
 addq.w #3,d1
 bra.s .idle
.attack31:
 tst.w swing31
 beq.s .idle
 moveq #8,d1
 subq.w #1,swing31
 cmpi.w #6,swing31
 bhs.s .send31
 addq.w #1,d1
 cmpi.w #3,swing31
 bhs.s .send31
 addq.w #1,d1
.send31:
.idle:
 ; d1 numero de pose 1..10. La tenue royale prime sur le metal forge.
 move.w armor15,d2
 cmpi.b #47,forge46
 bne.s .king91
 moveq #4,d2
.king91:
 cmpi.w #4,bonekey
 blo.s .pick91
 moveq #5,d2
.pick91:
 move.w job,d3
 add.w d3,d3
 lea outfit91(pc),a0
 move.w (a0,d3.w),d4
 tst.w d2
 bne.s .tier91
 cmpi.w #8,d1
 blo.s .walk91
 move.w job,d3
 mulu.w #3,d3
 add.w #140,d1
 add.w d3,d1
 addq.w #7,d4
 bra.s .publish91
.walk91:
 add.w 8(a0,d3.w),d1
 bra.s .flash91
.tier91:
 add.w d2,d4
 add.w 16(a0,d3.w),d1
 mulu.w #10,d2
 add.w d2,d1
.flash91:
 tst.w hurt
 beq.s .publish91
 tst.w job
 beq.s .red160
 moveq #102,d4
 bra.s .publish91
.red160:
 add.w #80,d4
.publish91:
 move.w #1408,(a5)
 move.w d1,2(a5)
 lsl.w #8,d4
 or.w facing,d4
 move.w d4,2(a5)
 rts
outfit91:
 dc.w 16,224,232,240
 dc.w 0,120,128,136
 dc.w 3220,3270,3320,3370
publish:
 jsr flicker162.l
 lea $3c0000.l,a5
 move.w #1,4(a5)
 tst.w mode
 bne.s .skip52
 bsr pose52
.skip52:
 tst.w upload
 beq.w .positions
 clr.w upload
 bsr drawmap
 lea buffer,a0
 moveq #64,d1
 moveq #20,d0
.col:
 move.w d1,(a5)
 rept 26
 move.w (a0)+,2(a5)
 endr
 add.w #64,d1
 dbra d0,.col
.positions:
 moveq #0,d5
 moveq #0,d6
 tst.w mode
 bne.w .place
 ; Valeurs absolues de caméra et du héros en pixels.
 move.w phase,d7
 add.w d7,d7
 move.w toX,d5
 move.w fromX,d0
 sub.w d5,d0
 muls.w d7,d0
 lsl.w #4,d5
 add.w d0,d5
 move.w toY,d6
 move.w fromY,d0
 sub.w d6,d0
 muls.w d7,d0
 lsl.w #4,d6
 add.w d0,d6
 move.w player,d0
 move.w oldpos,d1
 move.w d0,d2
 move.w d1,d3
 and.w #31,d2
 and.w #31,d3
 sub.w d2,d3
 muls.w d7,d3
 lsl.w #4,d2
 add.w d3,d2
 sub.w d5,d2
 move.w d2,heroX
 lsr.w #5,d0
 lsr.w #5,d1
 sub.w d0,d1
 muls.w d7,d1
 lsl.w #4,d0
 add.w d1,d0
 sub.w d6,d0
 add.w #14,d0
 move.w d0,heroY
 move.w baseX,d0
 lsl.w #4,d0
 sub.w d0,d5
 move.w baseY,d0
 lsl.w #4,d0
 sub.w d0,d6
.place:
 move.w #$8401,(a5)
 neg.w d5
 lsl.w #7,d5
 rept 21
 move.w d5,2(a5)
 add.w #2048,d5
 endr
 add.w #488,d6
 lsl.w #7,d6
 or.w #13,d6
 move.w #$8201,(a5)
 rept 21
 move.w d6,2(a5)
 endr
 tst.w mode
 beq.s .hero
 clr.w swing31
 move.w #0,2(a5)
 bra.w missile32
.hero:
 move.w #504,d0
 sub.w heroY,d0
 lsl.w #7,d0
 or.w #1,d0
 move.w d0,2(a5)
 move.w heroX,d0
 lsl.w #7,d0
 move.w #$8416,(a5)
 move.w d0,2(a5)
 bra.w missile32

; Position d'origine + difference signee en cases * 2 * indice [0..8].
; Le monstre peut avoir disparu ou bouge depuis la validation de la cible.
missile32:
 jsr projectile201.l
 tst.w mode
 bne.s .off32
 tst.w phase
 bne.s .off32
 tst.w flight32
 bne.s .animate32
.off32:
 clr.w flight32
 move.w #$8217,(a5)
 move.w #0,2(a5)
 bra.w status
.animate32:
 ; Deux publications par position pour garantir le depart et l'impact
 ; meme si la lecture Geolith tombe au milieu du transfert de VRAM.
 subq.w #1,flight32
 move.w flight32,d0
 lsr.w #1,d0
 moveq #8,d2
 sub.w d0,d2
 add.w d2,d2
 move.w player,d0
 and.w #31,d0
 move.w target32,d1
 and.w #31,d1
 sub.w d0,d1
 move.w d1,d3
 muls.w d2,d1
 add.w heroX,d1
 lsl.w #7,d1
 move.w #$8417,(a5)
 move.w d1,2(a5)
 move.w player,d0
 lsr.w #5,d0
 move.w target32,d1
 lsr.w #5,d1
 sub.w d0,d1
 move.w d1,d4
 muls.w d2,d1
 add.w heroY,d1
 move.w #504,d0
 sub.w d1,d0
 lsl.w #7,d0
 or.w #1,d0
 move.w #$8217,(a5)
 move.w d0,2(a5)
 bsr angle164
 bsr rotate166
 tst.w seed80
 beq.s .usual80
 move.w #289,d0
.usual80:
 cmpi.w #1,job
 bne.s .impact165
 tst.w seed80
 beq.s .tile32
.impact165:
 cmpi.w #2,flight32
 bhs.s .tile32
 move.w #164,d0
.tile32:
 move.w #1472,(a5)
 move.w d0,2(a5)
 tst.w seed80
 beq.s .hero80
 move.w seed80,d0
 addq.w #1,d0
 lsl.w #8,d0
 move.w d0,2(a5)
 bra.w status
.hero80:
 lea colours32(pc),a0
 move.w job,d0
 add.w d0,d0
 move.w (a0,d0.w),2(a5)
 bra.w status
colours32: dc.w $0100,$0300,$0200,$0400

; M164. Signes des axes dominants, diagonale si le rapport est entre 1/2 et 2.
angle164:
 cmpi.w #1,job
 bne.s .weapon
 move.w flight32,d1
 lsr.w #1,d1
 move.w #3459,d0
 sub.w d1,d0
 rts
.weapon:
 move.w job,d0
 mulu.w #9,d0
 add.w #3446,d0
 moveq #1,d1
 tst.w d3
 bpl.s .y
 neg.w d3
 neg.w d1
.y:
 moveq #3,d2
 tst.w d4
 bpl.s .axis
 neg.w d4
 neg.w d2
.axis:
 move.w d3,d5
 add.w d5,d5
 cmp.w d4,d5
 bls.s .vertical
 add.w d1,d0
 add.w d4,d4
 cmp.w d3,d4
 bls.s .end
.vertical:
 add.w d2,d0
.end:
 rts

; M166. Rotation du boomerang à partir de la direction initiale.
rotate166:
 cmpi.w #3,job
 bne.s .end
 sub.w #3469,d0
 lea octants166(pc),a0
 move.b (a0,d0.w),d0
 move.w flight32,d1
 lsr.w #1,d1
 sub.w d1,d0
 and.w #7,d0
 add.w #3469,d0
.end:
 rts
octants166: dc.b 5,6,7,4,0,0,3,2,1,0

; Deux chiffres décimaux. d0 <= 99. d1 = palette.
decimal:
 and.l #65535,d0
 divu.w #10,d0
 add.w d1,d0
 move.w d0,(a0)+
 swap d0
 add.w d1,d0
 move.w d0,(a0)+
 rts
status:
 jsr animate43.l
 jsr stream44.l
 lea panel,a0
 lea labels(pc),a1
 moveq #39,d0
.first:
 move.l (a1)+,(a0)+
 dbra d0,.first
 tst.w english170
 beq.s .hud177
 move.w #$4053,panel+70
.hud177:
 bsr gauge37
 bsr hud4
 bsr zone5
 lea panel+16,a0
 move.w depth,d0
 move.w #$0030,d1
 bsr decimal
 lea panel+30,a0
 move.w hp,d0
 move.w #$1030,d1
 bsr decimal
 lea panel+46,a0
 move.w money,d0
 and.l #65535,d0
 divu.w #100,d0
 tst.w d0
 beq.s .shortgold
 add.w #$0030,d0
 move.w d0,panel+46
.shortgold:
 lea panel+48,a0
 swap d0
.value:
 move.w #$0030,d1
 bsr decimal
 lea panel+62,a0
 move.w flasks,d0
 move.w #$2030,d1
 bsr decimal
 lea panel+74,a0
 move.w seed,d0
 and.l #65535,d0
 divu.w #100,d0
 swap d0
 move.w #$4030,d1
 bsr decimal
 moveq #0,d0
 tst.w timer
 bne.w .recent
 lea campaign+224,a0
 moveq #3,d1
.find:
 move.w depth,d2
 cmp.w (a0),d2
 bne.s .another
 move.w player,d2
 cmp.w 2(a0),d2
 bne.s .another
 moveq #45,d0
 bra.w .info
.another:
 lea 12(a0),a0
 dbra d1,.find
 lea terrain,a0
 move.w player,d2
 move.w #463,d0
 cmpi.b #44,(a0,d2.w)
 bhs.w .info
 move.w #381,d0
 cmpi.b #43,(a0,d2.w)
 beq.w .info
 move.w #375,d0
 cmpi.b #42,(a0,d2.w)
 beq.w .info
 move.w #372,d0
 cmpi.b #41,(a0,d2.w)
 beq.w .info
 move.w #350,d0
 cmpi.b #40,(a0,d2.w)
 beq.w .info
 move.w #332,d0
 cmpi.b #38,(a0,d2.w)
 beq.w .info
 move.w #333,d0
 cmpi.b #39,(a0,d2.w)
 beq.w .info
 move.w #321,d0
 cmpi.b #36,(a0,d2.w)
 beq.w .info
 move.w #322,d0
 cmpi.b #37,(a0,d2.w)
 beq.w .info
 move.w #607,d0
 cmpi.b #33,(a0,d2.w)
 blo.s .cook37
 move.w #298,d0
 cmpi.b #33,(a0,d2.w)
 beq.w .info
 move.w #301,d0
.look37:
 bra.w .info
.cook37:
 cmpi.b #32,(a0,d2.w)
 bne.s .npc28
 move.w #252,d0
 bra.w .info
.npc28:
 cmpi.b #3,(a0,d2.w)
 bne.s .flower
 move.w #203,d0
 bra.w .info
.flower:
 cmpi.b #30,(a0,d2.w)
 bne.s .well
 move.w #206,d0
 bra.w .info
.well:
 cmpi.b #15,(a0,d2.w)
 bne.s .pedestal
 move.w #201,d0
 bra.w .info
.pedestal:
 cmpi.b #28,(a0,d2.w)
 bne.s .vendor
 moveq #69,d0
 bra.w .info
.vendor:
 cmpi.b #27,(a0,d2.w)
 bne.s .ch5
 moveq #70,d0
 bra.w .info
.ch5:
 cmpi.b #10,(a0,d2.w)
 bne.s .steps
 moveq #15,d0
 bra.w .info
.steps:
 cmpi.b #7,(a0,d2.w)
 beq.s .stairs
 cmpi.b #8,(a0,d2.w)
 bne.s .info
.stairs:
 moveq #16,d0
 tst.w amulet
 beq.s .info
 cmpi.w #1,depth
 bne.s .info
 cmp.w entrance,d2
 bne.s .info
 moveq #90,d0
 bra.w .info
.recent:
 move.w msg,d0
.info:
 tst.w mode
 beq.s .hold
 move.w mode,d0
 add.w #16,d0
.hold:
 cmpi.w #4,mode
 bne.s .question
 move.w msg,d0
 tst.w timer
 beq.s .class
 cmpi.w #30,d0
 blo.s .class
 cmpi.w #38,d0
 bls.s .regular
.class:
 move.w S+120,d0
 add.w #78,d0
 bra.s .regular
.question:
 tst.w S+116
 beq.s .regular
 move.w S+116,d0
 cmp.w #6,d0
 bne.s .standard
 moveq #77,d0
 bra.s .regular
.standard:
 add.w #21,d0
.regular:
 mulu.w #80,d0
 lea (messages).l,a1
 tst.w english170
 beq.s .frmsg170
 lea $60000.l,a1
.frmsg170:
 adda.l d0,a1
 lea panel+160,a0
 moveq #19,d0
.line:
 move.l (a1)+,(a0)+
 dbra d0,.line
 lea controls(pc),a1
 tst.w mode
 beq.s .tip
 lea controls+80(pc),a1
.tip:
 cmpi.w #4,mode
 bne.s .running
 lea (messages+87*80).l,a1
 tst.w S+122
 beq.s .lastline
 lea 80(a1),a1
 bra.s .lastline
.running:
 tst.w mode
 bne.s .bag5
 tst.w amulet
 beq.s .bag5
 lea (messages+89*80).l,a1
 bsr pursuit192
.bag5:
 cmpi.w #1,mode
 bne.s .feedback
 lea (messages+43*80).l,a1
 tst.w S+116
 beq.s .lastline
 lea (messages+42*80).l,a1
 bra.s .lastline
.feedback:
 tst.w timer
 beq.s .lastline
 tst.w failcard
 beq.s .lastline
 lea (messages+44*80).l,a1
.lastline:
 tst.w english170
 beq.s .ready170
 cmpa.l #messages,a1
 blo.s .controls170
 adda.l #$20000,a1
 bra.s .ready170
.controls170:
 suba.l #controls,a1
 adda.l #$58000,a1
.ready170:
 moveq #19,d0
.last:
 move.l (a1)+,(a0)+
 dbra d0,.last
 tst.w demo7
 bne.s .late185
 bsr overlay7
 jsr feedback201.l
.late185:
 bsr overlay8
 bsr overlay9
 bsr overlay10
 bsr overlay11
 bsr overlay14
 bsr overlay15
 bsr overlay16
 bsr overlay21
 bsr overlay22
 bsr hint24
 bsr help114
 bsr hint25
 ifd CAMPAIGN207
 tst.w jump207
 beq.s .play207
 move.w #631,d0
 cmpi.w #2,jump207
 bne.s .question207
 move.w #636,d0
.question207:
 lea panel+240,a1
 jsr line7.l
.play207:
 endif
 bsr hint128
 bsr waterhint115
 bsr overlay27
 bsr overlay28
 bsr overlay29
 bsr overlay30
 bsr overlay33
 bsr overlay35
 bsr alert39
 jsr overlay51.l
 bsr overlay41
 jsr overlay46.l
 jsr overlay56.l
 bsr overlay63
 bsr overlay64
 jsr impact53.l
 bsr hint79
 jsr overlay130.l
 bsr recap89
 tst.w demo7
 beq.s .human186
 bsr overlay7
 bra.s .printed185
.human186:
 bsr warn198
 bsr warning186
.printed185:
 move.w #32,4(a5)
 lea panel,a0
 move.w #$7001,(a5)
 bsr.w fixrow
 move.w #$7002,(a5)
 bsr.w fixrow
 move.w #$701b,(a5)
 bsr.w fixrow
 move.w #$701c,(a5)
 bsr.w fixrow
 bsr curtain7
 move.w #1,4(a5)
 rts
 pursuit192:
 tst.w hard
 beq.s .end
 cmpi.b #10,layout34
 blo.s .end
 tst.w boss5
 bne.s .end
 lea mobs,a2
 moveq #0,d0
 moveq #3,d1
.count:
 tst.w (a2)+
 beq.s .absent
 addq.w #1,d0
.absent:
 dbra d1,.count
 tst.w d0
 beq.s .end
 mulu.w #80,d0
 lea (messages+585*80).l,a1
 adda.l d0,a1
.end:
 rts

; M89. Les lignes du haut restent disponibles en fin de partie.
recap89:
 tst.w demo7
 bne.w .end
 cmpi.w #2,mode
 beq.s .death
 cmpi.w #3,mode
 bne.w .end
 move.w #453,d0
 bra.s .footer
.death:
 tst.w paid7
 bne.s .score
 move.w #452,d0
.footer:
 lea panel+240,a1
 bsr line7
 ; M93. La mort payante conserve son invite de credit et le decompte.
 move.w hard,d0
 add.w d0,d0
 add.w amulet,d0
 add.w #454,d0
 lea panel+160,a1
 bsr line7
 move.w bonekey,d0
 add.w d0,panel+184
.score:
 move.w job,d0
 and.w #3,d0
 add.w #448,d0
 lea panel+80,a1
 bsr line7
 lea panel+126,a0
 move.w S+28,d0
 bsr.s .digits
 lea panel+156,a0
 move.w seed,d0
.digits:
 and.l #$ffff,d0
 moveq #4,d2
.loop:
 divu.w #10,d0
 swap d0
 add.w #$2030,d0
 move.w d0,-(a0)
 clr.w d0
 swap d0
 dbra d2,.loop
.end:
 rts
fixrow:
 rept 40
 move.w (a0)+,2(a5)
 endr
 rts
zone5:
 move.w region5,d0
 cmpi.w #21,depth
 bne.s .temple
 moveq #5,d0
.temple:
 cmpi.w #26,depth
 bne.s .show
 moveq #6,d0
.show:
 tst.w boss5
 bne.s .zone
 move.w #$0093,panel+130
 move.w bonekey,d1
 add.w #$0030,d1
 move.w d1,panel+132
 move.w #$2094,panel+136
 move.w relics,d1
 add.w #$2030,d1
 move.w d1,panel+138
.zone:
 mulu.w #12,d0
 lea zones5(pc),a0
 tst.w english170
 beq.s .zones174
 lea $71000.l,a0
.zones174:
 adda.w d0,a0
 move.l (a0)+,panel+2
 move.l (a0)+,panel+6
 move.l (a0)+,panel+10
 tst.w amulet
 beq.s .done
 move.l #$0041004d,panel+82
 move.l #$0055004c,panel+86
 move.l #$00450054,panel+90
 move.l #$00540045,panel+94
 tst.w english170
 beq.s .done
 move.l #$00200020,panel+94
.done:
 rts
zones5: incbin "zones.bin"
labels: incbin "labels.bin"
messages equ $40000
controls: incbin "controls.bin"
; La carte du sac encode un carré de 2x2 cases connues par caractère FIX.
mapbuf equ $104700
mapchange equ $1002c4
mapshown equ $1002c6
minimap:
 cmpi.w #1,mode
 beq.s .show
 tst.w mapshown
 beq.s .none
 clr.w mapshown
 move.w #1,mapchange
 lea mapbuf,a0
 move.w #183,d0
.zero:
 clr.l (a0)+
 dbra d0,.zero
.none:
 rts
.show:
 move.w #1,mapshown
 move.w #1,mapchange
 lea history,a1
.one:
 ; Réunir les 4 terrains. Les cases 7 et 8 sont les escaliers.
 lea mapbuf,a0
 moveq #0,d6
 moveq #15,d7
.line:
 moveq #15,d5
.cell:
 move.w #$4080,d0
 lea (a1,d6.w),a2
 moveq #0,d4
 moveq #0,d1
 bsr .bit
 moveq #1,d1
 bsr .bit
 moveq #32,d1
 bsr .bit
 moveq #33,d1
 bsr .bit
 move.w player,d1
 and.w #$ffde,d1
 cmp.w d6,d1
 bne.s .put
 move.w #$308f,d0
.put:
 move.w d0,(a0)+
 addq.w #2,d6
 dbra d5,.cell
 add.w #32,d6
 dbra d7,.line
 bsr bag18
 bra.w map8
.bit:
 add.w d6,d1
 move.w d1,d2
 bsr bit4
 btst d3,(a1,d2.w)
 beq.s .end
 lea terrain,a2
 move.b (a2,d1.w),d2
 cmpi.b #4,d2
 beq.s .end
 cmpi.b #18,d2
 beq.s .end
 cmpi.b #12,d2
 beq.s .end
 bset d4,d0
 cmpi.b #7,d2
 bne.s .down
 move.w #$208f,d0
.down:
 cmpi.b #8,d2
 bne.s .end
 move.w #$008f,d0
.end:
 addq.w #1,d4
 rts

drawmap:
 tst.w mapchange
 beq.s .done
 clr.w mapchange
 lea mapbuf,a0
 move.w #32,4(a5)
 move.w #$7047,d0
 moveq #15,d1
.row:
 move.w d0,(a5)
 rept 16
 move.w (a0)+,2(a5)
 endr
 addq.w #1,d0
 dbra d1,.row
 bsr write18
 move.w #1,4(a5)
.done:
 rts
