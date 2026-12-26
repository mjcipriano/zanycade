# Cabinet control overlays

**[Coverage of the whole library](COVERAGE.md)** · [How the library-wide guides are made](METHOD.md)

Releases [v9](releases/v9/README.md), [v10](releases/v10/README.md), [v11](releases/v11/README.md), [v12](releases/v12/README.md), [v13](releases/v13/README.md), [v14](releases/v14/README.md) and [v15](releases/v15/README.md) cover the library from most to least popular. [v16](releases/v16/README.md) and [v17](releases/v17/README.md) add the last games and correct earlier guides. [v18](releases/v18/README.md) covers games moved to an [emulator that can start them](../docs/EMULATOR_CHOICES.md). [v19](releases/v19/README.md) to [v22](releases/v22/README.md) follow later emulator changes, including games [moved to run faster](../docs/GAME_SPEED.md), and [v23](releases/v23/README.md) adds missing driving controls. [v24](releases/v24/README.md) covers Orbit, Top Gunner, TomCat, Teeter Torture and Buggy Boy after their controls or emulator changed. [v25](releases/v25/README.md) corrects how TomCat is started. A later release replaces an earlier guide for the same game.

Games that run outside RetroArch show a [launch card](LAUNCH-CARDS.md) instead.

[Release v8](releases/v8/README.md) adds 61 games from the saved favorites and personal collections.

[Release v7](releases/v7/README.md) adds Aliens, Magic Sword and Double Dragon 3. [One-command batch workflow](BATCH_WORKFLOW.md) documents cached evidence, limited-context delegation and reproducible builds.

[Release v6](releases/v6/README.md) adds Shinobi, Metal Slug X, Super Contra and Donkey Kong Jr. from personal collections, with action labels, inline previews and rollback records.

[Tetris coverage](TETRIS.md): v5 adds nine guides across arcade, Game Boy, Game Boy Color and PlayStation; four inventory entries remain unresolved. [Release, examples and rollback](releases/v5/README.md).

Each game has two full-screen RGBA images in one RetroArch preset:

1. **Play:** the original game bezel with a translucent Player 1 button guide in a reviewed sidebar location.
2. **Help:** the same bezel with a player-facing diagram of the cabinet, ordered P3 / P1 / P2 / P4, including the separate P3 and P4 button geometry, joysticks, trackball, start buttons, utility row and front/outer coin buttons.

![Player-facing cabinet controls](cabinet-guide.svg)

**Status:** Installed December 18, 2026, [v2](releases/v2/README.md) covers 13 four-player games and 22 fighters with source-reviewed actions, including an upgraded Simpsons guide. Street Fighter II and Centipede retain v1; Centipede remains a layout draft. Physical checks and in-game rendering remain pending. Diagram coordinates follow artwork and photographs, not measured drilling dimensions. Coin buttons are schematic front/outer-face positions.


## Toggle and compatibility

Installed RetroArch **1.8.8 / 9552f87** supports multiple overlay screens and the `overlay_next` hotkey. Two screens cycle play → help → play. The installed controller profile has Hotkey on button 4 and RT on button 5; `input_overlay_next_btn = "5"` assigns **Hotkey + P1 RT**. Other existing hotkeys remain in place.

The guide does **not pause gameplay**. Pause separately when reading it. Neither image changes the viewport, resolution or aspect ratio. Per-pixel transparency is baked into the PNGs, so global overlay opacity remains 1.0. The sidebar background is 0.62 alpha; text and button outlines remain readable. Help uses translucent panels. There are no touch-sensitive input descriptors.

