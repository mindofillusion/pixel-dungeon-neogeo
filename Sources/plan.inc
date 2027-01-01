; M45. Un point doit avoir ete vu sur sa case exacte. Le simple souvenir
; des quatre cases d'une cellule ne suffit pas. Reinitialise a la generation.
found45 equ $1004da
spots45: dc.w 185,805,164,824,528,527,431,153,837,142,452,472,782
discover45:
 lea spots45(pc),a0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .static207
 ; Twelve relocated objects from npcA207 through wellPlace207.
 lea npcA207,a0
.static207:
 endif
 lea vision,a1
 moveq #12,d2
 ifd CAMPAIGN207
 sub.w liveMap207,d2
 endif
 move.w found45,d0
.loop:
 move.w (a0)+,d1
 tst.b (a1,d1.w)
 beq.s .next
 bset d2,d0
.next:
 dbra d2,.loop
 ; Les trois bits restants suivent les coffres vus dans cet étage.
 lea terrain,a2
 moveq #15,d2
.more106:
 bsr chest106
 tst.w d1
 beq.s .next106
 tst.b (a1,d1.w)
 beq.s .next106
 bset d2,d0
.next106:
 subq.w #1,d2
 cmpi.w #13,d2
 bhs.s .more106
 move.w d0,found45
 rts

; Index 15 et 14 pour les deux coffres ordinaires. Pour la réserve,
; un seul des quatre centres possibles peut contenir un coffre fermé.
centers106: dc.w 330,340,650,660
chest106:
 move.w chests,d1
 cmpi.w #15,d2
 beq.s .end
 move.w chests+2,d1
 cmpi.w #14,d2
 beq.s .end
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 moveq #0,d1
 rts
.classic207:
 endif
 lea centers106(pc),a0
 moveq #3,d3
.find:
 move.w (a0)+,d1
 cmpi.b #10,(a2,d1.w)
 beq.s .end
 dbra d3,.find
 moveq #0,d1
.end:
 rts

markers106:
 lea terrain,a2
 lea mapbuf,a1
 move.w found45,d5
 moveq #15,d2
.loop:
 btst d2,d5
 beq.s .next
 bsr chest106
 cmpi.b #10,(a2,d1.w)
 bne.s .next
 move.w d1,d0
 and.w #30,d0
 and.w #$3c0,d1
 lsr.w #1,d1
 add.w d1,d0
 move.w (a1,d0.w),d1
 and.w #$f000,d1
 cmpi.w #$4000,d1
 bne.s .next
 move.w #$0043,(a1,d0.w)
.next:
 subq.w #1,d2
 cmpi.w #13,d2
 bhs.s .loop
 rts
marks114:
 lea terrain,a0
 lea mapbuf,a1
 plateA207 d0
 bsr.s .one
 plateB207 move,d0
.one:
 cmpi.b #25,(a0,d0.w)
 bne.s .end
 move.w d0,d1
 and.w #30,d0
 and.w #$3c0,d1
 lsr.w #1,d1
 add.w d1,d0
 move.w (a1,d0.w),d1
 and.w #$f000,d1
 cmpi.w #$4000,d1
 bne.s .end
 move.w #$3058,(a1,d0.w)
.end:
 rts

markers45:
 bsr marks114
 bsr markers106
 lea spots45(pc),a0
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .static207
 ; Twelve relocated objects from npcA207 through wellPlace207.
 lea npcA207,a0
.static207:
 endif
 lea terrain,a1
 lea mapbuf,a2
 move.w found45,d5
 moveq #12,d4
 ifd CAMPAIGN207
 sub.w liveMap207,d4
 endif
.loop:
 move.w (a0)+,d0
 btst d4,d5
 beq.w .next
 move.b (a1,d0.w),d1
 move.w #$204a,d2
 cmpi.b #41,d1
 beq.w .add
 move.w #$504c,d2
 cmpi.b #42,d1
 beq.w .add
 move.w #$0054,d2
 cmpi.b #43,d1
 beq.w .add
 move.w #$203f,d2
 cmpi.b #40,d1
 beq.s .add
 cmpi.b #38,d1
 beq.s .add
 cmpi.b #33,d1
 beq.s .add
 cmpi.b #3,d1
 beq.s .add
 cmpi.b #39,d1
 beq.s .quest
 cmpi.b #30,d1
 beq.s .quest
 cmpi.b #34,d1
 beq.s .quest
 cmpi.b #35,d1
 beq.s .quest
 move.w #$5050,d2
 cmpi.b #15,d1
 beq.s .add
 move.w #$0093,d2
 cmpi.b #36,d1
 beq.s .add
 move.w #$0043,d2
 cmpi.b #37,d1
 bne.s .next
 bra.s .add
.quest:
 move.w #$004f,d2
.add:
 move.w d0,d1
 and.w #30,d0
 and.w #$3c0,d1
 lsr.w #1,d1
 add.w d1,d0
 cmpi.w #$308f,(a2,d0.w)
 beq.s .next
 move.w d2,(a2,d0.w)
.next:
 dbra d4,.loop
 rts

