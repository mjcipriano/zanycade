bash $HOME/RetroPie-BGM-Player/bgm_system.sh -i --autostart
#while pgrep omxplayer >/dev/null; do sleep 1; done
/usr/bin/python3 /home/pi/custom/setLedByGame.py emulationstation --effect startup || echo "LED startup failed" >&2
# (sleep 10; mpg123 -Z /home/pi/RetroPie/roms/music/*.mp3 >/dev/null 2>&1) &
emulationstation #autou
