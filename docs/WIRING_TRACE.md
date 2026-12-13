# Wiring and control trace

The map combines cabinet photographs, supplied design references, installed input
configuration and lighting source. **No electrical continuity, physical input or
lamp-response test has been performed.** A candidate channel is not a verified connection.

![Player-facing controls](../media/diagrams/control-trace.svg)

[34-control inventory (CSV)](../hardware/control-trace.csv) · [Structured inventory (JSON)](../hardware/control-trace.json) · [Input/action mappings](CONTROLLER_MAPPING.md)

## Evidence levels

- **Observed:** visible connector, button color/label or device enumeration.
- **Correlated:** matching position, cluster geometry and color across views.
- **Candidate:** a source-code or hardware-layout explanation consistent with the evidence.
- **Unresolved:** an obscured endpoint, untested electrical connection or ambiguous label.

A cable disappearing into tape cannot be traced electrically by following a similar-colored
wire out of the bundle. LED channel numbers, encoder socket labels and Linux button indices
are separate numbering systems.

## Top-to-underside registration

The rear hinge is the anchor: Start and the four utility controls are near the monitor
on top and near the hinge in the opened underside views. Gameplay buttons toward the
front edge appear farther from that hinge. Photos 401/405 and 407 preserve station order
P3/P1/P2/P4 from left to right; use these anchors rather than rotating every photo by a
fixed angle. Perspective varies between shots.

| Station | Top reference | Underside reference | Identification |
|---|---|---|---|
| P3, left outer | [393](../media/photos/2026-12-13/393.png) | [401](../media/photos/2026-12-13/401.png), [404](../media/photos/2026-12-13/404.png) | Two white/cyan buttons plus blue B and red A; black joystick; white/red-marked ribbon harness and black encoder. |
| P1, left center | [394](../media/photos/2026-12-13/394.png) | [401](../media/photos/2026-12-13/401.png), [403](../media/photos/2026-12-13/403.png), [405](../media/photos/2026-12-13/405.png) | Seven-button group dominated by red, with blue B, green R and yellow RT; green encoder and individual leads. |
| P2, right center | [395](../media/photos/2026-12-13/395.png) | [407](../media/photos/2026-12-13/407.png), [408](../media/photos/2026-12-13/408.png), [411](../media/photos/2026-12-13/411.png) | Seven-button group dominated by blue, with red A, green R and yellow RT; green encoder and individual leads. |
| P4, right outer | [396](../media/photos/2026-12-13/396.png) | [407](../media/photos/2026-12-13/407.png), [410](../media/photos/2026-12-13/410.png) | Diamond group with green X/Y, blue B and red A; white/red-marked ribbon harness and black encoder. |

The P4 top view places X at the rear/top, Y at left, A at right and B at the front/bottom.
In photo 410's underside view, B is the upper blue button, A the right red button,
Y the left green button and X the lower green button. This agrees with the supplied
P4 reference when related through the hinge. P3 similarly has blue B/red A farther
from the hinge and white/cyan Y/X closer to it in photo 401.

## Photo pairs

| Top P3 | Underside P3/P1 |
|---|---|
| ![P3 top](../media/photos/2026-12-13/393.png) | ![P3 and P1 underside](../media/photos/2026-12-13/401.png) |

| Top P4 | Underside P4 |
|---|---|
| ![P4 top](../media/photos/2026-12-13/396.png) | ![P4 underside](../media/photos/2026-12-13/410.png) |

## Button identity and input map

These input numbers come from the installed configuration, joined to photographed labels;
no physical press has confirmed the join. Colors are photographed appearances.

