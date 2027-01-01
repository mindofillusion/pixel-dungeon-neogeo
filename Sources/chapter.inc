; PD68 M4. Etat durable du chapitre.
food equ campaign+170
ankh equ campaign+172
blade equ campaign+174
mail4 equ campaign+176
pump equ campaign+178
bonekey equ campaign+180
acid equ campaign+182
beat equ campaign+184
event4 equ S+114

; case -> octet d2 et bit d3 de la zone 2x2
bit4:
 move.w d2,d3
 lsr.w #1,d3
 lsr.w #4,d2
 lsr.w #1,d2
 and.w #30,d2
 btst #3,d3
 beq.s .ok
 addq.w #1,d2
.ok:
 rts

arena:
 lea terrain,a6
 move.l a6,a1
 move.w #255,d0
.wall:
 move.l #$04040404,(a1)+
 dbra d0,.wall
 lea 294(a6),a1
 moveq #12,d0
.row:
 moveq #18,d1
.col:
 move.b #1,(a1)+
 dbra d1,.col
 lea 13(a1),a1
 dbra d0,.row
 bsr rand
 moveq #0,d1
 btst #3,d0
 beq.s .left
 moveq #2,d1
.left:
 lea 393(a6),a1
 adda.w d1,a1
 move.b #4,(a1)
 move.b #4,10(a1)
 move.b #4,192(a1)
 move.b #4,202(a1)
 lea 460(a6),a1
 adda.w d1,a1
 moveq #2,d0
.pool:
 move.l #$09090909,(a1)
 lea 32(a1),a1
 dbra d0,.pool
 move.w #655,entrance
 move.w #335,exitpos
 move.b #7,655(a6)
 move.b #8,335(a6)
 move.w #655,player
 move.w #655,oldpos
 move.w #652,chests
 move.w #338,chests+2
 move.b #10,652(a6)
 move.b #10,338(a6)
 btst #0,opened+1
 beq.s .second
 move.b #11,652(a6)
.second:
 btst #1,opened+1
 beq.s .boss
 move.b #11,338(a6)
.boss:
 lea gates,a1
 moveq #5,d0
.zero:
 clr.l (a1)+
 dbra d0,.zero
 move.l #$01cf0000,mobs
 clr.l mobs+4
 move.l #$00500000,life
 clr.l life+4
 cmpi.w #1,request
 bne.s .end
 move.w #65,msg
 move.w #120,timer
.end:
 rts

traps4:
 tst.w boss5
 bne.s .end
 cmpi.w #21,depth
 beq.s .end
 cmpi.w #26,depth
 beq.s .end
 bsr record4
 lea 5(a0),a1
 plateA207 d1
 bsr.s .one
 plateB207 move,d1
.one:
 moveq #0,d0
 move.b (a1)+,d0
 cmp.w #2,d0
 bhs.s .end
 add.w #24,d0
 lea terrain,a2
 move.b d0,(a2,d1.w)
.end:
 rts

notice4:
 move.w d0,msg
 move.w #95,timer
 rts
chapterturn:
 clr.w pending201
 clr.w cause201
 bsr check82
 bsr tick16
 bsr tick17
 bsr recharge8
 move.w event4,d7
 clr.w event4
 ifd CAMPAIGN207
 tst.w slow207
 beq.s .normal207
 subq.w #1,slow207
 cmpi.w #8,d7
 bne.s .normal207
 addq.w #1,extra9
.normal207:
 endif
 cmpi.w #7,d7
 beq.s .swing31
 cmpi.w #2,d7
 bne.s .turn31
 tst.w power8
 bne.s .turn31
.swing31:
 move.w #9,swing31
.turn31:
 bsr tick22
 bsr harvest26
 bsr step27
 bsr hunger9
 cmpi.w #6,d7
 bne.s .regen
 bsr drink20
.regen:
 bsr regen13
 bsr rinse115
 bsr tick19
.status:
 tst.w acid
 beq.s .act
 lea terrain,a0
 move.w player,d1
 cmpi.b #9,(a0,d1.w)
 bne.s .burn
 clr.w acid
 bra.s .act
.burn:
 move.w #597,pending201
 subq.w #1,acid
 record205 2,#1
 subq.w #1,hp
.act:
 tst.w hp
 ble.w revive
 cmpi.w #4,d7
 beq.w trade5
 cmpi.w #5,d7
 beq.w take5
 cmpi.w #3,d7
 bne.s .check
 bsr quest5
 bsr reward108
 move.w player,d0
 cmp.w chests,d0
 bne.s .check
 cmpi.w #4,depth
 bhi.s .check
 bsr supply9
 move.w depth,d0
 cmpi.w #2,d0
 blo.s .check
 cmpi.w #4,d0
 bhi.s .check
 lea ankh,a0
 move.w d0,d1
 subq.w #2,d1
 add.w d1,d1
 move.w #1,(a0,d1.w)
 add.w #57,d0
 bsr notice4
