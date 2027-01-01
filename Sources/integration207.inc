 ; SPDX-License-Identifier: GPL-3.0-or-later
 ; Campaign layout 11. The Atlas supplies only the ordinary floors and shop.
 ; The engine, inventory, combat, clocks, bosses and ending stay in M206.
 include "partition.s"

remember207:
 move.w player,d0
 jsr camera.l
 lsl.w #5,d2
 add.w d2,d1
 lea history,a4
 lea vision,a2
 moveq #12,d6
.row:
 moveq #20,d5
.column:
 tst.b (a2,d1.w)
 beq.s .skip
 move.w d1,d2
 jsr bit4.l
 bset d3,(a4,d2.w)
.skip:
 addq.w #1,d1
 dbra d5,.column
 addi.w #11,d1
 dbra d6,.row
 rts

fixed207:
 clr.w held207
 clr.w flames207
 clr.w numberDoors207
 clr.w jump207
 clr.w liveMap207
 rts
reset207:
 clr.w slow207
 clr.w fall207
 lea extension207,a1
 moveq #34,d0
.clear:
 clr.l (a1)+
 dbra d0,.clear
 clr.w cacheTop207
 rts

 ; Keep the original absolute locations on older layouts and special floors.
anchors207:
 tst.w liveMap207
 bne.s .end
 move.w entrance,d0
 move.w d0,first207
 addq.w #1,first207
 move.w #494,second207
 move.w d0,brew207
 addi.w #32,brew207
 subq.w #1,d0
 move.w d0,lampPlace207
 move.w d0,store207
 move.w #164,npcA207
 move.w #824,npcB207
 move.w #528,rose207
 move.w #527,wand207
 move.w #431,lock207
 move.w #153,ironN207
 move.w #837,ironS207
.end:
 rts

 ; A cold load can regenerate the entire prefix from one seed. Cached
 ; priorities are expendable. Never use an entry from another campaign.
floor207:
 move.w #1,liveMap207
 clr.w wall25
 clr.l fork107
 clr.w attempt207
 move.w seed,seed207
 move.w seed,d0
 cmp.w cacheKey207,d0
 beq.s .same
 move.w d0,cacheKey207
 clr.w cacheTop207
.same:
 move.w depth,d0
 subq.w #1,d0
 beq.s .cold
 moveq #0,d1
 move.w d0,d1
 divu.w #5,d1
 swap d1
 tst.w d1
 bne.s .previous
 subq.w #1,d0
.previous:
 cmp.w cacheTop207,d0
 bls.s .reuse
 move.w cacheTop207,d0
 beq.s .cold
.reuse:
 move.w d0,depth207
 lsl.w #4,d0
 lea cacheState207,a0
 lea (a0,d0.w),a0
 lea carry207,a1
 bsr.w copy16c207
 bra.s .make
.cold:
 clr.w depth207
.make:
 move.b d0,$300001
 bsr.w generate207
 tst.w d0
 beq.s .make
 movea.l a4,a2
 move.w depth207,d0
 cmp.w cacheTop207,d0
 bls.s .save
 move.w d0,cacheTop207
.save:
 lsl.w #4,d0
 lea cacheState207,a1
 lea (a1,d0.w),a1
 lea carry207,a0
 bsr.w copy16c207
 move.w depth207,d0
 cmp.w depth,d0
 blo.s .make
 movea.l a2,a4
 move.b d0,$300001
 move.w result+10,trials207
 lea pages207,a0
 bsr.w access207
 move.w pitId207,pitIndex207
 lea pages207,a0
 moveq #0,d0
 move.b 3(a0),d0
 moveq #0,d1
 move.b 8(a0),d1
 add.b 9(a0),d1
 add.w d1,d1
 add.w d1,d0
 move.b 10(a0,d0.w),landing207
 move.b 11(a0,d0.w),landing207+1
 bsr.w carve207
 move.w entry207,entrance
 move.w leave207,exitpos
 move.w entrance,player
 cmpi.w #2,request
 bne.s .arrive
 move.w exitpos,player
