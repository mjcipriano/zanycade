#!/bin/bash
# On the cabinet, as pi, from the folder with these files: puts them to /home/pi/zanycade-panel, starts the service and adds one line each to
# RetroPie's start and end hooks, and small scripts for EmulationStation's events. Run again after a change. Undo: install.sh --remove
set -e
D=/home/pi/zanycade-panel; C=/opt/retropie/configs/all; B=/home/pi/.local/share/zanycade/panel/before; ES=/home/pi/.emulationstation/scripts
LINE_S="bash $D/tell start \"\$1\" \"\$2\" \"\$3\"   # LED panel"; LINE_E="bash $D/tell end   # LED panel"
if [ "$1" = --remove ]; then
  sudo systemctl disable --now zanypanel; sudo rm -f /etc/systemd/system/zanypanel.service; sudo systemctl daemon-reload
  sed -i '/# LED panel$/d' $C/runcommand-onstart.sh $C/runcommand-onend.sh; rm -f $ES/*/zanypanel.sh; echo "removed; the files stay in $D"; exit
fi
here=$(cd "$(dirname "$0")" && pwd)
if [ "$here" != $D ]; then mkdir -p $D; rm -rf $D/gifs $D/menu; cp -r "$here"/{pixeljoy.py,zanypanel.py,gifs96.py,fonts.json,library.json,gifs,menu,panel,tell,radio.sh,revive.sh,zanypanel.service,install.sh} $D/; fi
mkdir -p $B
for f in onstart onend; do
  h=$C/runcommand-$f.sh; [ -e $B/runcommand-$f.sh ] || cp -p $h $B/
  grep -q '# LED panel$' $h || { [ $f = onstart ] && l=$LINE_S || l=$LINE_E; printf '%s\n' "$l" | cat - $h > $B/new; cat $B/new > $h; rm $B/new; }
done
for e in screensaver-start:saver:1 screensaver-stop:saver:0 sleep:saver:1 wake:saver:0; do
  IFS=: read -r ev w v <<< "$e"; mkdir -p $ES/$ev; printf '#!/bin/bash\nbash %s/tell %s %s\n' $D $w $v > $ES/$ev/zanypanel.sh; chmod +x $ES/$ev/zanypanel.sh
done
sudo cp $D/zanypanel.service /etc/systemd/system/; sudo systemctl daemon-reload; sudo systemctl enable zanypanel 2>/dev/null; sudo systemctl restart zanypanel
echo installed
[ -s /home/pi/.local/share/zanycade/panel/address ] || echo "now tell it which panel: $D/panel find"
