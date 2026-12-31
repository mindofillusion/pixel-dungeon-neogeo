// Conversion des tuiles 4 bits et des écrans d'interface. Exécuté à la construction.
use ir68_2d::sprite::Tile;
use std::fs;
fn main() {
    if std::env::args().nth(1).is_none() {
        return;
    }
    let mut out = vec![];
    for chunk in fs::read("c.raw").unwrap().chunks_exact(256) {
        out.extend(ir68_3d::tiles::sprite(chunk.try_into().unwrap()).unwrap());
    }
    assert!(out.len() <= 1048576);
    out.resize(1048576, 0);
    fs::write("c1.bin", out).unwrap();
    let mut v = vec![];
    for a in fs::read("scene.raw").unwrap().chunks_exact(3) {
        let t = Tile::new(u16::from_be_bytes([a[0], a[1]]) as u32, a[2], false, false).unwrap();
        for w in t.words() {
            v.extend(w.to_be_bytes())
        }
    }
    let panels = v.split_off(v.len() - (4 * 273 + 22 * 36) * 4);
    fs::write("panelsen.bin", panels).unwrap();
    let english = v.split_off(v.len()-4368);
    fs::write("heroesen.bin", english).unwrap();
    let heroes = v.split_off(v.len()-4368);
    fs::write("heroes.bin", heroes).unwrap();
    fs::write("screens.bin", v).unwrap();
}
