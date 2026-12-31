; M24. Raccourcis successifs du stick et des boutons. Ne pas couvrir
; l'alarme de credit, les choix modaux, la remontee ou un echec carte.
hint24:
 tst.w mode
 bne.w .end
 tst.w S+116
 bne.w .end
 tst.w amulet
 bne.w .end
 tst.w demo7
 bne.w .end
 cmpi.w #5100,idle7
 bhs.w .end
 tst.w timer
 beq.w .end
 tst.w failcard
 bne.w .end
 move.w msg,d1
 cmpi.w #2,depth
 bhi.s .other133
 cmpi.w #4,d1
 beq.s .gear133
 cmpi.w #46,d1
 beq.s .gear133
 cmpi.w #59,d1
 bne.s .other133
.gear133:
 move.w #513,d0
 cmpi.w #1,depth
 beq.s .chest133
 addq.w #2,d0
.chest133:
 move.w player,d2
 cmp.w chests,d2
 beq.w .show
 addq.w #1,d0
 cmp.w chests+2,d2
 beq.w .show
.other133:
 cmpi.w #46,d1
 beq.w .rank
 cmpi.w #171,d1
 beq.w .rank
 move.w #228,d0
 cmpi.w #53,d1
 bne.s .flask
 cmpi.w #10,depth
 beq.w .show
 rts
.flask:
 move.w #229,d0
 cmpi.w #154,d1
 beq.s .stock
 cmpi.w #4,d1
 bne.s .status
.stock:
 move.w player,d2
 cmp.w chests,d2
 beq.w .show
 rts
.status:
 ; An active tick takes precedence over the generic bag shortcut.
 ; Keep the shortcut on the trigger itself, and keep rinse above both.
 cmpi.w #595,cause201
 blo.s .statusText
 cmpi.w #597,cause201
 bhi.s .statusText
 tst.w span201
 bne.s .end
.statusText:
 move.w #230,d0
 cmpi.w #191,d1
 beq.w .show
 cmpi.w #192,d1
 beq.w .show
 cmpi.w #198,d1
 beq.w .show
 cmpi.w #199,d1
 beq.w .show
 move.w #231,d0
 cmpi.w #223,d1
 beq.w .show
 cmpi.w #224,d1
 beq.w .show
 rts
.rank:
 move.w #227,d0
.show:
 lea panel+240,a1
 bra.w line7
.end:
 rts

