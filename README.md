# Six_Key-Hackpad — 3-key macropad + rotary encoder

> **Status: prototype design in progress. Not yet manufacturing-ready or submitted.**

A compact XIAO RP2040 macropad based on the Hack Club Hackpad DIY workflow. The design target is a 3-key macro row plus an EC11 rotary encoder. The three keys provide Copy, Paste, and Undo; the encoder provides volume control and mute on press.

This is an original project workspace, not a copied submission. The PCB, case, and firmware must be reviewed and tested before ordering or claiming completion.

## Design targets
- Controller: Seeed Studio XIAO RP2040
- Inputs: 3 MX-compatible mechanical switches + EC11 encoder with push switch
- USB: USB-C through the XIAO module
- Firmware: KMK (CircuitPython)
- Enclosure: 3D-printed sandwich case, top switch plate and bottom shell
- PCB: custom two-layer layout designed for the XIAO module

## Repository layout
- `CAD/` — editable parametric enclosure source; STEP exports are pending CAD validation.
- `PCB/` — KiCad source and manufacturing exports are pending.
- `Firmware/` — KMK source and flashing notes.
- `BOM.csv` — initial parts list.
- `docs/` — design assumptions and validation gates.

## Build status

| Item | Status |
|---|---|
| Design concept and pin plan | Drafted |
| Firmware source | Initial draft |
| Editable enclosure source | Initial draft |
| KiCad schematic and routed PCB | Not yet created/validated |
| Gerber ZIP | Not generated |
| STEP assembly | Not generated |
| Physical assembly and USB test | Not tested |

Do not submit this repository as complete until the missing CAD/PCB exports exist, the PCB passes ERC/DRC, the firmware is tested on the actual XIAO RP2040, and README photos/screenshots show the real design.

## Pin plan (draft)

| Function | XIAO pin |
|---|---|
| Key 1 | D0 |
| Key 2 | D1 |
| Key 3 | D2 |
| Encoder A | D3 |
| Encoder B | D4 |
| Encoder push | D5 |
| Ground | GND |

Each key and encoder push switch connects its GPIO to GND and uses the microcontroller's internal pull-up. Confirm the XIAO pin mapping against the exact module footprint before final PCB routing.

## Firmware
See [Firmware/README.md](Firmware/README.md). The source is an initial KMK configuration and still needs a hardware test.

## CAD
See [CAD/enclosure.scad](CAD/enclosure.scad). It is editable OpenSCAD source, not a STEP export. Check switch cutouts, USB-C clearance, mounting geometry, and actual PCB dimensions before manufacturing.

## BOM
See [BOM.csv](BOM.csv). Verify component footprints and source availability before ordering.

## Reference
The project follows the PCB schematic, routed PCB, case, and firmware workflow in the [Hackpad DIY guide](https://hackpad.hackclub.com/guide). The guide asks makers to personalize the example rather than submit an unchanged copy.
