# Pixel Dungeon for Neo Geo · M201

[Français](README.md) · **English** · [Illustrated player guide](Playing.md)

[Build without a private SDK](BUILD.md#english-instructions) · [M200 reproduction report](Validation/Reconstruction-M200.md#english-overview) · [Run all 288 tests with your BIOS files](GEOLITH.md#english-instructions)

[M201 changes and results](Validation/M201/README.md) · [Tracking Watabou updates](UPSTREAM.md#english-workflow)

**M201 is a playable release candidate for 1.0.** This unofficial IR68 adaptation of [Watabou’s Pixel Dungeon](https://github.com/watabou/pixel-dungeon) runs on the Neo Geo AES and MVS targets. Pick one of four heroes, descend 26 floors, defeat five bosses, claim the Amulet and make it back to the surface.

**[Download the campaign ROM](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M201/Pixel-Dungeon-M201.neo)** · [All builds and checksums](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M201)

![The four heroes on the M201 title screen](Validation/M201/aes-guide-lang170-1.png)

**New in M201** · New games have no traps on floor one. Shadow shots and poison are visible, dim walls retain the regional tileset and the locked chest prompt only appears on a locked chest.

## Development status

**Hold D by itself for half a second on the title screen to switch to English.** Tap D to toggle hard mode. A second long press switches back to French. Your language choice lasts until you switch again or restart.

New games use angled corridors, side chambers and hidden vaults. Throw a seed onto a revealed trap, lure a monster onto it or disarm it with D. The first two floors unlock weapons and armor. You can engrave a weapon with a rune. In hard mode, picking up the Amulet wakes surviving enemies.

The stick and four buttons handle all game actions. The maps, enemy groups, equipment and quests have been adapted for Neo Geo. Android saves are incompatible. The game has 29 sound effects and no music. BIOS files are excluded.

The [test suite](Sources/scenarios.txt) covers 288 scenarios on the [public Geolith bench tested on SER5](Validation/M201/README.md). The Windows frontend, physical controller feel and real Neo Geo hardware still need hands-on testing. See the [results](Validation/README.md), [M200 report](Report-M200.md) and [roadmap](ROADMAP.md).

## Run the game in Geolith

1. Set up Geolith with your own AES or MVS BIOS. Map the stick and player 1 buttons A through D. For paid MVS play, also map Coin 1 and Start 1.
2. Open one of the .neo files below. The GitHub source archives are for developers. Playing a ROM requires no IR68 installation.
3. For a first run, leave the Warrior selected with seed **00001** and normal difficulty. Press **A**. If the demo is running, press and release a button to return to the title first.

| Build | Where you start |
|---|---|
| [Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M201/Pixel-Dungeon-M201.neo) | Floor 1, free play on AES and MVS. |
| [Arcade](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M201/Pixel-Dungeon-M201-Arcade.neo) | MVS credit play. Insert a coin and press Start or A. AES stays in free play. |
| [Finale](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M201/Pixel-Dungeon-M201-Finale.neo) | Face Yog on floor 25, then pursue the Amulet and return home. No card required. |

Check downloads against [SHA256SUMS.txt](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M201/SHA256SUMS.txt).

## Controls

At the title, press left or right to choose a hero and up or down to adjust the seed. Press **D and Up together** to enter a specific seed. Left and right change the step, up and down adjust the value. Confirm with A or cancel with B. Release, then press A to start. B loads the card and C restores the automatic checkpoint in free play.

| In the dungeon | Action |
|---|---|
| Stick | Move or bump an enemy to attack. Diagonals work. Release between turns. |
| A | Open a chest or take the stairs under your feet. |
| B | Open the bag and map. Press again to cancel or close. |
| C | Drink a healing potion. |
| D | Search and spend a turn. With the Amulet, follow the route back. |
| B then A | Select a target with the stick and fire with A. |
| B then C | Eat with A or rest with D. |
| Hold B, release, then C | Browse the 20 help pages with the stick. |

## Save and resume

Tap and release **B**, move the stick, then confirm with **A**. Cancel with **B**.

| Storage | Save | Load |
|---|---|---|
| Session RAM | B ← A | B → A |
| Memory card | B ↑ A | B ↓ A |

A run takes **832 bytes**. Writing requires 13 free blocks, which can be scattered. Writing to the card also updates the manual RAM slot. Wait for **CARD VERIFIED / RAM OK** before closing Geolith. If only RAM is confirmed, keep playing in the same session until you can save to a working card. Both RAM checkpoints disappear on reset or exit.

In **paid MVS play**, B, D, A ends the credit and clears RAM saves. After about 80 seconds of inactivity, press Start during the ten-second countdown to keep playing. If time runs out the cabinet clears the session. After death, use a credit and Start or C within about ten seconds to continue. C at the title is disabled. A successful card load at the title costs a credit.

M201 keeps the PD68 M5 save format and the original layout of older runs. The 34 sample cards include four older layout versions. Back up your card before saving over an older run. Try the [sample cards](Cartes/README.md) with a separately named ROM copy. See [save instructions and error messages](Playing.md#saving-and-resuming).

## Feedback and source

[Report an issue](https://github.com/mindofillusion/pixel-dungeon-neogeo/issues) with your ROM variant, emulator version or hardware, AES or MVS mode, card status, hero, seed, difficulty, floor and steps to reproduce. A screenshot helps. Please leave out BIOS files.

[Sources](Sources/README.md) includes the game, converters, tests and original assets used in this adaptation. Full Git clones and public Debian 13 tools are sufficient to build the game with VASM. See the [IR68 review and compiler tests](Revue-IR68.md). See [build and test instructions](Reconstruction.md) for the development environment.

Original Pixel Dungeon © 2012–2015 Oleg Dolya (Watabou). [GNU GPL version 3 or later](LICENSE.txt).
