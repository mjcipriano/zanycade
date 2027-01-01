#!/bin/sh
# Run as root when the Bluetooth chip of a Raspberry Pi 3B hangs ("tx timeout" in dmesg; a reset by software does not reach it then).
# Switches off the chip's own power line and back on and loads its firmware again. BT_ON is line 128 of the firmware, as in the kernel's
# bcm2837-rpi-3-b.dts. 129 is WL_ON, the Wi-Fi: never touch that one. The first try often ends half set up (no "le"), the second works.
grep -q "Raspberry Pi 3 Model B Rev" /proc/device-tree/model || { echo "only for a Pi 3B"; exit 1; }
V=/opt/vc/bin/vcmailbox; exec 9>/run/zanypanel-revive.lock; flock -n 9 || exit 0
healthy() { timeout 6 script -qc "btmgmt --index 0 info" /dev/null </dev/null 2>/dev/null | grep -q "current settings:.* le "; }
for n in 1 2 3 4; do
  systemctl stop bluetooth hciuart 9>&-; pkill -x hciattach; sleep 1
  $V 0x00038041 8 8 128 0 >/dev/null; sleep 1; $V 0x00038041 8 8 128 1 >/dev/null; sleep 1
  timeout 40 systemctl start hciuart 9>&- || continue
  for i in 1 2 3 4 5 6; do [ -d /sys/class/bluetooth/hci0 ] && break; sleep 1; done; sleep 3
  systemctl start bluetooth 9>&-
  for i in 1 2 3 4 5 6; do sleep 1; healthy && { sh "$(dirname "$0")/radio.sh"; echo "Bluetooth is back (try $n)"; exit 0; }; done
done
echo "the Bluetooth chip stays away"; exit 1
