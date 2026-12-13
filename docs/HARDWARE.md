# Hardware and runtime

The live board is a Pi 3B Rev 1.2. Keep production targeting ARMv7, Godot/FRT 3.4 with GLES2, and LÖVE 11.1. Repository prose sometimes recommends Godot 3.5; that is not the installed cabinet runtime. The development host has Godot 3.4.5 headless, system Godot 3.5.2 and LÖVE 11.5. A desktop pass is not proof of Pi compatibility or frame rate.

The live output is 1080p60, while modern games render a 1280×720 internal layout. The active Pi 3 configuration uses legacy VideoCore, reserves 256 MiB GPU memory and enables I²C and SPI. The FKMS overlay is inside a Pi 4-only section, with the all-model overlay commented out. A `/dev/fb0` read alone may miss GPU layers; the verified screenshot path uses DispmanX.

USB topology: four DragonRise devices sit on hub ports 1, 2, 5 and 7. A Holtek keyboard interface is on port 3 and CHESEN keyboard/mouse on port 6. All share the Pi USB 2 bus with its Ethernet controller. Do external video capture and OpenCV processing on the nearby computer, not this bus.

Audio card 0 is HDMI; card 1 is analog headphones. ALSA's configured default playback points to card 1. LÖVE uses the existing OpenAL Soft configuration with ALSA, 44100 Hz, period_size=8192, periods=4, mmap=false. These buffers favor reliability but may contribute latency; physical latency was not measured. HDMI capture alone will therefore not necessarily record the audio heard from the cabinet speakers. Plan an analog audio tap or microphone when validating sound.

Running services include EmulationStation's login session, Samba, SSH, Avahi, triggerhappy, ALSA state management and network services. Background audio has several historical mechanisms: RetroPie-BGM-Player hooks, audacious observed running, and `.livewire.py` referenced by rc.local. The latter contains Python 2 print syntax although `python` now resolves to Python 3; its successful startup is not established. Do not execute it as a diagnostic.

Owner-supplied photographs received 2026-12-13 show a Dell monitor, two speakers, a keyboard, an auxiliary gamepad, a Plugable USB hub, a fan-equipped Pi case, a hinged control panel and wooden cabinet base. Exact peripheral models are not readable. The observed button colors include red, green, blue, white/cyan and amber/yellow; variable color capability remains unverified. Physical measurements still needed: panel width/depth, mounting height, button center coordinates and wiring topology. Capture USB port labels before moving any cable. Store approved photos under [media](../media/README.md).

Photo evidence: [reviewed gallery and provenance](../media/README.md).
