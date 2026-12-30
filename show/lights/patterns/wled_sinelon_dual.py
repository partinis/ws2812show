"""WLED-inspired effect adaptation: Sinelon Dual (WLED effect ID 93).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 93
WLED_EFFECT_NAME = 'Sinelon Dual'
WLED_FLAGS = '1'

class SinelonDual(Pattern):
    @classmethod
    def get_id(cls):
        return 434

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
