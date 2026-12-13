# Wiring and control diagrams

Reference diagrams for the printed sheets inside Zanycade. Cabinet photographs
and textual tables are paired in the [illustrated gallery](../README.md).

### PCA9685 connections

![pca](pca9685-wiring.svg)

The handwritten sheet specifies the following intended connections. Actual wire
continuity and V+ supply routing are unverified.

| Pi physical pin | BCM / function | Wire color | Board terminal |
|---|---|---|---|
| 9 | Ground | Black | GND |
| 11 | GPIO17 | White | OE |
| 5 | GPIO3 / SCL1 | Green | SCL |
| 3 | GPIO2 / SDA1 | Yellow | SDA |
| 1 | 3.3 V | Red | VCC |
| Unclear | Supply not established | Unspecified | V+ |

OE is annotated **active low**: low enables the outputs; high invokes the configured
disabled-output behavior. VCC is the logic supply label; V+ is a separate board
terminal. Do not infer V+ voltage from the VCC connection. See the
[NXP PCA9685 data sheet](https://www.nxp.com/docs/en/data-sheet/PCA9685.pdf) for OE behavior.

### Raspberry Pi header

![gpio](pi-gpio-header.svg)

Physical pins are connector positions; GPIO numbers are BCM signal identifiers.
The complete standard header supplements labels hidden by cables in the photograph.
See the [Raspberry Pi GPIO reference](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio).

| Odd pin | Signal | Even pin | Signal |
|---|---|---|---|
| 1 | 3.3 V | 2 | 5 V |
| 3 | GPIO2 / SDA1 | 4 | 5 V |
| 5 | GPIO3 / SCL1 | 6 | GND |
| 7 | GPIO4 | 8 | GPIO14 / TXD |
| 9 | GND | 10 | GPIO15 / RXD |
| 11 | GPIO17 | 12 | GPIO18 / PCM_CLK |
| 13 | GPIO27 | 14 | GND |
| 15 | GPIO22 | 16 | GPIO23 |
| 17 | 3.3 V | 18 | GPIO24 |
| 19 | GPIO10 / MOSI | 20 | GND |
| 21 | GPIO9 / MISO | 22 | GPIO25 |
| 23 | GPIO11 / SCLK | 24 | GPIO8 / CE0 |
| 25 | GND | 26 | GPIO7 / CE1 |
| 27 | GPIO0 / ID_SD | 28 | GPIO1 / ID_SC |
| 29 | GPIO5 | 30 | GND |
| 31 | GPIO6 | 32 | GPIO12 / PWM0 |
| 33 | GPIO13 / PWM1 | 34 | GND |
| 35 | GPIO19 / PCM_FS | 36 | GPIO16 |
| 37 | GPIO26 | 38 | GPIO20 / PCM_DIN |
| 39 | GND | 40 | GPIO21 / PCM_DOUT |

### Shift-register reference

![shift](shift-register-pinout.svg)

The printed pin names match the standard 16-pin 74HC595-style layout. This identifies
the reference diagram, not an installed chip. The historical shift-register scripts
are separate from the current PCA9685 controller.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 1 | QB | 16 | VCC |
| 2 | QC | 15 | QA |
| 3 | QD | 14 | SER |
| 4 | QE | 13 | OE (active low) |
| 5 | QF | 12 | RCLK |
| 6 | QG | 11 | SRCLK |
| 7 | QH | 10 | SRCLR (active low) |
| 8 | GND | 9 | QH′ |

QA–QH are outputs 0–7. SER accepts serial data; SRCLK clocks the shift register;
RCLK transfers its contents to the output register. OE is active low. SRCLR is
an active-low shift-register clear, not a generic “retain information” function.
QH′ carries serial data to another register. These functions follow the
[TI SN74HC595 data sheet](https://www.ti.com/lit/ds/symlink/sn74hc595.pdf).

### Button layout and printed shortcuts

![buttons](button-layouts.svg)

| Source view | Arrangement |
|---|---|
| P1/P2 underside | RT above-left; staggered B/A/R and Y/X/L rows |
| P3 underside | Staggered B/A upper pair; Y/X lower pair |
| P4 underside | Diamond: B top, Y left, A right, X bottom |
| P1/P2 player-facing | Y/X/L above B/A/R; RT below-left |

The underside sheets and top-facing controls use opposite viewing directions.
The printed shortcut annotations include **Back**, **Choose**, **HK+Reset**,
**PgDn**, **HK+Save**, **PgUp** and **HK+Load**; cables obscure some associations.
The installed RetroArch configuration provides the unambiguous software mapping:

| Combination | Configured action | Raw button |
|---|---|---|
| Hotkey + B | Reset | 1 |
| Hotkey + X | Menu toggle | 2 |
| Hotkey + L | Load state | 6 |
| Hotkey + R | Save state | 7 |
| Hotkey + Start | Exit emulator | 9 |
| Hotkey + left/right | Decrease/increase state slot | Axis 0 −/+ |
| Hotkey modifier | Enable hotkeys | 4 |

These combinations describe RetroArch, not every custom game. The clearer P1 source places HK+Reset by A, which conflicts with the installed B mapping. The central utility buttons are labeled
Exit, Reset, Hotkey and Pause; their electrical mapping remains unverified.

### USB encoder connectors

![encoder](usb-encoder-reference.svg)

| Label / group | Text interpretation | Confidence |
|---|---|---|
| USB Cable | Host USB connection | Readable |
| Mixed K/L/R/SE/ST labels | Twelve button input positions; final two both labeled K12 in black-board source | Clear source image; duplicated label unresolved |
| 5 V × 3 | Two upper and one lower supply-labelled connections | Clear source image |
| Mode, Clear, Turbo, Auto | Black-board function connector group | Clear source image; CY-822B order differs |
| Up, Down, Right, Left | Individual direction connections | Readable group; verify physical pin order |
| 5-pin joystick | Multi-pin joystick connector | Readable |

The recreation normalizes the board with USB at the top. The mixed labels are connector
labels, not verified Linux button numbers. Internal pin order and board variant
must be checked before using the drawing as a wiring guide.

### Switch and LED connections

![terminals](button-terminals.svg)

| Printed label | Meaning |
|---|---|
| 5 V | Encoder connector supply label |
| Trigger | Button signal label |
| Common/ground | Encoder common reference |
| Switch/button | Button switch contacts |
| LED ground | Lamp negative/ground terminal |
| LED 5 V | Lamp positive supply terminal |

The photograph shows references for both blue and yellow button bodies. Both
separate the switch contacts from the lamp terminals. The drawing is functional:
it does not establish connector keying, contact order or actual installed wiring.

### Hub labels and USB topology

![hub](usb-hub-reference.svg)

| Logical hub port | Documented association | USB identity |
|---|---|---|
| 1 | P1 | DragonRise 0079:0006 |
| 2 | P2 | DragonRise 0079:0006 |
| 3 | Keyboard | Holtek 04d9:1203 |
| 4 | Unassigned | No device in inventory |
| 5 | P3 | DragonRise 0079:0006 |
| 6 | Trackball adapter | CHESEN 0a81:0205 |
| 7 | P4 | DragonRise 0079:0006 |

P3, P2, trackball and P4 are visible on the hub labels. The remaining associations
come from the installed input configuration and USB topology. This diagram is not
a socket-position map; confirm the cable before moving it.


See the [original electronics reference comparison](../../references/electronics/README.md) for board variants, source-label conflicts and the physical hub diagram.