.check:
 tst.w boss5
 bne.w gooturn
 cmpi.w #21,depth
 beq.w peaceful5
 cmpi.w #26,depth
 beq.w peaceful5
 bsr record4
 move.b 4(a0),d0
 and.w #15,d0
 cmp.w dead,d0
 beq.s .same22
 bsr soul22
 bsr loot126
.same22:
 bsr burst17
 tst.w hp
 ble.w revive
 lea 5(a0),a1
 lea terrain,a2
 plateA207 d1
 cmpi.w #1,d7
 bne.s .first
 moveq #66,d0
 bsr notice4
.first:
 bsr.s .checktrap
 addq.l #1,a1
 plateB207 move,d1
 bsr.s .checktrap
 tst.w hp
 ble.w revive
 bsr search25
 bsr avoid22
 tst.w hp
 beq.w revive
 rts
.checktrap:
 cmpi.b #2,(a1)
 bhs.s .end
 move.w player,d2
 cmp.w d1,d2
 bne.s .near
 bsr spring19
 bra.s .off
.near:
 cmpi.w #1,d7
 bne.s .end
 bsr reach114
 bhi.s .end
 tst.b (a1)
 bne.s .disarm
 move.b #1,(a1)
 move.b #25,(a2,d1.w)
 bra.w reveal19
.disarm:
 moveq #57,d0
.off:
 move.b #2,(a1)
 move.b #1,(a2,d1.w)
 bra.w notice4
.end:
 rts

revive:
 cmpi.b #10,dew26
 bne.s .ankh
 clr.b dew26
 move.w maxhp11,hp
 clr.w mode
 move.w #237,d0
 bra.w notice4
.ankh:
 clr.w hp
 move.w #2,mode
 tst.w ankh
 beq.s .end
 clr.w ankh
 clr.w mode
 clr.w acid
 clr.l poison19
 move.w #20,hp
 moveq #54,d0
 bra.w notice4
.end:
 rts

gooturn:
 tst.w mobs
 beq.w .done
 bsr danger12
 tst.w hp
 ble.w revive
 cmpi.w #2,d7
 bne.w .heal
 move.w #8,S+42
 move.w power8,d0
 bne.s .normalhit
 moveq #6,d0
 tst.w blade
 beq.s .slash
 addq.w #4,d0
.slash:
 cmpi.b #31,forge46
 bne.s .plain47
 addq.w #2,d0
.plain47:
 add.w weapon15,d0
 add.w str16,d0
 bsr boss22
 cmpi.w #1,job
 bne.s .normalhit
 addq.w #3,d0
.normalhit:
 bsr strike12
 tst.w d1
 bne.w .heal
 sub.w d0,life
 bhi.s .wound
 clr.l mobs
 clr.l mobs+4
 clr.l life
 clr.l life+4
 clr.b gas12
 clr.w pump
 clr.w acid
 move.w #1,dead
 addq.w #1,bonekey
 bsr reward5
 moveq #53,d0
 bra.w notice4
.wound:
 moveq #64,d0
 bsr notice4
.heal:
 bsr phase12
 tst.w d0
 bne.w .done
 move.w mobs,d3
 cmpi.w #1,boss5
 bne.s .range
 lea terrain,a0
 cmpi.b #9,(a0,d3.w)
 bne.s .range
 cmpi.w #80,life
 bhs.s .range
 addq.w #1,life
.range:
 move.w player,d4
 move.w d3,d0
 and.w #31,d0
 move.w d4,d1
 and.w #31,d1
 sub.w d0,d1
 lsr.w #5,d4
 move.w d3,d0
 lsr.w #5,d0
 sub.w d0,d4
 moveq #1,d5
 tst.w d1
 bpl.s .dy
 neg.w d1
 neg.w d5
.dy:
 moveq #32,d6
 tst.w d4
 bpl.s .distance
 neg.w d4
 neg.w d6
.distance:
 cmp.w d4,d1
 bhs.s .ready
 exg d1,d4
 exg d5,d6
.ready:
 tst.w pump
 beq.s .idle
 subq.w #1,pump
 beq.s .slam
 moveq #50,d0
 bra.w notice4
