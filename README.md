# Week 2 Progress Report: Non-Blocking Timing, Circuit Verification & State Machines

**Status:** In Progress  
**Hardware:** ESP32 DevKit, 830-point split-rail breadboard, LEDs, tactile buttons, $220\ \Omega$ & $10\text{ k}\Omega$ resistors  

---

## Completed So Far

### 1. Breadboard & Circuit Verification
- **Continuity Testing:** Used multimeter continuity mode to map the breadboard rails and confirmed the vertical power columns are split in the middle.
- **ESP32 Electrical Limits & Datasheet Study:**
  - Documented safe logic thresholds for $3.3\text{ V}$ operation: $V_{IL(\max)} = 0.825\text{ V}$, $V_{IH(\min)} = 2.475\text{ V}$, $V_{OL(\max)} = 0.33\text{ V}$, $V_{OH(\min)} = 2.64\text{ V}$, and max per-pin drive current $I_{\max} = 12\text{ mA}$.
  - Verified strapping pin restrictions (`GPIO 0, 2, 5, 12, 15`) and the $3.6\text{ V}$ absolute maximum rating.
- **KVL & LED Current Measurements ($3.3\text{ V}$ source + $220\ \Omega$ resistor):**
  - Measured voltage drop across the $220\ \Omega$ resistor across four readings ($1.15\text{ V}$, $1.12\text{ V}$, $1.15\text{ V}$, $1.15\text{ V}$).
  - Calculated loop current $I = \frac{1.15\text{ V}}{220\ \Omega} \approx 5.23\text{ mA}$ and LED forward voltage $V_{LED} = 3.3\text{ V} - 1.15\text{ V} = 2.15\text{ V}$.
- **Circuit Theory Notes:** Documented voltage dividers, potentiometers, Kirchhoff's Voltage Law (KVL), current dividers, Kirchhoff's Current Law (KCL), and current sourcing vs. sinking.

### 2. Non-Blocking Firmware (`time_LED.py`)
- Replaced blocking `time.sleep()` delays with non-blocking `utime.ticks_ms()` timing logic to control LED state changes without halting the main loop.

### 3. Finite State Machine (FSM) Architecture & Diagrams
- **FSM Fundamentals:** Mapped out states, transitions, and incoming/outgoing events using a 4-state button-debounced LED state chart (`LED OFF` $\rightarrow$ `DEBOUNCING to ON` $\rightarrow$ `LED ON` $\rightarrow$ `DEBOUNCING to OFF`).
- **Decoupled Sensor Debounce FSM:** Designed a standalone per-sensor debounce state machine (`EMPTY` $\rightarrow$ `DEBOUNCING to Full` $\rightarrow$ `FULL` $\rightarrow$ `DEBOUNCING to Empty`) so noisy float-switch transitions are filtered before reaching the main controller.
- **Multi-Tank Water Router FSM:** Designed the high-level tank routing state machine covering:
  - `IDLE` $\rightarrow$ `CHECKING TANK C` $\rightarrow$ `S0` (Tank C filling) / `Use Tank C motor`
  - Fallback check to `CHECKING UNDERGROUND` $\rightarrow$ `Use UG motor` or `WAIT` (15-minute dry-run cooldown rollback)
  - `CHECK ROOF TANKS` routing into `S1` (Tank B filling) or `S2` (Tank A filling) based on tank level priority.

---

## Next Up
- Implement the debounced button and multi-tank priority FSM in MicroPython on the breadboard using physical pushbuttons (simulated tank sensors) and LEDs (simulated pump/valve outputs).

