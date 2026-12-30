"""WLED-inspired effect adaptation: Palette (WLED effect ID 65).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 65
WLED_EFFECT_NAME = 'Palette'
WLED_FLAGS = '1'

class Palette(Pattern):
    @classmethod
    def get_id(cls):
        return 398

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'rainbow', WLED_EFFECT_ID, WLED_FLAGS)