.arrive:
 move.w player,oldpos
 clr.w phase
 clr.w hurt
 clr.w S+42
 bsr.w weak207paint
 bsr.w thresholds207
 move.w landing207,d0
 cmpi.w #1024,d0
 bhs.s .slots
 lea vision,a0
 clr.b (a0,d0.w)
.slots:
 bsr.w populate207
 ifd NATURE207
 bsr.w sewerPaint207
 endif
 lea terrain,a6
 rts
copy16c207:
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 move.l (a0)+,(a1)+
 rts

 ; Prefer matching room roles. Reserve every slot before applying state,
 ; so collecting an item never moves another item on the next visit.
 ; d5=preferred role (zero for any room), d0=cell.
choose207:
 move.b d0,$300001
 jsr rand.l
 andi.w #1023,d0
 lea terrain,a0
 lea vision,a1
.retry:
 move.w #1023,d2
.loop:
 addi.w #353,d0
 andi.w #1023,d0
 cmpi.b #1,(a0,d0.w)
 bne.s .more
 move.b (a1,d0.w),d1
 beq.s .more
 cmpi.b #5,d1
 beq.s .more
 cmpi.b #6,d1
 beq.s .more
 cmpi.b #7,d1
 beq.s .more
 cmpi.b #9,d1
 beq.s .more
 tst.w d5
 beq.s .reserve
 cmp.b d5,d1
 beq.s .reserve
.more:
 dbra d2,.loop
 clr.w d5
 bra.s .retry
.reserve:
 clr.b (a1,d0.w)
 rts
populate207:
 lea demands207(pc),a4
 lea store207,a5
 moveq #14,d7
.anchors:
 moveq #0,d5
 move.b (a4)+,d5
 bsr.s choose207
 move.w d0,(a5)+
 dbra d7,.anchors
 lea orePlace207,a5
 moveq #2,d7
.ore:
 moveq #4,d5
 bsr.w choose207
 move.w d0,(a5)+
 dbra d7,.ore
 moveq #1,d5
 bsr.w choose207
 move.w d0,chests
 moveq #10,d1
 btst #0,opened+1
 beq.s .first
 addq.w #1,d1
.first:
 move.b d1,(a0,d0.w)
 moveq #15,d5
 bsr.w choose207
 move.w d0,chests+2
 moveq #10,d1
 btst #1,opened+1
 beq.s .second
 addq.w #1,d1
.second:
 move.b d1,(a0,d0.w)
 ; RegularLevel.randomRespawnCell samples STANDARD rooms first.
 lea result,a3
 lea nodes207,a5
 lea mobs,a4
 move.w post207,d6
 moveq #3,d7
.enemy:
 moveq #9,d4
.group:
 moveq #9,d5
 bsr.w pick207
 lea vision,a1
 tst.w d0
 bmi.s .more
 cmpi.b #4,(a1,d0.w)
 beq.s .free
.more:
 dbra d4,.group
 moveq #4,d5
 bsr.w choose207
.free:
 clr.b (a1,d0.w)
 move.w d0,(a4)+
 dbra d7,.enemy
 cmpi.w #1,depth
 bne.s .paint
 clr.w mobs+6
.paint:
 ifd NATURE207
 cmpi.b #12,layout34
 bne.s .classicPaint
 cmpi.w #4,depth
 bhi.s .classicPaint
 bra.w nature207
.classicPaint:
 endif
 ; Nature is walkable. Keep every threshold, anchor and stair clear.
 cmpi.w #21,depth
 beq.s .end
 lea terrain,a0
 move.w post207,d6
 moveq #0,d0
