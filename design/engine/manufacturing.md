# Manufacturing: in-house machining

The turbine spindle and turbine stator are machined in-house, and the turbine rotor is planned in-house.

## Machines

| Machine | Use |
|---|---|
| 6040 router, 2.2 kW spindle, Mach3 control, A/B rotary (trunnion) | 4- and 5-axis milling of turbine and shaft parts. Conservative cutting values; flood coolant only (no air blast). |
| Two Trees CNC | PCB milling in FR4 |

The workshop runs from a backup power inverter because the mains voltage fluctuates.

## CAM

- Fusion 360 (turbine spindle and general work) and Mastercam 2025 (post: `MPFAN.pst`).
- Turbine rotor blades: 4 mm ball or bull-nose finishing tool fits the 2.6 rotor passage (throat gap 5.32 mm). The finished root fillet equals the tool corner radius; model it in CAD before FEA.

## Rotary axes

| Item | Value |
|---|---|
| Kinematics | A rotates about X; B rotates about Z (B table sits on A) |
| A travel | −90° to +90° |
| A axis centreline to B table face | 44.298 mm (inside the part; the table sits low in the cradle) |
| Direction | A+ (viewed from the front) lowers the front edge of the table; B+ is anticlockwise viewed from above |
| B axis counting | Continuous past 360° (no rollover in Mach3) |
| Drive | Belt from a stepper motor, not a worm: no self-locking, relies on stepper holding torque |
| Rotary base plate / tool holder | Ø200 mm; 34 mm wide × 50 mm tall |

The A-axis height was first measured at 44.215 mm with an edge finder; leaving out the 2 mm edge-finder radius caused a Y over-cut, corrected by moving the Mastercam model 2 mm down.

## NC-program conventions

- **G54 and the Mastercam WCS at the A/B intersection:** table centre in X/Y, Z on the A-axis line (44.298 mm above the table face). The impeller axis is Mastercam Z.
- **Work coordinates always:** start and end in G54; no machine-coordinate G28 / G53 retracts.
- **Safe Z = Z80** for retracts and rotations.
- **5-axis cuts with A positive** (table tipping toward the operator). Full 5-axis with A tilting, not A parked at 90°.

## Spindle VFD

Unbranded VFD with P0-xx parameter groups.

| Parameter | Setting | Note |
|---|---|---|
| P0-02 (run command) | 0, keypad RUN/STOP | Was 1 (terminals); Mach3's run signal stopped and restarted the spindle during heavy A/B moves |
| P0-03 (frequency source) | Keypad | Was 2 (analog from Mach3); spindle speed is set by hand, not by the program's S word |
| P0-08 | Keypad frequency | Was 400 |
| P0-10 | 400 Hz | Maximum frequency |
