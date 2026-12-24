# Per-game lamps

When a game starts, only the buttons it uses stay lit. Leaving the game lights everything again.

| File | Holds |
|---|---|
| `game-lamps.json` | Every lamp each game can use, by name: `P1-A`, `P3-Start`, `Trackball`, `Utility-Hotkey`. Generated; do not edit. |
| `lamp-channels.json` | Which driver output feeds each lamp. `null` means the lamp is not connected to a driver yet. |
| `led-assignments.json` | Older per-system settings, used when a game has no entry above. |

P1 and P2 action buttons are connected today. P3, P4, Start, Coin/Select, trackball and utility lamps are listed for every game but stay always-on, because their wiring does not pass through the driver board.

## Adding lamps later

1. Connect the lamps to free outputs, or add another PCA9685 board with its own I²C address.
2. Add a new board's address to `boards`. Channel numbers continue: the first board is 0–15, the second 16–31.
3. Replace `null` with the channel number for each connected lamp.
4. Check with `python3 setLedByGame.py arcade x '/home/pi/RetroPie/roms/arcade/simpsons.zip' --dry-run`. `channels` lists what will light and `not_wired` lists the rest.

No game data changes. Support for more than one board is tested in software only.

## Rules

- A game with no action buttons turns all of them off.
- When players take turns on the P1 controls, only P1's action buttons light. `P2-Start` stays in the list because it selects two players.
- A button that only opens an emulator menu is not lit.
- Games without a reviewed guide keep the older system setting, or all lamps on.
