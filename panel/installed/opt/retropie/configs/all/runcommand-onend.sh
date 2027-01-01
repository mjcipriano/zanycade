bash /home/pi/zanycade-panel/tell end   # LED panel
bash $HOME/RetroPie-BGM-Player/bgm_system.sh -p
pkill -STOP mpg123
echo "quiting system:$1 emulator:$2 rom:$3"  >> ~/logs/gamerun.log
/usr/bin/python3 /home/pi/custom/setLedByGame.py emulationstation emulationstation emulationstation || echo "LED menu restore failed" >&2