Source verification: [RetroArch overlay switching at the installed revision](https://github.com/libretro/RetroArch/blob/9552f87/retroarch.c#L7715) and [Libretro overlay format](https://docs.libretro.com/development/retroarch/input/overlay/).

## Sources and building

- `layout.json`: top-facing control positions. Compare with [wiring/photo evidence](../docs/WIRING_TRACE.md) and [final artwork](../references/README.md). Do not use underside button sheets without correcting orientation.
- `placements.json`: separately reviewed sidebar rectangles and protected instruction panels for each game. From v9 on, `../tools/suggest_placements.py` proposes positions and each bezel is checked by eye.
- `../hardware/control-trace.json`: photographed button colors and identities.
- `../controls/game-controls.overrides.json`: established source for future verified game actions. The renderer consumes reviewed bindings from the generated control catalog. It never interprets historical emulator BUTTONn names as physical bindings. Unreviewed games retain physical-label drafts.

Build on the development computer, using copies of the installed original PNGs named `simpsons.png`, `sf2.png` and `centiped.png`. Python 3, Node 22+, Chromium and Pillow (validation only) are required. No cabinet connection is used by these tools.

```sh
python3 tools/build_overlays.py --source-dir /path/to/originals --output-dir /path/to/new-build
node tools/render_overlays.mjs /path/to/new-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/new-build
```

The builder refuses to overwrite a nonempty output directory. It creates preserved original PNGs, two full-screen SVG compositions and PNGs plus an enlarged sidebar reference per game, two-screen `.cfg` presets, proposed `.override.cfg` fragments, a manifest and an interactive `index.html` comparison page. The browser preview uses a checkerboard for transparent gameplay; it is not a gameplay screenshot. The source PNG bytes are embedded unchanged in the SVG composition. The validator checks their hashes, pixel preservation outside the sidebar, untouched instruction panels, transparent gameplay, translucent help and preset references.

The exact installed build is stored in [releases/v1](releases/v1/), including original bezel copies, generated SVG/PNG/CFG files, deployment targets, hashes and rollback records. These are cabinet assets, not ROMs. Keep released files unchanged; use a new version for revisions.

## Installation and rollback

The builder does not deploy. The versioned installer performs the backup, merge and readback steps below; v2 has its own [receipt](releases/v2/deployment.json); prior v1 records remain available.

1. Identify the core actually selected for the game. Installed configuration selects Simpsons `lr-mame2003`, SF2 `lr-fbalpha2012` and Centipede `lr-mame2010`; verify the running core before modifying an override. Do not assume every similarly named core directory is in use.
2. Save the existing core/game `.cfg` byte-for-byte, its original path and SHA-256. Record whether the file existed. Back up any additional configuration edited. Preserve the original bezel PNG and preset as well.
3. Copy only the generated game `.cfg` and its two PNGs to a new `/opt/retropie/configs/all/retroarch/overlay/ZanycadeControls/v1/` directory. Do not overwrite an existing release. The PNG names in each preset are relative to that directory.
4. Merge the five settings from the matching `.override.cfg` fragment into the selected core/game override, preserving all unrelated settings. Do not replace the entire existing override with the fragment. The fragment fixes the overlay path, enables overlays, sets opacity 1.0, disables orientation auto-switching and assigns button 5 to Next Overlay.
5. Start the game normally. Confirm the small guide, unchanged game size, Hotkey + RT showing all four stations, and a second press returning to the sidebar. Check pause separately, original utility shortcuts, coin/start inputs and that the guide shortcut does not trigger a game action. Confirm the original instructions remain readable. Repeat for each selected core.
6. **Rollback:** restore the saved core/game override bytes to the recorded path. If an override did not exist, remove only the newly created override after reviewing it. Restart the game normally; its original overlay reference and hotkeys are restored. Versioned generated assets can remain unused. No original artwork needs replacing.

The initial three-game set is installed; physical testing is pending. Physical confirmation is recorded separately from source-reviewed expansion. Matching artwork to additional ROM variants requires checking their selected preset and physical action bindings, rather than assuming clone names share configurations.

## Street Fighter II action mapping

The installed `lr-fbalpha2012` package records source revision `7b731d010339ecda87f147a104fdf19607690cbf`. Its classic RetroPad mapping assigns the six SF2 inputs as follows. The installed arcade remap directory contains no remaps, and the examined global/system/game settings contain no controller-device override. Status: source reviewed, physical testing pending.

| Physical position | Panel label | Game action |
|---|---|---|
| Upper left | Y | Weak Punch |
| Upper middle | X | Medium Punch |
| Upper right | L | Strong Punch |
| Lower left | B | Weak Kick |
| Lower middle | A | Medium Kick |
| Lower right | R | Strong Kick |

The same mapping is recorded for P1 and P2. P3/P4 are dimmed in this game's full guide. Sources and configuration evidence are stored with `arcade/sf2.zip` in the control overrides. Other cores or ROM variants need their own mapping review.

## Release files and previews

[Interactive comparison](releases/v1/index.html) · [Installation receipt](releases/v1/deployment.json) · [Asset hashes](releases/v1/asset-hashes.json) · [Rollback records](releases/v1/rollback/receipt.json)

| Game | Current guide | Files |
|---|---|---|
| Street Fighter II | Traced punch/kick actions; physical test pending | [Play](releases/v1/sf2-play.png) · [Full guide](releases/v1/sf2-help.png) · [Preset](releases/v1/sf2.cfg) |
| The Simpsons | Source-reviewed actions in v2; physical test pending | [Play](releases/v2/simpsons-play.png) · [Full guide](releases/v2/simpsons-help.png) · [Preset](releases/v2/simpsons.cfg) |
| Centipede | Physical-layout draft; actions still need tracing | [Play](releases/v1/centiped-play.png) · [Full guide](releases/v1/centiped-help.png) · [Preset](releases/v1/centiped.cfg) |

![SF2 action guide](releases/v1/sf2-sidebar.png)

![SF2 full cabinet guide](releases/v1/sf2-help.png)

## Consistent authoring for future agents

Follow [AGENTS.md](AGENTS.md) and [STYLE.md](STYLE.md). Templates are in [templates/](templates/): placement geometry, a control-binding record and deployment target metadata. Existing release v1 is the complete working example.

For a new release:

```sh
python3 tools/build_game_controls.py
python3 tools/build_overlays.py --source-dir /path/to/originals --output-dir /path/to/new-build --release-name v2 --placements /path/to/reviewed-placements.json
node tools/render_overlays.mjs /path/to/new-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/new-build
python3 tools/package_overlay_release.py /path/to/new-build /path/to/verified-targets.json
python3 -m unittest discover -s tools/tests -v
```

Copy the complete validated build into a new `overlays/releases/v2/` directory before committing. The packager ensures the release name, game list and deployed asset hashes match. Record the actual core library names and SHA-256 values in the target file. A static folder labeled `FB Alpha` is not evidence that the running core uses it: installed SF2 reports `FB Alpha 2012`.

Transfer the build and installer to the cabinet. On the cabinet:

```sh
python3 /path/to/install_overlay_release.py /path/to/release
python3 /path/to/install_overlay_release.py /path/to/release --apply
```

The first command only shows the plan. Installation keeps byte-for-byte backups under `~/.local/share/zanycade/overlay-backups/` and prints a JSON receipt. Save that receipt with the release. To undo an authorized installation:

```sh
python3 /path/to/install_overlay_release.py --restore /path/from/receipt/backup
```

Restoration checks for later edits before writing anything, restores existing overrides, and removes only overrides created by that installation. It retains the versioned images. For v1, the correct FB Alpha 2012 override was newly created; the older FB Alpha/sf2.cfg remains untouched. No global hotkey file, emulator setting, viewport or ROM was modified.

## Expanded release

[v2 game list, previews and rebuild instructions](releases/v2/README.md) · [Evidence](evidence-v2.json). Supply `--placements overlays/placements-v2.json --release-name NEW_VERSION` for this batch. Use a new version for changes; v1 and v2 are immutable.

## Cooperative arcade expansion

[v3](releases/v3/README.md) adds eight cooperative beat ’em ups with actions for the two or three supported players. Includes Alien vs. Predator, Armored Warriors, Cadillacs and Dinosaurs, Final Fight, Knights of the Round, The King of Dragons, The Punisher and Warriors of Fate. Use placements-v3.json for rebuilds. Physical tests remain pending.

## Favorites and personal collections

[v4 guides](releases/v4/README.md) cover ten selected collection games. [Collection coverage and remaining priorities](COLLECTIONS.md) records saved favorites and personal collection membership. Joystick-only titles have explicit movement notes; upright alternating-player games explain shared P1 controls.
