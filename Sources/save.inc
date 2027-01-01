; PD68 M5. Un point RAM, une zone de lecture indépendante.
slot equ $105000
stage equ $105700
failcard equ $1002d0
title3: dc.b "PIXEL DUNGEON M5    "
copy3:
 move.w #207,d0
.loop:
 move.l (a0)+,(a1)+
 dbra d0,.loop
 rts
; Reflected CRC-32, skip 56..59. Keep the accumulator byte-swapped to
; XOR one big-endian longword at a time. Lowest byte uses T, then T^2,
; T^3, T^4. Both segments are aligned and divisible by four.
crc3:
 movem.l d3-d4/a2-a4,-(sp)
 moveq #-1,d0
 lea crctab.l,a1
 lea 1024(a1),a2
 lea 1024(a2),a3
 lea 1024(a3),a4
 moveq #13,d2
 bsr.s .part
 addq.l #4,a0
 move.w #192,d2
 bsr.s .part
 ror.w #8,d0
 swap d0
 ror.w #8,d0
 movem.l (sp)+,d3-d4/a2-a4
 not.l d0
 rts
.part:
 move.l (a0)+,d1
 eor.l d0,d1
 moveq #0,d3
 move.b d1,d3
 add.w d3,d3
 add.w d3,d3
 move.l (a1,d3.w),d0
 move.w d1,d3
 lsr.w #6,d3
 and.w #$3fc,d3
 move.l (a2,d3.w),d4
 eor.l d4,d0
 swap d1
 moveq #0,d3
 move.b d1,d3
 add.w d3,d3
 add.w d3,d3
 move.l (a3,d3.w),d4
 eor.l d4,d0
 lsr.w #6,d1
 and.w #$3fc,d1
 move.l (a4,d1.w),d4
 eor.l d4,d0
 dbra d2,.part
 rts
card3:
 move.b d0,$10fdc4
 move.b #$83,$10fdc6
 move.l #stage,$10fdc8
 move.w #832,$10fdcc
 move.w #$684f,$10fdce
 clr.w $10fdd0
 movem.l d0-d7/a0-a6,-(sp)
 move.b d0,$300001
 jsr $c00468.l
 move.b d0,$300001
 movem.l (sp)+,d0-d7/a0-a6
 moveq #0,d0
 move.b $10fdc6,d0
 rts
manage:
 move.w S+118,d7
 clr.w S+118
 clr.w mode
 clr.w failcard
 move.w #1,dirty
 cmpi.w #5,d7
 beq.w deposit
 btst #0,d7
 beq.w .load
 ifd CAMPAIGN207
 tst.w liveMap207
 beq.s .classic207
 ; A menu can open immediately after a one-cell camera scroll.
 ; Include the final viewport before sealing the 832 bytes.
 move.w d7,-(sp)
 bsr sight
 jsr remember207.l
 move.w (sp)+,d7
.classic207:
 endif
 bsr archive
 lea campaign,a0
 bsr crc3
 move.l d0,campaign+56
 lea campaign,a0
 lea slot,a1
 bsr copy3
 lea slot,a0
 jsr pack203.l
 moveq #28,d0
 cmpi.w #3,d7
 beq.w result3
 move.w #1,failcard
 ; Carte Geolith 2 Kio. Le BIOS peut toucher le répertoire avant 84.
 ; Ne demander aucune écriture sans treize blocs libres dans les deux FAT.
 bsr preflight6
 bne.w bioserr
 moveq #1,d0
 bsr card3
 beq.s .space
 cmpi.w #$82,d0
 bne.w bioserr
.space:
 moveq #36,d0
 btst #6,$380000
 bne.w result3
 lea $80018b,a0
 moveq #26,d2
 moveq #0,d1
.fat:
 move.b (a0),d0
 cmp.b 128(a0),d0
 bne.w corruptfat
 tst.b d0
 bne.s .used
 addq.w #1,d1
