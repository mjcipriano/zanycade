# How the library-wide guides are made

Releases v9 and later cover the whole RetroArch library in batches. They keep the look of v1–v8. The data comes from repeatable steps instead of a hand review of each driver.

| Step | Source | Result |
|---|---|---|
| Button positions | Each installed emulator core, built at its pinned commit, prints its own input table for every game. Saved cabinet controls are applied. | Panel button → original game input |
| Action names | Input names in the driver, controls.dat, the history database shipped with MAME 2003-Plus, manuals, instruction cards, then secondary guides | Original game input → action |
| Player counts | nplayers list, driver player slots and current DIP switches | Active stations, or shared P1 controls |
| Sidebar position | `tools/suggest_placements.py` scores the art for free space and avoids OCR-detected text; every bezel was then checked by eye | Rectangle beside the game area |
| Build and checks | `tools/build_overlay_batch.py` | Two images per game; every gameplay pixel outside the sidebar compared with the original |

## Button numbers are matched by hardware bit

The same button can have different numbers in different emulators. In MAME 0.78, Mortal Kombat's Button 1 is Low Punch; in MAME 0.139 it is High Punch. Names are therefore carried from one emulator to another only when the hardware input bits line up. The pipeline was tested against 90 of the hand-reviewed games before use; this found the Mortal Kombat problem and errors in five installed guides.

## Status words

| Status | Meaning |
|---|---|
| `source_reviewed` | Every shown action has a source |
| `input_reviewed` | Button positions are exact, but at least one button shows its original number because no source names its action |
| `cabinet_tested` | Pressed and confirmed on the cabinet; no game has this status yet |

An unknown action is never guessed. The full guide says when it shows numbers only.

## Lamps

`tools/build_game_lamps.py` turns the same catalogue into `lighting/controller/game-lamps.json`, so the lit buttons match the guide.
