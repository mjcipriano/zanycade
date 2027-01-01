#!/bin/sh
# Run as root before the service: Bluetooth on, and a line to the panel may be silent for 3 s (not 0.42 s) before it counts as lost.
for i in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do [ -d /sys/class/bluetooth/hci0 ] && break; sleep 1; done        # right after a start it takes some seconds
hciconfig hci0 up
d=/sys/kernel/debug/bluetooth/hci0; [ -w $d/supervision_timeout ] && echo 300 > $d/supervision_timeout
exit 0