.used:
 addq.l #2,a0
 dbra d2,.fat
 moveq #35,d0
 cmpi.w #13,d1
 blo.w result3
 lea slot,a0
 lea stage,a1
 bsr copy3
 bsr pins6
 bne.w bioserr
 moveq #3,d0
 bsr card3
 bne.w bioserr
 bsr read3
 bne.w bioserr
 lea stage,a0
 lea slot,a1
 move.w #207,d1
 moveq #38,d0
.compare:
 cmpm.l (a0)+,(a1)+
 bne.w result3
 dbra d1,.compare
 clr.w failcard
 moveq #26,d0
 bra.w result3
.load:
 cmpi.w #2,d7
 beq.s .card
 moveq #30,d0
 lea slot,a0
 cmpi.w #6,d7
 bne.s .manual
 lea checkpoint,a0
.manual:
 tst.l (a0)
 beq.w result3
 lea stage,a1
 bsr copy3
 bra.s .validate
.card:
 bsr read3
 bne.w bioserr
.validate:
 lea stage,a0
 bsr crc3
 cmp.l stage+56,d0
 bne.w invalid
 lea stage,a0
 cmpi.l #$50443638,20(a0)
 bne.w invalid
 jsr unpack203.l
 bne.w invalid
 cmpi.l #$49523638,28(a0)
 bne.w invalid
 cmpi.w #$4d32,32(a0)
 bne.w invalid
 move.b 60(a0),d0
 subq.b #1,d0
 cmpi.b #25,d0
 bhi.w invalid
 bsr validate11
 bne.w invalid
 jsr validate130.l
 bne.w invalid
 bsr validate82
 bne.w invalid
 cmpi.w #99,68(a0)
 bhi.w invalid
 move.w 68(a0),d0
 cmp.w 202(a0),d0
 bne.w invalid
 cmpi.l #$00010001,192(a0)
 bne.w invalid
 cmpi.w #2,200(a0)
 bne.w invalid
 ; Le sceau est lié au premier coffre, il ne peut pas être déposé.
 btst #0,281(a0)
 beq.s .absent
 cmpi.l #$00030001,208(a0)
 bne.w invalid
 cmpi.w #$8000,212(a0)
 bne.w invalid
 cmpi.w #3,214(a0)
 bhi.w invalid
 bra.s .pack
.absent:
 tst.l 208(a0)
 bne.w invalid
 tst.l 212(a0)
 bne.w invalid
.pack:
 cmpi.w #3,36(a0)
 bhi.w invalid
 cmpi.w #1,38(a0)
 bhi.w invalid
 cmpi.w #1,40(a0)
 bhi.w invalid
 tst.w 40(a0)
 beq.s .normal
 cmpi.b #26,61(a0)
 bne.w invalid
 cmpi.l #$00040001,216(a0)
 bne.w invalid
.normal:
 lea 224(a0),a2
 moveq #3,d2
.drops:
 tst.w (a2)
 beq.s .skip
 cmpi.w #26,(a2)
 bhi.w invalid
 cmpi.l #$00020001,4(a2)
 bne.w invalid
 move.w 2(a2),d0
 bsr bounds3
 bne.w invalid
.skip:
 lea 12(a2),a2
 dbra d2,.drops
 move.w 70(a0),d0
 bsr bounds3
 bne.w invalid
 lea 280(a0),a2
 moveq #25,d3
.floor:
 bsr validate49
 bne.w invalid
 lea 8(a2),a2
 moveq #3,d2
.mob:
 move.w (a2)+,d0
 beq.s .next
 bsr bounds3
 bne.w invalid
.next:
 dbra d2,.mob
 addq.l #4,a2
 dbra d3,.floor
 lea 360(a0),a2
 moveq #4,d3
.keys:
 btst #0,4(a2)
 beq.s .live
 tst.w 8(a2)
 bne.w invalid
 bra.s .other
.live:
 tst.w 40(a0)
 bne.w invalid
