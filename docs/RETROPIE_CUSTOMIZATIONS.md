# RetroPie customizations

Installed-state reference, 13 December 2026. The cabinet runs RetroPie 4.7.12 on Raspbian 10 (Buster), ARMv7, with the legacy graphics stack. The original image is unavailable for a complete before/after comparison. Git comparisons identify local additions and edits; an installed third-party component alone does not establish who installed it or whether it came with the image.

![Current EmulationStation carousel](../media/screenshots/emulationstation-2026-12-13.png)

The live menu uses **hurstyblue**, fade transitions and automatic game-list view selection. This screenshot shows Arcade selected and 2,282 games available in that system. It is a capture of the running menu, not a reconstruction.

## Themes and custom artwork

Global themes live in `/etc/emulationstation/themes`. The active setting is `ThemeSet=hurstyblue` in `/home/pi/.emulationstation/es_settings.cfg`. That home directory is a symlink to `/opt/retropie/configs/all/emulationstation`.

The installed `hurstyblue` checkout is at `bab723deba240b68683ae232ec1d15f3750f026f`. Its tracked files are unchanged, but eight **untracked additions** supply cabinet-specific systems and collections:

| Added folder | Purpose / retained editable material |
|---|---|
| `coralyn` | Collection logo and CRT/background; `crt.pdn` |
| `michael` | Collection logo and CRT/background; `crt.pdn` |
| `rose` | Collection artwork; `crt.pdn`, `crt - Copy.pdn`, `rosesScreen.pdn` |
| `violet` | Collection artwork; `crt.pdn`, `system.pdn` |
| `zanybots` | Collection logo and CRT/background PNGs |
| `godot-engine` | Custom engine menu artwork, PNG/SVG logo and `crt.pdn` |
| `makecode` | MakeCode menu artwork and `crt.pdn` |
| `moonlight` | Streaming menu artwork, SVGs and `crt.pdn` |

Each added folder has `theme.xml`. For example, `zanybots/theme.xml` includes `../theme.xml`, supplies `_inc/system.png` as the logo for system/basic/detailed/video views, and places `_inc/crt.png` across the detailed/video view. Rebuilding requires both the parent theme and these additions. Paint.NET `.pdn` files are editable design sources, not files EmulationStation renders directly.

![Installed Zanybots background artwork](../media/screenshots/zanybots-theme-background.png)

The installed `hurstyblue/zanybots/_inc/crt.png` retains the title **zanyworld** in its artwork. This is the background asset, not a live screenshot. A second Zanybots theme source exists at `/home/pi/custom/themes/zanybots`; both copies belong in recovery storage. Third-party artwork retains its original authorship and rights.

The `carbon` checkout also has untracked `godot-engine`, `makecode` and `moonlight` theme folders. Its recorded base is `b09973e0b0c589cb11fe772c169a6ff5d588b390`.

All 21 installed themes: ComicMARVEL, CrazyTaxiSweet, DrMarioSweet, HarryPotterSweet, IncrediblesSweet, PacmanSweet, SimpsonsSweet, SpidermanSweet, XMenSweet, carbon, carbon-centered, carbon-nometa, clean-look, eudora-updated, flat, flat-dark, hurstyblue, hurstybluetake2, minimal, simple, simple-dark. Exact available Git revisions and changes are in the [inventory](../recovery/customization-inventory.json). Themes without Git metadata have no established upstream revision.

`/home/pi/scripts/themerandom.sh` chooses a theme from installed folders and replaces `ThemeSet`. No invocation was found in the inspected login/startup hooks, systemd units or user crontab. Preserve it as an available utility; automatic theme rotation is not confirmed.

### Reconstructing the theme customization

1. Recover the pinned base theme, preferably from the complete private themes archive. An upstream checkout alone omits the local additions listed above.
2. Restore each added folder beside the existing systems in `hurstyblue`. Keep its relative `../theme.xml` include and `_inc` paths intact. Retain the `.pdn` sources separately from their exported PNGs when editing artwork.
3. Restore collection membership files and the custom system entries with their original names and case. A themed folder, a collection list and a system launcher serve different roles; artwork alone does not create a working game collection.
4. Restore `ThemeSet=hurstyblue` and the enabled collection list. Verify menu logos and detailed/video layouts on a recovered card. Preserve the `carbon` additions as an alternative theme's custom-system coverage.

