# Installed lighting controller

Verified from `/home/pi/custom/setLedByGame.py` (4,784 bytes, May 3 2021), launch/end hooks, startup script and installed `adafruit_pca9685.py` version 3.3.6. The live game controller was absent from the original public repository and is now preserved in the [published lighting archive](../lighting/README.md). The separate `custom/test/adafruit/ledSetGame.py` is actually invoked at startup; it is not the launch hook controller. The published snapshot and independent local backups preserve both.

## Hardware evidence and limits

The game controller creates `busio.I2C(SCL, SDA)` and one `PCA9685(i2c_bus)` with no address override. The installed library's default is **0x40**. The software exposes **16 independently addressable PWM outputs**, all at **60 Hz**, with a 0–65535 API mapped onto 12-bit hardware PWM. This proves configured behavior, not the physical number of connected boards, active address response, or wiring. The physical I²C address and lamp response remain unverified.

The script has no RGB color model. Fixed-color lamps or shared/grouped outputs are possible. Do not equate 16 channels with 16 physical buttons: the documented panel has 22 gameplay buttons plus 8 Start/Select buttons. Number of lamps per channel, power driver circuitry, LED color capability, and all physical channel assignments remain unknown.

## Selection and execution

Runcommand on-start executes `setLedByGame.py $1 $2 $3 &`; on-end executes it with `emulationstation` in all three positions. Lookup priority is exact ROM path, system, then emulator. Unquoted on-start arguments can split ROM paths containing spaces. Every invocation initializes hardware, runs clear/breathe/wave/breathe sequences, then selects channels. Background execution has no lock; simultaneous invocations can reset/race one another.

| Key | Selected channels |
|---|---|
| arcade 1943.zip, simpsons.zip | 1,3,9,11 |
| arcade 1941.zip; godot-engine/DotsAdventure.zip | 0,1,8,9 |
| atari2600 | 1,9 |
| atari7800, nes, mastersystem, pcengine | 0,1,8,9 |
| smw, megadrive | 0,1,3,8,9,11 |
| neogeo | 0,1,2,3,8,9,10,11 |
| sega32x | 0,1,2,3,4,5,8,9,10,11,12,13 |
| lr-superflappybirds, superflappybirds, jumpnbump | 0,8 |
| emulationstation | all 0–15 |

ROM keys are absolute under the usual RetroPie ROM directories. All current versioned Dots Adventure packages miss the unversioned key. No generic `godot-engine` or `love` key exists; modern custom games therefore reach the unmatched fallback unless some other writer intervenes.

## Fade endpoint defect

`range(0,65535,1024)` ends at 64512, and `range(65535,0,-1024)` ends at 1023. A normal matched invocation ends with selected outputs at API duty 64512 and others at 1023. An unmatched invocation ends with all outputs at 1023. Driver quantization maps these to 4032/4096 (~98.4%) and 64/4096 (~1.6%). A readback through this driver would report 1024 for the latter. These are predicted final values, not measured brightness. The special `inputRom == "startup"` sequence ends with all channels high at the same fade endpoint. Physical visibility of residual duty is unverified.

## Readback and future API

There is no persistent lighting service, network API, state file or game-time event interface in the inspected code. Its helper functions support per-channel duty, breathing and wave effects, but importing the script executes top-level hardware work. Games could be integrated with a future single-writer controller; no existing custom-game integration was found.

**Never instantiate PCA9685 merely to read state:** its constructor calls `reset()`, which writes MODE1. A future non-initializing register reader can read PWM register state, but that still cannot prove a lamp is physically illuminated. Coordinate it with a single writer and camera evidence. Do not run an I²C scan as a supposedly passive inventory operation.

Next calibration needs approval to operate lights: photograph boards/wiring, illuminate one channel at a time at controlled duty, record all affected buttons, then characterize brightness and timing. Until then the channel-to-player/button table must stay unknown. Implement exact zero/full endpoints, locking and explicit game identifiers only in a later authorized change.

## Published source and history

See the [lighting archive](../lighting/README.md) for exact installed scripts, all game/channel assignments, hooks, startup animation, historical shift-register experiments, installed driver, boot configuration, lighting log and per-file hashes.

## Physical board and wiring reference

Photo 418 shows an installed PWM board consistent with the PCA9685 setup, with
connected harnesses and a red indicator. Photo 419 is a **printed** PCA9685 reference,
not a second board. Its handwritten notes associate Pi physical pins 9/GND,
11/OE, 5/SCL, 3/SDA and 1/VCC with black, white, green, yellow and red wires,
respectively; OE is annotated GPIO17, active low. These are wiring notes, not
continuity measurements. The photos do not prove actual pin contacts, address
straps or whether the current software drives OE.

An orange prototyping board appears in photos 405/407; its role is unverified.
Do not identify it as an active shift-register controller solely from the historical
code or nearby printed reference. Photos show illuminated buttons of several
colors, but do not establish per-button color changes, channel grouping or PWM
response.

See [Cabinet photographs](../media/README.md).

## Illustrated references

See the [wiring and control diagrams](../media/diagrams/README.md) for readable pinouts, connector labels and button layouts alongside the [cabinet photographs](../media/README.md).

## Additional historical prototypes

The [Arduino and Python prototype archive](../lighting/prototypes/README.md) contains two owner-supplied sketches and an incomplete shift-register snippet. Arduino board/core and the v2 Throttle library are unspecified. These are historical experiments, not the installed PCA9685 program. The [source electronics references](../references/electronics/README.md) include a 32-output RPi expansion-board product image; that image does not establish its presence in the cabinet.

## Wiring trace

The [photo/source wiring trace](WIRING_TRACE.md) matches player stations, photographed button colors and visible harness segments. It includes a 34-control inventory and a provisional PCA9685 map derived from animation geometry. Candidate channels are kept separate from electrically verified assignments; no output has been operated for this trace.
