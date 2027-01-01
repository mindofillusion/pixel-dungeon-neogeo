# Pixel Dungeon M207 and M206 · Neo Geo player guide

[Français](Jouer.md) · **English** · [Project home](README.en.md) · [Download M206](https://github.com/mindofillusion/pixel-dungeon-neogeo/releases/tag/M206)

**[M207-Sewers · New preview](Sewers.en.md)** · Start with the sewers guide for bridges, striped rooms, animated drains and 6/8 saves. The campaign controls below still apply. Back up your card before switching ROMs.

## [Start an M207 run](Campaign.en.md)

See the [M207 guide](Campaign.en.md) for new layouts, searching, iron keys, liquid flame and chasms. Basic controls carry over. The fixed routes, coordinates and room-specific advice below apply to M206 and classic saves.

These controls apply to the campaign. For the exploration cartridge see the [M207 Atlas guide](Atlas.en.md).

Your goal is to descend 26 floors, defeat five guardians, take the Amulet and return to the sewer entrance. **Hold D alone for half a second on the title screen to switch to English.** Some screenshots show the French interface. **PV** means HP, **sac** means bag, **étage** means floor and **graine** means seed. Arrows below are stick directions. Read a sequence like **B ← A** as three separate inputs.

**M206 development preview** · Start a new game to try M6 rules. Loading an M5 card keeps its rules. M201 cannot read M6. Keep a backup before changing ROMs.

**Paid MVS cabinets** · Hold B until you see the bag shortcuts, then release it. After D, check that you see the quests. If the screen asks you to end the credit, press **B** to cancel. A short B press followed by D and A ends the credit and clears its RAM saves.

**What just hit me?** Hold **B** to open the bag, release it, then press **D** for quests and **A** for the last six HP losses. The newest entry appears first. Each row shows the floor, cause and actual HP lost. Press **B** to go back. Dodges and fully absorbed hits do not add entries. Loading clears this log. Reading it does not spend a turn.

| Hold B, release, then D and A for the log | Tap B, then D for the exit prompt. Press B to cancel |
|---|---|
| ![Damage log](Validation/M206/mvs-field206-poison.png) | ![End credit confirmation](Validation/M206/borne-paid-exit.png) |

![Hero selection](Validation/M206/aes-guide-lang170-1.png)

[Getting started](#getting-started) · [Controls](#controls) · [Heroes](#heroes) · [Saves](#saving-and-resuming) · [Combat](#combat) · [Exploration](#exploration) · [Quests](#quests-and-equipment) · [Survival](#survival) · [Bosses and return route](#from-the-sewers-to-the-surface)

## Getting started

### Choose a ROM

Use your own BIOS in Geolith. Map player 1’s eight-way stick and four buttons. The test keyboard profile maps A, B, C, D to A, Z, E, R respectively. Check your own mappings if the buttons differ.

- **Pixel-Dungeon-M206.neo** starts the full campaign in free play. Press **A** to start with the Warrior, seed **00001**, normal mode. This setup has been tested all the way to the surface.
- **Pixel-Dungeon-M206-Finale.neo** starts directly in front of Yog-Dzewa on floor 25. The hero from a SER5 test run has 30 HP, four keys, 248 gold, 36 potions and the talisman. Yog is alive. You can finish the game and climb all the way back. No card is required.
- **Pixel-Dungeon-M206-Arcade.neo** uses credits on MVS and free play on AES. Map Coin 1 and Start 1. Insert a coin and press **Start** or **A**. A successful card load with **B** at the title also uses one credit. Inserting a coin during the demo restores the menu and retains the credit.

After roughly 12 seconds at the title, a demo starts. Press and release a button to return. The top of the screen shows the seed and difficulty, the bottom the selected hero’s bonus. Floor transition banners disappear on their own.

**Paid MVS warning.** **B D A** ends the credit and clears the RAM saves. **C** at the title is disabled. After death, use a credit and **Start** or **C** within about ten seconds. **B** ends the session immediately. After roughly 90 seconds without stick or button input, even in the bag, the run is cleared. Press Start during the ten-second warning to stay in the game. Card saves survive. The restart and automatic checkpoint instructions below apply to free play.

### Language, demos and credits

On the title screen, hold D alone for about half a second to switch to English or back to French. Release it before choosing your hero. A short press toggles hard mode. The language stays selected until you switch again or restart the machine. It does not change your save.

Leave the title screen idle for about twelve seconds to watch a hero play. The demos cycle through all four classes. A button or stick movement returns you to the title. Release the control before playing.

Watch the prompts at the bottom of the screen during the demo. They change as the hero fights, opens the chest and checks the map.

In coin-operated mode, a countdown appears after about 80 seconds of inactivity. Press START within ten seconds to keep playing without spending a turn. When time runs out the cabinet clears the session and returns to the title. Your card is unaffected.

### Choosing a dungeon

To enter a seed from 00000 to 65535, press D and Up together on the title screen. Left multiplies the step by ten and Right divides it by ten. Up adds that amount and Down subtracts it. Values wrap around at both ends. Press A to confirm or B to cancel. Release A and press it again to play. Editing costs no credit. After twelve seconds of inactivity the previous seed is restored.

Try seed 53584 for a long first floor. Opening the secret passage cuts the shortest path from 94 steps to 46. Seed 00641 already has all the connections.

![Editing seed 54321](Validation/mvs-guide-lang170-digits187-edit.png)

### First run on seed 00001

Start as the Warrior. Strike diagonally up-right and open the nearby chest. Hold **B**, release and press **C** to consult pages 9 and 10. Try saving with **B ← A** and loading with **B → A**.

On floor 2 look left of the entrance for the ghost. On floor 3 the southwest flower provides three seeds for the cauldron. On floor 4 look for the locked central chest, its key in the southwest and a library in the northeast. The trading ring helps after Goo. Look left of the entrance on floor 7 for the wandmaker. Later, watch the imp’s offers and your torch count.

![Campaign screen](Validation/aes-guide-lang170-english179-niveau1.png)

## Controls

At the title, move the gold frame with **← →**, set the seed from 00000 to 65535 with **↑ ↓**, and toggle hard mode with a short press of **D**. Challenge mode doubles hunger progression and makes bosses hit harder. **A** or **Start** begins a run. **B** reads the card. **C** restores the automatic checkpoint in free play.

| Input | Exploring | Bag open |
|---|---|---|
| Stick | Move, push through a door or bump an enemy to attack. Diagonals work. | Select a save or load operation. |
| A | Use your tile, open a chest, take stairs or search bare ground. | Aim or confirm. |
| B | Pause and open the bag and map. | Cancel or close. |
| C | Drink a regular potion for up to 12 HP. | Open provisions. Then A eats, C drops or retrieves a potion, D rests. |
| D | Search and spend a turn. With the Amulet, follow the return path. | Request a return to the title. A confirms, B cancels. |

Holding the stick repeats movement. Release it between attacks to control each turn. No extra buttons, keyboard or mouse are needed in the dungeon.

| Tap B | Hold B, release, press C |
|---|---|
| ![Bag and map on floor 22](Validation/aes-detours-equipement.png) | ![First help page](Validation/aes-guide-page0.png) |

### Shortcuts and help

Hold **B** for about a quarter second until shortcuts appear, then release it. Choose with the stick and press **A**. **B** cancels to the bag. The last confirmed shortcut is remembered for this run. Opening the selector costs nothing. Holding B while cancelling does not reopen it.

Shortcuts include flasks, runes, planting, upgrades, the tome, aiming and provisions. **REST** starts resting immediately when possible. For the table below, start in exploration and release B after holding it.

| Sequence | Result |
|---|---|
| Hold B, C | Help for the selected command. Browse 20 pages with the stick. B or C returns, A does nothing. From page 1 go left to 20, then 19. |
| Hold B, D | Journal and equipment. Switch panels with the stick. |
| Hold B, D, C | Remaining effect durations in turns. Red marks active penalties. |
| Hold B, D, C, A | Known flask colours and runes. B goes back one panel. |
| Hold B, D, C, A, A | Herbarium, including the planted seed and remaining protection. |
| Hold B, ↑ | Recall the last coloured flask, rune or dew you deliberately drank. Check stock and press A. Before first use, up cycles like left. Horizontal navigation still works. |
| B A, stick, A | Choose a ranged target and fire. |
| B C, ← or →, A | Upgrade weapon or armour respectively. |
| B C, ↑ or ↓ | Select a flask or open the mastery tome respectively. Choose with the stick and confirm with A. |
| B C ↑ C A | Drink all dew. At ten drops you give up an automatic rescue. |

![Save controls in the help menu](Validation/aes-guide-lang170-help174-8.png)
![Inventory](Validation/aes-guide-lang170-bag175-inventory.png)

![Quick selection](Validation/aes-rapide-choix.png)

### In-game help

Hold B, release it and press C. Use the stick to browse twenty pages without spending a turn. From the first page, go left for traps on page 20, left again for equipment, and left once more for recall. B or C returns to the shortcuts.

![Trap controls on page 20](Validation/aes-guide-lang170-help174-19.png)

### Read the display

The health bar turns yellow at half HP and red at one quarter. Exact HP stays above it. The shield shows remaining seal guards. The fork shows provisions until **HNGR** indicates you can eat. Other icons show the Ankh, sword, mail and the wandmaker’s fire or sprout. The key counts defeated guardians and the diamond counts fragments.

The bag shows the map on the left. On the right you’ll find weapon and armour ranks, upgrade scrolls, rations, hunger, flask counts in gold/ruby/jade/azure order, effect timers and bonus strength. The bottom line shows disarm or charm and its remaining duration. Hunger turns orange at 26 and red at 36. Opening and closing the bag costs no turn.

## Heroes

| French name | Class | Starting advantages |
|---|---|---|
| Guerrier | Warrior | +1 damage against ordinary enemies. Meals restore up to 5 HP. Recognises strength flasks. |
| Mage | Mage | +3 damage against bosses. Meals restore one spent wand charge. |
| Voleur | Rogue | 45 gold, slower hunger and immediate recognition of the mapping rune. |
| Chasseuse | Huntress | Five potions. Each point of strength adds one boomerang damage. Each drop of dew you drink heals one extra HP up to maximum. |

You start in cloth. Each armour scroll changes your outfit. The blacksmith’s defensive reward takes visual priority until you beat the Dwarf King and receive the class outfit shown on the title screen. Check the bag for actual upgrade ranks.

### Royal armour

After the Dwarf King, each melee hit deals one less damage, to a minimum of one. Hold **B**, release, then press **D → A**. The class panel previews cost and remaining HP before retaliation. **B** returns to equipment.

| Class | Input from panel | Ability |
|---|---|---|
| Warrior | Direction, A | Leap two tiles along a clear path. |
| Mage | A | Molten Earth deals 12 damage to visible ordinary enemies and prevents immediate retaliation. |
| Rogue | Direction, A | Smoke carries you three tiles, even over enemies. Scorpios lose aim and regular enemies cannot retaliate this turn. |
| Huntress | A | Strike each visible ordinary enemy with a spectral blade using melee weapon damage. Survivors can act. |

You need at least 3 HP. Each technique uses a turn and one third of current HP rounded down. At 35 HP you pay 11 and have 24 left before enemy actions. Both movement skills need a visible, empty landing tile on ordinary ground. Area attacks exclude bosses and their helpers. Invalid destinations or no targets cost nothing.

To practise, copy **Roi0.mcr** through **Roi3.mcr** from [Cartes/Armures](Cartes/Armures/README.md) in table order. These seed 1 saves start on the floor 20 exit after victory. Try moving left. For area attacks descend to the first enemies on floor 22.

## Saving and resuming

Tap and release **B**. Give a direction and confirm with **A**, or cancel with **B**.

| Storage | Save | Resume |
|---|---|---|
| Manual session RAM | B ← A | B → A |
| Geolith memory card | B ↑ A | B ↓ A |

**Only the card survives a reset or closing Geolith.** One save takes 832 bytes, or 13 blocks. Saving to the card updates manual RAM even if the card write fails. To keep two moments, save to card first and later to RAM only. In Finale the manual slot initially holds the duel start. A manual save replaces it.

In free play an independent automatic checkpoint is made when you start, enter a floor or load successfully. Press **C** at the title or after death. During play use **B D A** to return to the title, then **C**. Starting again with A replaces the automatic checkpoint. In exploration C still drinks a potion.

### Save messages

Wait for **CARD VERIFIED / RAM OK**, then exit Geolith normally to flush the card to disk. **RAM OK / CARD FAILED** means only RAM succeeded. Keep the emulator open. **B → A** restores the manual slot until another save replaces it.

| Screen text | What to do |
|---|---|
| NO SAVE IN RAM | Load a card or create a manual checkpoint with B ← A. |
| NO MEMORY CARD | Use RAM or check the reader before leaving. |
| CARD FULL / CARD WRITE PROTECTED | Use a writable card with 13 free blocks for each write. |
| CARD NOT FORMATTED / NO SAVED GAME ON CARD | Check the selected .mcr file and back it up before making changes. |
| INVALID DATA / CARD ERROR / VERIFICATION FAILED | Keep the original aside. Save the active run to another card if you want to keep it. |

### Sharing a memory card

A save uses 832 bytes. Writing takes thirteen free 64-byte blocks, even when replacing an existing save. The blocks can be scattered. If the card is full, keep the machine on and use the RAM slot. Watch the inactivity timer on a coin-operated cabinet. If the card reports an error, keep a copy of the file before attempting any changes.

On the title screen, use just one of A, B or C at a time. In the bag, choose the card or RAM with a single cardinal direction. When prompted to release, center the stick and release all buttons. Diagonals still work for movement and combat.

### Sample cards and compatibility

Fresh runs use [PD68 M6](Storage.md). Earlier M5 runs retain their format and map version. M3, M4 and Android saves are incompatible. Older cards can have their hero level inferred from kills while keeping current HP. M5–M10 reject HP above 30 and builds before M12 lack boss reinforcements. Keep an untouched copy. If an intermediate build rejected a save with sleeping monsters, try reading it before writing anything. A rejected read leaves the card unchanged.

1. Close Geolith. Copy the campaign ROM under an unused name such as **Trial-M206.neo**.
2. Copy one of the [sample cards](Cartes/README.md) into the Geolith save directory as **Trial-M206.mcr**. Keep personal files separate.
3. Enable the reader, open the renamed ROM and press **B** at the title. Arcade also requires a credit on MVS.

The four M5 samples are **Cite.mcr** at the floor 20 exit, **Yog.mcr** entering 25, **Amulette.mcr** after taking the Amulet and **Surface.mcr** one action before victory.

From the repository root, run `python3 Sources/lire_carte.py --en Cartes/Surface.mcr` to read the class, floor, seed and supplies offline without writing anything. It understands an 832-byte block or a 2 KiB Geolith card with one PD68 M5 or M6 entry, even when its blocks are scattered. It checks the directory, both allocation tables, their checksums, the CRC and selected fields. The game performs full checks on load.

### Start in a boss fight

The [guardian cards](Cartes/Gardiens/README.md) were made on SER5 with M12 and retain the older rewards.

| Card | Situation |
|---|---|
| 05-Goo.mcr | Goo has just prepared a strike. |
| 10-Tengu.mcr | Tengu has made his first jump. |
| 15-DM300.mcr | Gas is active and the robot is charging. |
| 20-Roi.mcr | Both guards have spawned. |
| 25-Yog.mcr | Both fists shield Yog. The top-level Yog.mcr starts earlier. |

On **25-Yog.mcr**, press **B A** to aim at Yog. Go right once for the Rotting Fist or twice for the Burning Fist. A fires one dart. Check each fist’s HP before deciding to close in.

### End screen

The second line gives hero, turns and seed. Below are guardians defeated, Amulet status and difficulty, unless the MVS continue countdown takes priority. At the surface **A** or **B** returns to the title. After death in free play **A** retries the seed, **B** returns to the title and **C** restores the automatic checkpoint.

| Facing Yog | Back at the surface |
|---|---|
| ![Death on floor 25](Validation/aes-bilan-mort.png) | ![Victory with the Amulet](Validation/aes-bilan-victoire.png) |

## Combat

### Read a turn

At the top right the gold sword shows enemy HP lost. Red is your net loss, green your net gain. Taking 4 damage and healing 1 displays −03. The seed reappears after about a second. Opening the bag clears the indicator.

Let go of the stick near the first rat. Breathing animations cost no turns. A hit animation takes priority over idle movement and a boss charge takes priority over a hit. For melee, push towards an adjacent enemy, even diagonally. You can act again immediately. Walking or opening the bag interrupts the three-pose swing without undoing damage.

![Warrior striking](Validation/aes-frappe0-pose149.png)

A **Z** means the monster is asleep. Normally it wakes within two tiles, including diagonals, and misses its turn. The Rogue can approach right next to a sleeper, but waiting beside it wakes it. The first hit while the Z is still visible deals **+2 damage**, in melee or at range, and wakes the target. Inspection shows sleep status.

### Aim, inspect and shoot

Press **B A** to aim while paused. A gold X marks the target’s four-tile map cell. **D.** means distance. Health uses **HP** in English and **PV** in French. Use the stick to cycle through visible targets in range. **A** fires and closes the bag, **B** cancels. A refused shot costs no turn. The impact flash marks the tile you aimed at, even if the enemy has moved in response.

Press **C** while aiming or from a refused shot to inspect. Cycle through visible enemies to see name, HP and a combat trait below the map. **B** returns to the bag. Inspection costs no turns or ammunition. Use C outside the bag to drink a potion.

| Hero | Weapon | Range | Base damage and supply |
|---|---|---:|---|
| Warrior | Darts | 5 | 5 damage, 8 shots |
| Mage | Magic missile | 7 | 9 damage, 3 charges. Recover one every 12 turns while below capacity. |
| Rogue | Throwing darts | 5 | 7 damage, 8 shots |
| Huntress | Boomerang | 7 | 4 damage, 2 at point-blank range. Reusable. |

Range is the larger of horizontal and vertical distance. Visibility also limits your choice. These figures precede boss defences and healing. Spent darts stay spent throughout the campaign. Try a shot on the first rat near the entrance, then try the Mage to see the wand recharge.

### Ranged attacks and terrain

Press **B then A**. Against ordinary enemies, **DAMAGE** shows the power of the shot before it is capped by the target’s remaining HP. **WATER +2** is already included when the mage aims at a target in water. B cancels without firing. The preview takes each boss’s defenses into account.

Goo recovers one HP per turn in water until fully healed. Lure Goo out of the pool. The charge warning takes priority over the rinse prompt.

### Enemies in the depths

Scorpions on floors 22 to 24 can back away at close range. Use their recovery turn to follow them or take cover. If a scorpion has already taken aim, move off the targeted tile. Cave bats can close in diagonally.
Bats fly over pressure plates and plants. A revealed trap remains dangerous after a bat crosses it.

A gnoll can walk around a staircase. To inspect an enemy, open the bag with **B**, aim with **A** and press **C**. Use the stick to switch targets. Check whether you are in range of a skeleton’s explosion, whether a scorpion is recovering or whether a monk or succubus can use its special attack again. Press **B** to return to the bag. Inspection takes no turn.
Even when a trap or plant kills a skeleton, its explosion costs you two HP within one tile, including diagonals.
Some bats drop a healing potion when killed. You collect it automatically if you have fewer than 99.
Some crabs and monks give you a ration if you carry fewer than five. Reloading does not change the loot.

**DISARMED** suspends melee weapon bonuses. **CHARMED** blocks shots and makes a melee attack miss. Move or wait with D to advance the countdown. A blocked shot costs no turn or ammunition.

### Enemy tactics

| Floors | Enemy | How to respond |
|---|---|---|
| 4 | Crab | Can move two tiles in a straight line. Shoot before it catches you. |
| 6–9 | Skeleton | Dies in an explosion costing 2 HP if you are adjacent, including diagonally. Finish it at range. |
| 11–14 | Bat | Heals by the damage it deals, up to 12 HP. Armour limits this healing. |
| 16–19 | Monk | Can suppress blade and weapon bonuses for two turns. Strength and shooting still work. |
| 22–24 | Succubus | While charmed for two turns, melee wastes a turn and shooting is blocked. Move, heal or wait with D on the way down. |
| 22–24 | Scorpio | In the central room it takes aim from two to five tiles away. Move to another tile or break line of sight on the next turn. It stops firing at one tile. |

Monks and succubi share an eight-turn cooldown between disabling effects. Saving preserves remaining durations. Opening the bag or saving does not break a Scorpio’s aim. To interrupt it, press **B A**, select it and fire with **A**. A hit cancels its shot and makes it spend its next turn reloading. After it fires you also get a turn before it aims again.

When a guardian prepares a shock, the corners of floor and water tiles within two spaces turn yellow, then red. Watch the countdown below. Move more than two tiles away, including diagonally. Tengu’s ordinary shots and reinforcement attacks have different ranges.

### Level up and improve gear

Regular enemies and bosses award experience. The first level takes 10 XP, then 15, 20 and so on. Rats give 1, gnolls 2, crabs 3 and Goo alone gives 10. Deeper enemies are worth more. Press **B** for level, XP and the next threshold. **NV** shows your level outside boss fights. Each level adds 5 to current and maximum HP up to a 95 HP cap. Changing floors alone grants no level-up healing.

The first chest on floors **1, 6, 11, 16 and 21** gives an upgrade scroll. Press **B C**, then **←** for weapon or **→** for armour. The stick switches items. Check rank and supply before pressing **A** to spend one scroll and one turn. **B** returns to provisions. No scroll or maximum rank means no turn spent.

Each rank adds one melee damage or subtracts one from a direct hit, up to three ranks per item. The ghost’s optional reward lets you reach all six ranks with five scrolls. Upgrades do not improve shots. Keep healing supplies for gas and traps.

### Changing equipment

The two regular chests on floor 1 unlock the dagger near the stairs and the mace in the central room. Floor 2 offers leather and plate in the same order. Finding an item keeps your current gear equipped.

- For weapons, press **B**, **C**, **left**, then **C**. For armour, use **right** instead of left.
- Browse with the stick. **A** equips a new item for one turn. **B** goes back for free. Upgrades from scrolls carry over when you switch.
- In regular melee combat, the dagger adds 2 damage when the target has 1 to 6 HP left. The mace adds 2 at 7 HP or more. Each deals 1 less damage outside its preferred range. Your starting weapon has no modifier.
- To try plate armor, open both regular chests on floor 2. With the starting armor equipped, press **B, C, right, C, left** in sequence. Check that the banner says **PLATE**, then press **A**. Equipping it spends one turn.
- In M6, ordinary melee armor absorbs a random amount between zero and the displayed limit. At grade zero, cloth can block up to 2 HP, leather 4, mail 6 and plate 10. Boss attacks use separate rules.
- For scorpion darts and older M5 melee attacks, leather reduces hits of 1 to 3 by one point. Plate reduces hits of 4 or more by one point. Each increases other hits in these categories by one point. Your starting armour has no modifier.
The enemy inspection screen shows your melee modifier when no higher-priority warning is active.
When a scorpion takes aim, **TARGETED DART** estimates the HP you will lose to its shot if you stay put with your current defences. Move to dodge.
In the arsenal, C switches between weapons and armour. The cursor returns to the equipped item. Each category shares a single upgrade level.

### Choose a specialisation

After defeating Tengu on floor 10, use **B C ↓** for the Tome of Mastery. You can wait before reading it. Browse both paths with the stick. **B** returns to provisions. **A** spends one turn to learn the path permanently. The bag then shows its name. **↑** still selects flasks.

| Hero | First path | Second path |
|---|---|---|
| Warrior | Gladiator gains up to +3 on consecutive strikes. | Berserker gains +4 melee damage at one third health or below. |
| Mage | Battlemage adds melee damage based on wand charge and recovers a charge per hit. | Warlock restores 2 HP and one point of hunger per ordinary kill. |
| Rogue | Assassin deals +3 against regular enemies with at least 12 HP. | Freerunner avoids ordinary retaliation when moving on even turns unless starving. |
| Huntress | Sniper deals +2 per shot. | Warden gains 2 protection for three enemy phases when stepping into grass. |

## Exploration

### Walking, opening the bag and searching

Taking a hit stops continuous walking. Release the stick and push again to move on. A hit also interrupts the guided return with D. Tap B alone during a step to open the bag when the step ends. A different direction or button before the end of the step cancels the request. Hold B for shortcuts.

New runs have angled corridors and side rooms of different shapes. The caves and city often offer several routes. In the demon halls, search for secret passages to cut down on backtracking.

When **DRAFT** appears, release the stick and press **D** to search. This costs one turn. Follow the revealed passage to the junction, then take the short side branch. Stand on the chest and press **A** to collect four gold. The room stays open and the looted chest stays empty after a reload or a change of floor.

The message tells you which way to turn **at the junction**. It reappears there while the chest is closed. The bag map uses **C** for closed chests you have seen since entering the floor or loading your save. Your hero’s marker takes priority.

| Room | Reward or feature |
|---|---|
| Plain floor | Four gold |
| Water in the corners | Four gold and a healing potion if you have room |
| Walled corners | Four gold and a ration if you have room |
| Footbridge | Four gold across the planks. The gap blocks movement. |

To try a bridge on the first floor, select seed 11. As the warrior, tap up-right twice to deal with the rat, then tap right twice and watch for **DRAFT**. Search and take the downward branch.

**Older runs**. Both the seed and the saved generator version determine your dungeon. Older runs keep their original layout even on floors you have yet to explore. Start a new run to see the new rooms. Back up your memory card before switching between ROM versions. Older ROMs may reject newer saves.

### Rooms, water and markers

Look for sewer pools, paired prison pillars, grass among cave rocks, city colonnades and blocks around the water in the depths. Pillars block sight, but central paths stay open. Old saves retain their original layout. Try seed 3 for vegetation on floor 1 or seed 4 for pools. Tall grass can give a seed and dew when you have room. Discovered water flows in all five regions and extinguishes fire. The animation stops during boss charges so you can see warnings.

Open the bag with **B**. Your marker takes priority. Step away to see what is underneath. Special markers may need rediscovering after loading or changing floors.

| Symbol | Meaning |
|---|---|
| Green ? | A character shares the arrival stairs’ map cell |
| P / O / C | Unused well / quest item / locked chest |
| Small gold key | Iron key |
| J / L / T | Garden / book / torch. Appears after discovery and vanishes after use. |

### Gardens, libraries and darkness

- **3, 8, 13, 18, 23:** Check the northeast or southwest room. Stand on the sun flower in the centre and press **A** for three sun seeds and one root seed. If you have seven or more sun seeds the garden waits. The cauldron near the entrance can turn the harvest into a flask.
- **4, 9, 14, 19, 24:** Look in the northeast or southwest for a library. Press **A** on the book and select KA or YR. **B** defers the choice. **A** takes a single scroll. Normal identification rules apply.
- **22–24:** In new runs **DARK** means reduced sight. Step one tile left of the arrival stairs and press **A** to light a torch for one turn of effort. **TOR** counts remaining light turns. Each floor keeps its own torch state when you leave. Spent torches stay spent.

### Secrets and traps

New games have no traps on floor one. M200 saves keep their original plates. A poison trap releases three particles. The HUD counts down the remaining damage turns. Spent plates are safe.

![Poison trap](Validation/M206/mvs-field206-trigger.png)

![Second poison tick and three turns remaining](Validation/M206/mvs-field206-tick.png)

At **DRAFT** (French **COURANT D AIR**) press **D** to search. A wall section may open into the next room. Searching costs a turn and monsters respond. These shortcuts are optional and remain open on the return trip. Try seed 4 on floor 1. Strike up-right twice, move down twice and press D.

While descending, press **D** within two tiles of a trap to reveal a cross and its type. Stay close and search again to disarm it. Each search takes a turn. An armed trap triggers once when stepped on. View poison and burn timers in the bag. You cannot rest while affected. On the ascent D guides you home.

| Trap | Damage | Response |
|---|---|---|
| Lightning | 4 HP immediately | Heal if needed. |
| Poison | In M6 duration and damage increase with depth. On floor 2 you lose 2, 2, 2, 1 and 1 HP. M5 keeps four ticks of 1 HP. | Drink a healing flask. |
| Fire | 1 HP immediately and 1 for three more actions | Step into water. |

### Traps and terrain

Holding the stick or using guided movement with D stops you before a revealed trap. To step on it deliberately, release the control and press toward the tile again. Hidden traps give no such warning.

Press **D** without a direction to search within two squares. A revealed trap shows up as a **red X** on the bag map. Press D again to disarm it, or lure a monster onto it. Lightning deals 4 damage, venom 3 and flames 5. Each trap triggers only once.

If you have a seed, press **B, C, up, D** to open the seed menu. Choose the seed, press **C** and aim at a revealed trap up to three squares away. **A** disarms it and plants the seed in one turn. **B** cancels aiming without using the seed.

**Try it**. With seed 1, descend to the second floor. Press **D** from the stairs to reveal a poison trap one tile to the right. Press **D** again to disarm it.

If you are burning or covered in acid, stand directly above, below or beside water. When **D TO RINSE** appears, press **D** to spend one turn rinsing off both effects in place. Press D again to search.

### Mimics and wells

A secondary chest can hide a mimic instead of one of the room’s enemies. Pressing **A** wakes it beside you and it may bite immediately. Strike or shoot it. The chest stays locked until it dies. Return to the chest and press **A** for normal loot plus six gold. Look on 3 or 4, 8 or 9, 13 or 14, 18 or 19 and 23 or 24, depending on seed.

On **2, 7, 12, 17 and 22**, search the corners of the side rooms for a gold fountain surrounded by water. Press **A** on it to restore HP and fullness, put out fire and cure poison and acid. Drinking takes a turn and enemies can retaliate. Each well works once. You can save it for the climb back.

### Iron keys and rings

On **4, 9, 14, 19 and 24**, find the chest two tiles north of the middle of the central room. Press **A** without the key for a clue. Pick up that floor’s key in the northeast or southwest room with **A** and return. Press **A**, choose a ring with the stick and confirm with **A** to equip it and take 15 gold. **B** leaves the treasure untouched.

The gold trading ring reduces each price by two gold. The green satiety ring slows hunger before starvation. Choosing another ring replaces the old one. Bonuses do not stack.

### Shops

On floors **6, 11, 16 and 21**, move one tile left from the arrival point and press **A**. Cycle through four items. Price and stock appear below. **A** buys and closes the shop. **B** leaves without spending a turn. Reopen for another purchase. Changing floors or reloading a post-purchase save does not replenish stock.

| Item | Gold before discounts | Per shop | Effect |
|---|---:|---:|---|
| Potion | 10 | 2 | One healing potion |
| Ration | 6 | 2 | One ration, maximum five |
| Ankh | 35 | 1 | One resurrection. You can carry only one. |
| Mapping scroll | 12 | 1 | Immediately reveals the current floor. Open the bag to see it. |

To try a shop quickly, load a copy of **Cite.mcr**, descend with A and move left. This hero has an Ankh. Trying to buy another should leave your gold untouched.

## Quests and equipment

Hold **B**, release and press **D**. The journal lists known objectives by the character’s floor. White means in progress, gold means return to the character, green means complete. **B** or **D** returns to the same shortcut without spending a turn.

Use the stick to switch to equipment. Check weapon and armour ranks, smithing, wand power and ring. The ranged bonus combines fire and the purified ring. When cursed, the panel shows purification cost.

Each quest giver stands one tile left of the arrival stairs. Talk with **A**. Where there is a choice, use the stick, confirm with **A** or press **B** to decide later.

### Floor 2 · Ghost

On odd seeds find the rose in the central room and pick it up with **A**. On seeds divisible by four, speak to the ghost while the central rat is alive to hunt the fetid rat. Otherwise, on even seeds kill all four rats. Earlier kills count for this objective. Return for one optional weapon or armour rank.

### The fetid rat

On seed 4, speak to the ghost on floor 2 before crossing the central room. Look for the rat with green bubbles. A melee hit that brings it from above seven HP to seven or less without killing it costs you an extra turn. Use a ranged attack or purity to avoid paralysis. Return to the ghost for your choice of upgrade.

### Floor 7 · Wandmaker

In the prison, collect the seed or dust one tile south of the central room’s midpoint with **A**. Return and choose fire for +2 shot damage or regrowth to heal 2 HP per shot up to your maximum. Your decision lasts for the run.

### Floor 12 · Blacksmith

Use **A** on the veins in the northeast, central and southwest rooms. Each gives five ore. Return with 15 and make a permanent choice. The upgraded icon turns green.

- The sharpened blade adds two melee damage, even against bosses, while your weapon is usable.
- Tempered mail reduces regular attacks and direct boss hits by two, to a minimum of one. Acid, starvation and traps still hurt.

### Floor 17 · Imp

After accepting the contract, kill City monks for tokens. The target is three or the number of monks left if fewer. Mimics do not count. Return and choose between 40 gold while keeping your equipment or a cursed red ring. It replaces your ring and grants +3 ranged damage but adds an extra hunger tick every turn of the descent. You cannot remove it while cursed.

At a shop on floor 6, 11, 16 or 21, press **D** with the red ring equipped. **A** spends 30 gold to purify it. **B** returns to shopping. The blue ring retains the damage bonus, restores normal hunger progression and can be replaced at an iron chest.

## Survival

### Food, rest and healing

Press buttons in sequence. **B C** opens provisions. **A** eats a ration, **C** drops or picks up a potion on your tile and **B** returns to the bag. C in exploration remains quick healing.

You start with one ration. Entrance chests on the first four floors, boss victories and shops replenish food up to five rations. You can eat when **HNGR** appears. Red **HNG!** means starvation and periodic HP loss. An empty bag alone does not mean you’re starving. The Rogue lasts longer. Hunger stops when you pick up the Amulet.

**Eating takes three turns.** Get clear of enemies first. Warriors also heal up to 5 HP and Mages recover one spent charge. A refused meal leaves the ration intact.

Press **B C D** to rest, then release the controls. A new button press or stick movement interrupts without moving you. Release the stick before walking again. Rest uses normal turns and food. You cannot start in a boss fight, with a monster in sight, while affected by acid, poison or fire, at full HP or while starving. Rest stops at full health, danger or starvation. Reloading always wakes you.

You recover 1 HP every tenth turn unless starving. Plan ahead.

- On floors 1–4, chests give 10 gold and a potion. The first chest can also give a ration.
- Later, chests give 4 gold. Look in the second chest for a potion.
- Defeating a guardian heals up to 12 HP and gives a potion and a ration if there is space. Level-up healing may apply too.
- Save six Warrior darts for Yog’s fists if possible. At five tiles, three darts can destroy a fist. Four tiles away is already dangerous.

### Coloured flasks

Use **B C ↑**, choose a colour, then **A** to drink in one turn or **B** to return. The first chests on the four ordinary floors of a region supply gold, ruby, jade and azure flasks in order. The seed assigns effects to colours. Warriors know strength immediately. Other effects are identified on first use and stay known even at zero stock.

| Label | Effect |
|---|---|
| HEALING | Restores full health and clears acid and poison. Enemies can still respond. |
| STRENGTH | Adds one melee damage for the rest of the run. |
| SIGHT | For 20 turns, exclamation marks show enemies on the map. Obstacles still block shots. |
| PURITY | Clears acid and protects against gas. The timer starts at five after drinking and decreases each turn. |

### Rune scrolls

Find **KA** in the second chest on floors 1, 6, 11, 16 and 21 and **YR** on 2, 7, 12, 17 and 22. Press **B C**, then **←** or **→**, then **D**. Choose with the stick. **A** reads, **B** returns to equipment.

The seed decides which rune maps the floor and which teleports you. The name appears after the first successful reading. The Rogue knows mapping from the start. Mapping leaves traps armed. Teleportation seeks a free tile near a room centre on the same floor. It is unavailable in arenas, the temple and on the ascent with the Amulet. Refusal costs neither a turn nor a scroll.

### Engraving a weapon or reading a rune

From the dungeon, press **B**, **C**, **left**, then **D**. Select KA or YR with the stick. **A** reads it. **C** previews an engraving for your current weapon. Check its name and the rune count. **A** confirms and **B** goes back.

Each weapon takes **one permanent engraving**. It costs one rune and one turn. Switching weapons preserves the engraving. KA restores up to 2 HP when a melee strike kills a regular enemy. YR adds 2 melee damage against a target in water. Engravings are inactive while disarmed. They do not affect shots or boss fights.

Engraving does not identify the reading effect, which depends on the seed. Magic mapping reveals active traps and the secret passage. Once identified, a usable teleportation rune marks its destination with **T** on the map. Identified healing vials show the HP restored before enemies respond.

A cauldron turns three sun seeds into a healing vial or three fire seeds into a purity vial. Each cauldron works once. Brewing identifies the resulting colour in the bag and notebook. If purity is the only available recipe, it is selected automatically. Against DM-300, it clears the gas. **The slam still lands.**

### Dew and seeds

Walk through tall grass to collect a drop of dew and a sun or fire seed. Each room’s patch can be harvested once. A Warden gains protection on the first crossing. Carry up to nine of each seed. The bag shows dew and stocks under **SUN**, **FIR** (fire) and **RT** (root).

At **ten drops**, the vial automatically saves you from the next lethal blow and restores full HP before an Ankh would be used. This empties the vial. To drink it deliberately press **B C ↑ C A**.

![Seed and dew supplies](Validation/aes-rosees-reserve.png)

### Plant or throw

On bare ground press **B C ↑ D**. Select sun, fire or root with the stick. **A** plants at your feet for one turn. **B** returns to flasks. Step away so the next crossing activates it. **D** uproots the active plant, even on another floor, without refunding the seed. Only one plant can be active in the dungeon. Arenas, the market and the temple are excluded. Cancellation and refusal are free.

- **Sun** heals immediately on activation and for two further turns if you stay still. A monster trampling it destroys it.
- **Fire** deals 8 damage to a monster stepping on it. Crossing it yourself sets you on fire.
- **Root** gives protection equal to maximum HP when you step on it. It absorbs hits and darts while you stand still. Each garden yields one root alongside three sun seeds.

![Seed selection](Validation/aes-plante-menu.png)
![Planted seed](Validation/aes-plante-champ.png)

Press **C** in seed selection to aim. Tap the same direction repeatedly for one, two or three tiles. All eight directions work. A diagonal cannot squeeze between two blocked side tiles. **A** throws at the green cross, **B** goes back. Without a cross, nothing is spent. Sun seeds fly green, fire seeds red.

Try seed 1. Save the root from the floor 3 garden. At the floor 4 entrance press **B C ↑ D**, then **←** from sun to root. Press **C ↑**, confirm with **A** and step onto the plant. Stay put so the crab hits your protection before your HP.

Hold **B**, release, then **D C A A** for the herbarium. It lists seed counts, active plant and floor, root protection and remaining sun healing turns. **B** returns to the notebook.

| Throwing reticle | Root protection |
|---|---|
| ![Target beside the hero](Validation/aes-plante-lancer-mire.png) | ![27 points of protection](Validation/aes-jardin1-terre-protection.png) |

### Brew a flask

On floors **3, 8, 13, 18 and 23**, step one tile below the arrival stairs onto the cauldron. Press **A** and browse recipes. **A** brews in one turn, **B** cancels. Each cauldron works once.

| Ingredients | Result |
|---|---|
| Three sun seeds | Healing flask |
| Three fire seeds | Purity flask |

The new flask joins the colour assigned by the seed, even if unidentified. A **+** in the bag means ten flasks of that colour. See the flask selector for details.

## From the sewers to the surface

Upstairs is green, downstairs gold. Your map marker can cover the stairs. Stand on a chest and press **A**. On ordinary floors the first chest is one tile down and two left or right from the entrance. The second is in the central room. Open both to replenish supplies.

| Floors | What to look for |
|---|---|
| 1–5 · Sewers | Get the seal, Ankh, sword and mail from entrance chests on 1–4. Lure Goo out of water. |
| 6–10 · Prison | Shop on 6. First fragment in the central chest on 7. Expect two jumps from Tengu. |
| 11–15 · Caves | Shop on 11, second fragment on 12. Avoid DM-300’s heavy hit. |
| 16–20 · City | Shop on 16, last fragment on 17. The Dwarf King is less protected while preparing his strike. |
| 21–25 · Market and depths | Floor 21 is safe. Stock up before the last three ordinary floors and Yog-Dzewa. |
| 26 · Sanctuary | Go three tiles north. Stand on the pedestal and press A to take the Amulet. |

All three fragments together reduce boss damage by one. The Ankh automatically restores 20 HP once. In an arena the boss HP display replaces the key and fragment counters.

### Boss fights and the final floors

On floor 20, watch the king’s two guards. While you can see them, they close in every other turn. Back away to gain distance and keep an escape route open.

Press B then A to aim and C to inspect. Tengu jumps at 58 and 28 HP. The hint shows where he will land if you attack from your current column. Crossing the middle of the room reverses the direction.

Aiming shows shot damage before any healing. The king absorbs two points unless he is charging his attack. Each surviving fist halves damage to Yog’s body. A successful shot always deals at least one point.

In water, the rotting fist regains one HP each turn you leave it alone. Keep hitting it to prevent healing.

The burning fist can set you on fire for two turns at close range. Step into water to put out the flames. You still take damage from hits.

Check enemy details during combat to see whether Goo is in water and whether purity protects you from DM300’s gas. Even with purity, move out of range of the slam.

On floors 22 to 24, press A to light the torch by the entrance. It extends your sight and gives nearby floor tiles a warm glow for 60 turns.

### Warnings and guardians

**!2** announces a charge. Back away two tiles if the route is clear. **!1** means one action left. Be at least three tiles from the boss when the attack lands. **X** on the status display means acid. Reach water to clear it. After victory the key is automatic. Take the gold arrow at the north of the arena with **A**.

| Floor | Boss | How to survive |
|---|---|---|
| 5 | Goo | Heals 1 HP per turn in water. Lure it onto dry land and escape its two-tile blast radius. |
| 10 | Tengu | Shoots at four tiles and jumps twice. Keep ammunition and use pillars to break line of sight. |
| 15 | DM-300 | Charges with two turns of toxic gas. Move three tiles from the centre. Gas can still cost 3 HP as you flee. |
| 20 | Dwarf King | At 60 HP or less he summons two 12 HP undead. His guards advance every other turn. Keep a retreat route or take them out first. |
| 25 | Yog-Dzewa | Each surviving fist halves damage to Yog, minimum one. Kill the fists first. The Burning Fist fires at range and the Rotting Fist inflicts acid in melee. |

The burning fist on the right can shoot every other turn while visible within four tiles, including diagonals. A violet shadow shot and the HUD identify the 2 HP hit. Only contact can set you on fire. Explored walls keep their regional appearance in the dark.

![Shadow shot](Validation/M206/aes-m201-yog-effect.png)

For a direct attempt, open **Pixel-Dungeon-M206-Finale.neo**. Yog is in the centre and the two fists appear on the first turn. Advance once, open the bag with B, aim with A and switch targets with the stick. Check the X and HP before firing with A. Each fist has 14 HP. Diagonal melee also works.

Reinforcements give no XP or keys. They disappear when the guardian dies. Saving in combat preserves their positions and HP, and reloading from card restores combat effects at the same stage.

### Returning with the Amulet

In a new hard-mode run, the Amulet wakes surviving enemies. Mobile foes head for the stairs where you arrived. Scorpions still need to see you to shoot. The enemy count at the bottom of the screen includes foes out of sight. Hold D to follow the route back and press A on the stairs. Normal mode and runs from earlier map versions keep their original return behavior.

![Enemy count on the way back](Validation/aes-s36402-j0-h1-appelen-pursuit.png)

### Return to the surface

![The Amulet](Validation/aes-guide-lang170-english179-temple.png)

Taking the Amulet heals you, stops hunger and turns **D** into a guide. Centre the stick and **hold D** to follow the path to the green stairs. Release it to stop. Movement, combat, opening doors and taking damage still happen. Watch HP and press C to heal if necessary.

**At each staircase release D and press A.** The guide stops there. On floor 1 press A on the green stairs once more to reach the surface. The victory screen ends the run. Press A or B to return to the title.
