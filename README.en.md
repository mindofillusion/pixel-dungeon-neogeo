# Pixel Dungeon for Neo Geo · M207

[Français](README.md) · **English** · [Illustrated player guide](Playing.md)

## [M207 · The sewers](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Sewers/Pixel-Dungeon-M207-Sewers.neo)

**[Download the new preview](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Sewers/Pixel-Dungeon-M207-Sewers.neo)** · [Three illustrated routes](Sewers.en.md) · [Local test results](Validation/M207-Sewers/README.md)

Play all 26 floors with new rooms on floors one through four. For a quick look in Geolith, hold **D** at the title to switch to English. Choose the Warrior on normal difficulty, use **D + up** to enter **01050**, start a new run and tap right seven times. Try **01865** for a bridge or **00308** for animated drains.

![A sewer bridge](Validation/M207-Sewers/aes/bridge.png) ![Strips of tall grass](Validation/M207-Sewers/aes/stripes.png)

**Back up your memory card.** Both campaign ROMs use the same slot. Keep your 6/7 run safe before starting a 6/8 game. The older ROM cannot load that new save. Two RAM checkpoints remain available without a card.

## [M207-Campaign · Previous preview](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/Pixel-Dungeon-M207-Campaign.neo)

The [first M207 campaign](Campaign.en.md) integrates Atlas maps with combat, quests and saving. Start on floor one, defeat all five guardians, retrieve the Amulet on floor 26 and return to the surface. The twenty generated maps include the market. The arenas and temple retain their M206 layouts.

**[Download M207-Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/Pixel-Dungeon-M207-Campaign.neo)** · [Controls and four seeds to try](Campaign.en.md) · [Technical notes](tools/parity/Campaign.md) · [Geolith tests](Validation/M207-Campaign/README.md)

![Selecting a hero](Validation/M207-Campaign/aes/aes-depart.png) ![Using liquid flame](Validation/M207-Campaign/aes/aes-fire.png)

**Back up your card first.** Start a fresh run for M207 layouts. M5 and M6 saves resume on their original maps. Older ROMs cannot read new runs. Development continues on room details, items, creatures and physical hardware testing.

**For a first Geolith run**, supply your own AES or MVS BIOS. At the title, hold **D** to switch to English, keep seed **00001** and press **A** to start. Try **00011** to find a locked door and a barricade on the first floor. Two RAM checkpoints support play without a card during the current session.

[Build the campaign](BUILD.md) · [Run the M207 scenarios](GEOLITH.md) · [Differences from the original](Fidelity.md#english-summary)

## Other available versions

**[M207 Atlas](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M207-Atlas)** — Pick a seed and walk the layouts of 20 floors. This experimental ROM lets you explore without combat. [Controls and sample seeds](Atlas.en.md) · [Results](Validation/M207/README.md)

[Build without a private SDK](BUILD.md#english-instructions) · [M200 reproduction report](Validation/Reconstruction-M200.md#english-overview) · [Run all 311 M206 tests with your BIOS files](GEOLITH.md#english-instructions)

[M206 validation](Validation/M206/README.md) · [Tracking Watabou updates](UPSTREAM.md#english-workflow)

**M206 is a playable development preview.** This unofficial IR68 adaptation of [Watabou’s Pixel Dungeon](https://github.com/watabou/pixel-dungeon) runs on the Neo Geo AES and MVS targets. Pick one of four heroes, descend 26 floors, defeat five bosses, claim the Amulet and make it back to the surface.

**[Download the M206 campaign ROM](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206.neo)** · [All builds and checksums](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M206)

![The four heroes on the M206 title screen](Validation/M206/aes-guide-lang170-1.png)

**New in M206** · Fresh runs use opposed melee rolls, armor that can completely absorb a hit and depth-dependent poison. Crabs and bats move in half-turns. Monks can strike twice. To review the six most recent HP losses, hold **B**, release, then press **D** and **A**. On paid cabinets, confirm only from the quests page. If you see the end-credit prompt, cancel with **B**. See [what matches Watabou and what still differs](Fidelity.md#english-summary).

The [previous M201 candidate](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M201) remains available. Back up your card before switching versions.

## Development status

**Hold D by itself for half a second on the title screen to switch to English.** Tap D to toggle hard mode. A second long press switches back to French. Your language choice lasts until you switch again or restart.

New games use angled corridors, side chambers and hidden vaults. Throw a seed onto a revealed trap, lure a monster onto it or disarm it with D. The first two floors unlock weapons and armor. You can engrave a weapon with a rune. In hard mode, picking up the Amulet wakes surviving enemies.

The stick and four buttons handle all game actions. The maps, enemy groups, equipment and quests have been adapted for Neo Geo. Android saves are incompatible. The game has 29 sound effects and no music. BIOS files are excluded.

On SER5, [M207 Campaign](Validation/M207-Campaign/README.md) passed 92 cases and 16 cold reloads at door 29 under Geolith, including 88 returns to the surface. Separate generation diagnostics checked initial floor states for all 65,536 seeds on both BIOS variants.

The [M206 test suite](Sources/scenarios.txt) covers 311 scenarios on the [public Geolith bench tested on SER5](Validation/M206/README.md). The Windows frontend, physical controller feel and real Neo Geo hardware still need hands-on testing. See the [results](Validation/README.md), [M200 report](Report-M200.md) and [roadmap](ROADMAP.md).

## Run the game in Geolith

1. Set up Geolith with your own AES or MVS BIOS. Map the stick and player 1 buttons A through D. For paid MVS play, also map Coin 1 and Start 1.
2. Open one of the .neo files below. The GitHub source archives are for developers. Playing a ROM requires no IR68 installation.
3. For a first run, leave the Warrior selected with seed **00001** and normal difficulty. Press **A**. If the demo is running, press and release a button to return to the title first.

| Build | Where you start |
|---|---|
| [Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206.neo) | Floor 1, free play on AES and MVS. |
| [Arcade](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206-Arcade.neo) | MVS credit play. Insert a coin and press Start or A. AES stays in free play. |
| [Finale](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/Pixel-Dungeon-M206-Finale.neo) | Face Yog on floor 25, then pursue the Amulet and return home. No card required. |

Check downloads against [SHA256SUMS.txt](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M206/SHA256SUMS.txt).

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

The [M6 save](Storage.md) still fits in 832 bytes. M5 runs retain their format, rules and layout. M201 cannot read M6. The 34 sample cards include four older layout versions. Back up your card before saving over an older run. Try the [sample cards](Cartes/README.md) with a separately named ROM copy. See [save instructions and error messages](Playing.md#saving-and-resuming).

## Feedback and source

[Report an issue](https://github.com/mindofillusion/pixel-dungeon-neogeo/issues) with your ROM variant, emulator version or hardware, AES or MVS mode, card status, hero, seed, difficulty, floor and steps to reproduce. A screenshot helps. Please leave out BIOS files.

[Sources](Sources/README.md) includes the game, converters, tests and original assets used in this adaptation. Full Git clones and public Debian 13 tools are sufficient to build the game with VASM. See the [IR68 review and compiler tests](Revue-IR68.md). See [build and test instructions](Reconstruction.md) for the development environment.

Original Pixel Dungeon © 2012–2015 Oleg Dolya (Watabou). [GNU GPL version 3 or later](LICENSE.txt).
