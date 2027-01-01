# The LED panel

A PixelJoy panel of 96×16 pixels (model P0AD, Bluetooth LE) for the place above the screen. It shows the logo and a clock while the menu waits, the name of a game while it runs, and in our own games what goes on: bosses, points, winners, who sings.

![What the panel shows](preview.png)

**Nothing waits for the panel.** One background service owns the connection. Everybody else drops it a note, one UDP packet to the same computer, and goes on. The panel may be switched off and on at any time, in the middle of a game too: the service looks for it every few seconds and puts up the right picture when it is back.

**Setting it up, settings, troubleshooting: [SETUP.md](SETUP.md).** New pictures: [tools/panel_workshop](../tools/panel_workshop/README.md).

## Messages and pictures

On the cabinet, in `/home/pi/zanycade-panel`:

| Command | |
|---|---|
| `./panel say Dinner is ready` | The text runs through for 15 seconds |
| `./panel show winner 10` | An animation for 10 seconds; `./panel list` names them |
| `./panel hush` | Enough of that |
| `./panel free 10` | Lets go of the panel for 10 minutes, so that the phone app can have it |
| `./panel how` | What is going on |
| `./panel find` | Looks for a new panel and writes down its address |

From another computer with an ssh login: `tools/panel.py say ...`, and `tools/panel.py picture CAT.jpg 20` for any picture or GIF, cut to 96×16.

## Files

| File | |
|---|---|
| `zanypanel.py` | The service: what is shown (layers), how the panel is kept up to date |
| `pixeljoy.py` | The Bluetooth driver, Python 3.7 without packages |
| `tell` | Drops a note from a shell script, in 20 thousandths of a second |
| `install.sh` | Installs it on the cabinet; `install.sh --remove` takes it out |
| `gifs/`, `fonts.json`, `library.json` | Painted by `tools/build_panel_art.py` and `tools/build_panel_library.py` |
| `revive.sh` | Switches a hung Bluetooth chip (Raspberry Pi 3B) off and on. The service calls it by itself |
| `test_zanypanel.py` | Checks the service with a pretend panel that is switched off at the worst moments |

`install.sh` adds one line each to RetroPie's `runcommand-onstart.sh` and `runcommand-onend.sh` (marked `# LED panel`). The former files are kept in `~/.local/share/zanycade/panel/before/`.

**Never put a script at EmulationStation's events `screensaver-start`, `screensaver-stop`, `sleep` or `wake`.** When any child of EmulationStation 2.9.6 ends, its signal handler (`catch_child` in `VideoPlayerComponent.cpp`) waits until one of its children ends. If the screensaver's video is playing in an endless loop at that moment, the menu hangs: the video or a black picture stays, and no button works. Ending `omxplayer.bin` frees it. The service therefore looks for the running player itself.

## While somebody browses in the menu

EmulationStation 2.9.6, the version on the cabinet, tells nobody what is selected. Later versions can start a script for every move, which is slow on a Raspberry Pi. So the cabinet has the same 2.9.6 with a small addition, `menu/emulationstation-2.9.6.patch`: when the selection changes it drops one note, without a script and without waiting. The panel shows one picture that stands still; 45 seconds after the last move the idle show comes back.

![Names and symbols](names.png)

- The name is as large as it fits. A little longer: year and maker in small type below it. Still longer: two halves, broken at a dash or colon if there is one.
- Beside it stands a picture. Our own games, MakeCode, ports and the RetroPie menu have theirs in `tools/panel_icons.py`. 2,559 drawings in `tools/panel_library.txt` cover 2,877 names, one letter per lamp; after a change run `tools/build_panel_library.py`. Systems, about 50 well-known series and the symbols for kinds of games are in `tools/panel_icons.py` (then `tools/build_panel_art.py`). A game that is in neither gets the symbol of its kind from the game lists, if the name keeps its size.
- Everything was drawn by hand as text, with a picture of the running game as the model. For some games after films or comics an object stands for the game instead of the character.

Build it on the cabinet from commit `723935d` of [RetroPie/EmulationStation](https://github.com/RetroPie/EmulationStation) with the patch: `cmake . -DFREETYPE_INCLUDE_DIRS=/usr/include/freetype2/ -DRPI=On -DUSE_GLES1=On && nice make -j2` (about half an hour), then `menu/swap.sh emulationstation`. `menu/swap.sh --back` restores the original, which is kept beside it. An update of EmulationStation through RetroPie-Setup replaces it; then only the browsing is missing.

## Notes

UDP to `127.0.0.1:8421`. Words with tabs between them (`start`, system, emulator, ROM; `end`; `saver`, 1 or 0; `say`, text; `pick`, `system`, name, full name, number of games; `pick`, `game` or `folder`, system, name, year, maker, players) or JSON:

| `k` | |
|---|---|
| `scene` | `app`, `v`: what a game shows all the time. Forgotten when the game has said nothing for 20 seconds |
| `flash` | `v`, `secs`: a moment, then the scene comes back |
| `say` | `v`, `secs`: a person's message, above everything else |
| `best` | `app`, `rows`: the best three of one of our games, for the idle show |
| `bye`, `calm`, `hush`, `free` (`min`) | End of the scene, the flash, the message; letting go |

`v` is a view or a list of views that take turns (`secs` each): `anim` (`n`), `text` (`s`, `c`, `run`), `lines` (`a`, `b`, `ca`, `cb`, `face`), `score` (`p`), `bar` (`s`, `r`, `v`, `c`), `versus` (`va`, `vb`, `s`), `clock`, `gif` (`path`, `ms`), `pic` (`hex`).

## Facts about the panel

- It accepts one connection. While the phone app has it, the cabinet cannot have it, and the other way round.
- A whole picture takes 0.25 seconds when one waits for its second answer (`A1 26 ... 01`). A picture sent before that answer is lost.
- Filled boxes: 43 a second. A stored animation starts at once; storing takes about 0.2 seconds for 1 KB.
- **Names of stored files have at most 8 signs.** With 10 it does not find the file again, with 12 it crashes and forgets what was stored just before.
- **GIFs need every picture, whole, with one table of colours** (`gifs96.py`). The panel shows each picture equally long and ignores the times in the file. Ordinary programs leave out pictures that look the same, and then the animation jumps.
- Never send a clock style above 9 (it writes into the panel's memory), nor anything to the firmware services `AE00` and `AE3A`.
- The Bluetooth chip of the Raspberry Pi 3B can hang (`link tx timeout` in `dmesg`, first seen during a long copy over Wi-Fi with low voltage). The panel then keeps its last picture. The service notices it within seconds, `revive.sh` cuts the chip's power line and loads its firmware again; the panel is back after about 35 seconds. The Wi-Fi goes on.
- Linux gives up a silent Bluetooth connection after 0.42 seconds. The panel is silent for longer while it stores a file; `radio.sh` sets 3 seconds.

The protocol was worked out by [pixeljoy-ble](https://github.com/rgr4y/pixeljoy-ble), [openJoy](https://github.com/sdylewski/openJoy) and [now-playing](https://github.com/rarous/now-playing), all under the MIT licence. The driver here is written anew from their descriptions. The large letters are Lilita One (SIL Open Font License), the small ones the public-domain X11 font 5x7.