This reconstructs the installed arrangement. It does not establish the original sequence of editing or installation commands.

## Library selection

Mike describes a deliberately approachable best-of game set, supplemented with three- and four-player games. He recalls that the starting image may have been a no-ROM image and that he added the selection himself. That starting point remains unverified. Repeated 25-game console folders fit a curated selection, but do not identify the base image or establish which pack supplied the games.

The [public game inventory](../inventory/README.md) lists installed files by system, with searchable titles, recorded player counts and saved collection membership. It distinguishes file presence from metadata; neither establishes that a game has been tested. The saved `4player` collection is not proof that every three- or four-player title is present.

## Collections and presentation

`CollectionSystemsCustom` enables the following collections. Counts are lines in the saved collection files, not a guarantee that every referenced ROM exists.

| Collection | Entries | Collection | Entries |
|---|---:|---|---:|
| 4player | 228 | coralyn | 7 |
| driving | 175 | fighting | 527 |
| michael | 31 | pacman | 12 |
| rose | 19 | shmups | 266 |
| sports | 468 | trackball | 76 |
| violet | 3 | zanybots | 93 |

Collection files are `/home/pi/.emulationstation/collections/custom-*.cfg`. More collection files exist than are enabled, including `custom-Zanyworld.cfg`. Preserve the whole directory and the enabled-list setting. Collections refer to game paths; recreating names alone does not recreate membership.

The screensaver starts after 240 seconds, chooses random videos, changes videos every 30 seconds, shows game information, and is configured with video audio unmuted. Screen-saver controls and OMX playback are enabled. Restore scraped videos as well as XML metadata; empty media folders cannot reproduce this behavior.

![Running random-video screensaver](../media/screenshots/screensaver-2026-12-13.png)

The live screensaver capture shows Cosmic Guerilla with its game/system caption. The display is playing a scraped video; this is not evidence of a launched emulator or an input test.

`/home/pi/RetroPie-Convert-Videos/retropie-convert-videos-settings.cfg` was changed from its Git defaults to convert `yuv444p` to `yuv420p`, using `skyscraper` as the scraper. The exact changes are preserved in [local-changes.patch](../recovery/local-changes.patch). Skyscraper settings/cache are under `/opt/retropie/configs/all/skyscraper`; raw settings remain private because scraper credentials can be present.

The cabinet contains about 5.3 GiB of RetroArch overlays and 369 MiB of per-core/game configuration under `/opt/retropie/configs/all/retroarch`. Bezel Project tooling is present in `/home/pi/custom` and the RetroPie menu. Installed overlay assets and their configuration references must be recovered together; their presence does not prove every game enables a bezel.

## Configuration dependencies

```mermaid
flowchart TD
    startup[autostart.sh] --> bgm[RetroPie-BGM-Player]
    startup --> lights[Pi LED startup script]
    startup --> es[EmulationStation]
    settings[es_settings.cfg] --> es
    theme[hurstyblue base + custom folders] --> es
    collections[custom-*.cfg collections] --> es
    media[gamelist XML + images + videos] --> es
    systems[User es_systems.cfg] --> es
    es --> runcommand[Runcommand for configured systems]
    runcommand --> hooks[Start/end hooks]
    hooks --> bgm
    hooks --> pca[setLedByGame.py → PCA9685]
    hooks --> joystick[Joystick-selection start hook]
    runcommand --> runtime[Emulator or custom engine]
    games[ROMs / PCK / LOVE + user data] --> runtime
    es --> makecode[MakeCode ELF → McAirpos mapper]
```

Direct `.sh` launchers and MakeCode's direct launcher have their own paths; do not assume every system passes through the same runcommand hooks.

## Music, startup and game hooks

`/opt/retropie/configs/all/autostart.sh` starts RetroPie-BGM-Player, starts `/home/pi/custom/test/adafruit/ledSetGame.py` in the background, then launches EmulationStation. The BGM installation identifies itself as version 2.0 dated 2019-02-27; its configured branch is `dev`, player `mp3`, volume 60, enabled toggle 1, fade 0, nonstop 0 and delay 0. Music occupies about 235 MiB under `/home/pi/RetroPie/roms/music`.

