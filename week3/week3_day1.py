import time
from machine import Pin

drive = Pin(25, Pin.OUT, value=0)
sense = Pin(32, Pin.IN, Pin.PULL_DOWN)

PERIOD_MS = 2000
PULSE_MS = 5

RESTING, POWERED = "RESTING", "POWERED"
state = RESTING
entered = time.ticks_ms()

while True:
    now = time.ticks_ms()
    elapsed = time.ticks_diff(now, entered)

    if state == RESTING:
        if elapsed >=PERIOD_MS:
            drive.value(1)
            state = POWERED
            entered = now
    elif state == POWERED:
        if elapsed >= PULSE_MS:
            if sense.value()==1:
                print("WET")
            else:
                print("DRY")
            drive.value(0)
            state = RESTING
            entered = now