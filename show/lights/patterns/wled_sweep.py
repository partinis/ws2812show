"""WLED-inspired effect adaptation: Sweep (WLED effect ID 6).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 6
WLED_EFFECT_NAME = 'Sweep'
WLED_FLAGS = '1'

class Sweep(Pattern):
    @classmethod
    def get_id(cls):
        return 455

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wipe', WLED_EFFECT_ID, WLED_FLAGS)