.slam:
 cmp.w #2,d1
 bhi.s .miss
 lea vision,a0
 tst.b (a0,d3.w)
 beq.s .miss
 moveq #13,d2
 cmpi.w #3,boss5
 bne.s .plain
 moveq #17,d2
.plain:
 moveq #51,d0
 bra.w .strike
.miss:
 moveq #62,d0
 bra.w notice4
.idle:
 moveq #1,d2
 cmpi.w #2,boss5
 bne.s .near5
 moveq #4,d2
 lea vision,a0
 tst.b (a0,d3.w)
 beq.w .chase
.near5:
 cmp.w d2,d1
 bhi.w .chase
 addq.w #1,beat
 cmpi.w #3,beat
 blo.s .normal
 clr.w beat
 move.w #2,pump
 moveq #49,d0
 cmpi.w #3,boss5
 bne.s .warn12
 tst.w pure16
 bne.s .warn12
 move.b #2,gas12
 move.w mobs,center12
 move.w #148,d0
.warn12:
 bra.w notice4
.normal:
 moveq #5,d2
 moveq #52,d0
 cmpi.w #2,boss5
 bne.s .close12
 move.w #147,d0
.close12:
 tst.w acid
 bne.s .strike
 cmpi.w #2,beat
 bne.s .strike
 cmpi.w #1,boss5
 beq.s .toxic
 cmpi.w #5,boss5
 bne.s .strike
.toxic:
 tst.w pure16
 bne.s .strike
 move.w #3,acid
 moveq #63,d0
.strike:
 add.w boss5,d2
 subq.w #1,d2
 bsr notice4
 tst.w mail4
 beq.s .raw
 subq.w #2,d2
.raw:
 tst.w hard
 beq.s .nocurse
 addq.w #2,d2
.nocurse:
 tst.w blessing
 beq.s .plainhit
 subq.w #1,d2
.plainhit:
 cmpi.w #8,path22
 bne.s .armor22
 tst.w chain22
 beq.s .armor22
 subq.w #2,d2
.armor22:
 cmpi.b #47,forge46
 bne.s .steel47
 subq.w #2,d2
.steel47:
 cmpi.w #4,bonekey
 blo.s .ordinary67
 subq.w #1,d2
.ordinary67:
 sub.w armor15,d2
 bgt.s .guarded
 moveq #1,d2
.guarded:
 move.w #9,hurt
 record205 40,d2
 sub.w d2,hp
 ble.w revive
.done:
 rts
.chase:
 cmpi.w #5,boss5
 beq.s .done
 lea vision,a0
 tst.b (a0,d3.w)
 beq.s .done
 move.w d5,d2
 bsr canwalk
 beq.s .move
 move.w d6,d2
 bsr canwalk
 bne.s .done
.move:
 move.w d2,mobs
 rts

hud4:
 bsr hud9
 tst.b ring41
 beq.s .basic41
 move.w #$00a2,panel+156
 cmpi.b #4,ring41
 bne.s .bound57
 move.w #$50a2,panel+156
 bra.s .basic41
.bound57:
 cmpi.b #3,ring41
 bne.s .free56
 move.w #$30a2,panel+156
 bra.s .basic41
.free56:
 cmpi.b #2,ring41
 bne.s .basic41
 move.w #$20a2,panel+156
.basic41:
 tst.w ankh
 beq.s .sword
 move.w #$0090,panel+114
.sword:
 tst.w blade
 beq.s .mail
 move.w #$0091,panel+118
 cmpi.b #31,forge46
 bne.s .mail
 move.w #$2091,panel+118
.mail:
 tst.w mail4
 beq.s .boss
 move.w #$0092,panel+122
 cmpi.b #47,forge46
 bne.s .boss
 move.w #$2092,panel+122
.boss:
 cmpi.b #3,craft35
 blo.s .plain37
 move.w #$3096,panel+126
 cmpi.b #4,craft35
 bne.s .plain37
 move.w #$2097,panel+126
.plain37:
 tst.w boss5
 beq.s .end
 lea panel+130,a0
 tst.w dead
 beq.s .alive
 tst.w english170
 beq.s .key177
 move.l #$204b2045,(a0)+
 move.w #$2059,(a0)
 rts
.key177:
 move.l #$2043204c,(a0)+
 move.w #$2045,(a0)
 rts
.alive:
 bsr bosslabel5
 move.w life,d0
 move.w #$3030,d1
 bsr decimal
 tst.w pump
 beq.s .ooze
 move.w #$3021,panel+142
 move.w pump,d0
 add.w #$3030,d0
 move.w d0,panel+144
.ooze:
 tst.w acid
 beq.s .end
 move.w #$3058,panel+148
.end:
 rts
