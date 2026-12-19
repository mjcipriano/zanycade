# Tetris guides — v5

Installed December 19, 2026. Nine game-specific guides use source-reviewed actions matched to the installed emulator versions. Physical button and in-game display checks remain pending.

**Hotkey + P1 yellow RT** cycles between the sidebar and full cabinet guide. Pause separately. The original game or system bezel and gameplay size are preserved.

[Interactive preview](index.html) · [All 13 Tetris entries and remaining work](../../TETRIS.md) · [Source evidence](../../evidence-v5.json) · [Deployment receipt](deployment.json)

| Game | Installed emulator | Cabinet action buttons |
|---|---|---|
| Tetris (Atari) | lr-fbneo | B: Rotate / Start |
| Tetris (Sega System 16A) | lr-fbneo | B: Rotate |
| Tetris Plus (Arcade) | lr-mame2003 | B and Y: Rotate; RT: MAME Menu |
| Tetris Plus 2 | lr-fbneo | B: Rotate Right; A: Rotate Left; Y: Bomb |
| Tetris: The Grand Master 2 | lr-fbneo | B and Y: Rotate Left; A: Rotate Right |
| Tetris: The Grand Master | lr-mame2015 | A and X: Rotate Left; B: Rotate Right |
| Tetris (Game Boy) | lr-gambatte | A: Rotate Right; B: Rotate Left |
| Tetris DX | lr-gambatte | A: Rotate Right; B: Rotate Left |
| Tetris Plus (PlayStation) | lr-pcsx-rearmed | A: Rotate Right; B: Rotate Left |

Left/right moves the piece; down accelerates falling. TGM2 also has an upward sonic drop, which moves the piece to the bottom without immediately locking it. TGM1 has no sonic drop. Neither TGM title has Hold.

Atari Tetris starts with its Rotate button. Game Boy titles use P1 only: the installed Gambatte link mode is disconnected. Start pauses the handheld and PlayStation titles; Select (the cabinet coin input) toggles the next-piece preview in Tetris DX. PlayStation labels describe the manual's default controls; game Options can change them.

## Examples

![TGM2 sidebar](tgm2-play.png)

TGM2 keeps its game-specific artwork, with the P1 guide in the left sidebar.

![TGM2 full cabinet guide](tgm2-help.png)

The full guide shows the two active stations in their physical positions and leaves unused stations dimmed.

![Game Boy Tetris sidebar](gb-tetris-play.png)

The handheld guide uses the existing Game Boy system bezel.

![PlayStation Tetris Plus sidebar](psx-tetris-plus-play.png)

PlayStation Circle and Cross become the physical cabinet's A and B actions.

## Mapping and configuration

MAME 2015 maps TGM1's first three buttons to A/B/X. FBNeo maps TGM2's first three buttons to B/A/Y. Copying the TGM2 layout to TGM1 would therefore label the wrong physical buttons. The pinned MAME 2015 special-case branches do not match TGM1.

Arcade Tetris Plus labels both verified rotation inputs as Rotate because the reviewed manual does not establish their directions. Tetris Plus2 labels follow named input functions matched to hardware port bits. All mappings remain source-reviewed, not cabinet-tested.

Console override filenames use the exact content stem, including spaces and region tags. Asset filenames use short stable slugs. TGM1 inherits the installed MAME system bezel; an unused game-specific PNG is not substituted.

## Build and restore

Follow [authoring rules](../../AGENTS.md), [style](../../STYLE.md) and [templates](../../templates/). From the repository root, use an empty output directory and a new release name:

```sh
python3 tools/build_game_controls.py
python3 tools/build_overlays.py --source-dir overlays/releases/v5/originals --output-dir /path/to/new-build --placements overlays/placements-v5.json --release-name NEW_VERSION
node tools/render_overlays.mjs /path/to/new-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/new-build
python3 -m unittest discover -s tools/tests -v
```

Copy and review `targets.json` for the new version before packaging with `tools/package_overlay_release.py`. Recheck the live core, source artwork and applicable overrides/remaps. The installer runs plan-only unless `--apply` is supplied.

Rollback backup: `/home/pi/.local/share/zanycade/overlay-backups/v5-of6vt9gh`. On the cabinet, run the installer recorded in [build-info.json](build-info.json) with `--restore` and that backup directory. Restoration refuses later override drift. The previous settings and receipt are also retained in [rollback](rollback/).

Validation: nine image/preset checks and ten unit tests passed. Independent cabinet readback verified 27 assets, nine overrides and nine backup snapshots. EmulationStation remained running. No gameplay or physical-button test is implied by these checks.
