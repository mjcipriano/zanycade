# Controller mapping

Physical player order is **P3, P1, P2, P4**, from left to right facing the cabinet. Input labels agree across the installed configuration and game sources. Electrical device associations and lamp wiring require press-by-press and channel-by-channel calibration.

| Documented player | Position | Godot device / LÖVE list index | Live Linux device | USB hub port | Physical link confidence |
|---|---|---|---|---|---|
| P3 | left outer | 2 / 3 | js2, event5 | 5 | inferred from documented enumeration |
| P1 | left center | 0 / 1 | js0, event0 | 1 | inferred from documented enumeration |
| P2 | right center | 1 / 2 | js1, event1 | 2 | inferred from documented enumeration |
| P4 | right outer | 3 / 4 | js3, event10 | 7 | inferred from documented enumeration |

All four report USB 0079:0006 and SDL GUID `03000000790000000600000010010000`. They have identical names and no unique serial in the inspected input records. `/dev/input/by-id` resolves the shared joystick name to only one controller (js3 in the documented baseline). Use **by-path**/USB topology for identification and verify SDL ordering at launch; do not assume it survives cable changes or virtual-device creation.

| Physical label | Players documented | Linux/ES/RetroArch zero-based button | LÖVE raw one-based button | Cobalt Sweep action | Pocket Heist action | Wardens action | LED output |
|---|---|---|---|---|---|---|---|
| A | all | 0 | 1 | dig, rescue | use, crack, help a friend | build, upgrade | P1 0, P2 8 |
| B | all | 1 | 2 | flag a mine | punch, throw | attack (hold) | P1 1, P2 9 |
| X | all | 2 | 3 | the diver's special | the role's skill | the warden's power | P1 2, P2 10 |
| Y | all | 3 | 4 | hint | tool (smoke bombs first) | switch tower at a socket, dash elsewhere | P1 3, P2 11 |
| Hotkey / L2 | physical location unverified | 4 | 5 | with P1 Start quits | with P1 Start quits | with P1 Start quits | unknown |
| RT / R2 | P1/P2 | 5 | 6 | not used | not used | attack (P1, P2) | P1 6, P2 14 |
| L | P1/P2 | 6 | 7 | not used | not used | same as Y | P1 4, P2 12 |
| R | P1/P2 | 7 | 8 | not used | not used | same as Y | P1 5, P2 13 |
| Coin / Select | all | 8 | 9 | with P1 Start quits | with P1 Start quits | hold beside a tower to sell; with P1 Start quits | always on |
| Start | all | 9 | 10 | join, pause | join, pause | join, pause | always on |
| Stick X/Y | all | axes 0/1 | axes 1/2 | swim, menus | walk, menus | run, menus | n/a |

ES confirms A/B/X/Y, Select, Start and pageup/pagedown=6/7. RetroArch adds Hotkey=4, R2=5, L=6, R=7 and exit=Start with Hotkey. LÖVE input code agrees. Godot indices are engine-specific: consult each project's InputMap or raw event handling instead of mechanically applying the LÖVE offset. Historical games do not necessarily use the same action labels.

Documented panel rows for P1/P2: top Y/X/L; bottom B/A/R; RT below-left. P3 uses a staggered four-button cluster; P4 uses a diamond cluster. The supplied underside P4 sheet labels B at top, Y at left, A at right and X at bottom; do not apply that viewing orientation directly to the top-facing panel. Start is above each joystick; Select is on the front face. This totals 22 gameplay + 8 system buttons, plus four central utility buttons. The central utility labels, left to right facing the cabinet, are: **Exit (red), Reset (yellow), Hotkey (green), Pause (blue)**. The panel therefore has 34 buttons in total. Their labels do not establish electrical input indices; the green Hotkey must still be correlated with raw button 4.

The CHESEN `0a81:0205` PS/2-to-USB converter mouse interface at event7/mouse0 is the likely connection for the SYWAN 8541660729 PS/2 trackball. The product listing specifies three buttons; installed button mapping remains unverified. Use its stable by-path identifier from the [trackball reference](HARDWARE.md#trackball), since event numbers change with enumeration. ZanySing uses mouse position and synthesizes clicks from mapped controls. Confirm orientation, buttons and acceleration physically before writing pointer automation tests.

## Physical controls

The four player stations have black (P3), red (P1), blue/cyan (P2) and white (P4)
joystick balls. The upper player buttons appear white/cyan, red, blue and green
respectively. Colors describe this photographed state, not programmable RGB capability.
The center trackball is visibly green-lit.

Photo 404 shows a Plugable hub with P3, P2, trackball and P4 labels; obscured labels
and untraced cables prevent assigning every physical socket from this photograph.
The underside shows USB encoder boards and joystick harnesses. Printed board
pictures must not be counted as additional hardware.

See [Cabinet photographs](../media/README.md).

## Illustrated references

See the [wiring and control diagrams](../media/diagrams/README.md) for readable pinouts, connector labels and button layouts alongside the [cabinet photographs](../media/README.md).

## Source-layout comparison

The [electronics source reference](../references/electronics/README.md) includes separate P1–P4 diagrams, physical hub labels and encoder variants. P1 source/artwork labels put HK+Reset beside A, while the installed RetroArch profile maps reset to B (raw button 1). Printed artwork records intended controls; the installed configuration records current software behavior.

## Wiring trace

The [wiring trace](WIRING_TRACE.md) matches player stations, photographed button colors and visible harness segments. It includes a 34-control inventory and the confirmed lamp channels.

## More than four players

The Battle at Zany Gate and Zany Party take six. Players 5 and 6 use a USB or Bluetooth game pad, or a phone: the game serves a controller page to browsers on the home network while it runs, and shows a code to scan. No program has to be installed on the phone or the cabinet.

Zany Sing and Zany Jukebox serve a page in the same way. There a phone searches songs, adds them to the list and works as a remote control; up to 40 phones can take part. Phones can also send song files and a photo; both can be switched off in the settings. L or R on the title of Zany Sing changes to Zany Jukebox, KARAOKE in the menu of the jukebox changes back; P1 Start and Select leave either one.
