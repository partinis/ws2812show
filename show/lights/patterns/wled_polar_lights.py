"""WLED-inspired effect adaptation: Polar Lights (WLED effect ID 174).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 174
WLED_EFFECT_NAME = 'Polar Lights'
WLED_FLAGS = '2'

class PolarLights(Pattern):
    @classmethod
    def get_id(cls):
        return 408

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
