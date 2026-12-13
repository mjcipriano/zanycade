# Zanycade inventory

Verified 2026-12-13 through existing SSH access; physical observations are explicitly distinguished below. This repository is the cabinet documentation home. Raw machine evidence and backups are kept in the private investigation workspace outside Git.

| Item | Finding | Evidence type |
|---|---|---|
| Board | Raspberry Pi 3 Model B Rev 1.2 | device tree |
| OS | Raspbian GNU/Linux 10 (buster), ARMv7 32-bit | os-release, uname |
| Kernel | 5.10.17-v7+ | uname |
| RetroPie | Setup checkout reports 4.7.12, commit dc32717703612780539c31db90b4f1a33a33fa84 | Git metadata; individual packages may differ |
| EmulationStation | RetroPie stable commit 723935d22ab1c008c8bdb20f944d9328402dbd59, installed 2021-02-21 | retropie.pkg |
| Godot/FRT | Default frt_3.4_pi2.bin; 2.1.6, 3.0.6, 3.1.2, 3.3.4 also present | emulator config and files |
| LÖVE / SDL2 | 11.1-2 / 2.0.10+5rpi | dpkg |
| Python | python and python3 both report 3.7.3 | executable version |
| Screen | 1920×1080 at 60 Hz, DVI DMT 82 RGB full | tvservice |
| Graphics | Legacy VideoCore/DispmanX; fb0 present, no DRM device found | devices and boot config |
| Memory | 745 MiB Linux RAM, 532 MiB available at observation; 99 MiB swap | free; 256 MiB configured GPU reservation |
| Storage | Root 117 GiB, 89 GiB used, 24 GiB available | df; time-specific |
| Thermal | 40.8°C, throttled=0x0 at observation | vcgencmd; not a load test |
| Controllers | Four DragonRise USB 0079:0006 | USB and input inventory |
| Pointer | SYWAN LED trackball, model 8541660729 (PS/2) | owner-confirmed product; CHESEN `0a81:0205` adapter detected; cable/input correlation unverified |
| Cameras | No UVC camera found on cabinet or development host | USB/sysfs inventory |
| Lighting | One software-configured PCA9685, I²C default address 0x40, 16 channels, 60 Hz | installed program and dependency source; board count not physically verified |

SSH and the existing ROM SMB automount both work. BIOS/configs shares are configured and their underlying directories are accessible over SSH; independent SMB browsing of those two shares was not tested. Samba also defines splashscreens and karaoke shares. No router, authentication, OS or cabinet configuration edits were made. SSH and diagnostic programs may update their normal logs.

EmulationStation remained running. An attempted `--version` query unexpectedly started a second process; only that probe was terminated after validating its exact command line. Do not use that flag on this installed build. A read-only DispmanX screenshot successfully showed the original EmulationStation carousel afterward.

See [hardware](HARDWARE.md), [controls](CONTROLLER_MAPPING.md), [lighting](LED_CONTROLLER.md), [games](INSTALLED_GAMES.md), and [roadmap](PROJECT_ROADMAP.md).
