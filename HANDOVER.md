# Handover: schematic as of 2026-11-20

Where the schematic stands, what is still open, and how to change it from this repo.
Written because the reasoning behind the last three sheets lives in sessions that will not follow the project.

## Where it stands

All six sheets are drawn and saved in `hardware/`. ERC is clean, and every pin of every part is on the net `tools/expected_nets.json` says it should be (`tools/check_nets.py`).

Power has no current limiter of its own, by decision: the PSU already limits pin 12 at about 130 mA (manual p.7, internal schematic). At a cold start an empty C16 then charges through the PSU's limiter, so pin 12 ramps up over tens of ms and Standby and SEL-enable assert at independent points on the ramp. C22 (2.2 µF across R26, Control IO) delays SEL-enable by about 150 ms so it always follows Standby; without it the PSU could briefly sit in external mode with Standby open while U3 is under-supplied. Root bench test 6 should scope pins 12, 13 and 5, VSEL and the output at switch-on, from a discharged C16.

## Open

Nothing below is in the schematic. The second full review (2026-11-20) found the first five items; the rest were known before.

- R40 (1206, 0.25 W) reaches its rating with VBULK shorted at the top of the PSU limiter's spread (0.26 W at 160 mA). A 1210 or 2010 part fixes it.
- With the PSU on and the buck off, VREF back-feeds +3V3 through U4's input protection (up to 0.9 mA). Bench check: PSU on, U6 EN tied to DGND, measure +3V3, STBY_CTRL and SEL_CTRL. If +3V3 exceeds about 0.4 V, add a 1k bleeder on it.
- If pin 12 drops and returns within the 40 to 200 ms C16 keeps the MCU alive, the output comes back at the old setpoint with no hold-off. Firmware should treat VREF on AIN2 below about 9 V as port loss: Standby low, both codes zero.
- Uncalibrated, a setpoint is good to ±0.49 V at the pin worst case (±0.26 V RSS), mostly the MCP4728's reference and gain. Firmware needs a two-point calibration per channel; after it about ±34 mV remains worst case (INL). The monitors are within −0.57 to +0.23 % before calibration. A fourth 27k/10k divider from VSEL or CSEL to the unused AIN3 would let firmware calibrate without a meter.
- On a soft port (bench test 5), setpoints above about 85 % clip while the port sits in its limit during a long transmit burst. Cap transmit power in firmware if so.
- A hung (not reset) MCU keeps the output on; a release signal that needs a toggling waveform would close that.
- Firmware must use only the MCP4728 writes that do not store to EEPROM, check the DAC's stored settings before releasing Standby, and leave Wi-Fi modem sleep on (within its 100 mA rating the port supplies about 0.75 W at +5V).
- GPIO2 is floating although the ESP32-C3 datasheet recommends a pull-up (Table 3-3). It needs the SuperMini's schematic.
- No ESD protection on the DB15 signal pins, and a short on VSEL or CSEL would overload the 0603 output resistors.
- J1's gender is assumed from a photo.
- Only U5 has an MPN. When the ceramics get theirs, check C17, C19 and C20 against DC bias: the AP63205 wants 22 µF effective at its output.
- The label `+3V3A` names two separate nets, one on Setpoint and one on Monitor.
- The manual gives the port supply as 11 to 15 V on p.7 and 12 to 15 V in the specification table on p.6; the design assumes 11 V.

Still needed: the SuperMini board schematic, a BAT54J datasheet or a different Schottky for D1 to D3, and the bench tests listed on the root sheet.

## Changing the schematic

Edit `hardware/` through Backplane's KiCad, not by copying files: it keeps the project open and saves in a format stock KiCad 10.0 cannot read.

`tools/check_nets.py` guards the connectivity. It compares a netlist export of the project with `tools/expected_nets.json`, pin by pin, and fails on any pin that moved, any nets that merged and any part pin that is not listed; its docstring has the command. After an intended change, edit the JSON in the same commit.

The sheets were first drawn by a generator. It was removed once all six had landed and is in the history at `f9f33fe` (`tools/gen_sheets.py`, `tools/kisch.py`).

## What the last three sheets contain

| Sheet | Design | Values and reasons |
|---|---|---|
| PSU Port | DA-15 plug, ground tie, supply TVS | R39 1R between AGND and DGND, value to confirm from the contact resistance of pins 4 and 11. D4 SMAJ18CA on the port supply. Shell unconnected until its link to earth is measured. |
| Power | Series Schottky, 10R, 1000 µF bulk capacitor, AP63205 fixed 5 V buck, Schottky to +5V | D6 stops the bulk capacitor feeding back into the port. R40 keeps most of a transmit burst's current in C16. The enable divider 220k/33k starts the buck at 8.5 to 9.1 V and stops it at about 7.2 V. D5 stops USB back-feeding the converter. |
| Setpoint | Clamped op-amp supply, zero offset, more gain | U5 LP2951-50QDRM3Q1 with 93.1k/12k gives 10.38 to 10.64 V, the ceiling for VSEL and CSEL. Only M3 orderables are certain to be TI's new die, whose 1.188 to 1.212 V reference and stability with ceramic output capacitors this depends on; an -ADJ part keeps the older reference and would reach 11.0 V. 3M3 from VREF into each inverting input pulls code 0 to the op-amp's lower limit. 42k2 feedback (G = 5.23) puts full scale at 10.2 V or more. |

## Datasheets used

All were read against the schematic on 2026-11-20 except where noted.

| Part | Source | Note |
|---|---|---|
| PSU manual | `~/Dev/Lab/lab-tools/ea-ps-3150-04-b/manuals/` | pin table and internal schematic on p.7 |
| ESP32-C3 | espressif.com `esp32-c3_datasheet_en.pdf` | v2.5 |
| MCP4728 | ww1.microchip.com `DeviceDoc/22187E.pdf` | internal reference 2.007 to 2.089 V |
| ADS1115 | ti.com `lit/ds/symlink/ads1115.pdf` | |
| OPA2197 | ti.com `lit/ds/symlink/opa2197.pdf` | SBOS737C; swing limits are 25 °C figures |
| BSS138 | diodes.com `Datasheets/ds30144.pdf` | on-resistance not tabulated at a 3.3 V gate |
| BAT54J | none | only a BAT54 array-family sheet (`ds30152.pdf`) was found |
| AP63205 | diodes.com `Datasheets/AP63200-AP63201-AP63203-AP63205.pdf` | DS41326 Rev 3-2; enable currents are typical only |
| LP2951 | ti.com `lit/ds/symlink/lp2951-q1.pdf` | SLVSAW6J, read 2026-11-21; Table 8-1 says which orderables carry which die |
| SS14 | vishay.com `docs/88746/ss12.pdf` | |
| SMAJ18CA | diodes.com `Datasheets/SMAJ5.0CA-SMAJ200CA.pdf` | DS19005 Rev 19-2 |
