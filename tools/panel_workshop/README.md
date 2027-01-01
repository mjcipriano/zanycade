# Drawing pictures for the LED panel

**One picture for one game:** open `tools/panel_library.txt`, find `= NAME OF THE GAME` (capitals, without brackets), change the rows below it, or add a new block. One letter is one lamp; the colours are in `tools/panel_icons.py`. Then `python3 tools/build_panel_library.py`, copy `panel/library.json` to `/home/pi/zanycade-panel/` and `sudo systemctl restart zanypanel`.

**Many new games:** the way all pictures were made. Needs Pillow, numpy and OpenCV, and the game lists in `$PANEL_LISTS/SYSTEM/gamelist.xml`. Everything goes to `$PANEL_WORK`.

1. `trees/REPO.txt`: the names of the gameplay pictures in the repositories of [libretro-thumbnails](https://github.com/libretro-thumbnails): `git clone --depth 1 --filter=blob:none --no-checkout https://github.com/libretro-thumbnails/REPO.git`, then `git ls-tree -r --name-only HEAD | grep Named_Snaps/`. The names of the repositories are in `match.py`.
2. `match.py` finds the picture for every game, `fetch.py` downloads them, `cluster.py` puts games of a series together, `plan.py` makes sheets of 20 games.
3. Somebody who can see and draw (a person, or an agent with `BRIEF.md`) writes one drawing file for each sheet. `chk.py` checks it and shows it.
4. `collect.py` joins all files into `tools/panel_library.txt`; `draw/z*.txt` win over the others, so corrections go there.

The downloaded pictures stay out of this repository.
