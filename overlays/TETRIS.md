# Tetris inventory and overlay coverage

Reviewed December 19, 2026. The existing inventory contains 13 Tetris-related entries, including Puzzle King's Tetris subgame. Nine have installed v5 guides; four require further work. Inventory presence does not prove a game launches.

[Release and inline examples](releases/v5/README.md) · [Evidence](evidence-v5.json)

| Inventory entry | Guide status |
|---|---|
| `arcade/atetris.zip` | [Installed: Tetris (Atari)](releases/v5/atetris-play.png); physical checks pending |
| `arcade/tetris.zip` | [Installed: Tetris (Sega System 16A)](releases/v5/tetris-play.png); physical checks pending |
| `arcade/tetrisp.zip` | [Installed: Tetris Plus (Arcade)](releases/v5/tetrisp-play.png); physical checks pending |
| `arcade/tetrisp2.zip` | [Installed: Tetris Plus 2](releases/v5/tetrisp2-play.png); physical checks pending |
| `arcade/tgm2.zip` | [Installed: Tetris: The Grand Master 2](releases/v5/tgm2-play.png); physical checks pending |
| `arcade/tgmj.zip` | [Installed: Tetris: The Grand Master](releases/v5/tgmj-play.png); physical checks pending |
| `gb/Tetris (World).zip` | [Installed: Tetris (Game Boy)](releases/v5/gb-tetris-play.png); physical checks pending |
| `gbc/Tetris DX (World).zip` | [Installed: Tetris DX](releases/v5/gbc-tetris-dx-play.png); physical checks pending |
| `psx/Tetris Plus (USA).chd` | [Installed: Tetris Plus (PlayStation)](releases/v5/psx-tetris-plus-play.png); physical checks pending |
| `arcade/finalttr.zip` | Conflicting gameplay references; shared three-button driver does not identify actions. Need observed button functions. |
| `arcade/4in1boot.zip` | Four-game compilation shares a driver table. Tetris subgame action assignments not established; must not mislabel other subgames. |
| `snes/Super Tetris 3 (Japan) (En).zip` | Mode-specific controls and four-player/multitap configuration need confirmation; preserve extensive existing override. |
| `n64/New Tetris, The (USA).n64` | Selected standalone mupen64plus-gles2n64 does not consume RetroArch overlay presets; no emulator migration performed. |

## Completion requirements

- **Final Tetris:** establish the action of each physical button in actual play. Available references disagree about hard drop; the shared driver table only names generic buttons.
- **Puzzle King:** identify controls for the Tetris subgame and an appropriate guide for the compilation's other games. A single Tetris-only label set must not misrepresent the other subgames.
- **Super Tetris 3:** verify controls separately for its modes and confirm the configured four-player/multitap behavior. Preserve the existing extensive game override.
- **The New Tetris:** the selected standalone Mupen64Plus renderer does not load RetroArch overlay presets. A standalone display solution or separately tested emulator migration is needed.

For the nine installed guides, test actions, Start/coin/pause and Hotkey + P1 RT in game. Record physical results in the control catalog before changing the status to `cabinet_tested`.
