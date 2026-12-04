import time
from machine import Pin

sensor_1 = Pin(4, Pin.IN, Pin.PULL_UP)
sensor_2 = Pin(13, Pin.IN, Pin.PULL_UP)

Tank_A = Pin(14, Pin.OUT, value=0)
Tank_B = Pin(16, Pin.OUT, value=0)

last_s1_state = sensor_1.value()
last_s2_state = sensor_2.value()

CHECK_INTERVAL_MS = 60_000  
RUN_DURATION_MS = 30_000    

last_check_time = time.ticks_ms()

def run_tank(tank_pin, duration_ms):
    tank_pin.value(1)
    start = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), start) < duration_ms:
        time.sleep_ms(50)
    tank_pin.value(0)

while True:
    now = time.ticks_ms()

    if time.ticks_diff(now, last_check_time) >= CHECK_INTERVAL_MS:
        curr_s1 = sensor_1.value()
        curr_s2 = sensor_2.value()

        s1_changed = (curr_s1 != last_s1_state)
        s2_changed = (curr_s2 != last_s2_state)

        last_s1_state = curr_s1
        last_s2_state = curr_s2

        if s1_changed:
            run_tank(Tank_A, RUN_DURATION_MS)

        if s2_changed:
            run_tank(Tank_B, RUN_DURATION_MS)

        last_check_time = time.ticks_ms()

    time.sleep_ms(50)
