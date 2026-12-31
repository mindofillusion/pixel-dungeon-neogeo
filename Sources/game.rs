// SPDX-License-Identifier: GPL-3.0-or-later
// Boucle logique Pixel Dungeon IR68 M200. Les données vidéo ne pilotent pas le combat.
#![no_std]
use core::ptr::{read_volatile as rd, write_volatile as wr};
#[inline(always)]
unsafe fn g(i: usize) -> u16 {
    rd((0x100210 + i * 2) as *const u16)
}
#[inline(always)]
unsafe fn p(i: usize, v: u16) {
    wr((0x100210 + i * 2) as *mut u16, v)
}
#[inline(always)]
unsafe fn tile(i: u16) -> u8 {
    rd((0x103000 + i as usize) as *const u8)
}
#[inline(always)]
unsafe fn change(i: u16, t: u8) {
    wr((0x103000 + i as usize) as *mut u8, t)
}
#[inline(always)]
unsafe fn message(i: u16) {
    p(9, i);
    p(10, 84);
}
#[inline(always)]
unsafe fn refresh() {
    p(16, 1);
}
#[inline(never)]
unsafe fn begin() {
    p(1, 165);
    p(2, 1);
    p(3, 30);
    p(4, 0);
    p(6, 1);
    p(7, 0);
    p(14, 0);
    p(15, 3);
    p(21, 0);
    p(24, 0);
    p(25, 0);
    p(26, 0);
    p(27, 0);
    p(57,0); p(58, 0); p(59, 0);
    message(1);
    refresh();
}
#[no_mangle]
pub unsafe extern "C" fn ir68_init() {
    p(0, 0x684e);
    p(5, 0);
    p(11, 0);
    p(12, 0);
    p(13, 0);
    p(8, 1); p(60,0); p(61,0);
    begin(); p(7,4);
}
#[inline(never)]
unsafe fn turn() {
    p(14, g(14).wrapping_add(1));
    p(25, 1);
    refresh()
}
#[inline(never)]
unsafe fn drink() {
    if g(6) == 0 {
        message(8);
        return;
    }
    let maximum=rd(0x100448 as *const u16);
    if g(3) >= maximum {
        message(9);
        return;
    }
    p(6, g(6) - 1);
    p(3, (g(3) + 12).min(maximum));
    p(7, 0);
    message(7);
    turn()
}
#[inline(never)]
unsafe fn interact() {
    let pos = g(1);
    match tile(pos) {
        43 => p(59,43),
        42 => p(58,34),
        41 => p(59,41),
        40 => p(59,38),
        38 => p(59,35),
        39 => p(59,36),
        36 => p(59,32),
        37 => p(59,33),
        33 => p(59,29),
        34 | 35 => p(59,30),
        32 => {
            let sun=rd(0x10209c as *const u8);
            let fire=rd(0x10209d as *const u8);
            p(58,if sun<3 && fire>=3 {27} else {26});
        }
        3 => p(59,16),
        30 => p(59,18),
        15 => { p(57,6); turn(); }
        27 => { p(58,10); }
        28 => { p(57,5); turn(); }
        29 => message(71),
        10 => {
            let mask = if pos == g(40) { 1 } else if pos == g(41) { 2 } else { 4 };
            if g(18) & mask == 0 {
                let mimic=mask==2 && rd(0x100458 as *const u16)!=0;
                if mimic && g(19)&8==0 { p(59,20);return; }
                p(18, g(18) | mask);
                if g(2)<=4 && mask!=4 {
                    p(4,g(4)+10);
                    if g(6)<99 { p(6,g(6)+1); }
                    message(4);
                } else {
                    p(4,g(4)+4);
                    if mask==2 && g(6)<99 { p(6,g(6)+1);message(155); }
                    else if mask==1 && (g(2)==6 || g(2)==11 || g(2)==16 || g(2)==21) { message(171); }
                    else { message(154); }
                }
                if mimic { p(4,g(4)+6);message(226); }
                change(pos, 11);
                p(57,3);
                turn();
            }
        }
        11 => message(5),
        7 => {
            if g(2) > 1 {
                p(2, g(2)-1);
                p(15, 2);
                message(11);
                refresh()
            } else {
                if rd(0x102028 as *const u16)!=0 { p(7,3); refresh(); } else { message(12) }
            }
        }
        8 => {
            if g(56)!=0 && g(32)!=0 { message(48); }
            else if g(2)<26 {
                p(2,g(2)+1); p(15,1); message(10); refresh();
            }
        }
        _ => {
            message(6); p(57,1);
            turn();
        }
    }
}
#[inline(never)]
unsafe fn hit(i: usize) {
    if rd(0x102076 as *const u16)!=0 { message(193); turn(); return; }
    if g(56)!=0 { p(28,g(32+i)); p(57,2); turn(); return; }
    p(21, 10);
    p(28, g(32 + i));
    // Commit the projected draw only for an actual ordinary melee attack.
    // Previewing a target or cancelling a menu must never spend RNG.
    if rd(0x102018 as *const u16)==6 {
        // One aligned big-endian projection, next RNG state then miss bits.
        // LLVM 19 may widen a volatile word followed by a variable BTST.
        let roll=rd(0x107004 as *const u32);
        wr(0x1002a4 as *mut u16,(roll >> 16) as u16);
        if roll & (1u32<<i) != 0 {
            message(610);
            turn();
            return;
        }
    }
    let mut power = 4 + (g(14) & 1);
    let mut mark=0u8;
    if g(60)==0 { power += 1; }
    if rd(0x102074 as *const u16)==0 {
        if rd(0x1020ae as *const u16) != 0 { power += 3; }
        power += rd(0x102066 as *const u16);
        let style=rd(0x102114 as *const u8);
        mark=(rd(0x102116 as *const u8)>>(2*style))&3;
        if mark==2 && tile(g(32+i))==9 { power+=2; }
        if style!=0 {
            let weak=g(36+i)<=6;
            if (style==1)==weak { power+=2; } else { power-=1; }
        }
        if rd(0x1020be as *const u8)==31 { power += 2; }
    }
    power += rd(0x102072 as *const u16);
    if g(17) & (1u16 << (12+i)) != 0 { power += 2; }
    p(57,7);
    match rd(0x102080 as *const u16) {
        1 => power += rd(0x102082 as *const u16),
        2 if g(3)*3<=rd(0x100448 as *const u16) => power += 4,
        3 => power += 3-rd(0x102050 as *const u16),
        5 if g(36+i)>=12 => power += 3,
        _ => {}
    }
    if g(36 + i) <= power {
        p(32 + i, 0);
        p(36 + i, 0);
        p(19, g(19) | (1u16 << i));
        p(4, g(4) + 2);
        message(3);
        if mark==1 {
            let max=rd(0x100448 as *const u16);
            if g(3)<max {
                let v=g(3)+2;
                p(3,if v>max {max} else {v});
                message(528);
            }
        }
    } else {
        p(36 + i, g(36 + i) - power);
        message(2);
    }
    turn()
}
#[inline(never)]
unsafe fn attempt(keys: u16, repeated: bool) {
    let old = g(1);
    let mut pos = old;
    if keys & 1 != 0 {
        pos -= 32
    }
    if keys & 2 != 0 {
        pos += 32
    }
    if keys & 4 != 0 {
        pos -= 1;
        p(26, 1)
    }
    if keys & 8 != 0 {
        pos += 1;
        p(26, 0)
    }
    let t = tile(pos);
    if t == 4 || t == 12 || pos == old {
        return;
    }
    if keys & 3 != 0 && keys & 12 != 0 {
        let h = (old & 0xffe0) | (pos & 31);
        let v = (pos & 0xffe0) | (old & 31);
        if blocks(tile(h)) && blocks(tile(v)) {
            return;
        }
    }
    if t == 5 {
        for i in 0..12 {
            if g(44 + i) == pos {
                p(17, g(17) | (1u16 << i));
                break;
            }
        }
        change(pos, 6);
        message(14);
        turn();
        return;
    }
    for i in 0..4 {
        if g(32 + i) == pos {
            hit(i);
            return;
        }
    }
    // Une impulsion volontaire permet de traverser une dalle révélée.
    // La répétition du stick ou du guidage n'y engage jamais le héros.
    if repeated && t == 25 {
        p(12,65535);
        message(590);
        return;
    }
    p(20, old);
    p(1, pos);
    p(24, 7);
    p(57,8);
    if t == 43 {
        message(381)
    } else if t == 42 {
        message(375)
    } else if t == 41 {
        message(372)
    } else if t == 40 {
        message(350)
    } else if t == 38 {
        message(332)
    } else if t == 39 {
        message(333)
    } else if t == 36 {
        message(321)
    } else if t == 37 {
        message(322)
    } else if t == 33 {
        message(298)
    } else if t == 34 || t == 35 {
        message(301)
    } else if t == 32 {
        message(252)
    } else if t == 3 {
        message(203)
    } else if t == 30 {
        message(206)
    } else if t == 15 {
        message(201)
    } else if t == 10 {
        message(15)
    } else if t == 8 || t == 7 {
        message(16)
    } else if g(9) == 15 || g(9) == 16 || g(9) == 201 {
        p(10, 0);
    }
    turn()
}
#[inline(always)]
fn blocks(t: u8) -> bool {
    t == 4 || t == 12 || t == 5
}
#[no_mangle]
pub unsafe extern "C" fn ir68_frame() {
    let keys = rd(0x100400 as *const u16);
    let press = keys & !g(11);
    p(11, keys);
    p(5, g(5).wrapping_add(1));
    if g(10) != 0 {
        p(10, g(10) - 1)
    }
    if g(21) != 0 {
        p(21, g(21) - 1);
        if g(21) == 0 {
            refresh();
        }
    }
    // Un impact interrompt la marche et le retour automatique jusqu'au
    // relâchement du stick ou une nouvelle impulsion. État de commande volatil.
    if g(27) >= 8 && g(12) != 0 {
        p(12, 65535)
    }
    if g(27) != 0 {
        p(27, g(27) - 1)
    }
    if g(12) != 0 && g(12) != 65535 {
        p(12, g(12) - 1)
    }
    if keys & 143 == 0 {
        p(12, 0)
    }
    if g(24) != 0 {
        p(24, g(24) - 1);
        return;
    }
    let mode = g(7);
    // Seule l'ouverture initiale du sac arme le maintien. Une annulation reste une annulation.
    if mode==1 && g(58)==0 && keys==32 && g(63)!=0 {
        if g(63)>=15 {
            p(58,30+rd(0x1020a8 as *const u8) as u16);
            p(63,0);
        } else { p(63,g(63)+1); }
        return;
    }
    p(63,0);
    if mode == 4 {
        if press & 12 != 0 { refresh(); }
        if press & 64 != 0 { p(59,6); return; }
        if press & 4 != 0 { p(60,g(60).wrapping_add(3)&3); }
        if press & 8 != 0 { p(60,g(60).wrapping_add(1)&3); }
        if press & 1 != 0 { p(8,g(8).wrapping_add(1)); }
        if press & 2 != 0 { p(8,g(8).wrapping_sub(1)); }
        if press & 128 != 0 { p(61,g(61)^1); }
        if press & 16 != 0 { begin(); }
        if press & 32 != 0 { p(59,2); }
        return;
    }
    if mode == 2 {
        if press & 64 != 0 { p(59,6); return; }
        if press & 32 != 0 { p(7,4); refresh(); return; }
        if press & 16 != 0 {
            begin();
        }
        return;
    }
    if mode == 3 {
        if press & 48 != 0 {
            p(7, 4);
            refresh();
            p(10, 0);
        }
        return;
    }
    if mode == 0 && g(58)>=36 {
        if press & 32 != 0 { p(7,1);p(58,g(58)-12);refresh(); }
        else if press & 15 != 0 { p(59,47); }
        else if press & 16 != 0 { p(59,48); }
        return;
    }
    if mode == 0 && g(58)>=34 {
        if press & 32 != 0 { p(58,0);message(375); }
        else if press & 16 != 0 { p(59,42); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)==32 {
        if press & 32 != 0 { p(58,10); }
        else if press & 16 != 0 { p(59,40); }
        return;
    }
    if mode == 0 && g(58)>=30 {
        if press & 32 != 0 { p(58,0);message(350); }
        else if press & 16 != 0 { p(59,39); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)>=28 {
        if press & 32 != 0 { p(58,0);message(332); }
        else if press & 16 != 0 { p(59,37); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)>=26 {
        if press & 32 != 0 { p(58,0);message(252); }
        else if press & 16 != 0 { p(59,23); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)>=24 {
        if press & 32 != 0 { p(58,0);message(322); }
        else if press & 16 != 0 { p(59,34); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)>=22 {
        if press & 32 != 0 { p(58,0);message(298); }
        else if press & 16 != 0 { p(59,31); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)>=20 {
        if press & 32 != 0 { p(58,0);message(203); }
        else if press & 16 != 0 { p(59,17); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 0 && g(58)>=10 {
        if press & 32 != 0 { p(58,0);message(70); }
        else if press & 128 != 0 && rd(0x1020bd as *const u8)==3 { p(58,32); }
        else if press & 16 != 0 { p(59,12); }
        else if press & 5 != 0 { p(58,10+((g(58)-7)&3)); }
        else if press & 10 != 0 { p(58,10+((g(58)-9)&3)); }
        return;
    }
    if mode == 1 && g(58)>=220 {
        if press & 240 != 0 { p(58,g(58)-170); refresh(); }
        return;
    }
    if mode == 1 && g(58)>=208 {
        if press & 32 != 0 { p(58,g(58)-180); }
        else if press & 16 != 0 { p(59,50); }
        else { return; }
        refresh();
        return;
    }
    if mode == 1 && g(58)>=200 {
        let v=g(58);
        let start=if v>=204 {204} else {200};
        if press & 32 != 0 { p(58,if v>=204 {15} else {14}); }
        else if press & 16 != 0 { p(59,49); }
        else if press & 64 != 0 {
            if v>=204 { p(58,200+rd(0x102114 as *const u8) as u16); }
            else { p(58,204+rd(0x102115 as *const u8) as u16); }
        }
        else if press & 5 != 0 { p(58,if v==start {start+2} else {v-1}); }
        else if press & 10 != 0 { p(58,if v==start+2 {start} else {v+1}); }
        else { return; }
        refresh();
        return;
    }
    if mode == 1 && g(58)>=180 {
        if press & 96 != 0 { p(58,g(58)-20); refresh(); }
        return;
    }
    if mode == 1 && g(58)>=160 {
        if press & 16 != 0 { p(58,g(58)+20);refresh();return; }
        if press & 96 != 0 { p(58,g(58)-20); refresh(); }
        return;
    }
    if mode == 1 && g(58)>=140 {
        if press & 16 != 0 { p(58,g(58)+20);refresh();return; }
        if press & 96 != 0 { p(58,g(58)-90); refresh(); }
        return;
    }
    if mode == 1 && g(58)>=130 {
        if press & 32 != 0 { p(58,g(58)-114); refresh(); }
        else if press & 16 != 0 { p(59,45); }
        return;
    }
    if mode == 1 && g(58)>=80 {
        let slot=(g(58)-80)%10;
        if press & 160 != 0 { p(58,60+slot); refresh(); }
        else if (g(60)==1 || g(60)==3) && press & 16 != 0 { p(59,44); }
        else if g(60)==0 || g(60)==2 {
            if press & 1 != 0 { p(58,90+slot); }
            else if press & 2 != 0 { p(58,100+slot); }
            else if press & 4 != 0 { p(58,110+slot); }
            else if press & 8 != 0 { p(58,120+slot); }
            else if press & 16 != 0 && g(58)>=90 { p(59,44); }
            refresh();
        }
        return;
    }
    if mode == 1 && g(58)>=70 {
        let page=g(58);
        if press & 96 != 0 { p(58,30+rd(0x1020a8 as *const u8) as u16); }
        else if press & 5 != 0 { p(58,if page==70 {49} else {page-1}); }
        else if press & 10 != 0 { p(58,if page==79 {40} else {page+1}); }
        else { return; }
        refresh();
        return;
    }
    if mode == 1 && g(58)>=50 {
        if press & 160 != 0 { p(58,g(58)-(if g(58)>=60 {30} else {20})); refresh(); }
        else if press & 16 != 0 && g(58)<60 { p(58,g(58)+170); refresh(); }
        else if press & 16 != 0 && g(58)>=60 && rd(0x1020b5 as *const u8)>=4 { p(58,g(58)+20); refresh(); }
        else if press & 64 != 0 { p(58,g(58)+90);refresh(); }
        else if press & 15 != 0 { p(58,if g(58)>=60 {g(58)-10} else {g(58)+10}); refresh(); }
        return;
    }
    if mode == 1 && g(58)>=40 {
        let page=g(58);
        if press & 96 != 0 {
            p(58,if page<48 {page-10} else {30+rd(0x1020a8 as *const u8) as u16});
        } else if press & 5 != 0 { p(58,if page==40 {79} else {page-1}); }
        else if press & 10 != 0 { p(58,if page==49 {70} else {page+1}); }
        else { return; }
        refresh();
        return;
    }
    if mode == 1 && g(58)>=30 {
        if press & 128 != 0 { p(58,g(58)+20);refresh();return; }
        if press & 64 != 0 { p(58,g(58)+10);refresh();return; }
        if press & 32 != 0 { p(58,0);refresh(); }
        else if press & 16 != 0 { p(59,25); }
        else if press & 15 == 1 && rd(0x10203e as *const u8)!=0 {
            p(58,rd(0x10203e as *const u8) as u16); refresh();
        }
        else if press & 5 != 0 { p(58,30+((g(58)-23)&7)); }
        else if press & 10 != 0 { p(58,30+((g(58)-29)&7)); }
        return;
    }
    if mode == 1 && g(58)>=28 {
        if press & 32 != 0 { p(58,14); }
        else if press & 16 != 0 { p(59,24); }
        else if press & 64 != 0 { p(58,g(58)+180); refresh(); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 1 && g(58)>=24 {
        if press & 32 != 0 { p(58,16); }
        else if press & 16 != 0 { p(59,21); }
        else if press & 64 != 0 { p(59,46); }
        else if press & 128 != 0 { p(59,22); }
        else if press & 5 != 0 { p(58,if g(58)==24 {26} else {g(58)-1}); }
        else if press & 10 != 0 { p(58,if g(58)==26 {24} else {g(58)+1}); }
        return;
    }
    if mode == 1 && g(58)>=22 {
        if press & 32 != 0 { p(58,9); }
        else if press & 16 != 0 { p(59,19); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 1 && g(58)>=16 {
        if press & 32 != 0 { p(58,9); }
        else if press & 16 != 0 { p(59,15); }
        else if press & 64 != 0 { p(58,g(58)+114); refresh(); }
        else if press & 128 != 0 { p(58,24); }
        else if press & 5 != 0 { p(58,16+((g(58)+3)&3)); }
        else if press & 10 != 0 { p(58,16+((g(58)+1)&3)); }
        return;
    }
    if mode == 1 && g(58)>=14 {
        if press & 32 != 0 { p(58,9); }
        else if press & 16 != 0 { p(59,14); }
        else if press & 64 != 0 && g(58)==15 { p(58,204+rd(0x102115 as *const u8) as u16); refresh(); }
        else if press & 64 != 0 && g(58)==14 { p(58,200+rd(0x102114 as *const u8) as u16); refresh(); }
        else if press & 128 != 0 { p(58,28); }
        else if press & 15 != 0 { p(58,g(58)^1); }
        return;
    }
    if mode == 1 && g(58)==11 {
        if press & 32 != 0 { p(58,0);refresh(); }
        else if press & 5 != 0 { p(59,28); }
        else if press & 10 != 0 { p(59,27); }
        return;
    }
    if mode == 1 && g(58)==9 {
        if press & 32 != 0 { p(58,0);refresh(); }
        else if press & 16 != 0 { p(59,11); }
        else if press & 64 != 0 { p(58,0);p(59,5); }
        else if press & 128 != 0 { p(59,13); }
        else if press & 1 != 0 { p(58,16); }
        else if press & 2 != 0 { p(58,22); }
        else if press & 4 != 0 { p(58,14); }
        else if press & 10 != 0 { p(58,15); }
        return;
    }
    if mode == 1 && g(58) >= 7 {
        if press & 32 != 0 || g(58)==8 && press & 16 != 0 { p(58,0);refresh(); }
        else if press & 64 != 0 { p(59,26); }
        else if g(58)==7 {
            if press & 16 != 0 { p(59,10); }
            else if press & 5 != 0 { p(59,9); }
            else if press & 10 != 0 { p(59,8); }
        }
        return;
    }
    if mode == 1 && g(58) != 0 {
        if press & 32 != 0 { p(58, 0); }
        else if press & 16 != 0 {
            if g(58)==6 { p(7,4); refresh(); } else { p(59,g(58)); }
            p(58,0);
        }
        return;
    }
    if press & 32 != 0 {
        if mode==0 && keys==32 { p(63,1); }
        p(7, mode ^ 1);
        refresh();
        return;
    }
    if mode == 1 {
        if press & 128 != 0 { p(58,6); return; }
        if press & 1 != 0 { p(58, 1); return; }
        if press & 2 != 0 { p(58, 2); return; }
        if press & 4 != 0 { p(58, 3); return; }
        if press & 8 != 0 { p(58, 4); return; }
        if press & 64 != 0 { p(58,9);refresh();return; }
        if press & 16 != 0 {
            p(59,7);
        }
        return;
    }
    if press & 64 != 0 {
        drink();
        return;
    }
    if press & 16 != 0 {
        interact();
        return;
    }
    if keys & 128 != 0 && keys & 15 == 0 {
        if rd(0x102028 as *const u16)!=0 {
            if g(12)==0 || press & 128 != 0 {
                let step=rd((0x106000+g(1) as usize) as *const u8) as u16;
                if step!=0 { p(12,9); attempt(step,press & 128 == 0); }
            }
        } else if press & 128 != 0 { p(57,1); turn(); }
        return;
    }
    if keys & 15 != 0 && (press & 15 != 0 || g(12) == 0) {
        p(12, 10);
        attempt(keys,press & 15 == 0);
    }
}
