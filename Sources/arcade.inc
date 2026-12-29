; PD68 M7. Entrées filtrées, crédits locaux et attract mode.
pad7 equ $100400
paid7 equ $100402
credits7 equ $100404
lastcoin7 equ $100406
start7 equ $100408
idle7 equ $10040a
demo7 equ $10040c
demoindex equ $10040e
demowait equ $100410
mute7 equ $100412
demoaud equ $100414
timer7 equ $100416
prev7 equ $100418
pos7 equ $10041a
lives7 equ $10041c
turn7 equ $10041e
trans7 equ $100420
lastfx equ $100422
gate7 equ $100424
coin7 equ $100426
oldmsg7 equ $100428
hp7 equ $10042a
demohero equ $10042c
demoseed equ $100430
fxcount equ $100432
oldkey7 equ $100434
fxcool equ $100436
curtainbuf equ $104a00
init7:
 ; Le programme de démarrage IR68 a effacé les registres de travail.
 btst #7,$380000
 beq.s .done
 cmpi.b #1,$10fd8c
 bne.s .aud
 move.w #1,mute7
.aud:
 cmpi.b #1,$10fd8d
 bne.s .hard
 move.w #1,demoaud
.hard:
 cmpi.b #1,$10fd8b
 bne.s .cab
 move.w #1,S+122
.cab:
 ifd CABINET
 btst #6,$300001
 beq.s .done
 cmpi.b #1,$10fd8a
 beq.s .done
 move.w #1,paid7
 endc
.done:
 rts

input7:
 move.w mode,prev7
 move.w player,pos7
 move.w life,lives7
 move.w hp,hp7
 move.w S+28,turn7
 move.w msg,oldmsg7
 move.w S+22,oldkey7
 clr.w lastfx
 clr.w coin7
 moveq #0,d0
 move.b $300000,d0
 not.b d0
 move.w d0,pad7
 moveq #0,d1
 move.b $380000,d1
 not.b d1
 and.w #1,d1
 move.w start7,d2
 move.w d1,start7
 tst.w d2
 beq.s .edge
 clr.w d1
.edge:
 tst.w paid7
 beq.s .check
 moveq #0,d2
 move.b $320001,d2
 not.b d2
 and.w #7,d2
 move.w lastcoin7,d3
 move.w d2,lastcoin7
 not.w d3
 and.w d3,d2
 beq.s .check
 move.w #1,coin7
 cmpi.w #99,credits7
 bhs.s .check
 addq.w #1,credits7
.check:
 tst.w demo7
 beq.s .human
 or.w d1,d0
 or.w coin7,d0
 bne.w enddemo7
 bra.w replay7
.human:
 tst.w gate7
 beq.s .open
 or.w start7,d0
 bne.s .block
 clr.w gate7
.block:
 clr.w pad7
 rts
.open:
 tst.w d1
 beq.s .normal
 cmpi.w #4,mode
 bne.s .continue
 or.w #16,pad7
 bra.s .normal
.continue:
 cmpi.w #2,mode
 bne.s .normal
 or.w #64,pad7
.normal:
 cmpi.w #4,mode
 bne.s .play
 tst.w pad7
 bne.s .wakeup
 tst.w coin7
 bne.s .wakeup
 addq.w #1,idle7
 cmpi.w #720,idle7
 bhs.w begindemo7
 rts
.wakeup:
 clr.w idle7
 tst.w paid7
 beq.s .exit
 ; Le menu payant autorise seulement nouvelle partie ou lecture carte.
 and.w #$bf,pad7
 tst.w credits7
 bne.s .exit
 move.w pad7,d0
 and.w #$30,d0
 beq.s .exit
 move.w #1,gate7
 and.w #$8f,pad7
.exit:
 rts
.play:
 tst.w paid7
 beq.s .exit
 cmpi.w #2,mode
 bne.s .victory
 and.w #$60,pad7
 tst.w credits7
 bne.s .skip
 and.w #32,pad7
.skip:
 subq.w #1,timer7
 bne.s .exit
 move.w #32,pad7
 clr.w S+22
 rts
.victory:
 cmpi.w #3,mode
 beq.s .skip
 tst.w pad7
 beq.s .age
 clr.w idle7
 rts