| Event | Installed behavior |
|---|---|
| Login/autostart | BGM `-i --autostart`, LED startup script, EmulationStation |
| Runcommand start | BGM `-s`, `pkill -STOP mpg123`, game log entry, `setLedByGame.py` with system/emulator/ROM arguments, joystick-selection `js-onstart.sh` |
| Runcommand end | BGM `-p`, `pkill -STOP mpg123`, log entry, `setLedByGame.py emulationstation emulationstation emulationstation` |

The first line of each hook tells the [LED panel](../panel/README.md) which game starts or that it has ended. EmulationStation does the same for its screensaver, through `~/.emulationstation/scripts/<event>/zanypanel.sh`; such scripts work without a restart of the menu. The panel's service is `zanypanel.service`, its files are in `/home/pi/zanycade-panel`.

Both hooks contain `pkill -STOP mpg123`; this is the installed behavior, not a verified music-resume prescription. Preserve the BGM directory and hooks together. Audio behavior needs a listening/game-launch test after restoration.

The captured Python 3 environment includes Adafruit-Blinka 6.6.0, adafruit-circuitpython-pca9685 3.3.6, busdevice 5.0.6, RPi.GPIO 0.7.0 and evdev 1.4.0. The [full Python package inventory](../recovery/python3-package-versions.txt) records the remaining versions.

LED control is **Pi Python → PCA9685**, not an Arduino dependency. See [LED controller](LED_CONTROLLER.md) and the [installed lighting snapshot](../lighting/README.md). Merely running the scripts or initializing the driver operates hardware.

## Additional systems and input integration

The user-level `/home/pi/.emulationstation/es_systems.cfg` is present, as well as the global `/etc/emulationstation/es_systems.cfg`. Preserve both: the user file takes precedence. The inventory records each source separately.

| Integration | Files needed beyond a stock image |
|---|---|
| Godot | Custom `godot-engine.sh` RetroPie-Setup module, emulator/configuration, ROM directory and custom theme; [runtime/deployment reference](DEPLOYMENT.md) |
| LÖVE | User system entry for `.love` files, `configs/love/emulators.cfg`, runtime and game packages |
| MakeCode Arcade | User `MakeCode` system entry for `.elf` files; `/home/pi/McAirpos/McAirpos/launCharc/launCharc`; custom theme and input mapper |
| Moonlight | User system entry runs `.sh` launchers; `retromoonlight`, `moonlight-embedded`, theme and launcher directory; pairing information stays private |
| Joystick selection | Extra RetroPie-Setup supplementary module and `/opt/retropie/supplementary/joystick-selection`, called by runcommand |

The MakeCode game directory contains five deployed ELF builds: `Violet-MiniQuests1.elf`, `arcade-TestTwoPlayer.elf`, `Coralyn-Flappy-bird.elf`, `arcade-TestFourPlayer.elf`, and `Viole-Flappy-Bird.elf` (spelling retained). These binaries are preserved privately; their filenames do not identify matching source revisions.

McAirpos has confirmed local edits to `arcade1.py` and `arcade2.py` button mappings. `input-create`, `input-read` and `input-replay` explicitly use **Python 2** rather than generic Python. Replacing the OS with a modern image without preserving this dependency is not an equivalent restoration. See the exact [patch](../recovery/local-changes.patch).

Godot user data occupies about 1.8 GiB under `/home/pi/.local/share/godot/app_userdata`. It is separate from deployed `.pck` files and is included in the configuration recovery group. SteamLink files also exist under `.local/share`; installation alone does not establish current use.

## Provenance and rebuilding

The [machine-readable inventory](../recovery/customization-inventory.json), [package versions](../recovery/package-versions.txt), and [manual package list](../recovery/manual-packages.txt) complement the private archives. Package lists describe the installed environment; they do not contain installable packages or guarantee old repositories remain available.

The historical `/home/pi/configs-complete.tar.gz` is dated April 2021. It is not established as the original image, and its contents have not been used as a complete baseline. Image-supplied scripts, third-party installations and later owner edits must not all be attributed to the same author.