| Label | Linux raw / LÖVE raw | P1 | P2 | P3 | P4 |
|---|---|---|---|---|---|
| A | 0 / 1 | red | red | red | red |
| B | 1 / 2 | blue | blue | blue | blue |
| X | 2 / 3 | red | blue | white/cyan | green |
| Y | 3 / 4 | red | blue | white/cyan | green |
| L | 6 / 7 | red | blue | absent | absent |
| R | 7 / 8 | green | green | absent | absent |
| RT | 5 / 6 | yellow | yellow | absent | absent |
| Start | 9 / 10 | red | blue | white/cyan | green |
| Front Coin/Select | 8 / 9 | red | yellow | white/cyan, provisional | green |

Photo [391](../media/photos/2026-12-13/391.png) locates the red P1 and yellow P2 front-face
buttons and the green fitting on the outer right. The hanging white/cyan fitting on the
outer left is a candidate P3 Select. Position and design notes support these identities;
the cable endpoints and raw events remain untested. Do not identify Select by the Start
color: P2 has a blue Start and yellow front button.

The four small utility bodies below the trackball near the hinge in
[406](../media/photos/2026-12-13/406.png) correlate left-to-right with Exit, Reset,
Hotkey and Pause. Their exact encoder sockets, possible shared contacts and any macro
wiring remain unresolved. A physical Exit button need not emit a dedicated exit event;
the installed RetroArch shortcut is Hotkey+Start. The printed reset label beside A
still conflicts with the configured Hotkey+B action.

## Visible cable paths and stopping points

| Segment | What can be traced | What remains hidden |
|---|---|---|
| P4 joystick to local black encoder | Photo 410 shows the flat joystick ribbon leaving the clear joystick mechanism and curving into the encoder's right-edge multi-pin connector. | Individual direction pin continuity and pin order. |
| P3 joystick/encoder group | Photos 401/402 show the local black encoder, joystick and white ribbon harness in the same outer station. | Full joystick cable path is partly obscured. |
| Outer-player button plugs | Photos 404/410 show small button PCBs with white plugs and red-marked flat cables heading toward their local encoders. | Individual encoder slot endpoints overlap behind other leads. |
| P1/P2 button harnesses | Photos 403/405/407/411 show individual insulated terminal leads, red/yellow/black wiring and green encoder boards. | Which terminal is lamp versus switch on every button, and each path through taped bundles. |
| PCA9685 signal header | Photo 418 shows a populated header and a multiwire harness; photo 419 records Pi pin/color assignments. | Exact contact continuity, address straps, lamp-channel endpoints and V+ routing. |
| USB encoder cables | Black USB cables leave local boards and route toward the labeled hub. Photo 410 shows the P4 encoder's USB plug. | Complete cable-to-socket paths across overlapping coils. |
| Trackball | Photos 406/414 show the black housing, a green PS/2 connection and a dangling purple connector; live USB sees the CHESEN converter. | End-to-end cable continuity and trackball switch/lighting supply wiring. |
| Orange prototyping board | Photos 405/407 show an assembled perfboard. | Function, active connections and component identities; it cannot be assigned as an Arduino or LED driver from these views. |

Outer stations' three-conductor-looking button plugs are consistent with the supplied
switch/lamp encoder references. The center stations have visibly different harnesses.
This makes separate outer-player lighting plausible, but **does not prove always-on
lighting or exclusion from PCA9685 control**. The actual split or shared grounds may be
inside taped sections. The orange board's role remains open.

## Candidate PCA9685 channel map

The strongest new evidence is the actual `waveArray` in both installed
[game controller](../lighting/snapshot-2026-12-13/rootfs/home/pi/custom/setLedByGame.py)
and [startup animation](../lighting/snapshot-2026-12-13/rootfs/home/pi/custom/test/adafruit/ledSetGame.py):

```text
6 → [3,1] → [2,0] → [4,5] → 14 → [11,9] → [10,8] → [12,13]
```

This matches a sweep across **two seven-button center clusters**: RT, left column,
middle column, right column, then the next player's RT and three columns. The second
bank repeats the first at +8. The six-button `sega32x` assignment selects 0–5 and 8–13;
four-button assignments select 0–3 and 8–11. Together these support the following
working model, but do not uniquely prove it:

