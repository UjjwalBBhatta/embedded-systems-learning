import time
from machine import Pin, ADC

drive = Pin(25, Pin.OUT, value=0)
sense = ADC(Pin(32), atten=ADC.ATTN_11DB)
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
            print(sense.read_uv() / 1_000_000, "V")
            time.sleep_ms(500)
            drive.value(0)
            state = RESTING
            entered = now


