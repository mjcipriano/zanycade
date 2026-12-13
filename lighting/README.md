# Cabinet lighting

The [maintained controller](controller/README.md) contains the deployed fixes, operating instructions and game-coverage report. The historical installed scripts, configuration, game/channel assignments and experiments below are preserved as a snapshot dated 2026-12-13.

- [Analysis and known issues](../docs/LED_CONTROLLER.md)
- [Pre-fix installed controller](snapshot-2026-12-13/rootfs/home/pi/custom/setLedByGame.py), including the original buttonAssignments table
- [Readable game/channel mapping](game-channel-assignments.json), extracted without executing the script
- [Game-start hook](snapshot-2026-12-13/rootfs/opt/retropie/configs/all/runcommand-onstart.sh)
- [Game-end hook](snapshot-2026-12-13/rootfs/opt/retropie/configs/all/runcommand-onend.sh)
- [Autostart hook](snapshot-2026-12-13/rootfs/opt/retropie/configs/all/autostart.sh)
- [Startup animation and PCA9685 experiments](snapshot-2026-12-13/rootfs/home/pi/custom/test/adafruit)
- [Previous shift-register controller](snapshot-2026-12-13/rootfs/home/pi/custom/setLedByGame.py.old) and [experiments/notes](snapshot-2026-12-13/rootfs/home/pi/custom/test)
- [Installed PCA9685 driver](snapshot-2026-12-13/rootfs/usr/local/lib/python3.7/dist-packages/adafruit_pca9685.py), distribution version 3.3.6
- [Boot configuration](snapshot-2026-12-13/rootfs/boot/config.txt), including I²C enablement
- [Lighting invocation log](snapshot-2026-12-13/rootfs/home/pi/custom/setLED.log)
- [Original paths, sizes and SHA-256 hashes](snapshot-2026-12-13/manifest.json)

Snapshot files are byte-for-byte copies of inspected cabinet files, preserving directory structure. The lighting log contains historical NUL padding; it is retained unchanged and may display as binary on GitHub. It records invocation arguments, not measured lamp brightness or hardware readback. The JSON mapping is a derived convenience file; the Python script is the authoritative captured implementation.

These are archival copies, not an installer. Importing or running the controller operates lights; constructing PCA9685 resets the chip. Do not run old shift-register experiments to infer current wiring. The older program uses wiringPi numbering (data 12, clock 14, latch 10); manualShift uses pigpio BCM numbering (10, 11, 8). They describe historical experiments, not verified current hardware.

The original repository's home/custom files remain as historical material. This dated snapshot distinguishes the installed game controller from the older demonstration program and preserves both without overwriting history. Physical button-to-channel wiring remains unknown; add photos and verified calibration here later.

The Adafruit driver/example retain their SPDX copyright notices. [MIT license](LICENSE-Adafruit.txt) was retrieved from the upstream PCA9685 3.3.6 tag. Historical third-party attribution is retained in the shift-register example. No blanket relicensing is applied to the archive.

## Owner-supplied prototype sources

[Historical Arduino sketches and shift-register snippet](prototypes/README.md) are archived separately from the installed snapshot, with missing build dependencies and source defects documented. The [saved WiringPi references](../references/software/README.md) explain the older approach.
