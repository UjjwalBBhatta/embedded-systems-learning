import time
from machine import Pin

p0 = Pin(4, Pin.OUT)
p1 = Pin(13, Pin.OUT)

st_300 = time.ticks_ms()
st_500 = time.ticks_ms()

while True:
    now = time.ticks_ms()
    if time.ticks_diff(now, st_300) > 300:
        p0.value((not p0.value()))
        st_300 = now
    if time.ticks_diff(now, st_500) > 500:
        p1.value(not p1.value())
        st_500 = now