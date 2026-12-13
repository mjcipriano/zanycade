# Hardware and runtime

The live board is a Pi 3B Rev 1.2. Keep production targeting ARMv7, Godot/FRT 3.4 with GLES2, and LÖVE 11.1. Repository prose sometimes recommends Godot 3.5; that is not the installed cabinet runtime. The development host has Godot 3.4.5 headless, system Godot 3.5.2 and LÖVE 11.5. A desktop pass is not proof of Pi compatibility or frame rate.

The live output is 1080p60, while modern games render a 1280×720 internal layout. The active Pi 3 configuration uses legacy VideoCore, reserves 256 MiB GPU memory and enables I²C and SPI. The FKMS overlay is inside a Pi 4-only section, with the all-model overlay commented out. A `/dev/fb0` read alone may miss GPU layers; the verified screenshot path uses DispmanX.

USB topology: four DragonRise devices sit on hub ports 1, 2, 5 and 7. A Holtek keyboard interface is on port 3 and CHESEN keyboard/mouse on port 6. All share the Pi USB 2 bus with its Ethernet controller. Do external video capture and OpenCV processing on the nearby computer, not this bus.

Audio card 0 is HDMI; card 1 is analog headphones. ALSA's configured default playback points to card 1. LÖVE uses the existing OpenAL Soft configuration with ALSA, 44100 Hz, period_size=8192, periods=4, mmap=false. These buffers favor reliability but may contribute latency; physical latency was not measured. HDMI capture alone will therefore not necessarily record the audio heard from the cabinet speakers. Plan an analog audio tap or microphone when validating sound.

Running services include EmulationStation's login session, Samba, SSH, Avahi, triggerhappy, ALSA state management and network services. Background audio has several historical mechanisms: RetroPie-BGM-Player hooks, audacious observed running, and `.livewire.py` referenced by rc.local. The latter contains Python 2 print syntax although `python` now resolves to Python 3; its successful startup is not established. Do not execute it as a diagnostic.

The cabinet includes a Dell monitor, two speakers, a keyboard, an auxiliary gamepad, a Plugable USB hub, a fan-equipped Pi case, a hinged control panel and wooden cabinet base. Exact peripheral model numbers are unverified. The observed button colors include red, green, blue, white/cyan and amber/yellow; variable color capability remains unverified. Physical measurements still needed: panel width/depth, mounting height, button center coordinates and wiring topology. Capture USB port labels before moving any cable.

See [Cabinet photographs](../media/README.md).

## Trackball

The trackball is mounted in the center of the control panel between P1 and P2.
It appears green-lit in the [panel photograph](../media/photos/2026-12-13/395.png).
The [underside assembly](../media/photos/2026-12-13/406.png) has a rectangular
housing secured with four bolts. The [USB hub](../media/photos/2026-12-13/404.png)
has a connection labeled `trackball`.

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
| Physical trackball manufacturer/model and ball diameter | Not exposed by the USB adapter; unverified |
| Resolution, axis orientation, acceleration and mouse-button mapping | Unverified |

The USB descriptors identify the CHESEN adapter exactly, but contain no downstream
trackball manufacturer or model string. The adapter-to-trackball association
requires cable tracing or a controlled movement test. The mouse interface advertises
relative X/Y movement, wheel capabilities and five mouse buttons; these are adapter
capabilities and do not establish the trackball’s physical buttons or resolution.
Event and mouse numbers can change after reconnection or reboot. Calibration
should correlate horizontal/vertical movement with relative input events and
check pointer response in ZanySing.
