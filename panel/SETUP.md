# Setting up the LED panel from the beginning

For a Raspberry Pi 3B with RetroPie on Raspbian Buster (Python 3.7), user `pi` with `sudo` without a password. No packages are needed beyond what RetroPie brings (`bluez` for the radio).

1. **Panel on, phone app closed.** The panel accepts one connection.
2. **Files and service.** Copy the folder `panel/` to the cabinet and run it there as `pi`:

   ```
   scp -r panel pi@CABINET:/home/pi/panel-new
   ssh pi@CABINET 'cd panel-new && bash install.sh'
   ```

   This puts everything into `/home/pi/zanycade-panel`, starts the service `zanypanel` now and at every start and adds one line each to `runcommand-onstart.sh` and `runcommand-onend.sh`.
3. **Which panel:** `/home/pi/zanycade-panel/panel find`. It writes the Bluetooth address to `~/.local/share/zanycade/panel/address`. The first time the service sends its 20 animations to the panel; that takes about a minute.
4. **Browsing in the menu** needs the changed EmulationStation 2.9.6. The finished program for this cabinet is here; the source is the patch beside it:

   ```
   cd /home/pi/zanycade-panel/menu
   gunzip -k -c emulationstation-2.9.6-panel.gz > /tmp/emulationstation
   sha256sum /tmp/emulationstation     # f5d48087244be1445701d923aedf9c9ed6c23889de04897d3cbf0b1a0c237314
   bash swap.sh /tmp/emulationstation
   ```

   Then restart the menu (Start, Quit, Restart EmulationStation). `swap.sh --back` restores the original.
5. **Look:** `./panel how` must say `"panel": true`. `./panel say HELLO` shows a text.

Our own games tell the panel by themselves what goes on; they bring what they need with them.

## Settings

| What | Where |
|---|---|
| Address of the panel | `~/.local/share/zanycade/panel/address`, one line. Not in this repository |
| Best scores for the idle show, what lies in the panel's memory | `state.json` and `state.json.slots` beside it, written by the service |
| Brightness | The panel keeps its own, set with its remote or app. The service does not change it |
| Seconds until the idle show comes back while browsing | `BROWSE` in `zanypanel.py` |
| What the idle show consists of | `Desk.idle` in `zanypanel.py` |
| How often it looks for a panel that is off | `TRY` and `PAUSE` in `zanypanel.py` |
| Port for notes | 8421, or `PANEL_PORT` |
| Patience of the Bluetooth line | `radio.sh`, 3 seconds |

`installed/` holds the hooks and the service file as they are on the cabinet.

## When something is wrong

| | |
|---|---|
| The panel keeps an old picture | `./panel how`. If `panel` is false for more than a minute: `journalctl -u zanypanel`, `dmesg | grep -i bluetooth`. A hung chip is reset by the service itself; by hand: `sudo sh revive.sh` |
| `panel` is false, the radio is fine | Is the phone app connected? Is the panel on? |
| Animations are missing or old | They are sent again when the service starts |
| The menu does not react while a video plays | `pkill -x omxplayer.bin`. There must be no scripts in `~/.emulationstation/scripts/screensaver-*`, see [README](README.md) |
| Take it all out | `bash install.sh --remove`, `bash menu/swap.sh --back` |
