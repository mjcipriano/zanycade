# Hardware and runtime

The live board is a Pi 3B Rev 1.2. Keep production targeting ARMv7, Godot/FRT 3.4 with GLES2, and LÖVE 11.1. Repository prose sometimes recommends Godot 3.5; that is not the installed cabinet runtime. The development host has Godot 3.4.5 headless, system Godot 3.5.2 and LÖVE 11.5. A desktop pass is not proof of Pi compatibility or frame rate.

The live output is 1080p60, while modern games render a 1280×720 internal layout. The active Pi 3 configuration uses legacy VideoCore, reserves 256 MiB GPU memory and enables I²C and SPI. The FKMS overlay is inside a Pi 4-only section, with the all-model overlay commented out. A `/dev/fb0` read alone may miss GPU layers; the verified screenshot path uses DispmanX.

USB topology: four DragonRise devices sit on hub ports 1, 2, 5 and 7. A Holtek keyboard interface is on port 3 and CHESEN keyboard/mouse on port 6. All share the Pi USB 2 bus with its Ethernet controller. Do external video capture and OpenCV processing on the nearby computer, not this bus.

Audio card 0 is HDMI; card 1 is analog headphones. ALSA's configured default playback points to card 1. LÖVE uses the existing OpenAL Soft configuration with ALSA, 44100 Hz, period_size=8192, periods=4, mmap=false. These buffers favor reliability but may contribute latency; physical latency was not measured. HDMI capture alone will therefore not necessarily record the audio heard from the cabinet speakers. Plan an analog audio tap or microphone when validating sound.

Running services include EmulationStation's login session, Samba, SSH, Avahi, triggerhappy, ALSA state management and network services. Background audio has several historical mechanisms: RetroPie-BGM-Player hooks, audacious observed running, and `.livewire.py` referenced by rc.local. The latter contains Python 2 print syntax although `python` now resolves to Python 3; its successful startup is not established. Do not execute it as a diagnostic.

The cabinet includes a Dell monitor, two speakers, a keyboard, an auxiliary gamepad, a Plugable USB hub, a fan-equipped Pi case, a hinged control panel and wooden cabinet base. Exact peripheral model numbers are unverified. The observed button colors include red, green, blue, white/cyan and amber/yellow; variable color capability remains unverified. Physical measurements still needed: panel width/depth, mounting height, button center coordinates and wiring topology. Capture USB port labels before moving any cable.

See [Cabinet photographs](../media/README.md).

## Trackball

The cabinet uses a **SYWAN LED trackball, model 8541660729**, mounted in the
center of the control panel between P1 and P2.
It appears green-lit in the [panel photograph](../media/photos/2026-12-13/395.png).
The [underside assembly](../media/photos/2026-12-13/406.png) has a rectangular
housing secured with four bolts. The [USB hub](../media/photos/2026-12-13/404.png)
has a connection labeled `trackball`.

### Product specifications

Product identity is owner-confirmed; the specifications below are from the supplied
product listing. They are distinct from the USB adapter descriptors and physical
measurements of the installed cabinet.

| Specification | Value |
|---|---|
| Brand / manufacturer | SYWAN / Sywan |
| Model name and number | `8541660729` |
| Manufacturer part number | `Sywan021457` |
| ASIN | `B07HJ3BC33` |
| UPC | `713325028405` |
| Connection | PS/2, corded |
| Movement detection | Trackball |
| Listed button quantity | 3; installed button wiring/mapping unverified |
| Illumination / listed color | LED lights; Red & Green |
| Hand orientation | Ambidextrous |
| Listed dimensions, L × W | 3.94 × 3.94 inches (approximately 100 × 100 mm) |
| Listed weight | 12.8 ounces (approximately 363 g) |
| Enclosure | Plastic |
| Included components | LED trackball mouse and four screws |
| Listed platform compatibility | PC / Windows |

The listed length and width are product dimensions, not the ball diameter.
The Red & Green listing does not establish software-selectable colors. The cabinet
photographs show green illumination; lighting control and power routing remain
unverified. Windows is the listed platform; the cabinet's Linux input device is
provided by the separate CHESEN adapter.

### Cabinet connection and input

| Property | Current reference |
|---|---|
| USB adapter identity | CHESEN `PS2 to USB Converter`, VID:PID **`0a81:0205`**, on hub port 6 |
| Adapter device revision | `bcdDevice 0.10` (sysfs `0010`) |
| Adapter serial number | None (`iSerial 0`) |
| USB interfaces | HID keyboard (interface 0), HID mouse (interface 1); USB 1.10 |
| Pointer device in the current inventory | `/dev/input/event7`, `/dev/input/mouse0`; event numbers are not stable |
| Stable event path | `/dev/input/by-path/platform-3f980000.usb-usb-0:1.3.6:1.1-event-mouse` |
| Stable mouse path | `/dev/input/by-path/platform-3f980000.usb-usb-0:1.3.6:1.1-mouse` |
| Game integration | ZanySing uses mouse position for navigation and mapped controls to synthesize clicks |
| Visible illumination | Green; lighting channel and color-change capability unverified |
| Ball diameter | Unverified; not specified in the supplied listing |
| Resolution, axis orientation, acceleration and mouse-button mapping | Unverified |

The USB descriptors identify the CHESEN adapter exactly, but contain no downstream
trackball manufacturer or model string. The adapter-to-trackball association
requires cable tracing or a controlled movement test. The mouse interface advertises
relative X/Y movement, wheel capabilities and five mouse buttons; these are adapter
capabilities, not the SYWAN listing’s three-button specification. The installed
button mapping and motion resolution remain unverified.
Event and mouse numbers can change after reconnection or reboot. Calibration
should correlate horizontal/vertical movement with relative input events and
check pointer response in ZanySing.

## Construction sources

The [cabinet construction guide](CABINET_BUILD.md) documents panel source files, physical page sizes, historical cutting notes and missing fabrication dimensions. [Electronics references](../references/electronics/README.md) distinguish encoder variants and the separate physical hub-label drawing. Design drawings and product illustrations are not evidence that a particular circuit is installed.

## Wiring trace

The [photo/source wiring trace](WIRING_TRACE.md) matches player stations, photographed button colors and visible harness segments. It includes a 34-control inventory and a provisional PCA9685 map derived from animation geometry. Candidate channels are kept separate from electrically verified assignments; no output has been operated for this trace.
