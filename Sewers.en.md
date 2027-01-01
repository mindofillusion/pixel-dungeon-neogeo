# M207 · The sewers

[Home](README.en.md) · [Français](Sewers.md) · [Campaign guide](Campaign.en.md) · [Local results](Validation/M207-Sewers/README.md)

**[Download Pixel-Dungeon-M207-Sewers.neo](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/download/M207-Sewers/Pixel-Dungeon-M207-Sewers.neo)** · Full campaign preview for AES and MVS free play. Supply your own BIOS to Geolith. Check the filename because the title still says M207. The Atlas and the first M207 campaign are separate cartridges.

**Back up your memory card before playing.** The game shares the previous save slot. To keep an existing run safe, remove the card or use a separate card image. Start a **new run** to get the new water and grass patterns.

## Try it in fifteen directional inputs

1. Select the Warrior on normal difficulty. Hold **D** at the title to switch languages. Release it, then use **D + up** to enter a seed.
2. Set **00308**. Left multiplies the step by ten, right divides it by ten. Up and down change the value. Confirm with **A**, release and press **A** to start.
3. From the entrance, tap the directions below one at a time. Let each action finish. The sequence includes melee attacks.

| Start | Through the door | Fight and approach | Water’s edge |
|---|---|---|---|
| ↓ → | ↓ ↓ ↓ → → | ↑ ↑ ↑ → | ↓ ↓ → → |

![Starting position, seed 00308](Validation/M207-Sewers/aes/start308.png) ![Three drains, seed 00308](Validation/M207-Sewers/aes/pool308.png)

This route was replayed on both BIOS variants under Geolith. If you have already spent a turn, use the scenery as a guide. Leave by the bottom door and cross the room on the right towards the three drains. The in-game display shows only the final seed digits. Droplets and ripples animate while you stand still without spending turns.

## Two rooms to visit on floor one

Start a fresh run for each seed with the same hero and difficulty. Each arrow is one tap from the starting stairs.

| Seed | Directions | What to look for |
|---|---|---|
| **01865** | → → → → → then ↑ ↑ ↑ then ← ← then ↑ ↑ → | A bent bridge between two doors. The boards stay dry. You can also walk in the water. |
| **01050** | → → → → → → → | Strips of wood and tall grass. Some cells stay clear for the room’s occupants. |

![Wooden bridge, seed 01865](Validation/M207-Sewers/aes/bridge.png) ![Grass stripes, seed 01050](Validation/M207-Sewers/aes/stripes.png)

To check a save, stand on the boards with a spare card inserted. Press **B**, up, **A**. Restart the ROM with the same card and press **B** at the title. Check that the hero and the floor patterns are in the same places.

## What changes

- **Floors 1–4.** Water collects in patches. Low and tall grass grow on dry ground. More decorated floor tiles appear near walls. Drains sit above water.
- **Gameplay.** Water remains walkable and can extinguish burning. Tall grass retains the port’s group harvesting rules. Low grass is decorative. The generator protects reserved item, monster and access positions.
- **Gardens.** On floors 3, 8, 13, 18 and 23, a collected key or a spent trap next to a garden should no longer turn into grass on reload.
- **Beyond the sewers.** Fight Goo on floor five and continue to the Amulet and the surface. See the [campaign controls](Campaign.en.md) for keys, searching, obstacles and falls.

![Remembered water on floor two](Validation/M207-Sewers/aes/exit2.png) ![Before Goo on floor four](Validation/M207-Sewers/aes/exit4.png)

## Saving and resuming

| Storage | Save | Resume |
|---|---|---|
| Manual RAM | **B**, left, **A** | **B**, right, **A** |
| Automatic RAM | On arrival or after loading | **C** at the title |
| Card | **B**, up, **A** | **B** at the title or **B**, down, **A** |

Both RAM checkpoints are temporary. Closing Geolith or turning off the system can erase them.

New runs use **PD68 6/8**, layout 12, still 832 bytes. Classic saves and M207 **6/7** cards, layout 11, retain their maps and format. Loading a 6/7 run here adds wall and floor decoration while keeping water in its original locations. The previous M207-Campaign ROM rejects 6/8 cards. See [storage details](Storage.md).

## Preview limits

The [Java projection](tools/parity/SewerCampaign.md) covers six special variants of standard rooms. Two are playable here, striped rooms and water bridges. A room stays ordinary when the draw requests a bridge over a chasm. Burned rooms, graveyards, studies and fissures are still pending. Visibility through tall grass, items, monsters and fire spread remain simplified. The flammable entrance sign is omitted. Testing used local Geolith. SER5 and physical hardware qualification for this release are pending.