.age:
 addq.w #1,idle7
 cmpi.w #5400,idle7
 blo.s .exit
 bsr menu7
 bsr erase7
 move.w #4,prev7
 rts

; La démonstration utilise la boucle normale avec une graine fixe.
begindemo7:
 move.l S+120,demohero
 move.w seed,demoseed
 clr.l S+120
 move.w #1,seed
 move.w #1,demo7
 clr.w demoindex
 clr.w demowait
 clr.w S+22
replay7:
 clr.w pad7
 tst.w demowait
 beq.s .next
 subq.w #1,demowait
 rts
.next:
 move.w demoindex,d0
 lea script7(pc),a0
 moveq #0,d1
 move.b (a0,d0.w),d1
 cmpi.b #255,d1
 beq.s enddemo7
 move.w d1,pad7
 addq.w #1,d0
 move.b (a0,d0.w),d1
 move.w d1,demowait
 addq.w #1,d0
 move.w d0,demoindex
 rts
script7:
 dc.b 16,60,9,31,9,39,2,20,4,20,4,38,16,75,32,115,32,30
 dc.b 1,21,1,24,8,21,8,20,128,45,128,45,8,22,8,22,8,22,8,22,8,32,8,28,8,20,8,20,8,65,255,0
enddemo7:
 move.l demohero,S+120
 move.w demoseed,seed
 clr.w demo7
 move.b #15,$320000
menu7:
 move.w #4,mode
 clr.w timer
 clr.w phase
 clr.w action
 clr.w S+116
 clr.w S+118
 clr.w S+42
 clr.w S+24
 clr.w pad7
 clr.w idle7
 move.w #1,dirty
 move.w #1,gate7
 move.w #4,prev7
 rts

; Purge de fin de crédit. Le contenu de la carte ne change pas.
erase7:
 clr.w idle7
 clr.w timer7
 lea campaign,a0
 lea slot,a1
 lea checkpoint,a2
 lea stage,a3
 move.w #207,d0
.loop:
 clr.l (a0)+
 clr.l (a1)+
 clr.l (a2)+
 clr.l (a3)+
 dbra d0,.loop
 clr.w S+120
 clr.w S+122
 cmpi.b #1,$10fd8b
 bne.s .easy
 move.w #1,S+122
.easy:
 move.w #1,seed
 rts

finish7:
 move.w request,d0
 beq.s .normal
 move.w #34,trans7
.normal:
 bsr step14
 tst.w demo7
 bne.w sounds7
 tst.w paid7
 beq.w sounds7
 move.w mode,d0
 cmp.w prev7,d0
 beq.w sounds7
 cmp.w #4,d0
 bne.s .charge
 bsr erase7
 bra.w sounds7
.charge:
 cmpi.w #2,d0
 beq.s .timeout
 cmpi.w #3,d0
 bne.s .active
.timeout:
 move.w #600,timer7
 bra.w sounds7
.active:
 tst.w d0
 bne.w sounds7
 cmpi.w #4,prev7
 beq.s .debit
 cmpi.w #2,prev7
 bne.w sounds7
.debit:
 tst.w credits7
 beq.s .empty
 subq.w #1,credits7
 clr.w idle7
 bra.w sounds7
.empty:
 bsr menu7
 bra.w erase7

; Une commande maximum par image. Effets de l'archive fournie.
sounds7:
 tst.w mute7
 bne.w .silent
 tst.w demo7
 beq.s .events
 tst.w demoaud
 beq.w .silent
.events:
 moveq #37,d0
 tst.w coin7
 bne.w .send
 move.w mode,d1
 cmp.w prev7,d1
 beq.s .same
 moveq #41,d0
 cmp.w #2,d1
 beq.w .send
 moveq #46,d0
 cmp.w #3,d1
 beq.w .send
 moveq #35,d0
 cmpi.w #34,trans7
 bne.w .send
 moveq #42,d0
 bra.w .send
.same:
 cmpi.w #34,trans7
 bne.s .turn
 moveq #42,d0
 bra.w .send
.turn:
 tst.w power8
 beq.s .ordinary
 moveq #45,d0
 cmpi.w #1,job
 bne.w .send
 moveq #47,d0
 bra.w .send
.ordinary:
 move.w S+28,d1
 cmp.w turn7,d1
 beq.s .ui
 move.w msg,d1
 cmp.w #84,timer
 bhs.s .event
 cmp.w oldmsg7,d1
 beq.s .move