.water:
 move.b (a1,d0.w),d1
 beq.s .skip
 cmpi.b #12,d1
 beq.s .pool
 cmpi.b #13,d1
 beq.s .grass
 cmpi.b #4,d1
 bne.s .skip
 move.w d0,d2
 eor.w d6,d2
 andi.w #15,d2
 bne.s .skip
.pool:
 move.b #9,(a0,d0.w)
 bra.s .skip
.grass:
 ; Legacy harvest groups use three bands per axis.
 cmpi.w #960,d0
 bhs.s .skip
 move.w d0,d2
 andi.w #31,d2
 cmpi.w #30,d2
 bhs.s .skip
 move.b #2,(a0,d0.w)
.skip:
 addq.w #1,d0
 cmpi.w #1024,d0
 blo.s .water
.end:
 rts
demands207:
 dc.b 3,16,16,1,1,4,4,20,4,4,19,1,13,14,10,0

 ; The seven extra bytes contain the first 28 two-bit states.
 ; Door 29 onwards uses the floor flags, leaving sleep bits untouched.
address207:
 move.w depth,d0
 sub.w region5,d0
 subq.w #1,d0
 mulu.w #7,d0
 lea extension207,a0
 adda.w d0,a0
 rts
thresholds207:
 bsr.w address207
 lea current207,a1
 moveq #6,d0
.load:
 move.b (a0)+,(a1)+
 dbra d0,.load
 move.b flags+1,(a1)+
 move.b flags,(a1)
 clr.w held207
 clr.w flames207
 lea fuel207,a0
 move.w #255,d0
.clearFuel:
 clr.l (a0)+
 dbra d0,.clearFuel
 lea keyCells207,a0
 moveq #29,d0
.clear:
 clr.l (a0)+
 dbra d0,.clear
 lea doors207,a0
 lea pages207+10,a1
 lea pages207+10,a6
 adda.w result+8,a6
 lea terrain,a2
 lea doorList207,a3
 lea current207,a4
 move.w result+8,d7
 subq.w #1,d7
 moveq #0,d6
.door:
 moveq #0,d0
 moveq #0,d1
 move.b (a0)+,d0
 move.b (a0)+,d1
 lsl.w #5,d1
 add.w d1,d0
 move.b (a1)+,d2
 cmpi.b #5,(a2,d0.w)
 bne.s .next
 cmpi.b #12,d2
 bne.s .single
 bsr.w spanWall207
 bra.s .next
.single:
 ; Door.Type.TUNNEL wins over EMPTY at e.g. an altar entrance.
 cmpi.b #13,d2
 beq.s .empty
 cmpi.b #1,d2
 bne.s .actual
.empty:
 move.b #1,(a2,d0.w)
 bra.s .next
.actual:
 move.w d0,(a3)+
 move.w d6,d4
 lsr.w #3,d4
 cmpi.b #9,d2
 beq.s .access
 cmpi.b #10,d2
 blo.s .ordinary
 cmpi.b #11,d2
 bhi.s .ordinary
.access:
 bsr.w applyLock207
 bra.s .advance
.ordinary:
 btst d6,(a4,d4.w)
 beq.s .closed
 move.b #6,(a2,d0.w)
 bra.s .advance
.closed:
 cmpi.b #6,d2
 bne.s .advance
 move.w d6,d3
 addq.w #1,d3
 btst d3,(a4,d4.w)
 bne.s .advance
 move.b #4,(a2,d0.w)
.advance:
 addq.w #2,d6
.next:
 dbra d7,.door
 lsr.w #1,d6
 move.w d6,numberDoors207
 rts

 ; RegularLevel.joinRooms. Open the intersection without its corners.
