; M17. Durees en actions du joueur, communes aux quatre adversaires.
disarm17 equ campaign+116
charm17 equ campaign+118
delay17 equ campaign+120
validate17:
 cmpi.w #2,116(a0)
 bhi.s .bad
 cmpi.w #2,118(a0)
 bhi.s .bad
 cmpi.w #8,120(a0)
 bhi.s .bad
 move.w 116(a0),d0
 beq.s .charm
 tst.w 118(a0)
 bne.s .bad
.charm:
 or.w 118(a0),d0
 beq.s .ok
 addq.w #6,d0
 cmp.w 120(a0),d0
 bne.s .bad
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
tick17:
 lea disarm17,a0
 moveq #2,d0
.loop:
 tst.w (a0)
 beq.s .next
 subq.w #1,(a0)
.next:
 addq.l #2,a0
 dbra d0,.loop
 rts

; Deux pas uniquement si la seconde case rapproche encore le crabe.
crab17:
 move.w d2,(a4)
 lea terrain,a0
 cmpi.b #25,(a0,d2.w)
 beq.s .end
 cmp.w pos27,d2
 bne.s .go113
 move.w depth,d0
 cmp.b floor27,d0
 beq.s .end
.go113:
 cmpi.w #4,depth
 bne.s .end
 tst.w d7
 bne.s .move
 tst.w mimic23
 bne.s .end
.move:
 move.w d2,d5
 sub.w d3,d5
 move.w d2,d0
 bsr dist12
 cmpi.w #1,d0
 bls.s .end
 move.w (a4),d3
 move.w player,d1
 eor.w d3,d1
 cmpi.w #1,d5
 beq.s .x
 cmpi.w #-1,d5
 beq.s .x
 and.w #$ffe0,d1
 bra.s .go
.x:
 and.w #31,d1
.go:
 beq.s .end
 move.w d5,d2
 bsr canwalk
 bne.s .end
 move.w d2,(a4)
 move.w #188,msg
 move.w #45,timer
.end:
 rts

; Le masque courant n'est archive qu'apres la riposte.
burst17:
 cmpi.w #1,region5
 bne.s .end
 move.b 4(a0),d0
 and.w #15,d0
 cmp.w dead,d0
 beq.s .end
 tst.w mimic23
 beq.s .near
 move.w dead,d0
 btst #3,d0
 beq.s .near
 btst #3,4(a0)
 beq.s .end
.near:
 move.w S+56,d0
 bsr dist12
 cmpi.w #1,d0
 bhi.s .end
 record205 6,#2
 subq.w #2,hp
 move.w #9,hurt
 move.w #189,msg
 move.w #60,timer
.end:
 rts

; M125. Mort pendant le pas, d4 est le message du terrain.
fall125:
 move.w (a4),-(sp)
 clr.w (a4)
 clr.w 8(a4)
 moveq #3,d0
 sub.w d7,d0
 bset d0,dead+1
 addq.w #2,money
 bsr soul22
 moveq #3,d0
 sub.w d7,d0
 bsr draw127
 tst.w d0
 beq.s .original
 move.w d0,d4
.original:
 move.w (sp)+,d0
 cmpi.w #1,region5
 bne.s .notice
 tst.w d7
 bne.s .blast
 tst.w mimic23
 bne.s .notice
.blast:
 bsr dist12
 cmpi.w #1,d0
 bhi.s .notice
 record205 6,#2
 subq.w #2,hp
 move.w #9,hurt
 move.w #488,d4
.notice:
 move.w d4,d0
 bra.w notice4

; d0 porte les degats apres armure. Une seule entrave par groupe.
bite17:
 cmpi.w #2,region5
 blo.s .end
 bhi.s .spell
 cmpi.w #12,8(a4)
 bhs.s .end
 add.w d0,8(a4)
 cmpi.w #12,8(a4)
 bls.s .heal
 move.w #12,8(a4)
.heal:
 move.w #190,msg
 bra.s .show
.spell:
 tst.w delay17
 bne.s .end
 move.w #8,delay17
 cmpi.w #3,region5
 bne.s .succubus
 move.w #2,disarm17
 move.w #191,msg
 bra.s .show
.succubus:
 move.w #2,charm17
 move.w #192,msg
.show:
 move.w #65,timer
.end:
 rts


; M126. Butin de Bat.java, une chance sur huit pour chaque emplacement.
; a0 doit rester sur la fiche. Seuls les nouveaux bits de mort comptent.
loot126:
 moveq #0,d0
 move.b 4(a0),d0
 not.w d0
 and.w dead,d0
 and.w #15,d0
 tst.w mimic23
 beq.s .index
 bclr #3,d0
.index:
 tst.w d0
 beq.s .end
 moveq #-1,d1
.next:
 addq.w #1,d1
 lsr.w #1,d0
 bcc.s .next
 move.w d1,d0
 bsr draw127
 tst.w d0
 bne.w notice4
.end:
 rts

; d0 = emplacement. Aucun tirage dans la séquence de combat.
draw127:
 cmpi.w #3,d0
 bne.s .type
 tst.w mimic23
 bne.s .none
.type:
 move.w depth,d1
 mulu.w #5,d1
 add.w seed,d1
 cmpi.w #2,region5
 bne.s .food
 cmpi.w #99,flasks
 bhs.s .none
 mulu.w #3,d0
 add.w d0,d1
 and.w #7,d1
 bne.s .none
 addq.w #1,flasks
 move.w #489,d0
 rts
.food:
 cmpi.b #5,meals9
 bhs.s .none
 moveq #6,d2
 cmpi.w #4,depth
 beq.s .roll
 cmpi.w #3,region5
 bne.s .none
 moveq #12,d2
.roll:
 mulu.w #5,d0
 add.w d0,d1
 addq.w #3,d1
 divu.w d2,d1
 swap d1
 tst.w d1
 bne.s .none
 addq.b #1,meals9
 move.w #490,d0
 rts
.none:
 moveq #0,d0
 rts

; M128. Le décompte suit les tours, jamais la durée vidéo du message.
hint128:
 move.w disarm17,d0
 beq.s .charm
 add.w #490,d0
 bra.s .check
.charm:
 move.w charm17,d0
 beq.s .end
 add.w #492,d0
.check:
 tst.w mode
 bne.s .end
 tst.w S+116
 bne.s .end
 tst.w demo7
 bne.s .end
 tst.w amulet
 bne.s .end
 tst.w failcard
 bne.s .end
 cmpi.w #5100,idle7
 bhs.s .end
 lea panel+240,a1
 bra.w line7
.end:
 rts
