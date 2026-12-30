# M200 · Technical report

[Home](README.en.md) · [Rapport français](Rapport-M200.md) · [Illustrated guide](Playing.md) · [French development log](Journal-M200.md) · [Build and test setup](Reconstruction.md)

**M200 is a release candidate for version 1.0 of the Neo Geo adaptation.** Four heroes can explore 26 floors, defeat five guardians and bring the Amulet back to the surface. The bench uses an instrumented Geolith core on the SER5. The Windows frontend, physical controls and real Neo Geo hardware still need hands-on testing. The adaptation changes map size, enemy groups, equipment and several rules from the Android game.

## Three things to try

1. **Test movement.** Hold D alone for half a second at the title to switch languages. Tap D to toggle hard mode. Start with the Warrior on seed 00001. Attack twice diagonally up-right. Press D to search, move one tile left, then hold right. The hero stops before the revealed trap. Release the stick before choosing your next move.
2. **Compare routes.** Press D and Up together at the title. Choose the step with Left and Right and adjust the value with Up and Down. Enter 53584 and confirm with A. Opening the first secret passage cuts the shortest route from 94 steps to 46. Seed 00641 starts with all twelve connections in place.
3. **Resume without a reader.** Press B, Left, A to save in RAM. Move away, then press B, Right, A to restore the position. With a disposable card image, B, Up, A saves and B, Down, A loads. Wait for the card verification message before closing the emulator.

## Controls and presentation

Taking a hit stops continuous walking. A short B press during a step opens the bag once the animation ends. Another input can cancel the request. The bag rejects ambiguous directions when selecting card or RAM. Diagonals still work for walking and fighting.

Both languages have twenty help pages. The interface previews shot damage, boss defenses and remaining effect durations. Projectiles face their destination, torches light nearby tiles and the four title demos explain each hero’s controls. The 29 sound effects come from the original assets. No music is included.

## One seed for 26 floors

A run stores one 16-bit seed. Floor number and generator version determine how to rebuild each map. New games use layout 10. Older runs keep their original layout rules. A floor uses a 32 × 32 grid with up to four enemy slots. Ordinary rooms use nine centers. Boss arenas have fewer variations and the final temple is fixed.

The [host check](Sources/exhaustif.py) covers all 65,536 seeds at each of the 26 depths. Traversable tiles are connected and objectives are reachable in the Python reference model across **1,703,936 seed and floor pairs**. Of 1,244,160 hidden passages, 286,945 shorten the route to the exit. The greatest saving is 50 steps on one floor. Distances use four directions and exclude the cost of actions. On Geolith, the tests compare selected maps produced by the 68000 with the reference model.

## Combat and progression

- The first two floors unlock weapons and armor. Upgrades apply across each category. Engravings stay with individual weapons. The game derives item ownership from opened chests.
- Throwing seeds can disarm traps. Ground enemies can trigger revealed traps. Bats fly and scorpions retreat to keep their range.
- The ghost can ask you to hunt a fetid rat. The interface helps anticipate Tengu’s jumps, guard movements and Yog’s defenses.
- In new hard-mode runs, the Amulet wakes surviving enemies. Mobile fighters out of sight approach the arrival stairs. A second 1,024-byte direction map is rebuilt in RAM and adds no bytes to the save.

## Storage and compatibility

| Component | Size |
|---|---:|
| Each .neo file | 3,411,968 bytes |
| Compiled Rust | 8,160 bytes |
| 68000 engine, campaign / arcade | 43,822 / 43,850 bytes |
| Short messages per language | 595 × 80 bytes |
| Help per language | 4,480 bytes |
| Sample data before padding | 251,904 bytes |
| PD68 M5 save | 832 bytes |
| Active run, manual slot, readback and checkpoint | 4 × 832 bytes before alignment |

A save takes 13 of the 27 usable blocks on a 2 KiB card. An initially empty card has 896 bytes left after one save, enough to write a replacement. Blocks may be scattered. The game checks both allocation tables, their checksums, directory entries, chain lengths and overlapping blocks. It reads the saved data back for comparison. Power loss during a write can still damage a card.

The .neo game ID now matches 684F in P1 and existing saves. The adjustment replaces the packaging template’s default value within the game project. The released ROMs use the original kit. See the [separate IR68 update and test results](Revue-IR68.md).

## Test coverage

The [281 scenarios](Sources/scenarios.txt) cover the campaign, three ROM variants, four heroes, two languages, paid play, 34 sample cards and RAM recovery after removal of the reader. The [results](Validation/bilan.txt) list exit codes. Card tests use disposable copies. An [independent rebuild](Reconstruction.md) produced byte-for-byte matches for all three files sent to the bench.

Remaining work includes testing physical sticks and cabinet displays, verifying memory cards on real hardware and gathering balance feedback from players unfamiliar with the layouts.
