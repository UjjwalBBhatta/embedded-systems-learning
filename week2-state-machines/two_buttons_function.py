import time
from machine import Pin

# --- Hardware Setup ---
# Active LOW: 0 = Tank needs water (button pressed), 1 = Tank full (button released)
sensor_1_pin = Pin(4, Pin.IN, Pin.PULL_UP)
sensor_2_pin = Pin(13, Pin.IN, Pin.PULL_UP)

tank_a_led = Pin(14, Pin.OUT, value=0)
tank_b_led = Pin(16, Pin.OUT, value=0)

# --- Timing Constants ---
DEBOUNCE_MS = 50
RUN_DURATION_MS = 10_000  

# --- States ---
STATE_IDLE = 0
STATE_RUN_A = 1
STATE_RUN_B = 2


class DebouncedSensor:
    def __init__(self, pin, debounce_ms=50):
        self.pin = pin
        self.debounce_ms = debounce_ms
        self.last_raw = pin.value()
        self.stable_state = self.last_raw
        self.last_change_time = time.ticks_ms()

    def update(self, now):
        raw = self.pin.value()
        if raw != self.last_raw:
            self.last_raw = raw
            self.last_change_time = now
        elif time.ticks_diff(now, self.last_change_time) >= self.debounce_ms:
            self.stable_state = raw

    def needs_water(self):
        return self.stable_state == 0  # Active LOW


# --- Initialize State Machine ---
s1 = DebouncedSensor(sensor_1_pin, DEBOUNCE_MS)
s2 = DebouncedSensor(sensor_2_pin, DEBOUNCE_MS)

current_state = STATE_IDLE
state_start_time = 0

print("System booted in STATE_IDLE")

while True:
    now = time.ticks_ms()

    # sample and debounce both sensors every tick
    s1.update(now)
    s2.update(now)

    # check State Transitions & Outputs
    if current_state == STATE_IDLE:
        tank_a_led.value(0)
        tank_b_led.value(0)

        # Check Tank A before Tank B
        if s1.needs_water():
            current_state = STATE_RUN_A
            state_start_time = now
            print("-> STATE_RUN_A")
        elif s2.needs_water():
            current_state = STATE_RUN_B
            state_start_time = now
            print("-> STATE_RUN_B")

    elif current_state == STATE_RUN_A:
        tank_a_led.value(1)
        tank_b_led.value(0)

        elapsed = time.ticks_diff(now, state_start_time)
        # Stop if timer finishes OR tank becomes full early
        if elapsed >= RUN_DURATION_MS or not s1.needs_water():
            tank_a_led.value(0)
            current_state = STATE_IDLE
            print("-> STATE_IDLE (Tank A complete)")

    elif current_state == STATE_RUN_B:
        tank_a_led.value(0)
        tank_b_led.value(1)

        elapsed = time.ticks_diff(now, state_start_time)
        if elapsed >= RUN_DURATION_MS or not s2.needs_water():
            tank_b_led.value(0)
            current_state = STATE_IDLE
            print("-> STATE_IDLE (Tank B complete)")

    time.sleep_ms(20)
