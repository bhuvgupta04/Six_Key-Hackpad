# Six Key Hackpad — initial KMK firmware
# Hardware target: Seeed XIAO RP2040 + 3 keys + EC11 encoder
# NOT HARDWARE-TESTED: verify KMK version and pin mapping before use.

import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import KeysScanner
from kmk.modules.encoder import EncoderHandler

keyboard = KMKKeyboard()

# Three switches and encoder push: GPIO to GND, using internal pull-ups.
keyboard.matrix = KeysScanner(
    pins=(board.D0, board.D1, board.D2, board.D5),
    value_when_pressed=False,
)

# EC11 A/B connect to D3/D4; encoder common connects to GND.
encoder = EncoderHandler()
encoder.pins = ((board.D3, board.D4),)
encoder.map = ((KC.VOLD, KC.VOLU),)
keyboard.modules.append(encoder)

keyboard.keymap = [
    [KC.LCTRL(KC.C), KC.LCTRL(KC.V), KC.LCTRL(KC.Z), KC.MUTE]
]

if __name__ == "__main__":
    keyboard.go()
