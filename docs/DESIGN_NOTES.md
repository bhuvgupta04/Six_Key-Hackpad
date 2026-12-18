# Design notes and validation gates

## Electrical architecture
- XIAO RP2040 is the USB HID controller.
- Each mechanical key is wired from one GPIO to GND.
- Internal pull-ups are used for the key inputs.
- EC11 A/B connect to two GPIO inputs; encoder common connects to GND.
- Encoder push connects to a separate GPIO and GND.
- No key matrix or per-key diodes are required for three independent direct inputs.

## Before PCB release
1. Confirm the exact XIAO RP2040 symbol and footprint from the Hack Club care package.
2. Confirm D0–D5 mapping against the XIAO pinout.
3. Confirm the EC11 footprint against the exact encoder part number.
4. Confirm MX switch footprint, orientation, and plate cutout.
5. Route all nets on a two-layer PCB and run KiCad ERC/DRC.
6. Check USB-C connector clearance and board outline against the enclosure.
7. Export Gerbers and inspect the 3D PCB view.
8. Export a complete STEP assembly including PCB, switches, encoder, top plate, and bottom shell.
9. Test firmware on the real controller and capture actual screenshots/photos.

## Known incomplete items
This repository currently contains early firmware and an editable OpenSCAD enclosure concept only. It does not yet contain validated KiCad project files, Gerbers, STEP exports, a verified BOM, or physical test evidence.
