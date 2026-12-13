# Source material index

Original panel designs, artwork, historical lighting prototypes and saved software references.
The [cabinet build guide](../docs/CABINET_BUILD.md) explains how these relate to the physical cabinet.
The [electronics reference](electronics/README.md) distinguishes board variants and conflicting labels.

## Supplied files

Files below retain their supplied bytes. [SHA-256 manifest](source-manifest.json).
Version names record design history; they do not by themselves identify the final manufactured panel.

| File | Documentation role |
|---|---|
| [control panel-zanybots-layoutPrint.pdf](../design/control-panel/sources/control%20panel-zanybots-layoutPrint.pdf) | Full-size layout export; page about 48.2664 × 20.1183 inches. |
| [control panel-zanybots-v2.svg](../design/control-panel/sources/control%20panel-zanybots-v2.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v3.svg](../design/control-panel/sources/control%20panel-zanybots-v3.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v4.pdf](../design/control-panel/sources/control%20panel-zanybots-v4.pdf) | Full-size layout export; page about 48.2664 × 20.1183 inches. |
| [control panel-zanybots-v4.svg](../design/control-panel/sources/control%20panel-zanybots-v4.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v5-original.svg](../design/control-panel/sources/control%20panel-zanybots-v5-original.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v5.svg](../design/control-panel/sources/control%20panel-zanybots-v5.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v6.svg](../design/control-panel/sources/control%20panel-zanybots-v6.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v7-dimentions-and-cuts-only-genericsvg.svg](../design/control-panel/sources/control%20panel-zanybots-v7-dimentions-and-cuts-only-genericsvg.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v7-dimentions-and-cuts-only.svg](../design/control-panel/sources/control%20panel-zanybots-v7-dimentions-and-cuts-only.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v7.svg](../design/control-panel/sources/control%20panel-zanybots-v7.svg) | Editable panel design; see revision gallery and layer guide. |
| [control panel-zanybots-v7b_steppingBack.svg](../design/control-panel/sources/control%20panel-zanybots-v7b_steppingBack.svg) | Editable panel design; see revision gallery and layer guide. |
| [control-panel-description.txt](../design/control-panel/sources/control-panel-description.txt) | Original artwork brief: outer border, bleed, separate labels and historical character choices. |
| [4 PLAYER CP.pdf](../design/artwork/sources/4%20PLAYER%20CP.pdf) | Artwork proof, 47 × 20 inch PDF page; not a machining template. |
| [Runcommand - RetroPie Docs.pdf](../references/software/Runcommand%20-%20RetroPie%20Docs.pdf) | 2021 saved RetroPie launch menu, hook arguments and logging documentation. |
| [Shift Register_ 74x595 _ Wiring Pi.pdf](../references/software/Shift%20Register_%2074x595%20_%20Wiring%20Pi.pdf) | 2021 WiringPi 74×595 / sr595 reference; historical GPIO-write API. |
| [The sr595 extension _ Wiring Pi.pdf](../references/software/The%20sr595%20extension%20_%20Wiring%20Pi.pdf) | 2021 WiringPi 74×595 / sr595 reference; historical GPIO-write API. |
| [shift-register-example.py](../lighting/prototypes/shift-register-example.py) | Incomplete historical shift-register snippet; not executable as supplied. |
| [ArcadeLEDv2.ino](../lighting/prototypes/ArcadeLEDv2.ino) | Historical Arduino lighting prototype; not installed controller. |
| [ArcadeLED.ino](../lighting/prototypes/ArcadeLED.ino) | Historical Arduino lighting prototype; not installed controller. |
| [cy822b-connector-schematic.jpg](../references/electronics/cy822b-connector-schematic.jpg) | Encoder reference extracted from the supplied v7 SVG. |
| [cy822b-annotated-board.jpg](../references/electronics/cy822b-annotated-board.jpg) | Encoder reference extracted from the supplied v7 SVG. |

## Image references supplied in chat

The accompanying images are source references for the [electronics and layout notes](electronics/README.md).
Two are also available as embedded rasters in the v7 SVG and are preserved here.
The remaining image contents were reviewed in chat; their original Windows files were not available
as local attachments. They are not represented as archived originals in the checksum manifest.

| Supplied name | Content and use |
|---|---|
| `61rUjRCZUdL._AC_SL1001_.jpg` | RPi I/O extension board, Q0–Q31; historical shift-register reference, not evidence of installation. |
| `71LFCa7R6uL._AC_SL1500_.jpg` | Black USB encoder; mixed button labels and duplicated K12 annotation. |
| `Bosega USB CY-822B led-joystick schematic.jpg` | Connector schematic; recovered from v7 as `cy822b-connector-schematic.jpg`. |
| `buttons-image.png` | Separate switch contacts and LED ground / 5 V terminals. |
| `Configure_wire_for_always_on_LED_button.jpg` | Vendor harness rearrangement illustration; not verified cabinet wiring. |
| `CY-822B led-joystick USB face.jpg` | Annotated green encoder; recovered from v7 as `cy822b-annotated-board.jpg`. |
| `HUB.png` | Physical hub-label arrangement, distinct from numbered USB topology. |
| `image.png` | Blue encoder connector labeled 5 V, Trigger, Common/ground. |
| `P1.png`, `P2.png` | Seven-button underside reference and P1 shortcut labels. |
| `P3.png`, `P4.png` | Distinct staggered four-button and diamond layouts. |
| `4%20PLAYER%20JPEG.jpg` | Arcade Wizard artwork presentation/proof. |
| `4 PLAYER CP-final-2021-03-26.png` | Final-named artwork with gameplay labels; original local PNG unavailable. |

## Incomplete reference

`mouse-enable.pdf` has zero bytes in the supplied attachment. No contents or mouse-enablement
procedure can be recovered from it. Trackball facts remain in [HARDWARE.md](../docs/HARDWARE.md#trackball).

## Attribution and scope

The artwork brief specifies personal, non-commercial use. Third-party character artwork,
vendor images and saved documentation retain their original attribution; this collection
adds no blanket license. Historical instructions describe their source environment, not
approved changes to the current cabinet. Original drawing filenames are preserved,
including `dimentions` and `steppingBack`.
