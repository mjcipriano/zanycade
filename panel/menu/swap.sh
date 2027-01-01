#!/bin/bash
# On the cabinet: swap.sh BUILT_PROGRAM puts a menu with the panel's addition in place (the original is kept), swap.sh --back restores it.
# The menu that is running goes on with the old program; restart it afterwards.
set -e
M=/opt/retropie/supplementary/emulationstation/emulationstation; O=$M.before-panel
if [ "$1" = --back ]; then sudo cp -p $O $M.new; sudo mv $M.new $M; echo "the original is back"; exit; fi
grep -aq "2.9.6rp" "$1" || { echo "this is not EmulationStation 2.9.6"; exit 1; }
ldd "$1" | grep "not found" && exit 1
[ -e $O ] || sudo cp -p $M $O
sudo cp "$1" $M.new; sudo chmod 755 $M.new; sudo chown root:root $M.new; sudo mv $M.new $M; sync; sha256sum $M $O
