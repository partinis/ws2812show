"""WLED-inspired effect adaptation: Colortwinkles (WLED effect ID 74).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 74
WLED_EFFECT_NAME = 'Colortwinkles'
WLED_FLAGS = '1'

class Colortwinkles(Pattern):
    @classmethod
    def get_id(cls):
        return 325

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sparkle', WLED_EFFECT_ID, WLED_FLAGS)
