import time
from machine import Pin

drive = Pin(25, Pin.OUT, value=0)
sense = Pin(32, Pin.IN)
motor = Pin(4, Pin.OUT)
error_led = Pin(13, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_UP)


PERIOD_MS = 2000
PULSE_MS = 5

count = 0

S_RESTING, S_POWERED = "S_RESTING", "S_POWERED"
sensor_state = S_RESTING
entered = time.ticks_ms()

M_RESTING, M_POWERED, M_PAUSED, ERROR = "M_RESTING", "M_POWERED", "M_PAUSED", "ERROR"
motor_state = "M_RESTING"
motor_start_time = 0
def motor_drive():
    """A function to turn motor on"""
    global motor_state, motor_start_time
    now = time.ticks_ms()
    if motor_state == "M_RESTING":
        motor.value(1)
        print("LED_ON")
        motor_start_time = now
        motor_state = "M_POWERED"
    counter_time = time.ticks_diff(now, motor_start_time)
    if counter_time >= 10_000 and motor_state == "M_POWERED":
        motor.value(0)
        print("LED_OFF")
        motor_state = "M_PAUSED"

def error():
    print("")

def debounce():
    print()

def sensor_drive():
    print()


while True:
    now = time.ticks_ms()
    elapsed = time.ticks_diff(now, entered)
    if sensor_state == S_RESTING:
        if elapsed >=PERIOD_MS:
            drive.value(1)
            sensor_state = S_POWERED
            entered = now
    elif sensor_state == S_POWERED:
        if elapsed >= PULSE_MS:
            check = sense.value()
            drive.value(0)
            if check==1:
                print("WET")
            else:
                print("DRY")
                motor_drive()
            sensor_state = S_RESTING
            print(f"Cycles: {count}")
            count = 0
            entered = now
        else:
            count += 1