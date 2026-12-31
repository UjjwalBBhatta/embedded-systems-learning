import time
from machine import Pin

drive = Pin(25, Pin.OUT, value=0)
sense = Pin(32, Pin.IN)
motor = Pin(4, Pin.OUT)
error_led = Pin(13, Pin.OUT)
button = Pin(14, Pin.IN, Pin.PULL_UP)


#Sensor Variables
S_RESTING, S_POWERED = "S_RESTING", "S_POWERED"
WET, DRY = "WET", "DRY"
sensor_state = S_RESTING
sensor_value = ""
PERIOD_MS = 2000
PULSE_MS = 5
count = 0
entered = time.ticks_ms()

#Motor Variables
M_RESTING, M_POWERED, M_PAUSED, ERROR = "M_RESTING", "M_POWERED", "M_PAUSED", "ERROR"
motor_state = "M_RESTING"
motor_start_time = 0

#Button Variables
DEBOUNCE_MS = 100

def motor_drive():
    """A function to turn motor on"""
    global motor_state, motor_start_time, sensor_value
    now = time.ticks_ms()
    if motor_state == M_RESTING and sensor_value == DRY:
        motor.value(1)
        print("LED_ON")
        motor_start_time = now
        motor_state = M_POWERED
    counter_time = time.ticks_diff(now, motor_start_time)
    if counter_time >= 10_000 and motor_state == "M_POWERED":
        motor.value(0)
        print("LED_OFF")
        motor_state = M_PAUSED
    if motor_state == M_PAUSED:
        if sensor_value == WET:
            motor_state = M_RESTING
        else:
            motor_state = ERROR
    if motor_state == ERROR:
        print("ERROR; MOTOR DRY AFTER RUNNING")
        blink_period = time.ticks_ms()
        while buttonPress() is False:
            led_now = time.ticks_ms()
            if time.ticks_diff(led_now, blink_period)>300:
                error_led.value(not error_led.value())
                blink_period = led_now
        motor_state = M_RESTING
        sensor_value = ""
        error_led.value(0)
        print("ERROR RESOLVED; MOTOR STATE: RESTING")  #Mayb add a resolution time later

def buttonPress():    #Returns a boolean
    button_trigger_last = 0
    button_now = time.ticks_ms()
    if button.value() == 0:
        if time.ticks_diff(button_now, button_trigger_last)>=DEBOUNCE_MS:
            if button.value() == 0:
                return True
            button_trigger_last = button_now
    else:
        return False


def sensor_drive():
    global entered, sensor_value, sensor_state, count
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
                sensor_value = WET
                print("WET")
            else:
                sensor_value = DRY
                print("DRY")
            sensor_state = S_RESTING
            print(f"Cycles: {count}")
            count = 0
            entered = now
        else:
            count += 1

while True:
    sensor_drive()
    motor_drive()

