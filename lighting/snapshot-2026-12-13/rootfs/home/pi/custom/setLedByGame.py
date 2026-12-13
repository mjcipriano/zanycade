#!/usr/bin/python
import sys
import os
import logging
from board import SCL, SDA
import busio
import time
# Import the PCA9685 module.
from adafruit_pca9685 import PCA9685


# Default Values

maxValue = 65535
stepSize =1024 
delayTime = 0.001
numLEDs = 16
waveDelay = 0.05
breathDelay = 0.001

#waveArray = [6,[3,1],[2,0],[4,5],14,[11,9],[10,8],[12,13]]
waveArray = [6,[3,1],[2,0],[4,5],14,[11,9],[10,8],[12,13], [12,13], [10,8], [11,9], 14, [4,5], [2,0], [3,1], 6]


def setLED(ledNum, value=maxValue):
    pca.channels[ledNum].duty_cycle = value

def clearLED(ledNum):
    setLED(ledNum,0)

def clearAllLED():
    for x in range(numLEDs):
        clearLED(x)

def setAllLED(value=maxValue):
    for x in range(numLEDs):
        setLED(x,value)

def breathAll(numTimes, thisDelay=breathDelay):
    for a in range(numTimes):
        for b in range(0,maxValue,stepSize):
            setAllLED(b)
            time.sleep(thisDelay)
        # Now off   
        for b in range(maxValue,0,-stepSize):
            setAllLED(b)
            time.sleep(thisDelay)

def breathOn(ledNum, thisDelay=breathDelay):
    if (isinstance(ledNum, int)) :
        for b in range(0,maxValue,stepSize):
            setLED(ledNum, b)
            time.sleep(thisDelay)
    else :
        for b in range(0,maxValue,stepSize):
            for thisLED in ledNum:
                setLED(thisLED, b)
            time.sleep(thisDelay)

def breathOff(ledNum, thisDelay=breathDelay):
    if (isinstance(ledNum, int)) :
        for b in range(maxValue,0,-stepSize):
            setLED(ledNum, b)
            time.sleep(thisDelay)
    else :
        for b in range(maxValue,0,-stepSize):
            for thisLED in ledNum:
                setLED(thisLED, b)
            time.sleep(thisDelay)

def wave(thisDelay=waveDelay):
    for outLED in waveArray:
        if (isinstance(outLED, int)) :
           clearAllLED()
           setLED(outLED)
           time.sleep(thisDelay)
        else :
            for inLED in outLED :
                if(isinstance(inLED, int)):
                    setLED(inLED)
            time.sleep(thisDelay)
            clearAllLED()

def waveBreath(thisDelay=waveDelay):
    for outLED in waveArray:
        if (isinstance(outLED, int)) :
           breathOn(outLED)
           time.sleep(thisDelay)
           breathOff(outLED)
        else :
            breathOn(outLED)
            time.sleep(thisDelay)
            breathOff(outLED)




total = len(sys.argv)
cmdargs = str(sys.argv)

logging.basicConfig(filename='/home/pi/custom/setLED.log', format='%(levelname)s:%(message)s',  level=logging.DEBUG)

logging.info ("The total numbers of args passed to the script: %d " % total)
logging.info("Args list: %s " % cmdargs)

inputSystem = 'emulationstation'
inputEmulator = ''
inputRom = ''

if (len(sys.argv) > 1) :
    inputSystem = sys.argv[1]
if (len(sys.argv) > 2) :
    inputEmulator = sys.argv[2]
if (len(sys.argv) > 3) :
    inputRom = sys.argv[3]

#logging.info("%s %s %s ", inputSystem, inputEmulator, inputRom)

# Create the I2C bus interface.
i2c_bus = busio.I2C(SCL, SDA)

# Create a simple PCA9685 class instance.
pca = PCA9685(i2c_bus)

# Set the PWM frequency to 60hz.
pca.frequency = 60

#breathOn(1)
#breathOn(2)
#breathOn([3,4])
#breathOn([5,6])
#breathOff([1,2,3,4])

#waveBreath()
#waveBreath()
#wave()
#clearAllLED()
#breathOn(range(0,16))
#breathOff(range(0,16))

buttonAssignments = { 
        '/home/pi/RetroPie/roms/arcade/1943.zip': [1,3,9,11],
        '/home/pi/RetroPie/roms/arcade/simpsons.zip': [1,3,9,11],
        '/home/pi/RetroPie/roms/arcade/1941.zip': [0,1,8,9],
        '/home/pi/RetroPie/roms/godot-engine/DotsAdventure.zip':[0,1,8,9],
        'smw':[0,1,3,8,9,11],
        'atari2600':[1,9],
        'atari7800':[0,1,8,9],
        'nes':[0,1,8,9],
        'mastersystem':[0,1,8,9],
        'megadrive':[0,1,3,8,9,11],
        'neogeo':[0,1,2,3,8,9,10,11],
        'pcengine':[0,1,8,9],
        'sega32x':[0,1,2,3,4,5,8,9,10,11,12,13],
        'lr-superflappybirds': [0,8],
        'superflappybirds': [0,8],
        'jumpnbump': [0,8],
        'emulationstation': range(0,16),
}

#print (sys.argv[3])

# First check rom name
thisGameButtons = buttonAssignments.get(inputRom)
if not thisGameButtons :
    thisGameButtons = buttonAssignments.get(inputSystem)
if not thisGameButtons :
    thisGameButtons = buttonAssignments.get(inputEmulator)

# Play animation first
clearAllLED()
breathAll(1)
clearAllLED()
wave()
breathAll(1)



# Set buttons

if thisGameButtons :
    breathOn(thisGameButtons)
else :
    # Check system
    breathOn(range(0,16))
    breathOff(range(0,16))

if(inputRom ==  "startup") :
    waveBreath()
    waveBreath()
    wave()
    clearAllLED()
    breathOn(range(0,16))
    breathOff(range(0,16))
    breathOn(range(0,16))



