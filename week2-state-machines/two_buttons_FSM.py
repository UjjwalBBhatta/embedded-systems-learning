import time
from machine import Pin

#Input_pins: pulled up so when 0, tank is LOW and needs water
low_a = Pin(4, Pin.IN, Pin.PULL_UP)
low_b = Pin(13, Pin.IN, Pin.PULL_UP)

#Output_pins: LED's for now
pump_a = Pin(14, Pin.OUT, value=0)
pump_b = Pin(16, Pin.OUT, value=0)

DEBOUNCE_MS = 30
MAX_RUN_MS = 30_000 # how long it takes to fill one tank
COOLDOWN_MS = 5_000 #How long it stops between runs

IDLE, FILL_A, FILL_B, COOLDOWN = "IDLE", "FILL_A", "FILL_B", "COOLDOWN"

class Debounced:
    def __init__(self, pin):
        self.pin = pin
        self.stable = pin.value()
        self.last_raw = self.stable
        self.changed_at = time.ticks_ms()

    def update(self, now):
        raw = self.pin.value()
        if raw != self.last_raw:
            self.last_raw = raw
            self.changed_at = now
        elif raw != self.stable and time.ticks_diff(now, self.changed_at) >= DEBOUNCE_MS:
            self.stable = raw
    
    def is_low(self):
        return self.stable == 0

sa, sb = Debounced(low_a), Debounced(low_b)
state = IDLE
entered = time.ticks_ms()

def go(new_state, now):
    global state,entered
    print(f"{now}, {state} -> {new_state}")
    state, entered = new_state, now
    pump_a.value(1 if new_state == FILL_A else 0)
    pump_b.value(1 if new_state == FILL_B else 0)

while True:
    now = time.ticks_ms()
    sa.update(now)
    sb.update(now)
    elapsed = time.ticks_diff(now,entered)

    if state == IDLE:
        if sa.is_low():
            go(FILL_A, now)
        elif sb.is_low():
            go(FILL_B, now)
    elif state == FILL_A:
        if not sa.is_low() or elapsed >= MAX_RUN_MS:
            go(COOLDOWN, now)
    elif state == FILL_B:
        if not sb.is_low() or elapsed >= MAX_RUN_MS:
            go(COOLDOWN, now)
    elif state == COOLDOWN:
        if elapsed >= COOLDOWN_MS:
            go(IDLE, now)