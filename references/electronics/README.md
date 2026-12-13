# Electronics and control source references

[Source inventory](../README.md) · [Installed controls](../../docs/CONTROLLER_MAPPING.md) · [Installed lighting](../../docs/LED_CONTROLLER.md)

## USB encoder variants

The references show at least two different connector arrangements. A matching USB ID
alone does not identify the exact board revision or its connector order.

| Black-board source (`71LFCa7R6uL...jpg`) | Recreated connector reference |
|---|---|
| USB socket at top; two upper 5 V connectors and one lower 5 V connector; twelve two-pin button slots. Original image is visible in the supplied chat, not archived as a local file. | ![Black USB encoder labels](../../media/diagrams/usb-encoder-reference.svg) |

The left row reads **K1, K2, K3, K4, L1, R1, L2, R2, SE, ST, K12, K12**.
Both final slots are labeled K12 in the source image; this is an unresolved annotation
error, not evidence of two identical inputs. The right row reads 5 V, 5 V, Mode,
Clear, Turbo, Auto, Up, Down, Right, Left, 5 V. A five-pin joystick connector sits below.
The previous generic K1–K12 transcription is not the connector labeling.

### CY-822B schematic

![CY-822B connector schematic](cy822b-connector-schematic.jpg)

Embedded in the v7 panel source, this reference shows a USB cable header, Mode,
Turbo, Clear and Auto connectors, direction connectors AU/AD/AR/AL, external LED
power and a five-pin joystick connection. The button row is printed as
**K1, K2, K3, K4, L2, R2, L2, R1, SE, ST, K11, K12**: L2 is duplicated.
The annotated board below uses **L1** for the seventh position. Keep this conflict
visible rather than silently treating the schematic as authoritative pin labeling.

### Annotated green board

![Annotated CY-822B board](cy822b-annotated-board.jpg)

The supplied filename identifies this as CY-822B. The image's mapping is a source
annotation, not a newly tested cabinet InputMap. `L` and `R` below are literal source labels.

| Connector label | Annotated gamepad label |
|---|---|
| K1 | L2 |
| K2 | L |
| K3 | R3 |
| K4 | L3 |
| L2 | X |
| R2 | Y |
| L1 | A |
| R1 | B |
| SE | Select |
| ST | Start |
| K11 | R |
| K12 | R2 |

Right-side labels are USB, Mode, Turbo, CLR/Clear, Auto, AU/Up, AD/Down, AR/Right,
AL/Left and +5 V output. The five-pin header is labeled AU, AD, AR, AL, VDD in the
image's marked direction. The source calls Mode “useless”; that is an annotation,
not a general hardware limitation. This variant's Mode/Turbo/Clear order differs
from the black-board reference's Mode/Clear/Turbo order.

No table here connects these board labels to physical player wiring or lighting channels.
Use [CONTROLLER_MAPPING.md](../../docs/CONTROLLER_MAPPING.md) for the installed software indices.

## Button switch and lamp terminals

![Switch and LED functions](../../media/diagrams/button-terminals.svg)

`buttons-image.png` labels the top pair as Switch/button, and the lamp terminals as
LED Ground and LED 5 V on both blue and yellow button bodies. `image.png` labels a
blue encoder's three-pin socket 5 V, Trigger and Common/ground in the displayed view.
These labels distinguish switch sensing from lamp supply; they do not establish every
installed cable's polarity or connector keying.

The vendor `Configure_wire_for_always_on_LED_button.jpg` shows removing black and
yellow contacts and exchanging their connector positions to change a harness from
press-to-light to always-on. This describes that illustrated harness only. It is not
an instruction to rearrange Zanycade's PCA9685-controlled wiring; the connector variant,
load circuit and current cable continuity are unverified.

## Physical hub labels

![Physical hub labels](../../media/diagrams/usb-hub-physical-layout.svg)

Transcription of `HUB.png`: top keyboard/mouse; left P3, P1, power and connection to Pi;
right P2, trackball and P4. This is a physical label diagram, not the numbered Linux
USB port tree. The separate [logical topology diagram](../../media/diagrams/usb-hub-reference.svg)
records inspected device paths and documented player associations. Old panel drawings
also contain rotated hub depictions; do not equate their screen positions with port numbers.

## Player reference sheets

![Four distinct player layouts](../../media/diagrams/button-layouts.svg)

| Sheet | Arrangement in the supplied underside reference |
|---|---|
| P1 | RT above-left; staggered B/A/R and Y/X/L rows; shortcut text |
| P2 | Same seven-button geometry without shortcut text |
| P3 | Staggered B/A upper pair and Y/X lower pair |
| P4 | Diamond: B top, Y left, A right, X bottom |

P1 text places Back by B, Choose and HK+Reset by A, PgDn/HK+Save by R,
HK+Menu by X and PgUp/HK+Load by L. The **HK+Reset annotation conflicts with the
installed RetroArch configuration**, where reset is raw button 1, mapped as B.
The final-named artwork also places HK+Reset by A. Preserve the distinction between
printed intent and configured behavior; do not silently change the cabinet mapping.
These are underside reference views. P4 should not be flattened into the same two-row
geometry as P3, and neither diagram supplies hole dimensions.

## RPi I/O extension board

The source image `61rUjRCZUdL._AC_SL1001_.jpg` shows a red RPi I/O extension board
with Q0–Q31 outputs, four 16-pin ICs, RPI IN and EXT headers. It is a reference product
image, not a photograph proving this board is installed. Its 32-output arrangement
fits the historical shift-register research; the current installed software instead
configures one 16-channel PCA9685. See [historical prototypes](../../lighting/prototypes/README.md).
