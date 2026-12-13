# RetroPie recovery

The current deliverable is an [inventory of the existing setup and games](../inventory/README.md). Only groups listed as completed in the [capture catalog](../recovery/capture-catalog.json) have verified archives; the larger groups were not completed. The procedure below describes a future restoration, not a demonstrated full backup.

The cabinet needs its custom artwork, collections, scripts, per-game settings and deployed games in addition to a RetroPie installation. [Customizations](RETROPIE_CUSTOMIZATIONS.md) explains those dependencies; [recovery artifacts](../recovery/README.md) indexes the available evidence.

## Recovery levels

| Recovery material | What it provides | What it does not provide |
|---|---|---|
| Public repository | Reviewed documentation, package/revision inventory, local patches, screenshots, lighting snapshot, capture and verification tools | Private configuration, complete themes/media, ROMs, BIOS or a bootable image |
| Private file archives | Captured installed files, ownership/modes, symlinks, ACL/xattr data and payload checksums, grouped by role | Atomic filesystem snapshot, complete OS, partition table, complete ROM library, guaranteed package availability |
| Offline whole-card image | Boot partition, root filesystem, installed OS and all files at shutdown | Available only after a separate offline imaging operation; none was created by this capture |

**A successful archive integrity check is not a successful cabinet restore.** A spare-card boot and functional acceptance test remain necessary. Keep the original card untouched until the replacement passes.

## Capture and integrity

Run from a trusted development host with established SSH access and a trusted known-hosts file. Choose a new private destination outside Git:

```bash
python3 tools/capture_recovery.py \
  --ssh-target USER@CABINET \
  --known-hosts /private/path/known_hosts \
  --destination /private/path/new-recovery-directory \
  --sudo-read

python3 tools/verify_recovery.py /private/path/new-recovery-directory/*.receipt.json
```

`--sudo-read` uses noninteractive sudo only for reading archive contents and ownership. Some old `.bkp` configurations are unreadable to `pi`. The tool refuses to overwrite an existing archive or partial capture. It does not install software, run game hooks, change configuration or restore files.

A complete group has `NAME.tar.gz`, `NAME.manifest.jsonl` and `NAME.receipt.json`. The receipt records the archive SHA-256, file count, byte count, capture interval, roots, exclusions and missing roots. The manifest records each member and hashes each regular-file payload. `.partial` files and groups without a receipt are **not verified backups**. Inspect private `.stderr` files after any failure; restart that group into a new directory.

These are live file reads. Files can change between captures; tar errors are treated as failures. Do not assume cross-file consistency or current game progress merely because tar finished. Database files are excluded rather than copied live. Git directories, SSH/GnuPG directories and `wpa_supplicant.conf` are excluded; archive contents may still include other private application settings and must remain private. Public receipts are an inventory, not an authentication signature.

## Archive groups

| Group | Captured content |
|---|---|
| configuration | `/opt/retropie/configs` except overlay assets; ES global system definitions; custom scripts except full ROM sets; login scripts; `.config`, `.local/share` including Godot user data; RetroPie-Setup and add-on working files; BGM, McAirpos, Moonlight and menu scripts |
| themes | Entire `/etc/emulationstation/themes`, including untracked custom artwork and `.pdn` design sources; Git metadata excluded |
| overlays | `/opt/retropie/configs/all/retroarch/overlay` |
| runtimes | Installed RetroPie emulator/core/port/supplementary binaries, `/usr/local`, `/boot`, kernel modules and selected service/device/audio/mount settings |
| custom-games | Godot and LÖVE ROM directories, including old versions, plus home-directory `DotsAdventure.pck` |
| presentation | Splashscreen assets and menu music |
| bios | Existing `/home/pi/RetroPie/BIOS` files, private |
| makecode-games | `/home/pi/RetroPie/roms/makecode`, including the five installed `.elf` games |
| owner-theme-additions | Separate small copy of the eight custom hurstyblue folders, three added carbon folders and `/home/pi/custom/themes`; the base themes are still required |
| rom-support | Files beneath ROM directories ending in `.xml`, `.cfg`, `.srm`, `.sav`, `.png`, `.jpg`, `.jpeg`, `.mp4`, `.sh`, `.nv`, `.hi`, `.rtc`, or containing `.state` in the filename |

