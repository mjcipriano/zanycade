bash /home/pi/zanycade-panel/tell start "$1" "$2" "$3"   # LED panel
bash $HOME/RetroPie-BGM-Player/bgm_system.sh -s
pkill -STOP mpg123
echo "starting system:$1 emulator:$2 rom:$3"  >> ~/logs/gamerun.log
/usr/bin/python3 /home/pi/custom/setLedByGame.py "$1" "$2" "$3" || echo "LED selection failed" >&2
# the line below is needed to use the joystick selection by name method
bash "/opt/retropie/supplementary/joystick-selection/js-onstart.sh" "$@"
