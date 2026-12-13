# Installed lighting controller

The maintained [controller and operating reference](../lighting/controller/README.md) were installed on 13 December 2026. The earlier installed script and startup demonstration remain unchanged in the [historical snapshot](../lighting/README.md).

## Current behavior

- Exact ROM path → system → emulator lookup, with unchanged historical channel assignments stored in `led-assignments.json`.
- Unmatched games leave all channels on. An explicitly empty assignment means all off.
- Exact 0/65535 fade endpoints; unselected channels are cleared before the final selection.
- Quoted hook arguments preserve ROM paths containing spaces.
- Startup and game hooks share one locked writer and run synchronously. Routine selection skips full-panel animations.
- Hardware-free import and `--dry-run`, validated channel lists, finite effects, bounded lock wait, rotated logs, and checked PWM register readback.

The former fades stopped at 1023/64512 instead of 0/65535, and background writers could overlap. Those defects are fixed in the maintained controller, not retroactively edited in the archival files. Versioned Dots Adventure paths still need explicit reviewed assignments; filename guesses have not been substituted for physical calibration.

## Hardware evidence and limits

One PCA9685 at configured address `0x40`, 60 Hz, exposes 16 independently addressable PWM channels. Successful live writes and register readback establish communication at that address. They do not identify which buttons are attached, prove visible brightness, or establish whether outputs control individual lamps or shared groups.

The controller has no RGB color model. The panel has more controls than independent channels; physical channel-to-button mappings remain unverified. No Arduino is used by the installed controller.

The live checks verified a known configured selection (1943: 1/3/9/11) at exact full duty with all other channels zero, then restored menu lights to all full duty. Physical appearance and launch/end integration still need confirmation. Ten hardware-free tests passed locally and on Python 3.7 on the Pi.

## Camera-assisted mapping

The [coverage report](../lighting/controller/coverage.csv) and [calibration workflow](../lighting/controller/README.md#camera-assisted-game-coverage) prepare the inventory for later mapping. There is no persistent lighting daemon or game-event network API. The single-writer CLI supports preview, selection, all-off and finite effects. It must not run concurrently with archived manual hardware scripts.

Do not instantiate PCA9685 just to inspect it: construction writes a reset. Register verification is performed within the same lock and initialized writer as the authorized lighting operation. Camera calibration will associate each channel with physical lamps before game-specific mappings are expanded.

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
