bash $HOME/RetroPie-BGM-Player/bgm_system.sh -p
pkill -STOP mpg123
echo "quiting system:$1 emulator:$2 rom:$3"  >> ~/logs/gamerun.log
/home/pi/custom/setLedByGame.py emulationstation emulationstation emulationstation &