Use the [recovery procedure](RESTORE.md) for restoration. Upstream references: [RetroPie themes](https://github.com/RetroPie/RetroPie-Docs/blob/master/docs/Themes.md), [EmulationStation collections](https://github.com/RetroPie/RetroPie-Docs/blob/master/docs/EmulationStation.md), and [custom-system configuration](https://github.com/RetroPie/RetroPie-Docs/blob/master/docs/Add-a-New-System-in-EmulationStation.md).

## Security package baseline

Targeted package update verified 13 December 2026:

| Packages | Installed version |
|---|---|
| openssh-server, openssh-client, openssh-sftp-server | `1:7.9p1-10+deb10u4` |
| openssl, libssl1.1, libssl-dev | `1.1.1n-0+deb10u6` |
| sudo | `1.8.27-1+deb10u6` |

These seven packages supersede their entries in the earlier package-version snapshot. Package lists were refreshed from the configured Buster repositories before installation. No kernel, firmware, emulator or graphics packages were updated. Kernel remains `5.10.17-v7+`.

Fresh SSH authentication, passwordless sudo, SSH/sudo configuration validation, an OpenSSL SHA-256 operation and the package database audit passed. The checked SSH, sudo and OpenSSL configuration files retained their hashes. SSH and Samba were active, and the original EmulationStation process remained running.

**Reboot verified:** after the restart on 13 December 2026, the boot ID changed, SSH and Samba were active, SSH/sudo configuration checks and the package audit passed, and no processes retained deleted OpenSSL/crypto library mappings. A screen capture confirmed the Hurstyblue Arcade carousel with 2,282 available entries. Kernel remains `5.10.17-v7+`. The owner confirmed the cabinet worked after this restart. These are historical Buster updates, not comprehensive current security coverage; [Debian Buster standard LTS ended June 2024](https://www.debian.org/News/2024/20240615).

### Second security package batch

Installed 13 December 2026, after owner confirmation that controls, trackball, sound and a game worked following the first batch's reboot:

| Packages | Installed version |
|---|---|
| curl, libcurl4, libcurl3-gnutls, libcurl4-openssl-dev | `7.64.0-4+deb10u9` |
| git, git-man | `1:2.20.1-2+deb10u9` |
| libexpat1, libexpat1-dev | `2.2.6-2+deb10u7` |
| zlib1g, zlib1g-dev | `1:1.2.11.dfsg-1+deb10u2` |

Ten upgrades, no added or removed packages. The package audit, HTTPS request using curl, Git remote-ref query, Expat XML parsing and zlib compression roundtrip passed. SSH and Samba remained active, and a screen capture showed the Hurstyblue Arcade game list. Kernel remained `5.10.17-v7+`.

**Second-batch reboot verified, 13 December 2026:** the boot ID changed, fresh SSH and sudo access worked, SSH/Samba were active, configuration checks and the package audit passed, and no processes retained deleted mappings for the updated SSL, crypto, curl, Expat or zlib libraries. Post-reboot HTTPS, Git, XML parsing and compression checks passed. A screen capture confirmed the Hurstyblue Arcade carousel with 2,282 entries. The owner also confirmed the cabinet worked after this second restart.


### Kernel compatibility review — 13 December 2026

The pre-update kernel was `5.10.17-v7+`. The reviewed Buster kernel and bootloader package is `1:1.20230509~buster-1`; its Pi 3 kernel is **`5.10.103-v7+`**, not a 6.x kernel. Installation and reboot verification are recorded below.

The package compatibility review found no removed driver required by the running cabinet. The [targeted rollback bundle and SD-card recovery procedure](KERNEL_RECOVERY.md) preserve the pre-update state. Package inspection alone does not establish gameplay compatibility; the post-installation checks below distinguish remote verification from physical testing.

| Cabinet requirement | Candidate-package evidence |
|---|---|
| Raspberry Pi 3 Model B | `kernel7.img` and `bcm2710-rpi-3-b.dtb` present |
| Currently loaded drivers | Every loaded module name exists in the candidate's modules or built-in module list |
| DragonRise controllers and USB trackball | DragonRise HID, generic HID and USB HID support retained |
| Analog audio | `snd_bcm2835` retained |
| I²C lighting interface | `i2c_bcm2835` and `i2c_dev` retained |
| Wi-Fi | `brcmfmac` retained |
| Legacy multimedia/graphics | VideoCore shared memory and MMAL/VCHIQ components retained; bootloader includes `start.elf`, `start_x.elf` and their fixup files |
| Boot partition | 208 MiB available at review time |

The kernel, bootloader and runtime-library packages matched the SHA-256 values in the Pi's APT metadata. APT simulation selects six upgrades with no additions/removals: the kernel, bootloader, `libraspberrypi0`, `libraspberrypi-bin`, `libraspberrypi-dev` and `libraspberrypi-doc`. The extracted runtime library package retains Broadcom EGL/GLES2, `libbcm_host`, OpenMAX IL and MMAL libraries. The existing Pi 3 configuration uses legacy graphics; its FKMS setting is scoped to `[pi4]`. Retained components support compatibility with the current stack, but do not prove that EmulationStation, OMX video or FRT/Godot will behave identically after a reboot. A test must cover the theme/menu, video previews, analog sound, all four controllers, trackball and game-driven lighting.

The available package remains historical. Upstream lists the 5.10 series as end-of-life, and the available 5.10.103 build predates its final release. This update cannot make Buster a currently maintained system. A supported OS migration should be tested on a separate SD card, including the cabinet's legacy graphics and game runtimes. See [kernel release status](https://www.kernel.org/) and [Raspberry Pi's software support policy](https://www.raspberrypi.com/for-industry/software-support/).


### Samba protocol policy — 13 December 2026

Samba requires SMB 2.0.2 or newer (`server min protocol = SMB2_02` in `/etc/samba/smb.conf`). Configuration validation and reload passed; network negotiation rejected the SMB1 NT LM 0.12 dialect and accepted SMB 2.0.2. Samba remains at the newest version offered by the configured repository, `2:4.9.5+dfsg-5+deb10u1+rpi1`; this configuration mitigation does not patch the daemon itself.

Guest access remains enabled for the existing shares, restricted by a global client-IP allowlist with `hosts deny = ALL`. The verified LAN addresses of OpenOakley, AlienSpeed and Michael-Portable-Laptop (identified by the owner as Alien Nugget) are allowed, along with loopback for local administration. Exact client addresses and configuration backups are kept in the private operational records.

Verification: OpenOakley negotiated SMB2 and read the existing guest ROM share; an unlisted LAN source received a network-level access denial. `testparm` confirmed all three trusted clients are allowed and the unlisted address is denied across all eight shares. Connections originating from AlienSpeed and the portable laptop have not been tested. No active Samba sessions were present before configuration reload.

The allowlist depends on stable client addresses: reserve them in DHCP or revise the list when they change. An IP allowlist limits exposure but does not authenticate a person. See the [Samba host-access reference](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html#HOSTSALLOW).


### Kernel and firmware update — 13 December 2026

**Running kernel: `5.10.103-v7+`.** The six packages `raspberrypi-kernel`, `raspberrypi-bootloader`, `libraspberrypi0`, `libraspberrypi-bin`, `libraspberrypi-dev` and `libraspberrypi-doc` are installed at `1:1.20230509~buster-1`. Installation completed successfully with six upgrades and no additions/removals. `/boot/config.txt` and `/boot/cmdline.txt` retained their pre-update SHA-256 hashes.

After reboot, a new boot ID and the running kernel confirmed activation. Package audit and SSH configuration validation passed; SSH, Samba and NetBIOS services were active, with no failed systemd units. The SMB2 minimum remained in effect. All four DragonRise controllers and the CHESEN trackball adapter were detected; four joystick devices, `/dev/i2c-1`, HDMI audio and analog headphones were present. The display reported 1920×1080 at 60 Hz, and throttling flags were zero. A legacy DispmanX screenshot confirmed the Hurstyblue Arcade carousel with 2,282 entries after startup completed.

Wi-Fi was connected. The kernel log included a Broadcom missing `clm_blob` warning about potentially limited channels; no claim is made that this warning was introduced by the update. Remote detection does not verify physical controller response, trackball movement, audible sound, video playback or game-driven lighting. The owner subsequently confirmed the requested cabinet checks worked after this update: a game, sound, all four players, trackball movement and button lighting. Video-preview playback was not separately confirmed.

The pre-update rollback bundle remains available. This historical Buster update does not restore current security support.
