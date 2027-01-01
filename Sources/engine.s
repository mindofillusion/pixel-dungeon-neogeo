    include "anchors207.inc"
    org $30000
; Source, amount before deduction. Keep the original SUB flags.
record205 macro
 movem.l d0-d2/a0,-(sp)
 move.w \2,d1
 moveq #\1,d0
 jsr loss205.l
 movem.l (sp)+,d0-d2/a0
 endm
swing31 equ $100460
flight32 equ $100462
target32 equ $100464
    bra.w launch
    bra.w step
    bra.w finish7
launch:
    ifd CAMPAIGN207
    clr.w liveMap207
    endif
    lea $20000.l,a0
    lea $400000.l,a1
    move.w #4095,d0
.colors:
    move.w (a0)+,(a1)+
    dbra d0,.colors
    move.b d0,$300001
    move.w #$8001,$3c0000
    moveq #23,d0
.zoom:
    move.w #$0fff,$3c0002
    dbra d0,.zoom
    clr.l cause201
    clr.l fire201
    clr.w flight32
    clr.w span53
    bsr init7
    clr.l $105000
    clr.l checkpoint
    clr.w pending6
    bsr update
    ifd DUEL
    lea duelstart.l,a0
    lea slot,a1
    bsr copy3
    clr.w mode
    move.w #4,S+118
    bsr update
    endc
    rts
step:
    ifd MATRIX207
    jmp matrix207.l
    endif
    addq.w #1,$10028c
    bsr publish
    bsr input7
    bsr restpad14
    jsr prepare205.l
    ifd CAMPAIGN207
    jsr tryDoor207.l
    endif
    ; M96. Hors menu, le compteur du maintien de B sert de tampon.
    ; Aucun autre bouton n'est rejoué. Une commande différente annule B.
    tst.w mode
    bne.s .end96
    tst.w demo7
    bne.s .end96
    tst.w pad7
    beq.s .pending96
    cmpi.w #32,pad7
    bne.s .cancel96
    tst.w phase
    beq.s .pending96
    btst #5,S+23
    bne.s .end96
    move.w #2,S+126
    rts
.pending96:
    tst.w phase
    bne.s .end96
    cmpi.w #2,S+126
    bne.s .end96
    move.w #32,pad7
    bclr #5,S+23
.cancel96:
    clr.w S+126
.end96:
    rts
    include "world.inc"
    include "turn.inc"
    include "video.inc"
    include "save.inc"
    include "chapter.inc"
    include "campaign.inc"
    include "persist.inc"
    include "arcade.inc"
    include "range.inc"
    include "food.inc"
    include "shop.inc"
    include "experience.inc"
    include "footer.inc"
    include "rosee.inc"
    include "terre.inc"
    include "lancer.inc"
    include "royal.inc"
    include "guardians.inc"
    include "rest.inc"
    include "upgrade.inc"
    include "potions.inc"
    include "faune.inc"
    include "sac.inc"
    include "pieges.inc"
    include "puits.inc"
    include "fantome.inc"
    include "maitrise.inc"
    include "mimique.inc"
    include "aide.inc"
    include "secret.inc"
    include "herbe.inc"
    include "plantes.inc"
    include "alchimie.inc"
    include "parchemins.inc"
    include "livres.inc"
    include "torche.inc"
    include "raccourcis.inc"
    include "examen.inc"
    include "salles.inc"
    include "baguette.inc"
    include "jauge.inc"
    include "menace.inc"
    include "coffre.inc"
    include "souffle.inc"
    include "eau.inc"
    include "plan.inc"
    include "forge.inc"
    include "sommeil.inc"
    include "scorpion.inc"
    include "impact.inc"
    include "diablotin.inc"
    include "journal.inc"
    include "lieux.inc"
    include "arsenal.inc"
    include "gravure.inc"
    include "feedback201.inc"
    include "compact203.inc"
    include "clock204.inc"
    include "history205.inc"
    include "rules202.inc"
    include "contact205.inc"
crctab: incbin "crc.bin"
    ifd DUEL
duelstart:
    incbin "finale.ref"
    endc

    ifd CAMPAIGN207
    even
    dc.b "END207"
    org $80000
    include "integration207.inc"
    ifd SEWERS207
    include "sewers207.inc"
    ifd NATURE207
    include "nature207.inc"
    ifd ROOMS207
    include "rooms207.inc"
    endif
    endif
    endif
    ifd MATRIX207
    include "matrix207.inc"
    endif
    endif