| Physical control candidate | P1 bank candidate | P2 bank candidate | Support / ambiguity |
|---|---|---|---|
| A | 0 | 8 | Conventional A/B assignment and middle-column wave pair; untested. |
| B | 1 | 9 | Conventional A/B assignment and left-column wave pair; untested. |
| X | 2 | 10 | Partner of A in middle-column wave pair; untested. |
| Y | 3 | 11 | Partner of B in left-column wave pair; untested. |
| L and R | {4,5} | {12,13} | Right-column pair; neither game assignments nor the wave distinguish top from bottom. |
| RT | 6 | 14 | Isolated first element before the three columns. |
| Unknown | 7 | 15 | Not in the wave or selective game sets; included by all-channel operations. |

The A/B choices also assume the author's lighting labels follow the conventional
button meanings; the script itself does not name them. Pair orientation and player-bank
assignment remain hypotheses. Channels 7/15 might be spare or serve other lamps;
there is no evidence sufficient to label them Start or Coin. Any output might feed
more than one lamp. P3/P4 grouping with these channels remains unproved.

**Do not use this table as a verified control API.** The machine-readable inventory
keeps `confirmed_led_channel` null and stores candidates separately. In particular,
Linux RT is button 5 while its LED candidate is 6/14; Linux L is button 6 while its
LED candidate is in 4/5 or 12/13. Copying joystick indices into lighting calls would
be unjustified even if the candidate map is confirmed.

## Pi control wiring reference

Photo 419 documents black ground to physical pin 9, white OE to physical pin 11
(BCM17), green SCL to physical pin 5 (BCM3), yellow SDA to physical pin 3 (BCM2),
and red VCC to physical pin 1 (3.3 V). Photo 418 is consistent with a populated
PCA9685 signal-header harness. The wire notes do not prove continuity or V+ voltage.
The inspected Python controller uses I²C but contains no GPIO17/OE manipulation.
Do not assume the OE wire is actively toggled by that script.

## Current USB corroboration

Read-only enumeration on 2026-12-13 again shows four DragonRise 0079:0006 interfaces
at hub branches `.1`, `.2`, `.5`, `.7`; Holtek keyboard at `.3`; CHESEN converter at `.6`.
These correspond to js0/event0, js1/event1, js2/event5 and js3/event10 for the four
joysticks. CHESEN's mouse is event7. The external hub identifies as Terminus
1a40:0201, while the photographed enclosure is Plugable-branded.

No `/dev/ttyACM*` or `/dev/ttyUSB*` node was present and no USB device was identified
as an Arduino in this enumeration. That supports the direct-Pi lighting architecture;
it cannot exclude a separately powered or non-USB microcontroller hidden elsewhere.
Use stable by-path links in [CONTROLLER_MAPPING.md](CONTROLLER_MAPPING.md), not event
numbers as permanent identifiers. Player-to-interface associations still need a physical press.

## Remaining trace targets

| Priority | Evidence needed | Resolves |
|---|---|---|
| 1 | A clear continuous view from numbered PCA9685 output plugs through each taped junction to lamp terminals | Actual channel-to-button wiring, shared loads and outer-player participation |
| 2 | Both ends of each center-station lead, including separate switch and lamp terminals | Input versus illumination circuits and any shared ground |
| 3 | Encoder connector labels with every ribbon endpoint visible | Exact P3/P4 and center-player socket assignments |
| 4 | Front button and utility-row terminal paths | Select identities and utility input wiring |
| 5 | Trackball supply/PS2 adapter path and perfboard close-ups | Trackball lamp source and unknown circuit role |

After passive tracing, a separately authorized channel-by-channel lamp test and one
physical press per control can confirm the candidate joins. Existing still photographs
cannot recover conductors inside opaque tape or establish electrical continuity.
