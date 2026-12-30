"""WLED-inspired effect adaptation: Ripple Peak (WLED effect ID 148).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 148
WLED_EFFECT_NAME = 'Ripple Peak'
WLED_FLAGS = '1A'

class RipplePeak(Pattern):
    @classmethod
    def get_id(cls):
        return 420

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
