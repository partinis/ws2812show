"""WLED-inspired effect adaptation: Shimmer (WLED effect ID 161).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 161
WLED_EFFECT_NAME = 'Shimmer'
WLED_FLAGS = '1'

class Shimmer(Pattern):
    @classmethod
    def get_id(cls):
        return 510

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'shimmer', WLED_EFFECT_ID, WLED_FLAGS)
