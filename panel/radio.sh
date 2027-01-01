#!/bin/sh
# Run as root before the service: Bluetooth on, and a line to the panel may be silent for 3 s (not 0.42 s) before it counts as lost.
hciconfig hci0 up
d=/sys/kernel/debug/bluetooth/hci0; [ -w $d/supervision_timeout ] && echo 300 > $d/supervision_timeout
exit 0
