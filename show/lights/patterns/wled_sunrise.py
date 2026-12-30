"""WLED-inspired effect adaptation: Sunrise (WLED effect ID 104).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 104
WLED_EFFECT_NAME = 'Sunrise'
WLED_FLAGS = '1'

class Sunrise(Pattern):
    @classmethod
    def get_id(cls):
        return 454

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sunrise', WLED_EFFECT_ID, WLED_FLAGS)
