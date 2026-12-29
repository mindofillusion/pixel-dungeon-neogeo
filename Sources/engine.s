    org $30000
swing31 equ $100460
flight32 equ $100462
target32 equ $100464
    bra.w launch
    bra.w step
    bra.w finish7
launch:
    lea $20000.l,a0
    lea $400000.l,a1
    move.w #4095,d0
.colors:
    move.w (a0)+,(a1)+
    dbra d0,.colors
    move.b d0,$300001
    move.w #$8001,$3c0000
    moveq #22,d0
.zoom:
    move.w #$0fff,$3c0002
    dbra d0,.zoom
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
    addq.w #1,$10028c
    bsr publish
    bsr input7
    bra.w restpad14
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
    ifd DUEL
duelstart:
    incbin "finale.ref"
    endc
