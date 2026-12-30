"""WLED-inspired effect adaptation: Random Colors (WLED effect ID 5).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 5
WLED_EFFECT_NAME = 'Random Colors'
WLED_FLAGS = '1'

class RandomColors(Pattern):
    @classmethod
    def get_id(cls):
        return 418

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'random', WLED_EFFECT_ID, WLED_FLAGS)