The ROM-support selection preserves common metadata, artwork, video, launcher and save formats. It is **not exhaustive for all possible save formats** and does not resolve every external path referenced by a gamelist. It does not follow symlinked directories. BIOS and game content stay in private storage.

Excluded bulk material includes the general ROM library, `/home/pi/custom/roms-fullsets/roms`, `BKUPOLDART`, the historical `configs-complete.tar.gz`, and most of the base operating system. Wi-Fi credentials, SSH identity, application databases and unusual save locations require separate recovery arrangements. Installed package lists do not substitute for `.deb` files or an OS image.

## Restoration on a replacement card

1. Verify all available receipts on the backup host. Retain an untouched copy of every archive and inventory. Check the recovery catalog for missing groups.
2. Prefer an offline image of the known-working card. Otherwise prepare a **separate** Pi 3-compatible 32-bit Buster/RetroPie environment matching the recorded versions as closely as possible. Modern RetroPie/OS releases are a migration, particularly for legacy graphics and Python 2. Do not overwrite the only working card.
3. Mount the replacement card offline. Inspect its root and boot partitions and confirm which is which. Stage archive files before copying them into the replacement filesystem. Preserve `pi` ownership (compare recorded numeric UID/GID), executable bits and symlinks. Never extract these archives over the development host's `/`.
4. Restore installed runtimes and required dependencies, then themes, overlay assets, BIOS, custom games, presentation and ROM-support data. Restore remaining ROMs separately at the original paths. Binary copies depend on matching shared libraries; the runtimes group is not a complete distribution.
5. Restore configuration and custom/add-on working files. Preserve `/home/pi/.emulationstation` → `/opt/retropie/configs/all/emulationstation`, `.config/retroarch` and `.config/ppsspp` symlinks. Restore both ES system-definition files; the user-level file overrides the global one. Preserve the entire `hurstyblue` directory, not just files tracked upstream.
6. Review machine-specific settings before applying them: `/etc/fstab`, boot `cmdline.txt` PARTUUIDs, hostname, network configuration, display/audio setup, systemd units and udev rules. Boot files go to the replacement boot partition. Old card identifiers must not be blindly reused. Do not enable restored startup hooks while still staging or verifying files.
7. Recreate excluded credentials/pairings securely. Install required Python packages using the private environment inventory and matching Python interpreters. McAirpos mapper wrappers explicitly require Python 2; lighting uses Python 3 Adafruit libraries. Do not test imports of executable lighting scripts.
8. Arrange a supervised first boot of the replacement card. Startup and runcommand hooks operate LEDs and audio. Run the acceptance checks below before treating the card as recovered.

For individual-file recovery, use an archive browser or extract only reviewed regular files to a fresh private staging directory. The archives intentionally contain absolute symlink targets; an indiscriminate extraction followed by writes through those links can affect files outside staging. The verifier never extracts or follows links.

## Acceptance checks

| Area | Evidence required |
|---|---|
| Boot/runtime | Correct OS/architecture/kernel; one EmulationStation process; expected video mode; no repeated startup failures |
| Menu/art | `hurstyblue`; family and Zanybots collections; matching logos/backgrounds; readable game lists |
| Media | Representative cover images/videos; random-video screensaver; menu music and splashscreen behavior |
| Input | Four controllers in intended player order, utility buttons, trackball axes/buttons; compare [controller map](CONTROLLER_MAPPING.md) |
| Games | Representative arcade/core game plus Godot, LÖVE and MakeCode launch/exit tests; Moonlight pairing/stream test if needed |
| Saves | Known progress/save loads; Godot user data present; save-state compatibility checked against preserved core versions |
| Lighting | Supervised menu/game transitions, using [LED documentation](LED_CONTROLLER.md); guessed physical channel mappings remain unverified |
| Recovery record | Replacement card identity, boot/test results, archive hashes used and any remaining deviations |

Never probe this cabinet with `emulationstation --version`: it starts a second instance. Read package metadata or use the existing read-only status tool instead.

## Completing disaster recovery

An offline whole-card image is the remaining route to preserving the exact OS and complete game library. Shut down cleanly during a maintenance window, image the removed card on another machine, verify the image, and test a clone on a spare card. This requires a separate disruptive operation and was not performed during the read-only capture. Keep any off-machine backup encrypted and verify that it can be recovered independently of the source host.
