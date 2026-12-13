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

![Trackball housing and mounting](photos/2026-12-13/406.png)

The **SYWAN LED trackball, model 8541660729**, sits in a rectangular housing secured by four bolts. It uses a PS/2 connection, and its cable bundle exits the underside. The product listing specifies three buttons and Red & Green illumination; the installed button mapping and color control remain unverified.

### Trackball connections

![Trackball connections](photos/2026-12-13/414.png)

This second angle shows the wiring around the housing and the green and purple PS/2 connectors below it. The cabinet detects a CHESEN PS/2-to-USB adapter on the hub connection associated with the trackball. See the [trackball reference](../docs/HARDWARE.md#trackball) for its USB identity and input path.

## USB controllers and hub

### Labeled USB hub

![Labeled USB hub](photos/2026-12-13/404.png)

The Plugable hub has player and trackball labels on its connections. Visible labels include P3, P2, trackball and P4. These labels help relate the physical cabling to the Linux USB topology.

### Hub and control reference

![Hub and control reference](photos/2026-12-13/403.png)

The hub sits below a joystick station. The attached control diagram includes gameplay labels and hotkey combinations. Exact input indices are listed in the [controller mapping](../docs/CONTROLLER_MAPPING.md).

### USB encoder board

![USB encoder board](photos/2026-12-13/402.png)

The encoder has rows of plug-in terminals and a USB connection. The printed board diagram above it is a connector reference, not another installed board.

### Outer-station joystick and buttons

![Outer-station joystick and buttons](photos/2026-12-13/410.png)

An outer four-button station has a joystick mechanism, encoder board and ribbon-style button leads. The transparent joystick base exposes the mechanism beneath the ball-top shaft.

### Adjacent station harnesses

![Adjacent station harnesses](photos/2026-12-13/411.png)

This angle shows two neighboring stations and their different wiring bundles. Individual cable routes overlap, so a complete electrical mapping still requires tracing or controlled input tests.

### Button-position references

![Button-position references](photos/2026-12-13/408.png)

Printed layouts beneath the panel label the button positions. The center-station diagram includes the additional L, R and RT controls.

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

![PCA9685 wiring reference](photos/2026-12-13/419.png)

This is a printed board illustration with handwritten wiring notes. The notes associate Pi physical pins 9/GND, 11/OE, 5/SCL, 3/SDA and 1/VCC with black, white, green, yellow and red wires. OE is annotated GPIO17, active low. These are intended connections, not continuity measurements.

### GPIO and shift-register pinouts

![GPIO and shift-register pinouts](photos/2026-12-13/420.png)

The cabinet contains printed Raspberry Pi GPIO and shift-register pinout references. The shift-register diagram relates to historical lighting experiments; it does not establish that a shift register is part of the active lighting circuit.

### Reference sheets and harness routing

![Reference sheets and harness routing](photos/2026-12-13/413.png)

This wider view shows how the reference sheets sit beneath the wiring. The active lighting scripts, historical experiments and game-channel assignments are documented in the [LED controller reference](../docs/LED_CONTROLLER.md).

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