spanWall207:
 movem.l d0-d5/a0-a1,-(sp)
 lea result,a0
 move.w edges207,d0
 lea (a0,d0.w),a1
 move.w result+8,d0
 subq.w #1,d0
 sub.w d7,d0
 add.w d0,d0
 adda.w d0,a1
 moveq #0,d0
 moveq #0,d1
 move.b (a1)+,d0
 move.b (a1),d1
 lsl.w #2,d0
 lsl.w #2,d1
 lea 16(a0,d1.w),a1
 lea 16(a0,d0.w),a0
 moveq #0,d2
 moveq #0,d3
 moveq #0,d4
 moveq #0,d5
 move.b (a0),d2
 cmp.b (a1),d2
 bhs.s .top
 move.b (a1),d2
.top:
 move.b 1(a0),d3
 cmp.b 1(a1),d3
 bhs.s .right
 move.b 1(a1),d3
.right:
 move.b 2(a0),d4
 cmp.b 2(a1),d4
 bls.s .bottom
 move.b 2(a1),d4
.bottom:
 move.b 3(a0),d5
 cmp.b 3(a1),d5
 bls.s .span
 move.b 3(a1),d5
.span:
 sub.w d2,d4
 bne.s .horizontal
 moveq #32,d0
 move.w d5,d4
 sub.w d3,d4
 bra.s .open
.horizontal:
 moveq #1,d0
.open:
 lsl.w #5,d3
 add.w d2,d3
 subq.w #2,d4
.loop:
 add.w d0,d3
 move.b #1,(a2,d3.w)
 dbra d4,.loop
 movem.l (sp)+,d0-d5/a0-a1
 rts

retain207:
 tst.w liveMap207
 beq.w .end
 movem.l d0-d7/a0-a4,-(sp)
 lea current207,a4
 clr.l (a4)
 clr.l 4(a4)
 clr.b 8(a4)
 lea doorList207,a1
 lea terrain,a2
 move.w numberDoors207,d7
 subq.w #1,d7
 bmi.s .store
 moveq #0,d6
.next:
 move.w (a1)+,d0
 move.w d6,d4
 lsr.w #3,d4
 lea keyCells207,a3
 tst.w (a3,d6.w)
 beq.s .ordinary
 move.w d6,d1
 lsr.w #1,d1
 lea picked207,a3
 tst.b (a3,d1.w)
 beq.s .unlocked
 move.w d6,d3
 addq.w #1,d3
 bset d3,(a4,d4.w)
.unlocked:
 cmpi.b #12,(a2,d0.w)
 beq.s .more
 bset d6,(a4,d4.w)
 bra.s .more
.ordinary:
 cmpi.b #6,(a2,d0.w)
 bne.s .closed
 bset d6,(a4,d4.w)
 bra.s .more
.closed:
 cmpi.b #5,(a2,d0.w)
 bne.s .more
 move.w d6,d3
 addq.w #1,d3
 bset d3,(a4,d4.w)
.more:
 addq.w #2,d6
 dbra d7,.next
.store:
 bsr.w address207
 moveq #6,d0
.copy:
 move.b (a4)+,(a0)+
 dbra d0,.copy
 andi.w #$f000,flags
 move.b (a4)+,flags+1
 move.b (a4),d0
 or.b d0,flags
 movem.l (sp)+,d0-d7/a0-a4
.end:
 rts

 ; Existing D action and map scroll. Only the original threshold is changed.
closeWall207:
 movem.l d1-d7/a0-a3,-(sp)
 lea terrain,a2
 lea doorList207,a1
 move.w numberDoors207,d7
 subq.w #1,d7
 bmi.s .far
.find:
 move.w (a1)+,d0
 cmpi.b #4,(a2,d0.w)
 bne.s .next
 move.w d0,wall25
 movem.l d7/a1-a2,-(sp)
 jsr dist12.l
 movem.l (sp)+,d7/a1-a2
 cmpi.w #1,d0
 bls.s .near
.next:
 dbra d7,.find
.far:
 clr.w wall25
 moveq #1,d0
 bra.s .end
.near:
 moveq #0,d0
.end:
 movem.l (sp)+,d1-d7/a0-a3
 tst.w d0
 rts
