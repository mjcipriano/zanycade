# Cabinet control overlays

Each game has two full-screen RGBA images in one RetroArch preset:

1. **Play:** the original game bezel with a translucent Player 1 button guide in a reviewed sidebar location.
2. **Help:** the same bezel with a player-facing diagram of the cabinet, ordered P3 / P1 / P2 / P4, including the separate P3 and P4 button geometry, joysticks, trackball, start buttons, utility row and front/outer coin buttons.

![Player-facing cabinet controls](cabinet-guide.svg)

**Status:** first build for Simpsons, Street Fighter II and Centipede. Not activated on the cabinet. Street Fighter II shows Weak/Medium/Strong Punch and Kick on the corresponding physical buttons, traced from the exact installed FB Alpha 2012 source revision and configuration. Physical presses and the toggle remain untested. Simpsons and Centipede remain layout drafts pending action tracing. Diagram coordinates follow the final artwork and photos; they are not measured drilling dimensions. Coin buttons are shown schematically below the top panel because they occupy front/outer faces.

## Toggle and compatibility

Installed RetroArch **1.8.8 / 9552f87** supports multiple overlay screens and the `overlay_next` hotkey. Two screens cycle play → help → play. The installed controller profile has Hotkey on button 4 and RT on button 5; `input_overlay_next_btn = "5"` assigns **Hotkey + P1 RT**. Other existing hotkeys remain in place.

The guide does **not pause gameplay**. Pause separately when reading it. Neither image changes the viewport, resolution or aspect ratio. Per-pixel transparency is baked into the PNGs, so global overlay opacity remains 1.0. The sidebar background is 0.62 alpha; text and button outlines remain readable. Help uses translucent panels. There are no touch-sensitive input descriptors.

Source verification: [RetroArch overlay switching at the installed revision](https://github.com/libretro/RetroArch/blob/9552f87/retroarch.c#L7715) and [Libretro overlay format](https://docs.libretro.com/development/retroarch/input/overlay/).

## Sources and building

- `layout.json`: top-facing control positions. Compare with [wiring/photo evidence](../docs/WIRING_TRACE.md) and [final artwork](../references/README.md). Do not use underside button sheets without correcting orientation.
- `placements.json`: separately reviewed sidebar rectangles and protected instruction panels for each game. Avoid automatic placement across the whole bezel library.
- `../hardware/control-trace.json`: photographed button colors and identities.
- `../controls/game-controls.overrides.json`: established source for future verified game actions. The renderer consumes reviewed bindings from the generated control catalog. It never interprets historical emulator BUTTONn names as physical bindings. Unreviewed games retain physical-label drafts.

Build on the development computer, using copies of the installed original PNGs named `simpsons.png`, `sf2.png` and `centiped.png`. Python 3, Node 22+, Chromium and Pillow (validation only) are required. No cabinet connection is used by these tools.

```sh
python3 tools/build_overlays.py --source-dir /path/to/originals --output-dir /path/to/new-build
node tools/render_overlays.mjs /path/to/new-build /path/to/chromium
python3 tools/validate_overlays.py /path/to/new-build
```

The builder refuses to overwrite a nonempty output directory. It creates preserved original PNGs, two full-screen SVG compositions and PNGs plus an enlarged sidebar reference per game, two-screen `.cfg` presets, proposed `.override.cfg` fragments, a manifest and an interactive `index.html` comparison page. The browser preview uses a checkerboard for transparent gameplay; it is not a gameplay screenshot. The source PNG bytes are embedded unchanged in the SVG composition. The validator checks their hashes, pixel preservation outside the sidebar, untouched instruction panels, transparent gameplay, translucent help and preset references.

Original game artwork and generated compositions stay in the local build directory. This repository contains the cabinet diagram and reproducible tools, not copies of the installed bezel library.

## Installation and rollback

These are deployment steps, not actions performed by the builder.

1. Identify the core actually selected for the game. Installed configuration selects Simpsons `lr-mame2003`, SF2 `lr-fbalpha2012` and Centipede `lr-mame2010`; verify the running core before modifying an override. Do not assume every similarly named core directory is in use.
2. Save the existing core/game `.cfg` byte-for-byte, its original path and SHA-256. Record whether the file existed. Back up any additional configuration edited. Preserve the original bezel PNG and preset as well.
3. Copy only the generated game `.cfg` and its two PNGs to a new `/opt/retropie/configs/all/retroarch/overlay/ZanycadeControls/v1/` directory. Do not overwrite an existing release. The PNG names in each preset are relative to that directory.
4. Merge the five settings from the matching `.override.cfg` fragment into the selected core/game override, preserving all unrelated settings. Do not replace the entire existing override with the fragment. The fragment fixes the overlay path, enables overlays, sets opacity 1.0, disables orientation auto-switching and assigns button 5 to Next Overlay.
5. Start the game normally. Confirm the small guide, unchanged game size, Hotkey + RT showing all four stations, and a second press returning to the sidebar. Check pause separately, original utility shortcuts, coin/start inputs and that the guide shortcut does not trigger a game action. Confirm the original instructions remain readable. Repeat for each selected core.
6. **Rollback:** restore the saved core/game override bytes to the recorded path. If an override did not exist, remove only the newly created override after reviewing it. Restart the game normally; its original overlay reference and hotkeys are restored. Versioned generated assets can remain unused. No original artwork needs replacing.

Apply and test one game before expanding the set. Matching artwork to additional ROM variants requires checking their selected preset and physical action bindings, rather than assuming clone names share configurations.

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
