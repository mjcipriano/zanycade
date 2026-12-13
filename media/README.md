# Cabinet photographs

A visual reference to Zanycade’s controls, electronics and construction.

[The cabinet](#the-cabinet) · [The four player stations](#the-four-player-stations) · [Inside the control panel](#inside-the-control-panel) · [Trackball](#trackball) · [USB controllers and hub](#usb-controllers-and-hub) · [Raspberry Pi](#raspberry-pi) · [Lighting controller and wiring references](#lighting-controller-and-wiring-references) · [Display, audio and rear connections](#display-audio-and-rear-connections)

## The cabinet

### Four-player control panel

![Four-player control panel](photos/2026-12-13/392.png)

Facing the cabinet, the stations run **P3 · P1 · P2 · P4**. The outer stations have four gameplay buttons each; the two center stations have seven each. The illuminated trackball sits between P1 and P2, below the four central utility buttons.

### Front and wooden base

![Front and wooden base](photos/2026-12-13/391.png)

The wide control enclosure rests on a wooden cabinet base. Start controls sit on top of the panel, with Coin/Select controls on the front face. A Dell monitor and two speakers sit above the controls; the figurines are cabinet decorations.

## The four player stations

### P3 — left outer station

![P3 — left outer station](photos/2026-12-13/393.png)

P3 has a black joystick ball, four gameplay buttons and a white/cyan upper player button. Its Spider-Man and Venom artwork distinguishes this end of the panel.

### P1 — left center station

![P1 — left center station](photos/2026-12-13/394.png)

P1 has a red joystick ball and seven gameplay buttons: B, A, X, Y, L, R and RT. The surrounding Avatar artwork includes printed action labels. The central utility row is labeled **Exit, Reset, Hotkey, Pause**.

### P2 — right center station

![P2 — right center station](photos/2026-12-13/395.png)

P2 mirrors the seven-button center layout with a blue/cyan joystick ball. The green trackball and utility row are immediately to its left when facing the cabinet.

### P4 — right outer station

![P4 — right outer station](photos/2026-12-13/396.png)

P4 has a white joystick ball and four gameplay buttons, with a green upper player button. The Incredibles artwork and Spider-Man decoration identify the right-hand end. The colors shown are the visible lamp colors; per-button color-changing capability is unverified.

## Inside the control panel

### Hinged panel and cable routing

![Hinged panel and cable routing](photos/2026-12-13/401.png)

The raised control panel exposes the joystick mechanisms, button terminals, USB encoder boards and bundled wiring. The long hinge runs along the panel edge. Underside views reverse the apparent player-facing arrangement.

### Center and adjacent stations

![Center and adjacent stations](photos/2026-12-13/407.png)

This wider underside view places the central trackball housing beside the joystick mechanisms and encoder boards. Printed references are attached near the components they describe.

### Central wiring and prototyping board

![Central wiring and prototyping board](photos/2026-12-13/405.png)

The center wiring includes separate harnesses for controls and lighting. An orange prototyping board is mounted above the trackball area; its current function is unverified.

## Trackball

### Trackball housing and mounting

| Cabinet photograph | Reference diagram |
|---|---|
| <img src="photos/2026-12-13/406.png" alt="Trackball housing and mounting" width="460"> | <img src="diagrams/button-terminals.svg" alt="Button switch and lamp terminals" width="460"> |

The **SYWAN LED trackball, model 8541660729**, sits in a rectangular housing secured by four bolts. It uses a PS/2 connection, and its cable bundle exits the underside. The product listing specifies three buttons and Red & Green illumination; the installed button mapping and color control remain unverified.

#### Switch and LED connections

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


### Trackball connections

![Trackball connections](photos/2026-12-13/414.png)

This second angle shows the wiring around the housing and the green and purple PS/2 connectors below it. The cabinet detects a CHESEN PS/2-to-USB adapter on the hub connection associated with the trackball. See the [trackball reference](../docs/HARDWARE.md#trackball) for its USB identity and input path.

## USB controllers and hub

### Labeled USB hub

| Cabinet photograph | Reference diagram |
|---|---|
| <img src="photos/2026-12-13/404.png" alt="Labeled USB hub" width="460"> | <img src="diagrams/usb-hub-reference.svg" alt="USB hub logical topology" width="460"> |

The Plugable hub has player and trackball labels on its connections. Visible labels include P3, P2, trackball and P4. These labels help relate the physical cabling to the Linux USB topology.

#### Hub labels and USB topology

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


### Hub and control reference

![Hub and control reference](photos/2026-12-13/403.png)

The hub sits below a joystick station. The attached control diagram includes gameplay labels and hotkey combinations. The [recreated button layouts and shortcut table](#button-position-references) distinguish these annotations from the installed software mappings.

### USB encoder board

| Cabinet photograph | Reference diagram |
|---|---|
| <img src="photos/2026-12-13/402.png" alt="USB encoder board" width="460"> | <img src="diagrams/usb-encoder-reference.svg" alt="USB encoder connectors" width="460"> |

The encoder has rows of plug-in terminals and a USB connection. The printed board diagram above it is a connector reference, not another installed board.

#### USB encoder connectors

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


### Outer-station joystick and buttons

![Outer-station joystick and buttons](photos/2026-12-13/410.png)

An outer four-button station has a joystick mechanism, encoder board and ribbon-style button leads. The transparent joystick base exposes the mechanism beneath the ball-top shaft.

### Adjacent station harnesses

![Adjacent station harnesses](photos/2026-12-13/411.png)

This angle shows two neighboring stations and their different wiring bundles. Individual cable routes overlap, so a complete electrical mapping still requires tracing or controlled input tests.

### Button-position references

| Cabinet photograph | Reference diagram |
|---|---|
| <img src="photos/2026-12-13/408.png" alt="Button-position references" width="460"> | <img src="diagrams/button-layouts.svg" alt="Underside and top-facing button layouts" width="460"> |

Printed layouts beneath the panel label the button positions. The center-station diagram includes the additional L, R and RT controls.

#### Button layout and printed shortcuts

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


### Encoder USB connection

![Encoder USB connection](photos/2026-12-13/409.png)

A closer view shows the USB cable entering an encoder and the surrounding cable ties. Some connector-reference labels are obscured by the cable bundle.

## Raspberry Pi

### Computer mounting

![Computer mounting](photos/2026-12-13/417.png)

The Raspberry Pi is mounted inside the cabinet in a dark transparent case with a cooling fan. Peripheral cables leave the case along its edges; a colored harness reaches the GPIO header.

### Pi connections

![Pi connections](photos/2026-12-13/416.png)

This closer angle shows the GPIO harness and external connections. The live hardware inventory identifies the computer as a **Raspberry Pi 3 Model B Rev 1.2**.

### Case and GPIO harness

![Case and GPIO harness](photos/2026-12-13/415.png)

The top view shows the fan, status illumination and wiring passing through the case opening. The case obscures the individual GPIO contacts; the wiring reference below supplies the intended pin assignments.

## Lighting controller and wiring references

### Installed PWM controller

![Installed PWM controller](photos/2026-12-13/418.png)

The PWM board has connected output harnesses and a red indicator. The installed software configures one PCA9685 instance at address **0x40**, with **16 PWM outputs at 60 Hz**. Channel-to-button wiring remains unverified.

### PCA9685 wiring reference

| Cabinet photograph | Reference diagram |
|---|---|
| <img src="photos/2026-12-13/419.png" alt="PCA9685 wiring reference" width="460"> | <img src="diagrams/pca9685-wiring.svg" alt="Pi to PCA9685 connections" width="460"> |

This is a printed board illustration with handwritten wiring notes. The notes associate Pi physical pins 9/GND, 11/OE, 5/SCL, 3/SDA and 1/VCC with black, white, green, yellow and red wires. OE is annotated GPIO17, active low. These are intended connections, not continuity measurements.

#### PCA9685 connections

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


### GPIO and shift-register pinouts

| Cabinet photograph | Reference diagram |
|---|---|
| <img src="photos/2026-12-13/420.png" alt="GPIO and shift-register pinouts" width="460"> | <img src="diagrams/pi-gpio-header.svg" alt="40-pin GPIO header" width="460"><br><img src="diagrams/shift-register-pinout.svg" alt="Shift register pinout" width="460"> |

The cabinet contains printed Raspberry Pi GPIO and shift-register pinout references. The shift-register diagram relates to historical lighting experiments; it does not establish that a shift register is part of the active lighting circuit.

#### Raspberry Pi header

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

#### Shift-register reference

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


### Reference sheets and harness routing

![Reference sheets and harness routing](photos/2026-12-13/413.png)

This wider view shows how the reference sheets sit beneath the wiring. The [GPIO and shift-register diagrams above](#gpio-and-shift-register-pinouts) reproduce the reference sheets. The active lighting scripts, historical experiments and game-channel assignments are documented in the [LED controller reference](../docs/LED_CONTROLLER.md).

## Display, audio and rear connections

### Rear equipment layout

![Rear equipment layout](photos/2026-12-13/399.png)

The Dell monitor sits above a rear shelf with a keyboard and auxiliary gamepad. Speakers flank the control panel. Exact monitor and speaker model numbers are not established.

### Speaker and monitor placement

![Speaker and monitor placement](photos/2026-12-13/397.png)

The speakers and decorative objects occupy space near the panel corners and screen. An observation camera needs a clear view of all four control stations and the central utility row.

### Keyboard and rear cabling

![Keyboard and rear cabling](photos/2026-12-13/398.png)

The keyboard rests behind the display, beside the monitor stand and bundled cables. It provides a local maintenance input separate from the arcade controllers.

### External power

![External power](photos/2026-12-13/400.png)

External adapters connect through an outlet block behind the cabinet. Adapter ratings and the complete power-distribution circuit remain unverified.

## Reference pages

- [Controller mapping](../docs/CONTROLLER_MAPPING.md): player positions, input indices and game actions.
- [Hardware and runtime](../docs/HARDWARE.md): computer, display, USB, trackball and audio configuration.
- [LED controller](../docs/LED_CONTROLLER.md): PWM configuration, game assignments and wiring references.
- [Image index](photos/2026-12-13/manifest.json): filenames, dimensions, checksums and descriptions.

See the [original electronics reference comparison](../references/electronics/README.md) for board variants, source-label conflicts and the physical hub diagram.

## Design and construction sources

The [panel revision gallery](../design/control-panel/README.md) shows editable layouts and full-size PDF exports. The [artwork page](../design/artwork/README.md) includes the original PDF proof. Use the [construction guide](../docs/CABINET_BUILD.md) for scale, cutting notes and layer selection, and the [source inventory](../references/README.md) for original files and checksums.

## Wiring correlations

The [wiring trace](../docs/WIRING_TRACE.md) pairs top and underside views, identifies station harnesses and distinguishes visible connections from candidate LED assignments.

## Installed menu and theme artwork

See [RetroPie customizations](../docs/RETROPIE_CUSTOMIZATIONS.md) for the inline live EmulationStation screenshot captured on 2026-12-13 and the installed Zanybots background asset, with their settings and source paths.
