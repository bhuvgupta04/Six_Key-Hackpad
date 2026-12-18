# Firmware

Initial KMK/CircuitPython configuration for the XIAO RP2040.

## Intended behavior
- Key 1: Ctrl+C (Copy)
- Key 2: Ctrl+V (Paste)
- Key 3: Ctrl+Z (Undo)
- Encoder rotation: volume down/up
- Encoder press: mute

## Setup
1. Install CircuitPython for the Seeed XIAO RP2040.
2. Copy the KMK library folder to the CIRCUITPY drive.
3. Copy `main.py` to the CIRCUITPY root.
4. Confirm the board pin names and encoder wiring match the PCB.
5. Test each key and encoder direction on a computer.

This source is a starting configuration. It has not been run on physical hardware; verify the KMK version, scanner API, encoder API, and pin mapping before use.
