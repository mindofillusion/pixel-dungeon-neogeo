# Pixel Dungeon for Neo Geo · M93

[Français](README.md) · **English** · [Illustrated player guide](Playing.md)

**M93 is a playable development build.** This unofficial IR68 adaptation of [Watabou’s Pixel Dungeon](https://github.com/watabou/pixel-dungeon) runs on the Neo Geo AES and MVS targets. Pick one of four heroes, descend 26 floors, defeat five bosses, claim the Amulet and make it back to the surface.

**[Download the campaign ROM](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93.neo)** · [All builds and checksums](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M93)

![The four heroes on the M93 title screen](Validation/aes-titre-0.png)

## Development status

The full campaign, seeded generation, class abilities, equipment upgrades, quests and saves with or without a card are playable. Combat, movement, items and quests have been adapted for a stick and four buttons. **The game interface is in French.** The [English guide](Playing.md) explains the French prompts. Android saves are incompatible. Sound effects are included. Music and BIOS files are omitted.

The instrumented Geolith core on the SER5 passed **107 scenarios**, including 13 full runs from floor 1. The Windows frontend, physical controller feel and real Neo Geo hardware still need hands-on testing. See the [test results](Validation/README.md), [M93 report](Rapport-M93.md) and [roadmap](ROADMAP.md).

## Run the game in Geolith

1. Set up Geolith with your own AES or MVS BIOS. Map the stick and player 1 buttons A through D. For paid MVS play, also map Coin 1 and Start 1.
2. Open one of the .neo files below. The GitHub source archives are for developers. Playing a ROM requires no IR68 installation.
3. For a first run, leave the Warrior selected with seed **00001** and normal difficulty. Press **A**. If the demo is running, press and release a button to return to the title first.

| Build | Where you start |
|---|---|
| [Campaign](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93.neo) | Floor 1, free play on AES and MVS. |
| [Arcade](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93-Arcade.neo) | MVS credit play. Insert a coin and press Start or A. AES stays in free play. |
| [Finale](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/Pixel-Dungeon-M93-Finale.neo) | Face Yog on floor 25, then pursue the Amulet and return home. No card required. |

Check downloads against [SHA256SUMS.txt](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M93/SHA256SUMS.txt).

## Controls

At the title, use left and right for the hero, up and down for the seed, and **D** for challenge mode. **A** starts a run, **B** loads the card and **C** restores the automatic checkpoint in free play.

| In the dungeon | Action |
|---|---|
| Stick | Move or bump an enemy to attack. Diagonals work. Release between turns. |
| A | Open a chest or take the stairs under your feet. |
| B | Open the bag and map. Press again to cancel or close. |
| C | Drink a healing potion. |
| D | Search and spend a turn. With the Amulet, follow the route back. |
| B then A | Select a target with the stick and fire with A. |
| B then C | Eat with A or rest with D. |
| Hold B, release, then C | Browse the 18 help pages with the stick. |

## Save and resume

Tap and release **B**, move the stick, then confirm with **A**. Cancel with **B**.

| Storage | Save | Load |
|---|---|---|
| Session RAM | B ← A | B → A |
| Memory card | B ↑ A | B ↓ A |

A run takes **832 bytes**. Writing to the card also updates the manual RAM slot. Wait for **CARTE VERIFIEE / RAM OK** before closing Geolith. If only RAM is confirmed, keep playing in the same session until you can save to a working card. Both RAM checkpoints disappear on reset or exit.

In **paid MVS play**, B, D, A ends the credit and clears RAM saves. About 90 seconds of inactivity also ends the session. After death, use a credit and Start or C within about ten seconds to continue. C at the title is disabled. A successful card load at the title costs a credit.

M93 reads Neo Geo saves from M5 through M93. Back up your card before saving over an older run. Try the [sample cards](Cartes/README.md) with a separately named ROM copy. See [save instructions and error messages](Playing.md#saving-and-resuming).

## Feedback and source

[Report an issue](https://github.com/mindofillusion/pixel-dungeon-neogeo/issues) with your ROM variant, emulator version or hardware, AES or MVS mode, card status, hero, seed, difficulty, floor and steps to reproduce. A screenshot helps. Please leave out BIOS files.

[Sources](Sources/README.md) includes the game, converters, tests and original assets used in this adaptation. The IR68 kit is external. See [build and test instructions](Reconstruction.md) for the development environment.

Original Pixel Dungeon © 2012–2015 Oleg Dolya (Watabou). [GNU GPL version 3 or later](LICENSE.txt).
