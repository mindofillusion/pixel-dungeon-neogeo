; M51. Le tir ne survit qu'a une reprise exacte de la position.
aim51 equ campaign+46
cool52 equ campaign+48
purge51:
 tst.w mobs+2
 bne.s .alive
 clr.w cool52
.alive:
 move.w aim51,d0
 beq.s .end
 cmp.w player,d0
 bne.s .cancel
 tst.w mobs+2
 bne.s .end
.cancel:
 clr.w aim51
.end:
 rts

shoot51:
 tst.w cool52
 beq.s .ready
 subq.w #1,cool52
 rts
.ready:
 move.w (a4),d3
 beq.w .cancel
 lea vision,a1
 tst.b (a1,d3.w)
 beq.w .cancel
 bsr wake49
 bne.w .cancel
 move.w d3,d0
 bsr dist12
 cmpi.w #2,d0
 blo.w flee120
 cmpi.w #5,d0
 bhi.w .cancel
 move.w aim51,d0
 bne.s .release
 move.w player,aim51
 rts
.release:
 move.w #1,cool52
 clr.w aim51
 cmp.w player,d0
 bne.s .miss
 tst.w campaign+214
 beq.s .damage
 subq.w #1,campaign+214
 move.w #47,msg
 bra.s .notice
.damage:
 moveq #5,d0
 bsr protect15
 beq.s .cancel
 jsr absorb82.l
 beq.s .cancel
 move.w #9,hurt
 move.w #346,msg
 record205 12,d0
 sub.w d0,hp
 bhi.s .notice
 clr.w hp
 move.w #2,mode
 rts
.miss:
 move.w #347,msg
.notice:
 move.w #60,timer
 rts
.cancel:
 clr.w aim51
 rts

; M120. Un pas cardinal qui gagne une case puis un tour de récupération.
; Une visée déjà engagée se perd au contact sans offrir un pas gratuit.
flee120:
 tst.w aim51
 beq.s .try
 clr.w aim51
 rts
.try:
 lea steps120(pc),a3
 moveq #3,d5
.loop:
 move.w (a4),d3
 move.w (a3)+,d2
 jsr canwalk.l
 bne.s .next
 move.w d2,d4
 move.w d2,d0
 bsr dist12
 cmpi.w #2,d0
 bne.s .next
 move.w d4,(a4)
 move.w #1,cool52
 move.w #479,d0
 bsr notice4
 bsr snare113
 bsr mob27
 bra.w purge51
.next:
 dbra d5,.loop
 rts
steps120: dc.w 1,-1,32,-32

overlay51:
 tst.w mode
 bne.w .end
 tst.w aim51
 bne.s .warn
 tst.w cool52
 beq.s .end
 cmpi.w #348,msg
 bne.s .end
 tst.w timer
 beq.s .end
.warn:
 tst.w demo7
 bne.s .end
 cmpi.w #5100,idle7
 bhs.s .end
 tst.w failcard
 bne.s .end
 tst.w aim51
 bne.s .estimate
 move.w #349,d0
 lea panel+240,a1
 bra.w line7
.estimate:
 move.w #345,d0
 lea panel+240,a1
 bsr line7
 moveq #0,d0
 tst.w campaign+214
 bne.s .print
 moveq #5,d0
 bsr protect15
 moveq #0,d1
 move.b guard82,d1
 sub.w d1,d0
 bpl.s .print
 moveq #0,d0
.print:
 lea panel+268,a0
 move.w #$3030,d1
 jmp decimal.l
.end:
 rts

validate51:
 move.w 48(a0),d0
 beq.s .aim
 cmpi.w #1,d0
 bne.s .bad
 tst.w 46(a0)
 bne.s .bad
 bra.s .level
.aim:
 move.w 46(a0),d0
 beq.s .ok
 cmp.w 70(a0),d0
 bne.s .bad
.level:
 moveq #0,d0
 move.b 60(a0),d0
 sub.w #22,d0
 cmpi.w #2,d0
 bhi.s .bad
 mulu.w #20,d0
 lea 700(a0),a2
 adda.w d0,a2
 tst.w 10(a2)
 beq.s .bad
 btst #1,4(a2)
 bne.s .bad
 btst #5,2(a2)
 bne.s .bad
 tst.b 17(a2)
 beq.s .bad
 move.w 46(a0),d1
 beq.s .ok
 move.w 10(a2),d0
 bsr between60
 subq.w #2,d0
 cmpi.w #3,d0
 bhi.s .bad
.ok:
 moveq #0,d0
 rts
.bad:
 moveq #1,d0
 rts

; Cible touchee mais vivante. Le compteur passe a 1 des ce tour.
interrupt52:
 cmpi.w #2,d3
 bne.s .end
 tst.w aim51
 beq.s .end
 clr.w aim51
 move.w #2,cool52
 move.w #348,d0
.end:
 rts