reveal207:
 lea terrain,a0
 move.w wall25,d0
 beq.s .end
 move.b #5,(a0,d0.w)
.end:
 rts
revealAll207:
 lea terrain,a0
 lea doorList207,a1
 move.w numberDoors207,d0
 subq.w #1,d0
 bmi.s .end
.loop:
 move.w (a1)+,d1
 cmpi.b #4,(a0,d1.w)
 bne.s .more
 move.b #5,(a0,d1.w)
.more:
 dbra d0,.loop
.end:
 rts

 ; Layout 11 uses PD68 version pair 6/7 on disk. Keep 6/5 in live RAM.
encode207:
 ifd NATURE207
 cmpi.b #12,169(a0)
 bne.s .classic
 move.w #8,26(a0)
 bra.s .shared
.classic:
 endif
 cmpi.b #11,169(a0)
 bne.s .end
 move.w #7,26(a0)
.shared:
 move.w slow207,784(a0)
 lea extension207,a1
 lea 644(a0),a2
 moveq #34,d0
.copy:
 move.l (a1)+,(a2)+
 dbra d0,.copy
.end:
 rts
decode207:
 ifd NATURE207
 cmpi.b #12,169(a0)
 bne.s .classic
 cmpi.l #$00060008,24(a0)
 bne.s .bad
 bra.s .shared
.classic:
 endif
 cmpi.b #11,169(a0)
 bne.s .old
 cmpi.l #$00060007,24(a0)
 bne.s .bad
.shared:
 cmpi.w #10,784(a0)
 bhi.s .bad
 move.w 784(a0),staged207+140
 clr.w 784(a0)
 lea 644(a0),a1
 lea staged207,a2
 moveq #34,d0
.copy:
 move.l (a1),(a2)+
 clr.l (a1)+
 dbra d0,.copy
 move.w #6,26(a0)
.old:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
accept207:
 clr.w cacheTop207
 clr.w slow207
 clr.w fall207
 cmpi.b #11,169(a0)
 ifd NATURE207
 blo.s .end
 else
 bne.s .end
 endif
 move.w staged207+140,slow207
 lea staged207,a1
 lea extension207,a2
 moveq #34,d0
.copy:
 move.l (a1)+,(a2)+
 dbra d0,.copy
.end:
 rts
 ; Handle the key item on the hero's cell. The old chest still uses
 ; iron40. These keys are interchangeable only within a single floor.
pickup207:
 move.w numberDoors207,d1
 lea keyCells207,a1
 lea picked207,a2
 moveq #0,d2
.loop:
 cmp.w d1,d2
 bhs.s .other
 move.w (a1)+,d0
 cmp.w player,d0
 beq.s .found
 addq.w #1,d2
 bra.s .loop
.found:
 st (a2,d2.w)
 lea terrain,a1
 move.b #1,(a1,d0.w)
 lea fuel207,a1
 tst.b (a1,d0.w)
 beq.s .iron
 addq.w #1,flames207
 move.w #632,d0
 rts
.iron:
 addq.w #1,held207
 move.w #622,d0
 rts
.other:
 moveq #0,d0
 rts

 ; Let the unmodified Rust loop decide diagonal legality, repeat delay
 ; and turn cost. Commit the key only if Rust actually opened the door.
tryDoor207:
 clr.w trial207
 tst.w jump207
 bne.w prompt207
 tst.w liveMap207
 beq.w .end
 tst.w mode
 bne.w .end
 tst.w phase
 bne.w .end
 tst.w S+116
 bne.w .end
 move.w pad7,d0
 beq.w .end
 cmpi.w #128,d0
 bne.s .direction
 tst.w amulet
 beq.w .end
 lea $106000,a0
 move.w player,d1
 moveq #0,d0
 move.b (a0,d1.w),d0
 bne.s .direction
 ; A fall may have bypassed a still-hidden route. Keep D available
 ; for the ordinary search action until the entrance can be reached.
 cmp.w entrance,d1
 beq.w .end
 btst #7,S+23
 bne.w .end
 clr.w pad7
 move.w #1,gate7
 move.w #1,event4
 addq.w #1,S+28
 move.w #1,action
 move.w #1,dirty
 rts
