from machine import Pin
import time

p0 = Pin(26, Pin.IN, Pin.PULL_UP)
p1 = Pin(13, Pin.OUT)

info = [1, 0] #[last state, last debounce time]
last_blink = 0
period = 200
DEBOUNCE_TIME = 100

def debounce(info, now):
    return time.ticks_diff(now, info[1]) > DEBOUNCE_TIME

while True:
    now = time.ticks_ms()
    curr_state = p0.value()

    if curr_state != info[0]:
        if debounce(info, now):
            if curr_state == 0:  #When button is pressed it switches to zero as it is pulled up
                period = 800 if period == 200 else 200
            info[0] = curr_state
            info[1] = now

    if time.ticks_diff(now, last_blink) > period:
        p1.value(not p1.value())
        last_blink = now
