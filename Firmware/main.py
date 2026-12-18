# Six Key Hackpad — initial KMK firmware
# Target: Seeed XIAO RP2040, 3 direct keys, EC11 encoder with push switch.
# NOT HARDWARE-TESTED: verify CircuitPython board pin names and wiring.

import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.modules.encoder import EncoderHandler

keyboard = KMKKeyboard()

# Each key switch connects its GPIO to GND; KeysScanner uses pull-ups.
keyboard.matrix = KeysScanner(
    pins=(board.D0, board.D1, board.D2),
    value_when_pressed=False,
)

# EC11 A, B, and push switch connect to D3, D4, D5 respectively.
encoder = EncoderHandler()
encoder.pins = ((board.D3, board.D4, board.D5),)
encoder.map = [
    ((KC.VOLD, KC.VOLU, KC.MUTE),),
]
keyboard.modules.append(encoder)

keyboard.keymap = [
    [KC.LCTRL(KC.C), KC.LCTRL(KC.V), KC.LCTRL(KC.Z)]
]

if __name__ == "__main__":
    keyboard.go()
