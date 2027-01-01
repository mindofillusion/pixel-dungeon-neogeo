; M25. Choisir une seule liaison manquante sans tirer de nombre supplementaire.
wall25 equ $10045a
edge25 equ $10045c
step25 equ $10045e
fork107 equ $1004e2
direction107 equ $1004e4
init25:
 clr.l fork107
 clr.w wall25
 tst.w boss5
 bne.s .end
 cmpi.w #21,depth
 beq.s .end
 cmpi.w #26,depth
 beq.s .end
 moveq #0,d0
 move.w seed,d0
 add.w depth,d0
 divu.w #12,d0
 swap d0
 moveq #11,d4
 lea gates,a0
.loop:
 move.w d0,d1
 add.w d1,d1
 tst.w (a0,d1.w)
 beq.s .found
 addq.w #1,d0
 cmpi.w #12,d0
 blo.s .more
 moveq #0,d0
.more:
 dbra d4,.loop
.end:
 rts
.found:
 move.w d0,edge25
 moveq #1,d2
 cmpi.w #6,d0
 blo.s .axis
 moveq #32,d2
.axis:
 move.w d2,step25
 lea roots(pc),a0
 mulu.w #5,d2
 add.w (a0,d1.w),d2
 move.w d2,wall25
 move.w flags,d1
 btst d0,d1
 bne.w open25
 rts

near25:
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic
 jmp closeWall207.l
.classic:
 endif
 move.w wall25,d0
 beq.s .far
 bsr dist12
 cmpi.w #3,d0
 bls.s .near
.far:
 moveq #1,d0
 rts
.near:
 moveq #0,d0
 rts
search25:
 cmpi.w #1,d7
 bne.s .end
 bsr near25
 bne.s .end
 bsr open25
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .normal207
 movem.l d0-d7/a0-a6,-(sp)
 bsr route5
 movem.l (sp)+,d0-d7/a0-a6
.normal207:
 endif
 move.w d7,-(sp)
 bsr sight
 move.w (sp)+,d7
 move.w #233,d0
 cmpi.b #9,layout34
 blo.s .tell103
 ifd CAMPAIGN207
 tst.w liveMap207
 bne.s .tell103
 endif
 move.w direction107,d0
.tell103:
 bra.w notice4
.end:
 rts
open25:
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic
 jmp reveal207.l
.classic:
 endif
 move.w edge25,d0
 move.w flags,d1
 bset d0,d1
 move.w d1,flags
 move.w wall25,d0
 move.w step25,d1
 lea terrain,a0
 sub.w d1,d0
 sub.w d1,d0
 moveq #4,d2
.carve:
 cmpi.b #4,(a0,d0.w)
 bne.s .next
 move.b #1,(a0,d0.w)
.next:
 add.w d1,d0
 dbra d2,.carve
 cmpi.b #9,layout34
 blo.w .finish103
 ; Les quatre espaces libres entre les pièces sont centrés en 10 ou 20.
 ; Entrée unique de trois cases perpendiculaire au passage ouvert.
 move.w wall25,d0
 moveq #1,d1
 cmpi.w #32,step25
 bne.s .vertical103
 move.w d0,d2
 and.w #31,d2
 cmpi.w #15,d2
 blo.s .neck103
 moveq #-1,d1
 bra.s .neck103
.vertical103:
 moveq #32,d1
 cmpi.w #480,d0
 blo.s .neck103
 moveq #-32,d1
.neck103:
 move.w d0,fork107
 move.w #458,d2
 cmpi.w #1,d1
 beq.s .store107
 addq.w #1,d2
 cmpi.w #-1,d1
 beq.s .store107
 addq.w #1,d2
 tst.w d1
 bpl.s .store107
 addq.w #1,d2
.store107:
 move.w d2,direction107
 moveq #2,d2
.dig103:
 add.w d1,d0
 move.b #1,(a0,d0.w)
 dbra d2,.dig103
 add.w d1,d0
 add.w d1,d0
 lea (a0,d0.w),a1
 lea room103(pc),a0
 moveq #7,d2
.vault103:
 ; d1 conserve le pas signé pour la passerelle.
 move.w (a0)+,d3
 move.b #1,(a1,d3.w)
 dbra d2,.vault103
 bsr style108
 bne.s .vault108
 cmpi.b #10,layout34
 blo.s .plain108
 bsr bridge110
 bra.s .plain108
.vault108:
 cmpi.w #2,d0
 blo.s .plain108
 moveq #4,d1
 cmpi.w #2,d0
 beq.s .pillars108
 moveq #9,d1
.pillars108:
 move.b d1,-33(a1)
 move.b d1,-31(a1)
 move.b d1,31(a1)
 move.b d1,33(a1)
.plain108:
 move.b #10,(a1)
 btst #2,opened+1
 beq.s .finish103
 move.b #11,(a1)
.finish103:
 clr.w wall25
 rts
room103: dc.w -33,-32,-31,-1,1,31,32,33

; a1 centre de la réserve, d1 pas signé depuis la bifurcation.
bridge110:
 movea.l a1,a0
 move.w step25,d2
 moveq #44,d3
 cmpi.w #1,d2
 beq.s .axis
 moveq #45,d3
.axis:
 moveq #2,d4
.span:
 suba.w d1,a0
 move.b d3,(a0)
 move.b #12,(a0,d2.w)
 neg.w d2
 move.b #12,(a0,d2.w)
 dbra d4,.span
 rts

; Même choix sur rechargement, sans nouvelle entrée dans la sauvegarde.
style108:
 move.w seed,d0
 add.w depth,d0
 and.w #3,d0
 rts
reward108:
 move.w player,d0
 cmp.w chests,d0
 beq.s .end
 cmp.w chests+2,d0
 beq.s .end
 bsr style108
 cmpi.w #3,d0
 beq.s .water
 cmpi.w #2,d0
 bne.s .end
 cmpi.b #5,meals9
 bhs.s .end
 bsr supply9
 move.w #462,d0
 bra.w notice4
.water:
 cmpi.w #99,flasks
 bhs.s .end
 addq.w #1,flasks
 move.w #155,d0
 bra.w notice4
.end:
 rts

hint25:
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
 move.w fork107,d0
 beq.s .air107
 cmp.w player,d0
 bne.s .end
 btst #2,opened+1
 bne.s .end
 move.w direction107,d0
 bra.s .label107
.air107:
 bsr near25
 bne.s .end
 move.w #232,d0
.label107:
 lea panel+240,a1
 bra.w line7
.end:
 rts

