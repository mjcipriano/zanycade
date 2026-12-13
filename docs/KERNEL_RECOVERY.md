# Kernel recovery reference

Rollback baseline: 13 December 2026, Raspberry Pi 3 Model B, Raspbian Buster, kernel `5.10.17-v7+`. The current kernel after the verified update is `5.10.103-v7+`; this bundle preserves the earlier state.

## Known-working package set

All six packages in the rollback baseline were installed at `1.20210303-1`:

- `raspberrypi-kernel`
- `raspberrypi-bootloader`
- `libraspberrypi0`
- `libraspberrypi-bin`
- `libraspberrypi-dev`
- `libraspberrypi-doc`

The reviewed update is `1:1.20230509~buster-1` and contains Pi 3 kernel `5.10.103-v7+`. Recovery must keep firmware, kernel modules and VideoCore libraries consistent, rather than replacing `kernel7.img` alone.

## Recovery material

The private investigation workspace contains a targeted rollback bundle under `recovery/kernel-rollback-2026-12-13/`. It covers `/boot`, `/lib/modules`, `/opt/vc`, additional installed files belonging to the six packages, and their package metadata. It also records package versions, boot configuration, mount layout and SHA-256 file hashes. The completed archive contains 8,871 entries (153,720,207 compressed bytes); every regular archive member was checked against the source SHA-256 manifest, and symlink targets and entry coverage were verified. It is not a full SD-card image and does not back up games or unrelated user data.

The card has a 256 MiB FAT boot partition and an approximately 118.9 GiB ext4 root partition. Device names on a recovery computer will differ from the Pi's `mmcblk0p1` and `mmcblk0p2`.

## Recovery using the SD card

1. Shut down or disconnect power from the Pi before removing its card. Attach the card to a Linux recovery computer and identify both partitions by their contents and layout.
2. Verify the bundle's `SHA256SUMS`. Inspect the card read-only first, and preserve any changed boot files and package state before overwriting them.
3. Mount the card's root partition at a dedicated recovery directory and its FAT partition at that directory's `boot` subdirectory. Confirm both mounts explicitly; otherwise boot files may be restored into the wrong filesystem.
4. Restore the saved boot files, matching kernel modules, VideoCore libraries and other affected package payloads to the card. Preserve Linux ownership, permissions and symlinks on ext4; FAT does not support those attributes. Do not extract the bundle into the recovery computer's own root directory.
5. Treat archived `/var/lib/dpkg/info` files and package records as reference material, not a standalone package-database restore. After recovering boot, reconcile the six installed package records with the restored versions, preferably by reinstalling the matching original packages. Do not overwrite the whole dpkg status database: unrelated security updates must remain recorded.
6. Boot the Pi and verify `uname -r`, package consistency, SSH, the EmulationStation menu, video previews, analog sound, all four controllers, trackball and game-driven lighting. Check for failed services and kernel errors.

A targeted rollback can repair an incompatible update when the card and filesystems remain readable. It cannot guarantee recovery from SD-card failure or unrelated corruption. No SD-card clone is required by this procedure.
