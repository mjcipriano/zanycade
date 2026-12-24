# Maintained LED controller

Installed on 13 December 2026. The historical snapshot remains unchanged under `../snapshot-2026-12-13/`.

| Source | Cabinet destination |
|---|---|
| `setLedByGame.py` | `/home/pi/custom/setLedByGame.py` |
| `led-assignments.json` | `/home/pi/custom/led-assignments.json` |
| `game-lamps.json` | `/home/pi/custom/game-lamps.json` |
| `lamp-channels.json` | `/home/pi/custom/lamp-channels.json` |
| `runcommand-onstart.sh` | `/opt/retropie/configs/all/runcommand-onstart.sh` |
| `runcommand-onend.sh` | `/opt/retropie/configs/all/runcommand-onend.sh` |
| `autostart.sh` | `/opt/retropie/configs/all/autostart.sh` |

## Selection and operations

**Per-game lamps come first.** `game-lamps.json` and `lamp-channels.json` choose the exact buttons a game uses; see [LAMPS.md](LAMPS.md). The rules below apply to games without an entry there.

The existing exact-ROM → system → emulator priority is retained. Channel lists are validated before opening hardware. An explicitly empty assignment means all off. Unmatched games use all channels on until a reviewed mapping exists. The historical assignments are preserved exactly; they are now used only for games without a lamp entry.

`--dry-run` reports the selected key, channels and effect as JSON without importing hardware modules, opening I²C, taking a lock or writing logs. Importing this maintained module is also hardware-free; the historical scripts are not safe to import.

```bash
# Preview only; this does not operate lamps.
python3 setLedByGame.py arcade lr-mame2003 '/home/pi/RetroPie/roms/arcade/1943.zip' --dry-run

# These commands operate the lamps when run on the cabinet:
python3 setLedByGame.py emulationstation
python3 setLedByGame.py emulationstation --effect breathe
python3 setLedByGame.py emulationstation --effect wave
python3 setLedByGame.py emulationstation --effect startup
python3 setLedByGame.py --channels 3
python3 setLedByGame.py --channels
```

The last two commands select channel 3 alone and all off, respectively. Effects are finite and finish at the selected static pattern. Legacy third-argument `startup` is supported. Normal game selection uses only a short fade, without a full-panel animation.

## Writer control and errors

The controller uses one persistent lock file, `.led-controller.lock`, in its directory. Locking precedes hardware construction and covers animations, writes and readback. Contention waits up to five seconds, then exits nonzero without opening hardware. Do not delete a lock file to clear contention. Startup and runcommand hooks invoke the same controller synchronously; the former independent startup demo is no longer invoked automatically. Legacy manual test programs do not honor this lock and must not run concurrently.

The driver address remains `0x40`, frequency 60 Hz. Fade endpoints explicitly include 0 and 65535. Every operation clears unselected outputs, sets selected outputs fully on, and verifies PWM register readback. I²C closes while outputs remain latched; `PCA9685.deinit()` is deliberately not called because the installed driver resets the chip there.

Errors return nonzero and are reported to stderr. Runtime requests, verified duty arrays and failures go to `led-controller.log`, with 1 MiB rotation and two backups. A hardware error can leave a partial physical state; the controller does not claim rollback or successful illumination. Hook failures are reported without preventing the remaining launch/end commands. Music and joystick-selection commands are preserved.

## Validation

Thirteen hardware-free tests pass on OpenOakley and the Pi's Python 3.7. They cover endpoint states across all effects, exact/system/emulator/fallback priority, empty selections, invalid inputs, paths with spaces, import safety, lock exclusion, register mismatch, hardware failure and preservation of original assignments. Shell syntax checks pass for all three hooks.

Live controller checks verified the 1943 selection at channels 1/3/9/11 = 65535 with every other channel = 0, then restored the menu to all channels = 65535. These are register-level checks, not camera-confirmed lamp identification. Startup animations and game launch/end integration have not been exercised end to end since deployment.

```bash
python3 -m unittest discover -s lighting/controller/tests -v
python3 lighting/controller/coverage.py > lighting/controller/coverage.csv
```

## Coverage

The channel map was confirmed by lighting each channel alone on camera on 23 December 2026: see the [channel map](../../docs/WIRING_TRACE.md#pca9685-channel-map). `coverage.csv` is the 13 December report from before per-game lamps existed.
