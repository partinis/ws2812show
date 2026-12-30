"""WLED-inspired effect adaptation: Noise 3 (WLED effect ID 72).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 72
WLED_EFFECT_NAME = 'Noise 3'
WLED_FLAGS = '1'

class Noise3(Pattern):
    @classmethod
    def get_id(cls):
        return 388

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
