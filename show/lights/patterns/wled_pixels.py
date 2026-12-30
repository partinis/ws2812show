"""WLED-inspired effect adaptation: Pixels (WLED effect ID 128).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 128
WLED_EFFECT_NAME = 'Pixels'
WLED_FLAGS = '1A'

class Pixels(Pattern):
    @classmethod
    def get_id(cls):
        return 403

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'random', WLED_EFFECT_ID, WLED_FLAGS)