.direction:
 cmpi.w #15,d0
 bhi.w .end
 move.w player,d1
 btst #0,d0
 beq.s .down
 subi.w #32,d1
.down:
 btst #1,d0
 beq.s .left
 addi.w #32,d1
.left:
 btst #2,d0
 beq.s .right
 subq.w #1,d1
.right:
 btst #3,d0
 beq.s .test
 addq.w #1,d1
.test:
 lea terrain,a0
 cmpi.b #5,(a0,d1.w)
 bne.s .lock
 move.w d1,trial207
 move.b #6,(a0,d1.w)
 rts
.lock:
 cmpi.b #12,(a0,d1.w)
 bne.s .end
 lea holes207,a1
 tst.b (a1,d1.w)
 beq.s .door
 move.w #1,jump207
 bra.w prompt207
.door:
 lea fuel207,a1
 tst.b (a1,d1.w)
 beq.s .iron
 tst.w flames207
 ble.s .missing
 move.w pad7,throw207
 move.w d1,target207
 move.w #2,jump207
 bra.w prompt207
.missing:
 move.w #633,d0
 bra.s .notice
.iron:
 tst.w held207
 ble.s .hint
 bra.w useDoor207
.hint:
 move.w #623,d0
.notice:
 move.w #1,dirty
 jmp notice4.l
.end:
 rts
useDoor207:
 ori.w #$4000,d1
 move.w d1,trial207
 andi.w #1023,d1
 move.b #5,(a0,d1.w)
 rts
finishDoor207:
 move.w trial207,d0
 beq.s .end
 clr.w trial207
 lea terrain,a0
 bclr #14,d0
 bne.s .unlock
 cmp.w player,d0
 beq.s .walked
 move.b #5,(a0,d0.w)
 rts
.walked:
 move.b #34,$320000
 rts
.unlock:
 cmpi.b #6,(a0,d0.w)
 beq.s .opened
 move.b #12,(a0,d0.w)
 rts
.opened:
 lea fuel207,a1
 tst.b (a1,d0.w)
 beq.s .iron
 subq.w #1,flames207
 move.b #1,(a0,d0.w)
 move.w #635,d0
 jmp notice4.l
.iron:
 subq.w #1,held207
 move.b #5,(a0,d0.w)
 move.w #624,d0
 jmp notice4.l
.end:
 rts

 ; Resolve one ordinary lock. PIT is handled separately, as it has
 ; no ordinary dropped key. a6 points to the projected Java drops.
applyLock207:
 movem.l d0-d7/a0-a5,-(sp)
 lea fuel207,a5
 cmpi.b #9,d2
 beq.s .iron
 move.b d2,(a5,d0.w)
.iron:
 move.w result+8,d5
 subq.w #1,d5
 sub.w d7,d5
 add.w d5,d5
 add.w edges207,d5
 lea result,a5
 move.w pitIndex207,d1
 cmp.b (a5,d5.w),d1
 beq.w .pit
 cmp.b 1(a5,d5.w),d1
 beq.w .pit
 move.w d0,-(sp)
 ; Access records have an odd payload offset when link count is odd.
 moveq #0,d0
 move.b (a6)+,d0
 lsl.w #8,d0
 move.b (a6)+,d0
 lea vision,a1
 cmpi.b #4,(a1,d0.w)
 beq.s .reserve
 moveq #4,d5
 bsr.w choose207
.pitKey:
.reserve:
 lea vision,a1
 clr.b (a1,d0.w)
 lea keyCells207,a5
 move.w d0,(a5,d6.w)
 lea held207,a3
 move.w (sp),d1
 lea fuel207,a5
 tst.b (a5,d1.w)
 beq.s .metal
 lea flames207,a3
 move.b #2,(a5,d0.w)
