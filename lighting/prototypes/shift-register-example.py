// https://www.raspberrypi.org/forums/viewtopic.php?t=123237

def pulsePin(pin):
    # Pulse a pin high then low
    # the latch and the clock pins
    # need this to load in and output data
    GPIO.output(pin, 1)
    GPIO.output(pin, 0)


def outputValue(value):
    # Convert a decimal value to a binary one
    # then load that onto the shift register, one bit at a time
    # by setting the datapin high for 1, low for zero
    # Pulse the clock pin until all 16 bits have been loaded
    # on to the shift register
    # then pulse the latch pin to output the data

    sbin = "{0:016b}".format(value)
    print "binary for %s is %s " % (value, sbin)
    # step through one bit at a time
    for bit in sbin:
        print "bit  == ", bit
        if bit == "1":
            GPIO.output(data_pin, 1)
        else:
            GPIO.output(data_pin, 0)
        pulsePin(clock_pin)
    # all bits loaded, now output them
    pulsePin(latch_pin)