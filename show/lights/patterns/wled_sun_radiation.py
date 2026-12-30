"""WLED-inspired effect adaptation: Sun Radiation (WLED effect ID 166).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 166
WLED_EFFECT_NAME = 'Sun Radiation'
WLED_FLAGS = '2'

class SunRadiation(Pattern):
    @classmethod
    def get_id(cls):
        return 453

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'sunrise', WLED_EFFECT_ID, WLED_FLAGS)
