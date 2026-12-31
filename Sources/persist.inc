; M6. La copie d'étape est indépendante du point manuel et de la carte.
checkpoint equ $105b00
pending6 equ $1002dc
checkpoint6:
 lea campaign,a0
 lea checkpoint,a1
 bsr copy3
 lea checkpoint,a0
 cmpi.l #$00060005,24(a0)
 beq.w pack203
 bsr crc3
 move.l d0,checkpoint+56
 rts

present6:
 moveq #0,d0
 move.b $380000,d0
 and.w #$30,d0
 beq.s .ok
 move.w #$80,d0
.ok:
 rts
pins6:
 bsr present6
 bne.s .end
 btst #6,$380000
 beq.s .end
 move.w #$85,d0
.end:
 rts

; Geolith, carte de 2 Kio sur bus 8 bits. Ne jamais suivre une chaîne
; de blocs arbitraire dans le BIOS avant vérification des deux FAT.
preflight6:
 bsr present6
 bne.w .end
 lea $800001,a1
 cmpi.b #$4e,64(a1)
 bne.w .blank
 cmpi.b #$45,68(a1)
 bne.w .blank
 lea 384(a1),a2
 moveq #31,d1
 moveq #0,d4
.check:
 move.b (a2),d0
 cmp.b 128(a2),d0
 bne.w .bad
 add.b d0,d4
 addq.l #2,a2
 dbra d1,.check
 ; Vérifier également les deux sommes avant tout appel au BIOS.
 cmp.b 26(a1),d4
 bne.w .bad
 cmp.b 28(a1),d4
 bne.w .bad
 lea 128(a1),a3
 lea 384(a1),a2
 moveq #31,d1
 moveq #0,d5
.directory:
 cmpi.b #$ff,(a3)
 beq.s .next
 moveq #0,d2
 move.b 6(a3),d2
 moveq #0,d3
.chain:
 cmpi.w #5,d2
 blo.s .bad
 cmpi.w #31,d2
 bhi.s .bad
 bset d2,d5
 bne.s .bad
 addq.w #1,d3
 add.w d2,d2
 move.b (a2,d2.w),d2
 cmpi.b #1,d2
 bne.s .chain
 tst.b (a3)
 bne.s .next
 cmpi.b #$68,2(a3)
 bne.s .next
 cmpi.b #$4f,4(a3)
 bne.s .next
 cmpi.w #13,d3
 bne.s .bad
 ; Les blocs 0 à 4 sont réservés. Le bit 0 marque la première
 ; entrée PD68. Deux entrées identiques rendraient la reprise ambiguë.
 bset #0,d5
 bne.s .bad
.next:
 addq.l #8,a3
 dbra d1,.directory
 bra.w present6
.bad:
 move.w #$83,d0
 rts
.blank:
 move.w #$81,d0
.end:
 rts

; Vérifier les invariants inter-étages avant de remplacer la partie active.
; a0 pointe sur stage. d7 contient la commande à préserver.
consistency6:
 moveq #0,d0
 move.b 61(a0),d0
 cmp.b 60(a0),d0
 blo.w .bad
 cmpi.w #26,d0
 bhi.w .bad
 cmpi.w #99,170(a0)
 bhi.w .bad
 cmpi.w #3,182(a0)
 bhi.w .bad
 cmpi.w #1,74(a0)
 bhi.w .bad
 cmpi.w #1,172(a0)
 bhi.w .bad
 cmpi.w #1,174(a0)
 bhi.w .bad
 cmpi.w #1,176(a0)
 bhi.w .bad
 tst.w 40(a0)
 bne.s .amulet
 tst.l 216(a0)
 bne.w .bad
.amulet:
 lea 280(a0),a1
 moveq #1,d1
 moveq #0,d2
 moveq #0,d3
.loop:
 cmp.w d0,d1
 bhi.w .unseen
 btst #7,4(a1)
 beq.w .bad
 ; M105. Le troisième coffre n'existe que sur un plan 9 avec passage.
 cmpi.w #7,(a1)
 bhi.w .bad
 btst #2,1(a1)
 beq.s .ordinary105
 cmpi.b #9,169(a0)
 blo.w .bad
 cmpi.w #21,d1
 beq.w .bad
 cmpi.w #26,d1
 beq.w .bad
 move.w d1,d4
 and.l #65535,d4
 divu.w #5,d4
 swap d4
 tst.w d4
 beq.w .bad
 move.w 2(a1),d4
 and.w #$0fff,d4
 beq.w .bad
.ordinary105:
 ; Douze portes et bits 13/14 de sommeil, combinaison verifiee dans validate49.
 move.w 2(a1),d4
 and.w #$9000,d4
 bne.w .bad
 cmpi.b #2,5(a1)
 bhi.w .bad
 cmpi.b #2,6(a1)
 bhi.w .bad
 cmpi.b #$22,7(a1)
 bhi.w .bad
 move.w d1,d4
 and.l #65535,d4
 divu.w #5,d4
 swap d4
 tst.w d4
 bne.s .ordinary
 btst #0,4(a1)
 beq.s .living
 addq.w #1,d2
 bra.s .next
.living:
 cmp.w d0,d1
 bne.w .bad
 tst.w 8(a1)
 beq.w .bad
 bra.s .next
.ordinary:
 ; M6. La phase d'un étage ordinaire est un masque de demi-tours.
 ; Seuls crabes, chauves-souris et moines peuvent le conserver.
 cmpi.w #6,24(a0)
 bne.s .fragments204
 cmpi.b #15,7(a1)
 bhi.w .bad
 tst.b 7(a1)
 beq.s .fragments204
 cmpi.w #4,d1
 beq.s .fragments204
 cmpi.w #11,d1
 blo.w .bad
 cmpi.w #19,d1
 bhi.w .bad
.fragments204:
 cmpi.w #7,d1
 beq.s .fragment
 cmpi.w #12,d1
 beq.s .fragment
 cmpi.w #17,d1
 bne.s .next
.fragment:
 btst #1,1(a1)
 beq.s .next
 addq.w #1,d3
 bra.s .next
.unseen:
 move.l (a1),d4
 or.l 4(a1),d4
 or.l 8(a1),d4
 or.l 12(a1),d4
 or.l 16(a1),d4
 bne.s .bad
.next:
 lea 20(a1),a1
 addq.w #1,d1
 cmpi.w #26,d1
 bls.w .loop
 cmp.w 180(a0),d2
 bne.s .bad
 cmp.w 44(a0),d3
 bne.s .bad
 moveq #0,d4
 cmpi.w #3,d3
 bne.s .check
 moveq #1,d4
.check:
 cmp.w 42(a0),d4
 bne.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
