# Launch cards

Games that run outside RetroArch cannot use an overlay. RetroPie shows a picture while such a game loads, so 86 of them show a control card for six seconds.

| Systems | Cards |
|---|---|
| Godot games | 41 |
| Arcade games that use AdvanceMAME | 19 |
| Dreamcast, PSP, PSP minis, Nintendo 64, LÖVE | 26 |

The cards are JPEG files at `roms/SYSTEM/images/GAME-launching.jpg` on the cabinet. RetroPie's `image_delay` in `runcommand.cfg` sets how long they stay; it was raised from 2 to 6 seconds and affects only these cards.

## Controls that differ from RetroArch games

| Emulator | Difference |
|---|---|
| AdvanceMAME 3.9 | Buttons 1 to 4 are X, B, Y, A. It has a built-in reorder for this joystick model. |
| AdvanceMAME 1.4 | Buttons 1 to 4 are A, B, X, Y. |
| AdvanceMAME, both | Start and Coin work only from a keyboard (1 and 5). |
| PPSSPP | P2's joystick is the PSP's analog stick. |

## Rebuilding

`tools/build_launch_cards.py GAMES.json OUTPUT CHROMIUM` draws the cards. Each entry has a title, actions by panel button, a joystick note, an optional note and how to start.