.event:
 cmpi.w #280,d1
 bhi.s .move
 lea fxmap7(pc),a0
 moveq #0,d0
 move.b (a0,d1.w),d0
 bne.w .send
.move:
 moveq #36,d0
 tst.w S+42
 bne.w .send
 move.w hp,d1
 cmp.w hp7,d1
 blo.w .send
 move.w player,d1
 cmp.w pos7,d1
 beq.s .silent
 moveq #32,d0
 lea terrain,a0
 cmpi.b #9,(a0,d1.w)
 bne.w .send
 moveq #33,d0
 bra.w .send
.ui:
 move.w pad7,d1
 move.w oldkey7,d2
 not.w d2
 and.w d2,d1
 beq.s .silent
 moveq #35,d0
 tst.w mode
 bne.w .send
 cmpi.w #1,prev7
 beq.w .send
 bra.s .silent
.send:
 move.w d0,lastfx
 addq.w #1,fxcount
 move.b d0,$320000
.silent:
 rts
fxmap7: incbin "fxmap.bin"

overlay7:
 tst.w demo7
 beq.s .title
 moveq #0,d0
 move.w demoindex,d0
 divu.w #10,d0
 add.w #93,d0
 lea panel+160,a1
 bsr line7
 moveq #98,d0
 bra.w .invite
.title:
 cmpi.w #4,mode
 bne.w .paid
 moveq #109,d0
 tst.w S+122
 beq.s .banner
 moveq #110,d0
.banner:
 lea panel,a1
 bsr line7
 lea panel+74,a0
 moveq #0,d0
 move.w seed,d0
 moveq #4,d2
.digits:
 divu.w #10,d0
 swap d0
 add.w #$2030,d0
 move.w d0,-(a0)
 clr.w d0
 swap d0
 dbra d2,.digits
 moveq #94,d0
 lea panel+80,a1
 bsr line7
 tst.w paid7
 beq.w .end
 moveq #100,d0
.invite:
 tst.w paid7
 beq.s .bottom
 tst.w credits7
 bne.s .bottom
 moveq #99,d0
.bottom:
 lea panel+240,a1
 bsr line7
 tst.w paid7
 beq.w .end
 moveq #108,d0
 lea panel+80,a1
 bsr line7
 lea panel+138,a0
 move.w credits7,d0
 move.w #$2030,d1
 bra.w decimal
.paid:
 tst.w paid7
 beq.w .end
 cmpi.w #2,mode
 bne.s .game
 moveq #101,d0
 tst.w credits7
 beq.s .ask
 moveq #105,d0
.ask:
 lea panel+160,a1
 bsr line7
 moveq #102,d0
 lea panel+240,a1
 bsr line7
 lea panel+296,a0
 moveq #0,d0
 move.w timer7,d0
 add.w #59,d0
 divu.w #60,d0
 move.w #$3030,d1
 bra.w decimal
.game:
 moveq #106,d0
 cmpi.w #5100,idle7
 bhs.s .tip
 cmpi.w #6,S+116
 bne.s .end
 moveq #103,d0
 lea panel+160,a1
 bra.s line7
.tip:
 lea panel+240,a1
 bra.s line7
.end:
 rts
line7:
 mulu.w #80,d0
 lea messages.l,a0
 adda.l d0,a0
 moveq #19,d0
.copy:
 move.l (a0)+,(a1)+
 dbra d0,.copy
 rts

curtain7:
 tst.w trans7
 beq.w .end
 lea curtainbuf,a0
 moveq #19,d0
.zero:
 clr.l (a0)+
 dbra d0,.zero
 tst.w mode
 beq.s .depth
 clr.w trans7
 bra.s .show
.depth:
 subq.w #1,trans7
 beq.s .show
 cmpi.w #33,trans7
 bne.s .end
 lea curtainbuf+26,a0
 move.w #$103e,(a0)+
 move.w #$1020,(a0)+
 lea panel+2,a1
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.l (a1)+,(a0)+
 move.w #$1020,(a0)+
 move.w depth,d0
 move.w #$2030,d1
 bsr.w decimal
.show:
 move.w #$7005,(a5)
 lea curtainbuf,a0
 bra.w fixrow
.end:
 rts


