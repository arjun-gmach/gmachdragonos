# Start, control and instrumentation

## Start sequence (planned)

1. **Air start.** Compressed air from a canister spins the engine up. Rotor speed is held by a PID loop on air pressure (valve position), with the Hall-effect sensor as feedback.
2. **Light-off.** Butane is opened by hand and ignited (spark plug in the plan; the current rig firmware drives a glow-plug relay).
3. **Preheat.** The ECU waits until a preheat temperature setpoint is reached.
4. **Liquid fuel.** The ECU starts the liquid-fuel pump and the engine accelerates toward self-sustaining speed.

## Controllers

| Role | Hardware |
|---|---|
| Engine ECU | Teensy 4.1. One controller acts as ECU, reads all sensors and outputs data for display. |
| Test rig control (current) | Arduino Mega running the rig over USB: air-valve servo with RPM PID, fuel-pump ESC, solenoids, glow plug, thermocouple, pitot pressures, automatic start sequence |
| Rig dashboard | Raspberry Pi serving the live dashboard on HDMI and the local network, logging each run to CSV |

Rig software is in this repository (`mega/`, `pi/`, `dashboard/`, `usb/`); see the [top-level README](../../README.md).

## Sensors

| Measurement | Plan |
|---|---|
| Temperature | **20** K-type mineral-insulated thermocouple probes, Ø1.5 mm, **brazed** through the walls to read gas temperatures. Compression fittings are not used. |
| Pressure | **20** pressure taps; transducers rated 1.2 MPa max |
| Speed | Hall-effect RPM sensor |
| Display | Live display of all channels on a laptop |

### Measurement stations

| Station | Measurements |
|---|---|
| Compressor stator (diffuser) outlet | Static pressure, dynamic (total) pressure, temperature |
| Turbine stator inlet | Static pressure, temperature, and gas velocity **measured directly** rather than calculated |
| Turbine shroud and disc side | Temperatures through shutdown and hot restart. These set the hot-restart case in the tip-clearance study (250 °C shroud assumed). |
