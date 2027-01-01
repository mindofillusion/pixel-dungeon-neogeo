# M207 Atlas · Exploring Watabou’s floor plans on Neo Geo

[Home](README.en.md) · [Guide français](Atlas.md) · [Download the ROM](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M207-Atlas) · [Geolith results](Validation/M207/README.md)

**For the 26-floor campaign, play [M207 Campaign](Campaign.en.md).** This separate cartridge lets you test the generator on foot. You can cross doors, compare floors and revisit a layout by entering its seed. Combat, loot and campaign saves are disabled.

![Seed selection](Validation/M207/mvs/mvs-title.png) ![First floor map](Validation/M207/mvs/mvs-map-1.png)

## First walk

1. Load `Pixel-Dungeon-M207-Atlas.neo` in Geolith with your own AES or MVS BIOS. Set up player 1. You can leave your campaign memory card inserted. Atlas does not use it.
2. Press **B**, then **A** to start with seed **00001**. You appear on the entrance stairs. Step away before pressing A again or you will climb back to the menu.
3. Press **D**. Red marks your position and initially covers the green entrance. Look for the yellow exit. Blue marks special rooms, including the shop. Press **D** again to close the map.
4. Follow the corridors to the exit. A door opens when you step onto its tile and closes when you leave it. Press **A** on the exit to descend, then **A** on arrival to turn back. You return to the exit of the previous floor.

| Screen | Stick | A | B | C | D |
|---|---|---|---|---|---|
| Title | Left/right selects a place, up/down adds or subtracts its value | Explore | Reset to 00001 | — | French / English |
| Floor | Walk in four directions | Use stairs underfoot, otherwise map | Previous | Next | Map |
| Map | — | Back to seeds | Previous | Next | Resume |

The value wraps from 65535 to 00000. Editing the tens adds or subtracts 10 from the whole number. **B** on the first floor and **C** on the last return to the title. Re-enter a seed after a restart to see the same layouts.

## Three walks worth trying

| Seed | Floor | What to look for |
|---|---|---|
| 00001 | 4 → 6 | C skips the guardian. Look for the shop on the floor 6 map. |
| 37857 | 16 | The first 58 proposals fail. Look for 59 attempts on the map. |
| 56009 | 21 | The last shop uses a different rule and takes 28 attempts. Compare the corridors with floor 22. |

![Last shop](Validation/M207/mvs/mvs-map-21.png) ![Floor 22](Validation/M207/mvs/mvs-map-22.png)

The count includes the accepted proposal. Generation can take a moment, especially on shop floors. When reporting an issue, include the seed, floor, BIOS, last inputs and a picture of the map.

## Scope

Walkable floors are **1–4, 6–9, 11–14, 16–19 and 21–24**. The five boss arenas and the Amulet floor have separate generators. Labels such as pit, traps or vault identify a room’s intended role. Interiors are empty and walkable. Locks, secrets, merged rooms and landing points are [separate experiments](tools/parity/Network.md). The entire map is visible on arrival for comparisons.

Seeds reproduce layouts within this Atlas version. The same number has no equivalent meaning in the M206 campaign or on Android.

[Build](BUILD.md) · [Tests](GEOLITH.md) · [Roadmap](ROADMAP.md)
