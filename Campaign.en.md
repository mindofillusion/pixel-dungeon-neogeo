# M207 · Play the campaign on the new maps

[Home](README.en.md) · [Français](Campaign.md) · [General controls](Playing.md) · [Geolith results](Validation/M207-Campaign/README.md)

**[M207-Sewers · New preview](Sewers.en.md)** · Start with the sewers guide for bridges, striped rooms, animated drains and 6/8 saves. The campaign controls below still apply. Back up your card before switching ROMs.

**[Download Pixel-Dungeon-M207-Campaign.neo](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Campaign/Pixel-Dungeon-M207-Campaign.neo)** · Development preview for AES and MVS free play. Supply your own BIOS to Geolith. Look for **M207** on the title screen. The separate [Atlas cartridge](Atlas.en.md) lets you explore without combat.

**Back up your memory card first.** M207 uses the same slot as M206. Saving a fresh run may replace your old one. To try the game without touching your card, remove it and use the two RAM slots.

![Warrior selected in M207](Validation/M207-Campaign/aes/aes-depart.png) ![First exit on seed 1](Validation/M207-Campaign/aes/aes-exit1.png)

## First expedition

1. At the title, press left or right to pick a hero, up or down to change the seed. **Hold D alone for half a second to switch to English.** A short press toggles hard mode.
2. Start with the Warrior on seed **00001** in normal mode. Press **A**. A demo may start after twelve seconds of inactivity. Press and release any button to return to the title.
3. Move in eight directions. Walk into a monster to attack. Stand on a chest, item or stair and press **A**. **B** opens the bag and **C** drinks a healing potion. To eat, press **B**, then **C**, then **A**.
4. If the exit seems unreachable, follow the walls and press **D** near a suspected passage. Searching takes a turn. It works in the peaceful market on floor 21 too. On the other generated floors a mapping scroll can also reveal secret doors. Use **D** in the market.
5. Defeat Goo, Tengu, DM-300, the King and Yog on floors 5, 10, 15, 20 and 25. Take the Amulet on floor 26 with **A**. Hold **D** to follow the way back to the stairs and press **A** to ascend. Repeat up to the exit on floor one.

![Goo on floor 5](Validation/M207-Campaign/aes/aes-charge5.png) ![Floor 21 market](Validation/M207-Campaign/aes/aes-exit21.png)

## Four short tests

Press **D + up** at the title to enter a seed. Left multiplies the step by ten, right divides it by ten. Up and down change the value. Confirm with **A**, release and press **A** again to start.

| Seed | What to look for on floor one |
|---|---|
| **00011** | A locked door and a barricade. Pick up the iron key with **A** and move towards the door. Unlocking takes a turn. Move again to pass through. |
| **00017** | A bookshelf blocks the way. Pick up liquid flame with **A**, stand next to the obstacle and move towards it. **A** throws the potion. **B** cancels. Cancel once to verify that you keep the potion. |
| **00018** | Approach a chasm in a weak-floor room. Press **B** to cancel for free or **A** to fall into the pit on floor two. Look for the key inside the pit room to get out. |
| **00065** | Confirm the jump. With no dedicated pit below, you land in an ordinary room on floor two. |

![A door without its key](Validation/M207-Campaign/aes/aes-missingFalse.png) ![Confirming the throw](Validation/M207-Campaign/aes/aes-fire.png)

Iron keys and liquid flame for obstacles belong to the floor where you found them. A locked chest has its own key. Ordinary doors open as you pass and close once the doorway is clear. A dropped item may keep a door open.

![Jump confirmation](Validation/M207-Campaign/aes/aes-chasm.png) ![Landing near the pit key](Validation/M207-Campaign/aes/aes-landing.png)

**Falling can kill you.** It costs between one third and one half of maximum HP, rounded down. The slow effect lasts ten turns. Movement takes extra time while it lasts. To review a loss of HP, see the [damage log](Playing.md).

## Saving and resuming

| Storage | Save | Resume |
|---|---|---|
| Manual RAM slot | **B**, left, **A** | **B**, right, **A** |
| Automatic RAM checkpoint | On entering a floor or after loading | **C** at the title |
| Neo Geo memory card | **B**, up, **A** | **B** at the title or **B**, down, **A** in play |

Press the controls in sequence. A reset can clear both RAM slots. To resume after closing Geolith, keep the card image saved by your emulator.

A new run uses **PD68 6/7**, still **832 bytes**. M207 reads classic M5 and M6 cards using their old maps. Start a new run to play the new maps. Keep a separate copy for older ROMs, which cannot read 6/7 saves. The [offline reader](Storage.md) also supports the new cards.

![Amulet on floor 26](Validation/M207-Campaign/aes/aes-amulet.png) ![Back at the surface](Validation/M207-Campaign/aes/aes-victory.png)

## Work in progress

One Neo Geo seed determines the twenty generated layouts, including the market. All five arenas and the final temple retain their M206 layouts. The four title demos use recorded controls on the original M206 map. Directions and fixed coordinates from the old player guide apply to classic saves.

The model uses selected methods from the supplied source, a 16-bit generator and a port-specific sequence of random draws. The same seed on Android can produce a different dungeon. Many room decorations, item placements and monster populations remain simplified. Liquid flame targets an adjacent obstacle. General fire propagation is pending. The paid arcade and Finale cartridges remain available in M206. Testing used Geolith. Physical AES and MVS qualification is pending.

[Implementation and reference checks](tools/parity/Campaign.md) · [Build](BUILD.md) · [Roadmap](ROADMAP.md)
