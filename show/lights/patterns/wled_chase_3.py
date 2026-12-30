"""WLED-inspired effect adaptation: Chase 3 (WLED effect ID 54).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 54
WLED_EFFECT_NAME = 'Chase 3'
WLED_FLAGS = '1'

class Chase3(Pattern):
    @classmethod
    def get_id(cls):
        return 316

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