.metal:
 move.w d6,d1
 lsr.w #1,d1
 lea picked207,a5
 move.w d6,d3
 addq.w #1,d3
 btst d3,(a4,d4.w)
 beq.s .drop
 st (a5,d1.w)
 addq.w #1,(a3)
 bra.s .check
.drop:
 move.b #36,(a2,d0.w)
.check:
 move.w (sp)+,d0
 btst d6,(a4,d4.w)
 beq.s .shut
 subq.w #1,(a3)
 lea fuel207,a5
 tst.b (a5,d0.w)
 beq.s .door
 move.b #1,(a2,d0.w)
 bra.s .done
.door:
 move.b #5,(a2,d0.w)
 bra.s .done
.shut:
 move.b #12,(a2,d0.w)
 bra.s .done
.pit:
 move.w d0,-(sp)
 move.w d6,-(sp)
 move.w pitIndex207,d0
 move.w post207,d6
 lea result,a3
 bsr.w randomCell207
 move.w (sp)+,d6
 bra.w .pitKey
.done:
 movem.l (sp)+,d0-d7/a0-a5
 rts
 ; The grid is a second view of solid cells. A void blocks ordinary
 ; movement, and must never be treated as a lock by the input handler.
 ; One strip per interior row (or column), rooted on the entrance wall.
 ; Room.width/height are coordinate differences, as in the pinned Rect.
weak207paint:
 lea holes207,a0
 move.w #255,d0
.clear:
 clr.l (a0)+
 dbra d0,.clear
 move.w #-1,weakId207
 tst.b weak207
 beq.w .end
 lea result,a3
 lea nodes207,a0
 moveq #0,d0
.find:
 cmpi.b #9,type207(a0)
 beq.s .found
 lea 16(a0),a0
 addq.w #1,d0
 cmp.w 6(a3),d0
 blo.s .find
 rts
.found:
 move.w d0,weakId207
 move.w d0,d1
 lsl.w #2,d1
 lea 16(a3,d1.w),a1
 move.w edges207,d1
 lea (a3,d1.w),a0
 lea doors207,a2
 move.w 8(a3),d2
 subq.w #1,d2
.link:
 cmp.b (a0),d0
 beq.s .side
 cmp.b 1(a0),d0
 beq.s .side
 addq.l #2,a0
 addq.l #2,a2
 dbra d2,.link
 rts
.side:
 moveq #0,d0
 moveq #0,d1
 moveq #0,d2
 moveq #0,d3
 move.b (a1),d0
 move.b 1(a1),d1
 move.b 2(a1),d2
 move.b 3(a1),d3
 sub.w d0,d2
 sub.w d1,d3
 subq.w #1,d2
 subq.w #1,d3
 lsl.w #5,d1
 add.w d0,d1
 addi.w #33,d1
 moveq #1,d4
 moveq #32,d5
 cmp.b (a2),d0
 beq.s .strips
 move.b 2(a1),d0
 cmp.b (a2),d0
 bne.s .north
 add.w d2,d1
 subq.w #1,d1
 neg.w d4
 bra.s .strips
.north:
 exg d2,d3
 exg d4,d5
 move.b 1(a1),d0
 cmp.b 1(a2),d0
 beq.s .strips
 move.w d2,d0
 subq.w #1,d0
 lsl.w #5,d0
 add.w d0,d1
 neg.w d4
.strips:
 move.w post207,d6
 lea terrain,a0
 lea holes207,a1
 subq.w #1,d3
 subq.w #1,d2
.strip:
 random207
 move.w d6,d0
 mulu.w d2,d0
 swap d0
 addq.w #1,d0
 move.w d1,d7
 move.w d2,-(sp)
.cell:
 subq.w #1,d0
 bpl.s .solid
 move.b #12,(a0,d7.w)
 st (a1,d7.w)
