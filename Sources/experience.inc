; M11. La progression se deduit des monstres vaincus, meme sur carte M5.
maxhp11 equ $100448
level11 equ $10044a
exp11 equ $10044c
need11 equ $10044e
flash11 equ $100450
; a0 = debut de l'image PD68. Ne modifie pas a0 ni d7.
; Retour d0 = PV max, d1 = niveau, d2 = experience, d3 = prochain seuil.
derive11:
 lea 284(a0),a1
 lea awards11(pc),a2
 lea count11(pc),a3
 moveq #25,d1
 moveq #0,d2
.loop:
 moveq #0,d0
 move.b (a1),d0
 and.w #15,d0
 move.b (a3,d0.w),d0
 moveq #0,d3
 move.b (a2)+,d3
 mulu.w d3,d0
 add.w d0,d2
 lea 20(a1),a1
 dbra d1,.loop
 moveq #30,d0
 moveq #1,d1
 moveq #10,d3
.level:
 cmp.w d3,d2
 blo.s .end
 sub.w d3,d2
 addq.w #1,d1
 addq.w #5,d3
 cmpi.w #95,d0
 bhs.s .level
 addq.w #5,d0
 bra.s .level
.end:
 rts
awards11:
 dc.b 1,1,2,3,10,5,5,5,5,20,7,7,7,7,30,11,11,11,11,40,0,12,12,12,50,0
count11:
 dc.b 0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4

; Comparer le masque avant archivage. Les transitions n'accordent aucun soin.
archive11:
 bsr record4
 move.b 4(a0),d0
 and.w #15,d0
 cmp.w dead,d0
 bne.s .changed
 tst.w pending6
 beq.w archive
.changed:
 bsr archive
 lea campaign,a0
 bsr derive11
 tst.w pending6
 bne.s .reset
 cmp.w level11,d1
 bls.s .save
 tst.w hp
 beq.s .save
 move.w d0,d4
 sub.w maxhp11,d4
 add.w d4,hp
 move.w hp,campaign+64
 move.w #100,flash11
 bra.s .save
.reset:
 clr.w flash11
.save:
 move.w d0,maxhp11
 move.w d1,level11
 move.w d2,exp11
 move.w d3,need11
 rts

validate11:
 bsr derive11
 tst.w 64(a0)
 beq.s .bad
 cmp.w 64(a0),d0
 blo.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
overlay11:
 cmpi.w #4,mode
 beq.w .end
 lea panel+36,a0
 move.w maxhp11,d0
 move.w #$1030,d1
 bsr decimal
 cmpi.w #1,mode
 beq.s .bag
 tst.w flash11
 beq.s .hud
 subq.w #1,flash11
 move.w #145,d0
 lea panel+80,a1
 bsr line7
 lea panel+128,a0
 bra.s .lv
.hud:
 tst.w boss5
 bne.s .end
 move.l #$204e2056,panel+142
 tst.w english170
 beq.s .level177
 move.w #$204c,panel+142
.level177:
 lea panel+148,a0
.lv:
 move.w level11,d0
 move.w #$2030,d1
 bra.w decimal
.bag:
 move.w #144,d0
 lea panel+80,a1
 bsr line7
 lea panel+100,a0
 move.w level11,d0
 move.w #$2030,d1
 bsr decimal
 lea panel+120,a0
 move.w exp11,d0
 move.w #$0030,d1
 bsr decimal
 move.w need11,d0
 lea panel+126,a0
 move.w #$1030,d1
 bra.w decimal
.end:
 rts