.other:
 lea 100(a2),a2
 dbra d3,.keys
 bsr validate55
 bne.w invalid
 bsr validate51
 bne.w invalid
 bsr validate46
 bne.w invalid
 bsr validate40
 bne.w invalid
 cmpi.b #4,186(a0)
 bhi.w invalid
 tst.b 186(a0)
 beq.s .no35
 cmpi.b #7,61(a0)
 blo.w invalid
.no35:
 ifd CAMPAIGN207
 ifd NATURE207
 cmpi.b #12,169(a0)
 else
 cmpi.b #11,169(a0)
 endif
 else
 cmpi.b #10,169(a0)
 endif
 bhi.w invalid
 cmpi.b #7,168(a0)
 bhi.w invalid
 bsr validate77
 bne.w invalid
 bsr validate64
 bne.w invalid
 bsr validate63
 bne.w invalid
 bsr validate29
 bne.w invalid
 bsr validate27
 bne.w invalid
 bsr validate26
 bne.w invalid
 bsr validate23
 bne.w invalid
 bsr validate22
 bne.w invalid
 bsr validate21
 bne.w invalid
 bsr validate20
 bne.w invalid
 bsr validate19
 bne.w invalid
 bsr validate17
 bne.w invalid
 bsr validate16
 bne.w invalid
 bsr validate15
 bne.w invalid
 bsr validate12
 bne.w invalid
 bsr check10
 bne.w invalid
 bsr check9
 bne.w invalid
 bsr check8
 bne.w invalid
 bsr consistency6
 bne.w invalid
 ifd CAMPAIGN207
 jsr clear205.l
 jsr accept207.l
 lea campaign,a1
 else
 jsr clear205.l
 lea campaign,a1
 endif
 bsr copy3
 move.w job,S+120
 move.w hard,S+122
 move.w campaign+34,seed
 moveq #0,d0
 move.b campaign+60,d0
 move.w d0,depth
 move.w campaign+64,hp
 move.w campaign+66,money
 move.w campaign+68,flasks
 move.w campaign+72,S+28
 move.w campaign+74,facing
 move.l campaign+76,combat
 move.w #4,request
 moveq #92,d0
 cmpi.w #6,d7
 beq.w result3
 moveq #25,d0
 add.w d7,d0
 bra.w result3
bounds3:
 cmpi.w #33,d0
 blo.s .bad
 cmpi.w #990,d0
 bhi.s .bad
 andi.w #31,d0
 beq.s .bad
 cmpi.w #31,d0
 beq.s .bad
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts
read3:
 bsr preflight6
 bne.s .error
 lea stage,a0
 move.w #207,d0
.clear:
 clr.l (a0)+
 dbra d0,.clear
 moveq #2,d0
 bsr card3
 bne.s .error
 bsr present6
.error:
 rts
bioserr:
 subi.w #128,d0
 cmpi.w #5,d0
 bls.s .known
 moveq #3,d0
.known:
 add.w #31,d0
 bra.w result3
corruptfat:
 moveq #34,d0
 bra.w result3
invalid:
 moveq #37,d0
result3:
 move.w d0,msg
 move.w #200,timer
 rts
deposit:
 lea campaign+224,a0
 suba.l a1,a1
 moveq #3,d1
.scan:
 tst.w (a0)
 bne.s .used
 move.l a0,a1
 bra.s .next
.used:
 move.w depth,d0
 cmp.w (a0),d0
 bne.s .next
 move.w player,d0
 cmp.w 2(a0),d0
 beq.s .take
.next:
 lea 12(a0),a0
 dbra d1,.scan
 moveq #8,d0
 tst.w flasks
 beq.s result3
 moveq #41,d0
 cmpa.l #0,a1
 beq.s result3
 move.w depth,(a1)+
 move.w player,(a1)+
 move.l #$00020001,(a1)+
 clr.l (a1)
 subq.w #1,flasks
 moveq #39,d0
 bra.w result3
.take:
 cmpi.w #99,flasks
 blo.s .space9
 move.w #131,d0
 bra.w result3
.space9:
 clr.l (a0)+
 clr.l (a0)+
 clr.l (a0)
 addq.w #1,flasks
 moveq #40,d0
 bra.w result3
