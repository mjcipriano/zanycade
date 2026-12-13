# Cabinet photo gallery

Mike supplied **29 photos**, received **2026-12-13**. Capture dates are unknown.
Original numeric identifiers are retained; no photo 412 was supplied.

![Zanycade control panel](photos/2026-12-13/392-masked.png)

## Privacy and evidence

At Mike's request, surrounding room areas and incidental personal material are
covered with opaque gray masks. Some peripheral hardware/cable context is hidden
by conservative mask boundaries. Originals remain in the private investigation
workspace. Interior photos containing only cabinet hardware require no visual mask.

These are lossless PNG derivatives created with deterministic Python/Pillow masks,
**not AI-generated reconstructions**. All retained RGB pixels were compared with
the decoded original JPEGs and match exactly. Metadata was removed. Orientation
and dimensions are as supplied; several views are sideways or upside down.
The [manifest](photos/2026-12-13/manifest.json) records original/published SHA-256
hashes, mask polygons, pixel counts, dimensions and captions. The receipt date is
not a claim about when the photographs were taken.

## Photo index

Click a photo number to open the full-resolution masked copy. Underside views
reverse the apparent layout: use the player-facing views to establish player order.

| Photo | View / evidence |
|---|---|
| [391](photos/2026-12-13/391-masked.png) | Full cabinet front and wooden base. |
| [392](photos/2026-12-13/392-masked.png) | Full control panel: P3, P1, P2, P4 from left to right. |
| [393](photos/2026-12-13/393-masked.png) | P3 controls: black joystick ball and four gameplay buttons. |
| [394](photos/2026-12-13/394-masked.png) | P1 controls and central utility buttons. |
| [395](photos/2026-12-13/395-masked.png) | P2 controls and green-lit trackball. |
| [396](photos/2026-12-13/396-masked.png) | P4 controls: white joystick ball and four gameplay buttons. |
| [397](photos/2026-12-13/397-masked.png) | Monitor, speaker and rear shelf; peripheral context masked. |
| [398](photos/2026-12-13/398-masked.png) | Rear keyboard and monitor connections. |
| [399](photos/2026-12-13/399-masked.png) | Dell monitor rear, speakers, keyboard and auxiliary gamepad. |
| [400](photos/2026-12-13/400-masked.png) | External power adapters and cabinet rear; connecting cable routes masked. |
| [401](photos/2026-12-13/401-masked.png) | Wider underside view of joystick stations and wiring. |
| [402](photos/2026-12-13/402-masked.png) | USB encoder and printed connector reference. |
| [403](photos/2026-12-13/403-masked.png) | USB hub and printed gameplay/hotkey reference. |
| [404](photos/2026-12-13/404-masked.png) | Plugable hub with visible player and trackball labels. |
| [405](photos/2026-12-13/405-masked.png) | Central underside wiring and unidentified orange prototyping board. |
| [406](photos/2026-12-13/406-masked.png) | Trackball underside and printed switch/LED reference. |
| [407](photos/2026-12-13/407-masked.png) | Wider underside view of trackball, joysticks and encoder boards. |
| [408](photos/2026-12-13/408-masked.png) | Button-layout references and inter-station wiring. |
| [409](photos/2026-12-13/409-masked.png) | USB encoder connection and partly obscured printed reference. |
| [410](photos/2026-12-13/410-masked.png) | Outer four-button station with USB encoder and joystick. |
| [411](photos/2026-12-13/411-masked.png) | Adjacent joystick stations and button harnesses. |
| [413](photos/2026-12-13/413-masked.png) | GPIO and historical shift-register reference sheets. |
| [414](photos/2026-12-13/414-masked.png) | Trackball underside and button wiring. |
| [415](photos/2026-12-13/415-masked.png) | Pi fan case and GPIO harness. |
| [416](photos/2026-12-13/416-masked.png) | Pi case, GPIO harness and connections. |
| [417](photos/2026-12-13/417-masked.png) | Wider Pi case view. |
| [418](photos/2026-12-13/418-masked.png) | Installed PWM board with connected harnesses. |
| [419](photos/2026-12-13/419-masked.png) | Printed PCA9685 reference and handwritten wiring notes; not a second board. |
| [420](photos/2026-12-13/420-masked.png) | GPIO and shift-register reference sheets inside the cabinet. |

## Findings and limits

The panel confirms left-to-right **P3, P1, P2, P4**, a central trackball and four
utility controls labeled **Exit, Reset, Hotkey, Pause**. See the
[controller mapping](../docs/CONTROLLER_MAPPING.md),
[hardware inventory](../docs/HARDWARE.md) and
[lighting investigation](../docs/LED_CONTROLLER.md).

Observed illumination includes red, green, blue, white/cyan and amber/yellow.
That does not prove individual buttons support changing colors. Photos do not
establish PWM channels, electrical polarity, I²C address straps, calibrated
brightness or the function of the orange prototyping board. Printed board images
are references, not additional installed controllers. No lighting was operated
for this review, and no photo has a controlled channel/duty test record.

## Adding media

Keep originals privately. Publish only reviewed copies with location metadata and
unrelated personal context removed. Preserve hardware pixels with deterministic
masks rather than generative edits. Record provenance, orientation and limitations;
never overwrite originals. Future lighting calibration photos should identify the
commanded channel/duty and test/run ID. Use diagrams/ for wiring drawings and
screenshots/ for reviewed software captures.
