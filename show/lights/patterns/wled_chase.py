"""WLED-inspired effect adaptation: Chase (WLED effect ID 28).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 28
WLED_EFFECT_NAME = 'Chase'
WLED_FLAGS = '1'

class Chase(Pattern):
    @classmethod
    def get_id(cls):
        return 314

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
