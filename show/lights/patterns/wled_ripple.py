"""WLED-inspired effect adaptation: Ripple (WLED effect ID 79).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 79
WLED_EFFECT_NAME = 'Ripple'
WLED_FLAGS = '12'

class Ripple(Pattern):
    @classmethod
    def get_id(cls):
        return 419

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'water', WLED_EFFECT_ID, WLED_FLAGS)
