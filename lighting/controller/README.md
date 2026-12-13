# Maintained LED controller

Installed on 13 December 2026. The historical snapshot remains unchanged under `../snapshot-2026-12-13/`.

| Source | Cabinet destination |
|---|---|
| `setLedByGame.py` | `/home/pi/custom/setLedByGame.py` |
| `led-assignments.json` | `/home/pi/custom/led-assignments.json` |
| `runcommand-onstart.sh` | `/opt/retropie/configs/all/runcommand-onstart.sh` |
| `runcommand-onend.sh` | `/opt/retropie/configs/all/runcommand-onend.sh` |
| `autostart.sh` | `/opt/retropie/configs/all/autostart.sh` |

## Selection and operations

The existing exact-ROM → system → emulator priority is retained. Channel lists are validated before opening hardware. An explicitly empty assignment means all off. Unmatched games use all channels on until a reviewed mapping exists. The historical assignments are preserved exactly; their physical correctness is still unverified.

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

Ten hardware-free tests pass on OpenOakley and the Pi's Python 3.7. They cover endpoint states across all effects, exact/system/emulator/fallback priority, empty selections, invalid inputs, paths with spaces, import safety, lock exclusion, register mismatch, hardware failure and preservation of original assignments. Shell syntax checks pass for all three hooks.

Live controller checks verified the 1943 selection at channels 1/3/9/11 = 65535 with every other channel = 0, then restored the menu to all channels = 65535. These are register-level checks, not camera-confirmed lamp identification. Startup animations and game launch/end integration have not been exercised end to end since deployment.

```bash
python3 -m unittest discover -s lighting/controller/tests -v
python3 lighting/controller/coverage.py > lighting/controller/coverage.csv
```

## Camera-assisted game coverage

[coverage.csv](coverage.csv) lists the 2,913 inventory file entries: 3 exact-ROM matches, 313 system matches, and 2,597 without either match. Emulator-specific matches are not evaluated because the inventory does not record the active runcommand emulator. Counts include dependencies and alternate versions, not just distinct playable games. Every physical mapping remains marked unverified.

Once a camera is available:

1. Illuminate one channel at a time and record every affected lamp against `hardware/control-trace.json`. Multiple lamps may share a channel; software cannot split a shared circuit.
2. Distinguish LED channels from joystick input indices and emulator button bindings. Camera evidence identifies lamps; input tests identify actions.
3. Review each game's player count and required actions, prioritizing the owner's best-of and three/four-player sets. Match clones and emulator/core overrides explicitly.
4. Add reviewed ROM/system/emulator assignments to `led-assignments.json`; preview them before applying. Keep unsupported or unresolved titles on the all-on fallback.
5. Verify representative launches, return-to-menu behavior and failures on camera; retain per-game evidence and an unresolved list. Do not infer complete game coverage from inventory presence alone.

## Recovery

The deployment receipt and original four live files are preserved in the private investigation workspace and in a dated backup directory on the Pi. Restore the previous script and three hooks together to recover the original behavior; the historical snapshot provides their original hashes. The additional JSON config is unused by the old controller. Do not restore kernel rollback files for an LED-only rollback.
