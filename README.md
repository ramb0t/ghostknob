# ghostknob

Wi-Fi interface box for the Elektro-Automatik EA-PS 3150-04 B bench supply (0–150 V, 4 A): an ESP32-C3 on the PSU's front 15-pin analog port sets voltage and current, switches the output and reads back the monitors.
It exists so the supply can be scripted; the unit has no digital interface and EA's own USB adapter (UTA12) is discontinued.

## Status

Schematic drawn; no board yet. `hardware/` is a KiCad project with a block-diagram root and six sheets (MCU, Setpoint, Monitor, Control IO, PSU Port, Power). ERC is clean. The files are saved by Backplane's KiCad (10.99) and no longer open in stock KiCad 10.0. The bench tests listed on the root sheet come before a board is ordered. Open items and how to resume are in `HANDOVER.md`.

## Safety

The port's ground is the PSU's output minus, so the whole box floats at output potential. Use a plastic enclosure, and never connect USB to the ESP32 while the DB15 is plugged in.

The PSU has no output switch of its own: if the cable is unplugged or the box loses power, it returns to local mode with the output on at the front-panel knob settings. Leave both knobs at zero while the box is fitted.

The setpoints have a hardware ceiling of 10.64 V, 106 % of full scale (U5 on the Setpoint sheet). Below that the PSU's OVP trimmer is the only hard limit, so set it for the load.

## References

Manual and port pinout (manual p.7): `~/Dev/Lab/lab-tools/ea-ps-3150-04-b/`.

## License

Copyright 2026 Ramb0t. The hardware design (`hardware/`, `mech/`, including the FreeCAD scripts that generate the enclosure) is licensed under CERN-OHL-P v2 (`LICENSE`); the helper scripts in `tools/` are MIT (`LICENSE-MIT`).
