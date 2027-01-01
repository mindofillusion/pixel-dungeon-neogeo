; PD68. RAM de jeu étendue en fiches de 20 octets, sans déplacement
; des champs des routines M5. Copies RAM et carte à 14 octets par étage.
; Version interne 6/5, fichier 6/6. M5 reste en lecture et écriture M5.
; a0 = copie indépendante de 832 octets. d7 préservé (commande).
pack203:
 cmpi.l #$00060005,24(a0)
 bne.w .end
 move.w #6,26(a0)
 lea 280(a0),a1
 movea.l a1,a2
 moveq #25,d6
.floor:
 ; Toutes les données d'une fiche sont lues avant écriture. Les fiches
 ; source et destination des premiers étages se chevauchent.
 movem.l (a1),d0-d4
 movem.l d0-d4,-(sp)
 move.b 4(sp),(a2)+
 move.b 6(sp),d0
 lsl.b #2,d0
 or.b 5(sp),d0
 lsl.b #3,d0
 or.b 1(sp),d0
 move.b d0,(a2)+
 move.w 2(sp),(a2)+
 move.b 7(sp),(a2)+
 movea.l a2,a3
 addq.l #1,a2
 moveq #0,d1
 moveq #0,d2
.mob:
 moveq #0,d0
 move.b 16(sp,d2.w),d0
 lsl.w #2,d1
 move.w d0,d3
 lsr.w #6,d3
 or.w d3,d1
 ror.w #6,d0
 and.w #$fc00,d0
 move.w d2,d3
 add.w d3,d3
 or.w 8(sp,d3.w),d0
 move.w d0,(a2)+
 addq.w #1,d2
 cmpi.w #4,d2
 blo.s .mob
 move.b d1,(a3)
 lea 20(sp),sp
 lea 20(a1),a1
 dbra d6,.floor
 ; 644..799 : réserve canonique, jamais des restes de fiches.
 moveq #38,d0
.zero:
 clr.l (a2)+
 dbra d0,.zero
 ifd CAMPAIGN207
 jsr encode207.l
 endif
 move.l a0,-(sp)
 jsr crc3.l
 movea.l (sp)+,a0
 move.l d0,56(a0)
.end:
 rts

; CRC du fichier déjà vérifié. Décompresser uniquement dans stage.
; Les validateurs de jeu contrôlent ensuite les mêmes champs qu'en M5.
unpack203:
 ifd CAMPAIGN207
 jsr decode207.l
 bne.w .bad
 endif
 cmpi.l #$00050005,24(a0)
 beq.w .ok
 cmpi.l #$00060006,24(a0)
 bne.w .bad
 cmpi.b #54,15(a0)
 bne.w .bad
 lea 644(a0),a1
 moveq #38,d0
.check:
 tst.l (a1)+
 bne.w .bad
 dbra d0,.check
 lea 630(a0),a1
 lea 780(a0),a2
 moveq #25,d6
.floor:
 btst #7,1(a1)
 bne.w .bad
 suba.w #14,sp
 movem.l (a1),d0-d2
 movem.l d0-d2,(sp)
 move.w 12(a1),12(sp)
 moveq #0,d0
 move.b 1(sp),d0
 move.w d0,d1
 and.w #7,d1
 move.w d1,(a2)
 move.w 2(sp),2(a2)
 move.b (sp),4(a2)
 lsr.w #3,d0
 move.w d0,d1
 and.w #3,d1
 move.b d1,5(a2)
 lsr.w #2,d0
 move.b d0,6(a2)
 move.b 4(sp),7(a2)
 move.b 5(sp),d1
 moveq #0,d2
.mob:
 move.w d2,d3
 add.w d3,d3
 move.w 6(sp,d3.w),d0
 move.w d0,d4
 and.w #1023,d4
 move.w d4,8(a2,d3.w)
 rol.w #6,d0
 and.b #63,d0
 move.b d1,d4
 and.b #$c0,d4
 or.b d4,d0
 move.b d0,16(a2,d2.w)
 lsl.b #2,d1
 addq.w #1,d2
 cmpi.w #4,d2
 blo.s .mob
 lea 14(sp),sp
 lea -14(a1),a1
 lea -20(a2),a2
 dbra d6,.floor
 move.w #5,26(a0)
 move.l a0,-(sp)
 jsr crc3.l
 movea.l (sp)+,a0
 move.l d0,56(a0)
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
