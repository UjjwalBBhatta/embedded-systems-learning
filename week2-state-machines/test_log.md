# Test Log: Two-Tank FSM

All tests were conducted on the ESP32 running [`two_buttons_FSM.py`](two_buttons_FSM.py)
(date: 2026-12-22).

| Test | Expected | Result |
|---|---|---|
| Hold both buttons | A fills, cooldown, then B | As expected |
| Release A mid-fill | LED A off instantly | As expected |
| Hold A over 30 s | Cutoff, then cooldown | As expected |
| Quick tap | Nothing happens | As expected |
| Serial log | Every state change printed | As expected |

## Circuit

Buttons on GPIO 4 (tank A low) and GPIO 13 (tank B low) with internal pull-ups;
LEDs standing in for pumps on GPIO 14 (pump A) and GPIO 16 (pump B).

![Breadboard circuit for the two-tank FSM](notes/two_buttons_FSM_circuit.jpg)