.solid:
 add.w d4,d7
 dbra d2,.cell
 move.w (sp)+,d2
 add.w d5,d1
 dbra d3,.strip
.end:
 rts

 ; A deliberate confirmation is required even if the stick is held.
 ; B cancels. Mask all other input until the question has been answered.
prompt207:
 move.w pad7,d0
 move.w S+22,d1
 not.w d1
 and.w d1,d0
 clr.w pad7
 btst #5,d0
 bne.s .cancel
 btst #4,d0
 beq.s .hint
 move.w #1,gate7
 cmpi.w #2,jump207
 bne.s .fall
 clr.w jump207
 move.w throw207,pad7
 lea terrain,a0
 move.w target207,d1
 bra.w useDoor207
.fall:
 clr.w jump207
 move.w #1,fall207
 addq.w #1,depth
 move.w #1,request
 move.w #1,dirty
 rts
.cancel:
 move.w #1,gate7
 clr.w jump207
 clr.w timer
 move.w #1,dirty
 rts
.hint:
 move.w #629,d0
 cmpi.w #2,jump207
 bne.s .announce
 move.w #634,d0
.announce:
 move.w #1,dirty
 jmp notice4.l

 ; The landing comes from RegularLevel.pitCell, including its fallback.
 ; On a revisit a moving actor can occupy the previously empty destination.
land207:
 clr.w fall207
 move.w landing207,d0
 cmpi.w #1024,d0
 bhs.w .damage
 cmp.w mobs,d0
 beq.s .fallback
 cmp.w mobs+2,d0
 beq.s .fallback
 cmp.w mobs+4,d0
 beq.s .fallback
 cmp.w mobs+6,d0
 bne.s .place
.fallback:
 move.w entrance,d0
.place:
 move.w d0,player
 move.w d0,oldpos
.damage:
 move.w #10,slow207
 moveq #0,d1
 move.w maxhp11,d1
 move.w d1,d2
 divu.w #3,d1
 lsr.w #1,d2
 sub.w d1,d2
 addq.w #1,d2
 move.w combat+2,d0
 mulu.w #25173,d0
 add.w #13849,d0
 move.w d0,combat+2
 mulu.w d0,d2
 swap d2
 add.w d2,d1
 move.w d1,-(sp)
 moveq #28,d0
 jsr loss205.l
 move.w #9,hurt
 move.w (sp)+,d1
 sub.w d1,hp
 ble.s .dead
 move.w #630,d0
 jmp notice4.l
.dead:
 jmp revive.l

 ; Door.enter/leave. A heap (one of the four M206 drop records)
 ; keeps an already opened door open even after the actor moves away.
occupy207:
 tst.w liveMap207
 beq.w .end
 move.w numberDoors207,d0
 subq.w #1,d0
 bmi.w .end
 lea doorList207,a0
 lea terrain,a1
.loop:
 move.w (a0)+,d1
 cmpi.b #5,(a1,d1.w)
 beq.s .actor
 cmpi.b #6,(a1,d1.w)
 bne.s .more
.actor:
 cmp.w player,d1
 beq.s .open
 cmp.w mobs,d1
 beq.s .open
 cmp.w mobs+2,d1
 beq.s .open
 cmp.w mobs+4,d1
 beq.s .open
 cmp.w mobs+6,d1
 beq.s .open
 cmpi.b #6,(a1,d1.w)
 bne.s .more
 lea campaign+224,a2
 moveq #3,d2
.heap:
 move.w (a2),d3
 cmp.w depth,d3
 bne.s .next
 cmp.w 2(a2),d1
 beq.s .more
.next:
 lea 12(a2),a2
 dbra d2,.heap
 move.b #5,(a1,d1.w)
 bra.s .more
.open:
 move.b #6,(a1,d1.w)
.more:
 dbra d0,.loop
.end:
 rts
